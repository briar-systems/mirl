[mirl](../../../README.md) / [machine](../../README.md) / [select](../README.md) / [engine](README.md) / **base**

# mirl.machine.select.engine.base

what every part of the selection engine stands on: its state's release, its refusals, its vectors and the register an
ir value is held in

Source: [`src/machine/select/engine/base.mach`](../../../../../src/machine/select/engine/base.mach)

Uses types from [`mirl.ir.id`](../../../ir/id.md), [`mirl.ir.opcode.row`](../../../ir/opcode/row.md), [`mirl.machine.select.reach`](../reach.md), [`mirl.target.record`](../../../target/record.md).

| Functions | |
| :--- | :--- |
| [`stop`](#stop) | stop the selection for `why`, kept on it, which the public entry hands back |
| [`state_dnit`](#state_dnit) | give back the storage a selection holds |
| [`unlaid`](#unlaid) | the refusal of a failed query of the data layout: the allocator's where storage was refused, else the type it gives no extent |
| [`alloc_err`](#alloc_err) | stop the selection for the allocator's refusal |
| [`push_u32`](#push_u32) | append to a list, stopping the selection where storage is refused |
| [`grow`](#grow) | grow a list to at least `n` entries, each new one `x` |
| [`grow_bool`](#grow_bool) | grow a list of flags to at least `n` entries, each new one false |
| [`instruction`](#instruction) | the data of an instruction of the function being selected |
| [`value`](#value) | the data of a value of the function being selected |
| [`pure`](#pure) | whether an instruction of an opcode neither traps nor touches memory |
| [`context_of`](#context_of) | the selector's context, none for a selection with none |
| [`reached`](#reached) | a refusal of the table's reach as selection's, the allocator's refusal kept as the allocator's |
| [`hold_of`](#hold_of) | the row of the table's holds that holds a type, its one row the build meets, none where the build meets none |
| [`hold_for`](#hold_for) | the row of the table's holds that holds a type (`hold_of`), a refusal where the build meets none |

---

## Functions

### stop

```mach
pub fun stop(st: *State, why: Error) *Error
```

stop the selection for `why`, kept on it, which the public entry hands back

### state_dnit

```mach
pub fun state_dnit(st: *State)
```

give back the storage a selection holds

### unlaid

```mach
pub fun unlaid(e: mirl.target.record.Error, ty: Type) Error
```

the refusal of a failed query of the data layout: the allocator's where storage was refused, else the type it
gives no extent

### alloc_err

```mach
pub fun alloc_err(st: *State, e: std.allocator.Error) err[*Error]
```

stop the selection for the allocator's refusal

### push_u32

```mach
pub fun push_u32(st: *State, v: *std.collections.vector.Vector[u32], x: u32) err[*Error]
```

append to a list, stopping the selection where storage is refused

### grow

```mach
pub fun grow(st: *State, v: *std.collections.vector.Vector[u32], n: usize, x: u32) err[*Error]
```

grow a list to at least `n` entries, each new one `x`

### grow_bool

```mach
pub fun grow_bool(st: *State, v: *std.collections.vector.Vector[bool], n: usize) err[*Error]
```

grow a list of flags to at least `n` entries, each new one false

### instruction

```mach
pub fun instruction(st: *State, i: mirl.ir.id.Instruction) *InstructionData
```

the data of an instruction of the function being selected

### value

```mach
pub fun value(st: *State, v: mirl.ir.id.Value) *ValueData
```

the data of a value of the function being selected

### pure

```mach
pub fun pure(op: mirl.ir.opcode.row.Opcode) bool
```

whether an instruction of an opcode neither traps nor touches memory

### context_of

```mach
pub fun context_of(s: *Selector) opt[*masc.core.state.Context]
```

the selector's context, none for a selection with none

### reached

```mach
pub fun reached(e: mirl.machine.select.reach.Error) Error
```

a refusal of the table's reach as selection's, the allocator's refusal kept as the allocator's

### hold_of

```mach
pub fun hold_of(st: *State, ty: Type) res[opt[u32], *Error]
```

the row of the table's holds that holds a type, its one row the build meets, none where the build meets none

### hold_for

```mach
pub fun hold_for(st: *State, ty: Type) res[u32, *Error]
```

the row of the table's holds that holds a type (`hold_of`), a refusal where the build meets none

