[mirl](../README.md) / [opt](README.md) / **instance**

# mirl.opt.instance

what a pass may ask of an instance and its row before it merges or moves it

one owner for the questions common subexpression elimination and the loop
passes both put to a row.

Source: [`src/opt/instance.mach`](../../../src/opt/instance.mach)

Uses types from [`mirl.pass.refusal`](../pass/refusal.md).

| Type | | |
| :--- | :--- | :--- |
| [`Prefix`](#prefix) | `tag` | how much of the header stands before an instruction that runs on every entry |

| Functions | |
| :--- | :--- |
| [`limit_alignment`](#limit_alignment) | limit a moved or copied access to the alignment proved where it now runs |
| [`reads_only`](#reads_only) | whether a row only reads memory, with no ordering to state |
| [`plain`](#plain) | whether an instance gives results, ends nothing, and is neither volatile nor kept, so it may stand for another or move |
| [`scalar`](#scalar) | whether a value of type `ty` is a scalar a register holds: an integer, a float, a pointer or a vector |
| [`whole`](#whole) | whether an instruction gives one aggregate that something takes whole, as a store, a call or a return does and an `extract` of a member does not |
| [`pure_call`](#pure_call) | whether a call reaches no memory beyond its callee's frame, as the declaration it trusts states (`read.call_effects`), so its results depend on its arguments alone: an equal call it dominates gives the same results, and returned where it did |
| [`may_stop`](#may_stop) | whether the program may stop at instruction `d`, or never come back from it, so what stands after it may not run: a division whose traps nothing tested before it, a call whose callee may trap or never return, or one that states nothing, and an inline block or a target's own op, which may leave the function |
| [`row_of`](#row_of) | the row of an instruction's opcode, or why it has none |
| [`past`](#past) | the prefix past instruction `d`, which stays, where the prefix before it is `p` |

---

## Types

### Prefix

```mach
pub tag Prefix: u8 {
    clear;
    faults;
    none;
}
```

how much of the header stands before an instruction that runs on every entry

| Case | Payload | |
| :--- | :--- | :--- |
| `clear` |  | nothing that traps or writes and stays |
| `faults` |  | only plain reads that stay, whose one trap is a fault, so a fault of the instruction's own coming first changes only which fault fires |
| `none` |  | something else, or the instruction is not in the header |

## Functions

### limit_alignment

```mach
pub fun limit_alignment(b: *Body, i: Instruction, align: u64)
```

limit a moved or copied access to the alignment proved where it now runs

| Parameter | |
| :--- | :--- |
| `b` | the body holding the access |
| `i` | the access |
| `align` | the alignment its address is known to hold |

### reads_only

```mach
pub fun reads_only(r: *Row) bool
```

whether a row only reads memory, with no ordering to state

### plain

```mach
pub fun plain(d: *InstructionData, r: *Row) bool
```

whether an instance gives results, ends nothing, and is neither volatile nor
kept, so it may stand for another or move

### scalar

```mach
pub fun scalar(m: *Module, ty: Type) bool
```

whether a value of type `ty` is a scalar a register holds: an integer, a float, a pointer or a vector

### whole

```mach
pub fun whole(m: *Module, b: *Body, d: *InstructionData) bool
```

whether an instruction gives one aggregate that something takes whole, as a store, a call or a return does and an
`extract` of a member does not. a store of a load beside it moves the bytes from memory to memory
(`mirl.legal.aggregate`), where apart from it the value is held in registers between the two

### pure_call

```mach
pub fun pure_call(m: *Module, b: *Body, d: *InstructionData) bool
```

whether a call reaches no memory beyond its callee's frame, as the declaration it trusts states
(`read.call_effects`), so its results depend on its arguments alone: an equal call it dominates gives the same
results, and returned where it did. a call that may trap or never return keeps the place it runs at, since its
trap or its endlessness is its arguments' too, so it moves only where it runs on every path it ran on

### may_stop

```mach
pub fun may_stop(m: *Module, b: *Body, d: *InstructionData) bool
```

whether the program may stop at instruction `d`, or never come back from it, so what stands after it may not run: a
division whose traps nothing tested before it, a call whose callee may trap or never return, or one that states
nothing, and an inline block or a target's own op, which may leave the function. a write that stands before it has
happened when it stops (doc/ir.md 6.1), so none is removed for one after it or moved past it. the fault of an access
is not counted, since the address a program reads or writes is one it may

### row_of

```mach
pub fun row_of(d: *InstructionData) res[*Row, mirl.pass.refusal.Error]
```

the row of an instruction's opcode, or why it has none

### past

```mach
pub fun past(d: *InstructionData, p: Prefix) res[Prefix, mirl.pass.refusal.Error]
```

the prefix past instruction `d`, which stays, where the prefix before it is `p`

