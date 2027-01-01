[mirl](../README.md) / [machine](README.md) / **zero**

# mirl.machine.zero

the writing of a row of a register and zero in the set's row of that register alone once registers are allocated

an instruction of a row a zeroing names (`isa.Zeroing`), its register at
operand 0 and zero at operand 1, is rewritten as the zeroing's row of that
register at every operand: x86's `mov eax, 0` as `xor eax, eax`, `cmp rax,
0` as `test rax, rax`, and a load of a float or vector zero as `xorps xmm0,
xmm0` or `vpxor ymm0, ymm0, ymm0`, by the first zeroing of the row whose
row the build admits. zero is the immediate zero, or a memory operand that
reads bytes the program never writes and that are all zero: an address of nothing but a
symbol and no addend, the symbol a global of the module that is constant,
defined here with an initial value, not replaceable and not seen by another
image, so no write and no other definition reaches its bytes, and its value
zero, or bits that are zero, or an aggregate of such lanes, as every
constant the pool legalisation loads is, and the read is not volatile. the zeroing states that the two
rows leave every location both leave defined the same. the rewriting is
made only where every location the two rows leave unlike each other, one
touching it and the other not or the zeroing row leaving unspecified what
the first defines, is dead after it (`mirl.machine.dead`), as the flags
x86's xor writes and its move does not, or the auxiliary carry flag test
leaves unspecified where cmp defines it. this runs after the frame, the
copies and the loops and before layout, where every location is assigned.

nothing here names a set: the rows are the set's zeroings, read as data.

Source: [`src/machine/zero.mach`](../../../src/machine/zero.mach)

| Functions | |
| :--- | :--- |
| [`zero`](#zero) | rewrite every instruction of a row and zero of function `f` whose zeroing leaves nothing live unlike it |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `ZERO` | `Pass` | `Pass{...}` | the step's record, by which a build turns it on or off |

## Functions

### zero

```mach
pub fun zero(a: *std.allocator.Allocator, f: *Function, ctx: *masc.core.state.Context, zs: Zeroings, m: *Module) err[std.allocator.Error]
```

rewrite every instruction of a row and zero of function `f` whose zeroing leaves nothing live unlike it

| Parameter | |
| :--- | :--- |
| `a` | the allocator the rewriting takes and gives back |
| `f` | the allocated, framed function, its copies lowered and loops expanded, not yet laid out |
| `ctx` | the context masc's footprints are asked under |
| `zs` | the set's zeroings |
| `m` | the module, whose globals a memory operand names |
| **returns** | ok, or the allocator's refusal, the function then holding the instructions rewritten so far |

