[mirl](../../README.md) / [legal](../README.md) / [abi](README.md) / **work**

# mirl.legal.abi.work

the lowering of one function and the code it emits: the record the modules
of the abi legalisation share, what it asks of the types and the layout, and
the instructions, constants and stack slots it builds

Source: [`src/legal/abi/work.mach`](../../../../src/legal/abi/work.mach)

Uses types from [`mirl.ir.module`](../../ir/module.md), [`mirl.ir.type.table`](../../ir/type/table.md), [`mirl.pass.refusal`](../../pass/refusal.md).

| Type | | |
| :--- | :--- | :--- |
| [`Work`](#work) | `rec` | one function's lowering |

| Functions | |
| :--- | :--- |
| [`body_of`](#body_of) | the body of the function |
| [`graph_of`](#graph_of) | the graph of the function's blocks, made the first time it is asked for |
| [`mark`](#mark) | where the storage of a slot the pass made for one call begins or ends, marked public as a marker reads no value |
| [`ir`](#ir) | an edit of the module as the outcome of the pass |
| [`shape_of`](#shape_of) | the shape of a type |
| [`intern`](#intern) | the type of a shape |
| [`integer_type`](#integer_type) | the integer type of a width |
| [`aggregate`](#aggregate) | whether a type is held in memory rather than as one scalar |
| [`size_of`](#size_of) | the bytes a type takes in memory |
| [`align_of`](#align_of) | the alignment of a type in memory |
| [`integer`](#integer) | a constant integer of a type in the function |
| [`no_targets`](#no_targets) | an empty list of branch targets |
| [`make`](#make) | emit an instruction of one result at the builder, its type read from its operands and immediates |
| [`unary`](#unary) | a conversion of a value to a type |
| [`binary`](#binary) | an operation of two values |
| [`load`](#load) | a load at the builder |
| [`store`](#store) | a store at the builder |
| [`address`](#address) | the address an offset past another, as secret as the base alone: the offset follows from types, so a piece of a secret value has a public address |
| [`built`](#built) | end what the builder made, giving the first refusal it met |
| [`slot`](#slot) | a stack slot of a type at the entry's head, where every slot the pass makes stands, so it dominates every use, stating public the bytes a declaration `held` of what it keeps leaves (`publics_of`), none stating nothing |
| [`at_head`](#at_head) | build at the entry's head, past the stack slots made there |
| [`block_of`](#block_of) | the block an instruction stands in |
| [`kind_of`](#kind_of) | the kind of register a place is in, none for a place that is no register |
| [`derived_unary`](#derived_unary) | an instruction forming a piece from bytes the pass moves, which carries no secrecy mark: a mark would declare the register it writes secret whatever the bytes hold (`machine/emit/handover.seed_results`), where the walk takes the secrecy of what it computes from the loads, each marked as the value is |
| [`derived_binary`](#derived_binary) | `binary` of values the pass moves, which carry no secrecy mark of their own |
| [`reading`](#reading) | the flags of a load the pass makes of bytes another access read: public and coherent as that access states them |
| [`stated_load`](#stated_load) | a load stating what `reads` states, as the access the bytes it reads were loaded by states them |
| [`note_unused`](#note_unused) | keep an aggregate load the pass read pieces from, to go once nothing uses it |
| [`unmark`](#unmark) | take out the markers of a slot's storage, before memory that is no slot of the function stands in for it for the whole function |

---

## Types

### Work

```mach
pub rec Work {
    m:          *Module;
    t:          *Target;
    basis:      opt[*Basis];
    build:      *Build;
    passages:   *Passages;
    convention: *Resolved;
    own:        *Resolved;
    l:          *Layout;
    f:          Function;
    entry:      Block;
    slots:      Instruction;
    ptr:        Type;
    slot:       Type;
    offset:     Type;
    unused:     Vector[Instruction];
    apart:      Vector[Value];
    carrier:    opt[Value];
    storage:    opt[Instruction];
    graph:      opt[Graph];
}
```

one function's lowering

| Field | Type | |
| :--- | :--- | :--- |
| `m` | `*Module` | the module |
| `t` | `*Target` | the target, whose capabilities bound the words a copy moves |
| `basis` | `opt[*Basis]` | the build's selection, which says which float formats it holds |
| `build` | `*Build` | the build |
| `passages` | `*Passages` | the module's signatures placed under the build's rows |
| `convention` | `*Resolved` | the row the entry, return or call being lowered is under, the one its signature names, set as it is classified |
| `own` | `*Resolved` | the row the function is defined under, which a call it makes leaving it as a jump must keep (`call.tail_admits`) |
| `l` | `*Layout` | the module's data layout |
| `f` | `Function` | the function |
| `entry` | `Block` | its entry block |
| `slots` | `Instruction` | the first stack slot made at the entry's head, the last of the head, `NO_INSTRUCTION` before one is made |
| `ptr` | `Type` | the pointer type an address has |
| `slot` | `Type` | the pointer type a stack slot's address has, into the target's slot space |
| `offset` | `Type` | the integer type an address offset has |
| `unused` | `Vector[Instruction]` | aggregate loads the pass read pieces from, which go once unused |
| `apart` | `Vector[Value]` | the slots whose address no use lets out, noted before a call is rewritten (`slots_apart`) |
| `carrier` | `opt[Value]` | the parameter the caller's result address arrives in, when a result travels by reference |
| `storage` | `opt[Instruction]` | the instruction that addresses the result's memory through the carrier, made once a variable is bound to that memory |
| `graph` | `opt[Graph]` | the graph of the function's blocks, none until one is asked for |

## Functions

### body_of

```mach
pub fun body_of(w: *Work) *Body
```

the body of the function

| Parameter | |
| :--- | :--- |
| `w` | the function's work |
| **returns** | the body |

### graph_of

```mach
pub fun graph_of(w: *Work) res[*Graph, mirl.pass.refusal.Error]
```

the graph of the function's blocks, made the first time it is asked for. the pass adds no block and no edge, so it
stays the graph of the body throughout

| Parameter | |
| :--- | :--- |
| `w` | the function's work |
| **returns** | the graph, or why it was not made |

### mark

```mach
pub fun mark(bld: *Builder, slot: Value, begins: bool)
```

where the storage of a slot the pass made for one call begins or ends, marked public as a marker reads no value

| Parameter | |
| :--- | :--- |
| `bld` | the builder |
| `slot` | the slot's address |
| `begins` | whether its storage begins |

### ir

```mach
pub fun ir(r: err[mirl.ir.module.Error]) err[mirl.pass.refusal.Error]
```

an edit of the module as the outcome of the pass

| Parameter | |
| :--- | :--- |
| `r` | the edit's |
| **returns** | the pass's outcome |

### shape_of

```mach
pub fun shape_of(w: *Work, ty: Type) res[mirl.ir.type.table.Shape, mirl.pass.refusal.Error]
```

the shape of a type

| Parameter | |
| :--- | :--- |
| `w` | the function's work |
| `ty` | the type |
| **returns** | the shape |

### intern

```mach
pub fun intern(w: *Work, s: mirl.ir.type.table.Shape) res[Type, mirl.pass.refusal.Error]
```

the type of a shape

| Parameter | |
| :--- | :--- |
| `w` | the function's work |
| `s` | the shape |
| **returns** | the type |

### integer_type

```mach
pub fun integer_type(w: *Work, width: u32) res[Type, mirl.pass.refusal.Error]
```

the integer type of a width

| Parameter | |
| :--- | :--- |
| `w` | the function's work |
| `width` | its bits |
| **returns** | the type |

### aggregate

```mach
pub fun aggregate(s: mirl.ir.type.table.Shape) bool
```

whether a type is held in memory rather than as one scalar

| Parameter | |
| :--- | :--- |
| `s` | the type's shape |
| **returns** | whether it is |

### size_of

```mach
pub fun size_of(w: *Work, ty: Type) res[u64, mirl.pass.refusal.Error]
```

the bytes a type takes in memory

| Parameter | |
| :--- | :--- |
| `w` | the function's work |
| `ty` | the type |
| **returns** | its bytes, or why it has none |

### align_of

```mach
pub fun align_of(w: *Work, ty: Type) res[u64, mirl.pass.refusal.Error]
```

the alignment of a type in memory

| Parameter | |
| :--- | :--- |
| `w` | the function's work |
| `ty` | the type |
| **returns** | its alignment in bytes, or why it has none |

### integer

```mach
pub fun integer(w: *Work, ty: Type, x: u64) res[Value, mirl.pass.refusal.Error]
```

a constant integer of a type in the function

| Parameter | |
| :--- | :--- |
| `w` | the function's work |
| `ty` | the integer type |
| `x` | the constant |
| **returns** | the constant's value |

### no_targets

```mach
pub fun no_targets() Slice[Branch]
```

an empty list of branch targets

| Parameter | |
| :--- | :--- |
| **returns** | the list |

### make

```mach
pub fun make(bld: *Builder, code: Opcode, operands: Slice[Value], immediates: Slice[Immediate]) Value
```

emit an instruction of one result at the builder, its type read from its operands and immediates. it answers the
body's first value once the builder refused a call, which `built` reports

| Parameter | |
| :--- | :--- |
| `bld` | the builder |
| `code` | the opcode |
| `operands` | its operands |
| `immediates` | its immediates |
| **returns** | the result |

### unary

```mach
pub fun unary(bld: *Builder, code: Opcode, v: Value, to: Type) Value
```

a conversion of a value to a type

| Parameter | |
| :--- | :--- |
| `bld` | the builder |
| `code` | the opcode |
| `v` | the operand |
| `to` | the type converted to |
| **returns** | the result |

### binary

```mach
pub fun binary(bld: *Builder, code: Opcode, a: Value, b: Value) Value
```

an operation of two values

| Parameter | |
| :--- | :--- |
| `bld` | the builder |
| `code` | the opcode |
| `a` | the first operand |
| `b` | the second |
| **returns** | the result |

### load

```mach
pub fun load(bld: *Builder, address: Value, ty: Type, align: u64) Value
```

a load at the builder

| Parameter | |
| :--- | :--- |
| `bld` | the builder |
| `address` | what it reads |
| `ty` | the type read |
| `align` | the alignment it states |
| **returns** | the loaded value |

### store

```mach
pub fun store(bld: *Builder, address: Value, v: Value, align: u64)
```

a store at the builder

| Parameter | |
| :--- | :--- |
| `bld` | the builder |
| `address` | what it writes |
| `v` | the value written |
| `align` | the alignment it states |

### address

```mach
pub fun address(w: *Work, bld: *Builder, base: Value, offset: u64) res[Value, mirl.pass.refusal.Error]
```

the address an offset past another, as secret as the base alone: the
offset follows from types, so a piece of a secret value has a public address

| Parameter | |
| :--- | :--- |
| `w` | the function's work |
| `bld` | the builder |
| `base` | the address stepped from |
| `offset` | the bytes past it |
| **returns** | the address |

### built

```mach
pub fun built(bld: *Builder) err[mirl.pass.refusal.Error]
```

end what the builder made, giving the first refusal it met

| Parameter | |
| :--- | :--- |
| `bld` | the builder |
| **returns** | nothing, or the first refusal |

### slot

```mach
pub fun slot(w: *Work, ty: Type, align: u64, held: opt[Secrecy]) res[Value, mirl.pass.refusal.Error]
```

a stack slot of a type at the entry's head, where every slot the pass makes
stands, so it dominates every use, stating public the bytes a declaration
`held` of what it keeps leaves (`publics_of`), none stating nothing

| Parameter | |
| :--- | :--- |
| `w` | the function's work |
| `ty` | the type it holds |
| `align` | its alignment in bytes |
| `held` | what a declaration states of its secrecy |
| **returns** | the slot's address |

### at_head

```mach
pub fun at_head(w: *Work, bld: *Builder)
```

build at the entry's head, past the stack slots made there

| Parameter | |
| :--- | :--- |
| `w` | the function's work |
| `bld` | the builder |

### block_of

```mach
pub fun block_of(b: *Body, i: Instruction) Block
```

the block an instruction stands in

| Parameter | |
| :--- | :--- |
| `b` | the body |
| `i` | the instruction |
| **returns** | the block, the first for an instruction placed in none |

### kind_of

```mach
pub fun kind_of(w: *Work, p: Place) opt[masc.core.register.Kind]
```

the kind of register a place is in, none for a place that is no register

| Parameter | |
| :--- | :--- |
| `w` | the function's work |
| `p` | the place, under the work's row |
| **returns** | the kind, or none |

### derived_unary

```mach
pub fun derived_unary(bld: *Builder, code: Opcode, v: Value, to: Type) Value
```

an instruction forming a piece from bytes the pass moves, which carries no secrecy mark: a mark would declare the
register it writes secret whatever the bytes hold (`machine/emit/handover.seed_results`), where the walk takes the
secrecy of what it computes from the loads, each marked as the value is

| Parameter | |
| :--- | :--- |
| `bld` | the builder |
| `code` | the opcode |
| `v` | the operand |
| `to` | the type converted to |
| **returns** | the result |

### derived_binary

```mach
pub fun derived_binary(bld: *Builder, code: Opcode, a: Value, b: Value) Value
```

`binary` of values the pass moves, which carry no secrecy mark of their own

| Parameter | |
| :--- | :--- |
| `bld` | the builder |
| `code` | the opcode |
| `a` | the first operand |
| `b` | the second |
| **returns** | the result |

### reading

```mach
pub fun reading(public: bool, coherent: bool) Flags
```

the flags of a load the pass makes of bytes another access read: public and coherent as that access states them

| Parameter | |
| :--- | :--- |
| `public` | whether the access states it public |
| `coherent` | whether the access is coherent |
| **returns** | the flags |

### stated_load

```mach
pub fun stated_load(bld: *Builder, address: Value, ty: Type, align: u64, reads: Flags) Value
```

a load stating what `reads` states, as the access the bytes it reads were loaded by states them

| Parameter | |
| :--- | :--- |
| `bld` | the builder |
| `address` | what it reads |
| `ty` | the type read |
| `align` | the alignment it states |
| `reads` | what the load states |
| **returns** | the loaded value |

### note_unused

```mach
pub fun note_unused(w: *Work, i: Instruction) err[mirl.pass.refusal.Error]
```

keep an aggregate load the pass read pieces from, to go once nothing uses it

| Parameter | |
| :--- | :--- |
| `w` | the function's work |
| `i` | the load |
| **returns** | nothing, or why it was refused |

### unmark

```mach
pub fun unmark(w: *Work, slot: Value) err[mirl.pass.refusal.Error]
```

take out the markers of a slot's storage, before memory that is no slot of
the function stands in for it for the whole function

| Parameter | |
| :--- | :--- |
| `w` | the function's work |
| `slot` | the slot's address |
| **returns** | nothing, or why it was refused |

