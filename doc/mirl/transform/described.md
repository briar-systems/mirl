[mirl](../README.md) / [transform](README.md) / **described**

# mirl.transform.described

keeping a variable described when what held it goes

a record or a storage binding never decides what code is made, so a pass
moves them after it has decided from the uses alone. a variable whose storage
is replaced by other memory is described at that memory's address.

Source: [`src/transform/described.mach`](../../../src/transform/described.mach)

Uses types from [`mirl.ir.point`](../ir/point.md), [`mirl.pass.refusal`](../pass/refusal.md).

| Type | | |
| :--- | :--- | :--- |
| [`Stored`](#stored) | `rec` | the variables a stack slot holds |
| [`Told`](#told) | `rec` | one record as it stands on one way through the blocks |
| [`Reader`](#reader) | `rec` | a record that stands in one block and reads a value of another |

| Functions | |
| :--- | :--- |
| [`at`](#at) | what a record reads for a variable in memory: the address, and what the memory there holds |
| [`held`](#held) | the type the stack slot an alloca makes holds, none for one that states no type |
| [`moved`](#moved) | describe the variables bound to a stack slot in the memory that stands in for it, which holds what the slot would from the cursor on |
| [`stood`](#stood) | describe variables in the memory that stands in for the slot which held them, as `moved` |
| [`unloaded`](#unloaded) | describe the variables whose records read an aggregate in the memory it was loaded from, before the load goes |
| [`tell`](#tell) | the records of a block, in the order a way through it runs them |
| [`passed_by`](#passed_by) | run the records of the blocks an edge is about to pass by on that edge: before the branch it leaves where the branch has no other way out, and otherwise nowhere, which leaves their variables unavailable where the edge arrives |
| [`defines`](#defines) | whether block `k` defines value `v`, as a parameter or as a result of an instruction in it |
| [`beyond`](#beyond) | the records outside a block that read a value it defines, which stand where the block may dominate no longer once an edge passes it by |
| [`reread`](#reread) | make a record read another value, its steps kept, or leave its variable unavailable |
| [`apart`](#apart) | leave every record outside a block that reads a value the block defines without it, once an edge passes the block by |

---

## Types

### Stored

```mach
pub rec Stored {
    bindings: Bindings;
    piece:    mirl.ir.point.Bits;
    held:     opt[Type];
}
```

the variables a stack slot holds

| Field | Type | |
| :--- | :--- | :--- |
| `bindings` | `Bindings` | the variables, UNBOUND for none |
| `piece` | `mirl.ir.point.Bits` | the bits of them it holds |
| `held` | `opt[Type]` | the type the slot holds, none where its alloca states none |

### Told

```mach
pub rec Told {
    binding: Binding;
    piece:   mirl.ir.point.Bits;
    reads:   Reads;
}
```

one record as it stands on one way through the blocks

| Field | Type | |
| :--- | :--- | :--- |
| `binding` | `Binding` | the variable |
| `piece` | `mirl.ir.point.Bits` | the bits of it the record gives |
| `reads` | `Reads` | what gives them on that way |

### Reader

```mach
pub rec Reader {
    record: u32;
    value:  Value;
    at:     Block;
}
```

a record that stands in one block and reads a value of another

| Field | Type | |
| :--- | :--- | :--- |
| `record` | `u32` | its position among the body's records |
| `value` | `Value` | the value it reads |
| `at` | `Block` | the block it stands in |

## Functions

### at

```mach
pub fun at(m: *Module, address: Value, ty: Type) res[Reads, mirl.pass.refusal.Error]
```

what a record reads for a variable in memory: the address, and what the memory there holds

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `address` | the pointer to the memory, which holds the variable for as long as the record stands |
| `ty` | the type the memory holds |
| **returns** | the reading, or why it was refused |

### held

```mach
pub fun held(d: *InstructionData) opt[Type]
```

the type the stack slot an alloca makes holds, none for one that states no type

### moved

```mach
pub fun moved(m: *Module, f: Function, bld: *Builder, slot: Instruction, address: Value) err[mirl.pass.refusal.Error]
```

describe the variables bound to a stack slot in the memory that stands in for it, which holds what the slot would
from the cursor on. another slot takes the bindings on its alloca beside its own, where a promotion reads them, and any other
address is read by a record at the cursor

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `f` | the function |
| `bld` | a builder in the function, at the point the memory holds the variables from |
| `slot` | the slot's alloca, which is going |
| `address` | the address of the memory in its place |
| **returns** | nothing, or why it was refused |

### stood

```mach
pub fun stood(m: *Module, f: Function, bld: *Builder, from: Stored, address: Value) err[mirl.pass.refusal.Error]
```

describe variables in the memory that stands in for the slot which held them, as `moved`. the slot may be another
function's, whose variables a copy of its code makes its own

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `f` | the function the memory is in |
| `bld` | a builder in the function, at the point the memory holds the variables from |
| `from` | the variables, as `f` names them, and what their slot held |
| `address` | the address of the memory in the slot's place |
| **returns** | nothing, or why it was refused |

### unloaded

```mach
pub fun unloaded(m: *Module, f: Function, v: Value, address: Value) err[mirl.pass.refusal.Error]
```

describe the variables whose records read an aggregate in the memory it was loaded from, before the load goes. the
memory must hold the aggregate at every point the records stand at and after. a record that reads it through steps
is left to go with it

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `f` | the function |
| `v` | the load's result |
| `address` | the address it was loaded from |
| **returns** | nothing, or why it was refused |

### tell

```mach
pub fun tell(b: *Body, k: Block, out: *std.collections.vector.Vector[Told]) err[mirl.pass.refusal.Error]
```

the records of a block, in the order a way through it runs them

| Parameter | |
| :--- | :--- |
| `b` | the body |
| `k` | the block |
| `out` | the records, added to |
| **returns** | nothing, or why it was refused |

### passed_by

```mach
pub fun passed_by(m: *Module, f: Function, from: Instruction, to: Block, told: Slice[Told]) err[mirl.pass.refusal.Error]
```

run the records of the blocks an edge is about to pass by on that edge: before the branch it leaves where the branch
has no other way out, and otherwise nowhere, which leaves their variables unavailable where the edge arrives

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `f` | the function |
| `from` | the branch the edge leaves |
| `to` | the block it will enter |
| `told` | the records, each reading a value that stands at `from` |
| **returns** | nothing, or why it was refused |

### defines

```mach
pub fun defines(b: *Body, k: Block, v: Value) bool
```

whether block `k` defines value `v`, as a parameter or as a result of an instruction in it

### beyond

```mach
pub fun beyond(b: *Body, k: Block, out: *std.collections.vector.Vector[Reader]) err[mirl.pass.refusal.Error]
```

the records outside a block that read a value it defines, which stand where the block may dominate no longer once an
edge passes it by. the body's records are walked only where some record reads one

| Parameter | |
| :--- | :--- |
| `b` | the body |
| `k` | the block |
| `out` | the records, added to |
| **returns** | nothing, or why it was refused |

### reread

```mach
pub fun reread(m: *Module, f: Function, r: u32, to: opt[Value]) err[mirl.pass.refusal.Error]
```

make a record read another value, its steps kept, or leave its variable unavailable

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `f` | the function |
| `r` | the record's position among the body's records |
| `to` | the value it reads from now on, none for no value |
| **returns** | nothing, or why it was refused |

### apart

```mach
pub fun apart(m: *Module, f: Function, k: Block, scratch: *std.allocator.Allocator) err[mirl.pass.refusal.Error]
```

leave every record outside a block that reads a value the block defines without it, once an edge passes the block by

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `f` | the function |
| `k` | the block |
| `scratch` | storage for the call |
| **returns** | nothing, or why it was refused |

