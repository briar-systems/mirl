[mirl](../README.md) / [opt](README.md) / **hoist**

# mirl.opt.hoist

constant hoisting: a constant the target makes again each time it is read, read inside a loop, is made once ahead
of it and carried through the loop as a parameter of its header

a value with no operands may still cost an instruction at every read. a register target makes such a value in the code
where an instruction reads it, so a loop that reads it pays for it on every trip. the class is every constant the
target makes with an instruction at each read: an integer of at most 64 bits no signed 32-bit immediate holds, the
address of a symbol (a global or a function) where it is formed in a register, and a float or vector constant the
target reads from read-only data (`mirl.legal.pool`) or makes in a register (`mirl.transform.pool.made`). for each
loop, every member of the class an instruction of the loop's blocks reads, one for each type and value however many
constants of the module hold it, becomes a new parameter of the loop's header: each edge entering the header from
outside the loop passes the constant and each back edge passes the parameter, so the parameter holds the constant on
every trip, and the loop's instructions read the parameter in its place. the constant is made once, where the loop is
entered, and a pooled one is loaded there, since the pool's load goes ahead of the edge that passes it.

a read leaves its constant alone where selection folds it into the instruction: an integer read in any role but a
value or a stored value (an offset, an index, a length, a call's argument and a branch's argument keep it), and an
address read as the address of an access or of an add whose offset or index is a constant, which selection folds
into the access's displacement. an address read as the address of an add whose offset or index is not a constant,
or as a value or a stored value, is formed in a register each time, as x86-64's lea of a rip-relative address,
aarch64's adrp and add and risc-v's auipc and addi. the judgement reads the opcode rows' roles and no target's
table, so it carries only where no register table mirl states folds the address: none states an access of a symbol
plus a register. a direct access of a symbol is left alone though aarch64 and risc-v form its high part at each
read, since only the selection table says what folds, which this pass does not read.

the rule covers loops and not straight-line code. a second read of a constant in one block, or along a dominating
path, would reuse the first only if the constant had a definition that dominates both reads, and the ir gives a
constant none: a loop header's parameter is the one place a pass can make it a value. reuse in straight-line code
belongs to the machine form: selection makes a constant at each read by the table's constant rules, the instructions
that make one value are shared where one dominates the other (`mirl.machine.constants`), and the allocator makes a
constant again in place of spilling it.

a carried constant holds a register through the whole loop, so it is weighed against the loop's pressure: the most
values of its bank (the general registers, or the float and vector registers) the liveness of the function holds at
once at any point of the loop's blocks, against the registers of that bank the target's selection admits and its
convention does not reserve. a constant is carried only where that, less the constants already carried through the
loop, leaves a register free, so a loop never trades the instruction that makes a constant for a spill and a reload of
it. the constants with the most reads in the loop are weighed first.

where the loop calls, a register the call does not preserve holds a constant no longer than to that call, and the
allocator makes it again past it. for a constant an instruction forms that costs what the read in place did. one the
target reads from read-only data costs more, since the instruction that wants it may read it from there itself and the
copy made again is a load of its own. so such a constant is weighed as well against the registers every call of the
loop preserves over its width, less the most values live across one, and stays at its reads where none is left.

a loop around another is weighed first and carries the constant for both, so a constant is carried once where it has
room there. one it has no room for is weighed again for each loop within, as a loop that calls nothing holds what the
one around it, which calls, cannot. a loop whose header is the function's entry carries nothing, since the entry's
parameters are the function's. a stack or logical target reads every such constant as an immediate or a value of the
module, so the pass applies to register targets alone. it runs after the family's legalisations, ahead of the pool
and of the shift bounding's second run, whose counts and masks an immediate holds, so it sees every constant the
legalisations make, the words a wide integer is split into and the addresses typed address folding forms, each as
selection will read it.

it costs each loop its instructions times the constants it reads, and the liveness of the function
where a loop reads a constant. it reads the loops and the liveness of the function (and through them its graph and
dominator tree). it adds a parameter and edge arguments and moves no edge, and it changes which registers a loop
holds, so it is held to no constant-time proof and breaks constant time: every function that requires it is
skipped.

Source: [`src/opt/hoist.mach`](../../../src/opt/hoist.mach)

Uses types from [`mirl.ir.module`](../ir/module.md), [`mirl.pass.refusal`](../pass/refusal.md).

| Type | | |
| :--- | :--- | :--- |
| [`Points`](#points) | `tag` | the points of a loop's blocks its peak is taken over (`peak`) |

| Functions | |
| :--- | :--- |
| [`bank_of`](#bank_of) | the bank a value of a type is held in |
| [`registers`](#registers) | the registers of each bank a value may take: of the class of single registers of the bank with the most, those the build's selection admits that hold no fixed role and the convention does not reserve |
| [`preserved`](#preserved) | the registers a value of a type stays in across a call: those of its bank the build's selection admits that the call's convention preserves over the value's width |
| [`peak`](#peak) | the most values of each bank live at once at some points of a loop's blocks, by a walk back through each block from the values live out of it |
| [`made_again`](#made_again) | count the constants some blocks read that the target makes again at each read, each of which the pass holds in a register through their loop where one is free |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `HOIST` | `Pass` | `Pass{...}` | the pass: it adds parameters and arguments and moves no edge |
| `GENERAL` | `usize` | `0` | the bank of the integers and addresses |
| `OTHER` | `usize` | `1` | the bank of the floats and vectors |

## Types

### Points

```mach
pub tag Points: u8 {
    all;
    calls;
}
```

the points of a loop's blocks its peak is taken over (`peak`)

| Case | Payload | |
| :--- | :--- | :--- |
| `all` |  | every one |
| `calls` |  | across each call, between its arguments and its results |

## Functions

### bank_of

```mach
pub fun bank_of(m: *mirl.ir.module.Module, ty: Type) usize
```

the bank a value of a type is held in

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `ty` | the type |
| **returns** | `GENERAL` or `OTHER` |

### registers

```mach
pub fun registers(c: *Context, scratch: *std.allocator.Allocator, out: *u32) err[mirl.pass.refusal.Error]
```

the registers of each bank a value may take: of the class of single registers of the bank with the most, those the
build's selection admits that hold no fixed role and the convention does not reserve. none without a selection

| Parameter | |
| :--- | :--- |
| `c` | the run of passes |
| `scratch` | where the count of each class goes |
| `out` | a count for each bank, `GENERAL` and `OTHER` |
| **returns** | ok, or the allocator's refusal |

### preserved

```mach
pub fun preserved(c: *Context, call: *InstructionData, ty: Type) res[opt[u32], mirl.pass.refusal.Error]
```

the registers a value of a type stays in across a call: those of its bank the build's selection admits that the call's
convention preserves over the value's width

| Parameter | |
| :--- | :--- |
| `c` | the run of passes |
| `call` | the call |
| `ty` | the type |
| **returns** | how many, none where the target states no registers, no convention of the call's or no size of the type, or why the call could not be read |

### peak

```mach
pub fun peak(m: *mirl.ir.module.Module, b: *Body, live: *Liveness, blocks: Slice[u32], points: Points, scratch: *std.allocator.Allocator, out: *u32) err[mirl.pass.refusal.Error]
```

the most values of each bank live at once at some points of a loop's blocks, by a walk back through each block from
the values live out of it

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `b` | the body |
| `live` | its liveness |
| `blocks` | the loop's blocks |
| `points` | which points |
| `scratch` | where the walk's set goes |
| `out` | a count for each bank, `GENERAL` and `OTHER` |
| **returns** | ok, or why it could not be walked |

### made_again

```mach
pub fun made_again(c: *Context, f: Function, b: *Body, blocks: Slice[u32], scratch: *std.allocator.Allocator, out: *u32) err[mirl.pass.refusal.Error]
```

count the constants some blocks read that the target makes again at each read, each of which the pass holds in a
register through their loop where one is free

| Parameter | |
| :--- | :--- |
| `c` | the run of passes |
| `f` | the function |
| `b` | its body |
| `blocks` | the blocks |
| `scratch` | where the constants go |
| `out` | a count for each bank, `GENERAL` and `OTHER`, added to |
| **returns** | ok, or why they could not be read |

