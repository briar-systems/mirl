# The constant folder

`mirl.fold` is the one place an operation of the opcode table is evaluated on constants. There is exactly one definition of each operation, and it is here. A front end that needs the value of an operation at compile time, such as a constant expression or a `comptime` block, calls the folder. It never evaluates the operation itself, so the compile-time value and the run-time value cannot differ. There is no IR interpreter.

## The operation

```
fold(a: *Allocator, t: *types.Table, nans: Slice[Nans], req: Request) Outcome
```

`fold` evaluates one operation and gives a result or a refusal.

- `a` is the allocator the results are taken from.
- `t` is the type table the request's types are in. The folder may intern a mask type in it.
- `nans` is the not-a-number the target's float operations return in each format, the rule at a format's index its own, as `mirl.target.basis.nans` reads it for the build. A front end folding for a target passes that target's rules, and the folding passes read them once a function.
- `req` is the operation, a `Request`.

A **request** holds the opcode, its operands in order (the fixed ones and then the tail) and one immediate per slot of the row. Lists are borrowed for the call. An **operand** is a constant `Value` and a flag saying whether it is secret. A **value** is a type, which is an integer, a float or a vector of either, and one `Bits` per lane of the lane type, a scalar being one lane. Each `Bits` holds the type and the bits in 64-bit words, low word first.

The **outcome** is one of two cases.

- `folded` holds the results, one value per result of the row in order, and a flag saying whether they are secret by the row's secrecy rule. The caller owns them until `release(a, folded)`.
- `refused` holds why there is no constant.

## Refusals

| refusal | meaning |
|---|---|
| `unfoldable` | the row is not evaluated on constants |
| `trap` | the operation would trap, by this trap of its row |
| `check` | the request breaks a typing rule of its row, with the checker's error |
| `operand` | the operand at this position does not hold one lane of bits per lane of its type |
| `types` | the type table refused a read |
| `alloc` | the allocator refused storage for a result |
| `nan` | a float result is a not-a-number whose bits the target leaves unspecified or does not state for its format |

An operation that would trap is refused by the trap and never answered. A fold gives exactly what the operation gives when it runs, or it refuses.

The folder decides nothing by opcode name. The row decides everything but the arithmetic. Its rules type the request through the one checker, its traps refuse what would trap, its overshift rule settles shifts past the width, its order settles comparisons of a not-a-number, and its secrecy rule marks the results. The arithmetic itself is the entry the row states in its `folding` field (`mirl.ir.opcode.folding`), `unfoldable` for a row that is not evaluated on constants. What a row is algebraically it states in its `algebra` field (`mirl.ir.opcode.algebra`), so the two sit with every other fact of the opcode and cannot fall out of step with it.

## What folds

Every row that reads or writes memory, transfers control, computes an address from a pointer or has declared secrecy is unfoldable, and so is every row whose operands or results are aggregates, an inline assembly block or a target op. These are `load`, `store`, `alloca`, `ptr.add`, `ptr.member`, `ptr.index`, `func.addr`, `br`, `cbr`, `switch`, `call`, `call.placed`, `ret`, `ret.placed`, `ptrtoint`, `inttoptr`, `unreachable`, `fence`, `mem.copy`, `mem.fill`, `extract`, `insert`, `asm`, `target.op`, `target.op.memory`, `timing.read`, `timing.set`, `timing.restore`, `arg.incoming`, `arg.outgoing` and every atomic opcode. Every other row folds, including the vector opcodes, the reductions and `declassify`.

The constant folding pass reads one of those rows itself, never through the folder: a `load` of a global the program never writes (`mirl.ir.module.fixed`: constant, defined by the module with an initial value, not thread-local, and replaced by nothing outside it) at an offset fixed in the code, and an `extract` of a member of the aggregate such a load gave, is the constant the global's initial value holds there, laid out by the target's data layout (`mirl.opt.fixed`). A number or a vector of numbers is read from those bytes, and a pointer from an address the initial value holds exactly there, a function's as a `func.addr`. A read that reaches past the global, part of an address, a byte that may be secret, or an address space whose pointers have no representation in memory is left to run. It also reads a `ptrtoint` of the null pointer, the `zero` constant of a pointer type, as the integer zero, since every bit of it is zero, so a test of a function pointer known to be null folds. A call whose callee is the null pointer is undefined, so the pass ends its block there with `unreachable`, and the call and everything after it go with the blocks no edge reaches.

## Secrecy

An operand carries a flag saying whether it is secret, and `folded` says whether the results are secret by the row's secrecy rule. A caller that places the results as constants in a function that requires constant time never places a public constant over a secret result: folding never produces a public value from a secret computation there, so the constant folding pass leaves such an instruction in place. Anywhere else a secrecy mark binds no pass (`mirl.ir.module.secret_in`), and the pass folds it as any other.

## Formats the build does not hold

The constant folding pass places no result of a float format the build holds no row of. Such a format is computed on its encoding by the half precision legalisation, which runs before the pass and makes a value of the format only where the convention places one, as its encoding reinterpreted. Folding that reinterpretation would give a constant of the format, which no rule of the target materialises.

## Not-a-number results

A float operation that gives a not-a-number gives one with a sign and payload that the IR leaves unspecified, and the target states which one it returns for each format it holds (`Nans`). The folder computes one: a not-a-number operand gives itself quieted, the first such operand when there are several, or the first signalling one where the target's priority puts those first, and an invalid operation gives the target's default not-a-number. The result's format's rule then decides what the fold gives, in one place for every float operation, `fpromote` and `fdemote` among them.

- `canonical`: the format's canonical quiet not-a-number, as RISC-V returns.
- `propagate`: the computed one, its operand's payload quieted. Its `Propagation` states the default not-a-number's sign and the priority among operands: `first`, the first not-a-number operand of the instruction, as x86-64 returns, or `signalling`, the first signalling one and otherwise the first quiet one, as AArch64's FPProcessNaNs chooses. Its `fused` states the order an `fma`'s operands are taken in: `operands`, the IR's, `addend`, the addend first, as AArch64's FPMulAdd calls FPProcessNaNs3, or `unordered`, as x86's FMA forms, which take the IR's operands in whichever order the selection chose, so an `fma` with two or more not-a-number operands is refused as `nan` there. Its `product` states what an `fma` of an infinity, a zero and a quiet not-a-number gives, which IEEE 754 leaves open: `addend`, the not-a-number, as x86's FMA forms, `default`, the default one, as AArch64's FPMulAdd, or `unordered`, neither fixed, as in SPIR-V, where such an `fma` is refused as `nan` too.
  A commutative operation, `fadd` and `fmul` among them, orders its operands no more than its algebra does, and selection reads them in whichever order is shorter. So one of two not-a-numbers, or a reduction that meets two, is refused as `nan` where the priority would give another with them exchanged.
- `unspecified`, or a format the target states no rule for: no fold, refused as `nan`, so the operation runs and gives what the target gives.

`fneg`, `fabs` and `fcopysign` work on the sign bit alone and keep every other bit, a not-a-number's included, so the rule does not touch them, and nor does `bitcast`, `select` or any other operation that moves bits unchanged.

## Floats

The folder computes every float format from its row of the number format table with exact multiword arithmetic and one rounding. It names no format, so a new row of the table folds as it stands.
