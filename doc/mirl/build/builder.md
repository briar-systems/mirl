[mirl](../README.md) / [build](README.md) / **builder**

# mirl.build.builder

the builder: the one maker of instructions and value binding records

it places each instruction at its cursor and fills its metadata record from
the sticky attributes, and binds a variable at its cursor's point with no
attribute at all. every call answers with a plain id, and the first
call refused is kept with what was being built, after which every call is
refused and answers a stand-in. a front end reads `done` once at the end.

Source: [`src/build/builder.mach`](../../../src/build/builder.mach)

Uses types from [`mirl.build.failure`](failure.md), [`mirl.ir.point`](../ir/point.md), [`mirl.ir.type.table`](../ir/type/table.md).

| Type | | |
| :--- | :--- | :--- |
| [`Cursor`](#cursor) | `tag` | where the next instruction goes |
| [`Builder`](#builder) | `rec` | a builder over one module |

| Functions | |
| :--- | :--- |
| [`make`](#make) | a builder over a module, in no function and with no attributes |
| [`enter`](#enter) | make instructions in function f, detached and with no attributes |
| [`at_end`](#at_end) | build at the end of block k |
| [`at_start`](#at_start) | insert first in block k |
| [`after`](#after) | insert just past placed instruction i |
| [`before`](#before) | insert just ahead of placed instruction i |
| [`replacing`](#replacing) | put the next instruction in old's slot |
| [`detach`](#detach) | make instructions listed in no block |
| [`cursor`](#cursor-1) | where the next instruction goes |
| [`locate`](#locate) | the source location the next instructions are built for |
| [`scope`](#scope) | the innermost debug scope the next instructions stand in, none for the function's own body |
| [`flags`](#flags) | the flags the next instructions carry |
| [`secret`](#secret) | whether the next instructions are marked secret |
| [`state_callee`](#state_callee) | the declaration the next instruction, a call that reaches its callee through a value, states that callee keeps (`module.add_stated`) |
| [`plain`](#plain) | the next instructions carry no location, scope, flags, secrecy or stated callee |
| [`derive`](#derive) | the next instructions read as origin, the instruction they rewrite: its location, scope and secrecy, and no flags |
| [`failed`](#failed) | whether a call has been refused |
| [`done`](#done) | the end of the work: ok, or the first call refused |
| [`emit`](#emit) | make an instruction at the cursor, its metadata from the sticky attributes |
| [`result`](#result) | the result of an instruction at a position |
| [`value`](#value) | make an instruction of one result at the cursor, as `emit` |
| [`splat`](#splat) | make the splat of a scalar at the cursor: a vbuild of the scalar in every lane of a vector type, the form a target states as `mirl.ir.form.SPLAT` |
| [`copy`](#copy) | copy an instruction of the module to the cursor, with its whole metadata record and results of its own |
| [`bind_at`](#bind_at) | bind a variable at the cursor's point, before the instruction the cursor places next and after the records already there |
| [`bind_piece_at`](#bind_piece_at) | bind part of a variable at the cursor's point, as `bind_at`, leaving its other bits as the records before gave them |
| [`copy_binding`](#copy_binding) | copy a record of the module to the cursor's point, as `bind_at` |
| [`block`](#block) | make a block in the function |
| [`parameter`](#parameter) | the parameter of a block at a position |
| [`name`](#name) | name a value, a block parameter or a result, as the text form prints it |
| [`label`](#label) | name a block, as the text form prints it |
| [`constant`](#constant) | add a constant to the module |
| [`use_constant`](#use_constant) | the value that stands for a constant in the function |
| [`symbol_name`](#symbol_name) | the handle of a symbol name in the module's names, by which a function or global is declared |
| [`global`](#global) | add a global to the module |
| [`initial`](#initial) | give a global its initial value, in place of any it had |
| [`signature`](#signature) | intern a function type in the module |
| [`function`](#function) | declare a function in the module, with an empty body |

---

## Types

### Cursor

```mach
pub tag Cursor: u8 {
    detached;
    end:       Block;
    start:     Block;
    after:     Instruction;
    before:    Instruction;
    replacing: Instruction;
}
```

where the next instruction goes

| Case | Payload | |
| :--- | :--- | :--- |
| `detached` |  | made in the function and listed in no block, for the caller to place |
| `end` | `Block` | appended to this block, which must not end in a terminator yet |
| `start` | `Block` | inserted first in this block, after which the cursor inserts just past it |
| `after` | `Instruction` | inserted just past this placed instruction, after which the cursor inserts just past the new one, so a run of instructions lands in order |
| `before` | `Instruction` | inserted just ahead of this placed instruction, wherever it stands when each is made, so a run lands in order and an insertion elsewhere in its block never moves the cursor off it |
| `replacing` | `Instruction` | put in this placed instruction's slot, taking the uses of its results, after which the cursor inserts just past it |

### Builder

```mach
pub rec Builder {
    m:        *Module;
    function: opt[Function];
    cursor:   Cursor;
    location: opt[Location];
    scope:    opt[Scope];
    flags:    Flags;
    secret:   bool;
    stated:   opt[Stated];
    failure:  opt[mirl.build.failure.Error];
}
```

a builder over one module

| Field | Type | |
| :--- | :--- | :--- |
| `m` | `*Module` | the module |
| `function` | `opt[Function]` | the function instructions are made in, none before one is entered |
| `cursor` | `Cursor` | where the next instruction goes |
| `location` | `opt[Location]` | the source location each instruction is built for |
| `scope` | `opt[Scope]` | the innermost debug scope each instruction stands in, none for the function's own body |
| `flags` | `Flags` | the flags each instruction carries |
| `secret` | `bool` | each instruction is marked secret |
| `stated` | `opt[Stated]` | the declaration the next instruction alone, a call through a value, states its callee keeps |
| `failure` | `opt[mirl.build.failure.Error]` | the first call refused, none while every call has succeeded |

## Functions

### make

```mach
pub fun make(m: *Module) Builder
```

a builder over a module, in no function and with no attributes

### enter

```mach
pub fun enter(b: *Builder, f: Function)
```

make instructions in function f, detached and with no attributes

### at_end

```mach
pub fun at_end(b: *Builder, k: Block)
```

build at the end of block k

### at_start

```mach
pub fun at_start(b: *Builder, k: Block)
```

insert first in block k

### after

```mach
pub fun after(b: *Builder, i: Instruction)
```

insert just past placed instruction i

### before

```mach
pub fun before(b: *Builder, i: Instruction)
```

insert just ahead of placed instruction i

### replacing

```mach
pub fun replacing(b: *Builder, old: Instruction)
```

put the next instruction in old's slot

### detach

```mach
pub fun detach(b: *Builder)
```

make instructions listed in no block

### cursor

```mach
pub fun cursor(b: *Builder) Cursor
```

where the next instruction goes

### locate

```mach
pub fun locate(b: *Builder, location: opt[Location])
```

the source location the next instructions are built for

### scope

```mach
pub fun scope(b: *Builder, s: opt[Scope])
```

the innermost debug scope the next instructions stand in, none for the function's own body

### flags

```mach
pub fun flags(b: *Builder, f: Flags)
```

the flags the next instructions carry

### secret

```mach
pub fun secret(b: *Builder, s: bool)
```

whether the next instructions are marked secret

### state_callee

```mach
pub fun state_callee(b: *Builder, s: opt[Stated])
```

the declaration the next instruction, a call that reaches its callee through a value, states that callee keeps
(`module.add_stated`). it holds for that one instruction, so no other call takes it

### plain

```mach
pub fun plain(b: *Builder)
```

the next instructions carry no location, scope, flags, secrecy or stated callee

### derive

```mach
pub fun derive(b: *Builder, origin: Instruction)
```

the next instructions read as origin, the instruction they rewrite: its
location, scope and secrecy, and no flags

### failed

```mach
pub fun failed(b: *Builder) bool
```

whether a call has been refused

### done

```mach
pub fun done(b: *Builder) err[mirl.build.failure.Error]
```

the end of the work: ok, or the first call refused

### emit

```mach
pub fun emit(b: *Builder, req: Request) Instruction
```

make an instruction at the cursor, its metadata from the sticky attributes

| Parameter | |
| :--- | :--- |
| `b` | the builder |
| `req` | what it is made from, typed by its opcode's row |
| **returns** | the instruction, or a stand-in once a call is refused |

### result

```mach
pub fun result(b: *Builder, i: Instruction, index: u32) Value
```

the result of an instruction at a position

### value

```mach
pub fun value(b: *Builder, req: Request) Value
```

make an instruction of one result at the cursor, as `emit`

| Parameter | |
| :--- | :--- |
| `b` | the builder |
| `req` | what it is made from, whose row gives it one result |
| **returns** | its result, or a stand-in once a call is refused |

### splat

```mach
pub fun splat(b: *Builder, scalar: Value, ty: Type) Value
```

make the splat of a scalar at the cursor: a vbuild of the scalar in every lane of a vector type, the form a target
states as `mirl.ir.form.SPLAT`

| Parameter | |
| :--- | :--- |
| `b` | the builder |
| `scalar` | the value every lane holds |
| `ty` | the vector type, whose lanes are of the scalar's type |
| **returns** | the vector, or a stand-in once a call is refused |

### copy

```mach
pub fun copy(b: *Builder, from: Function, i: Instruction, r: *Remap) Instruction
```

copy an instruction of the module to the cursor, with its whole metadata
record and results of its own

each value and block it names is read through r, and one r does not bind
stands for itself when the copy is made in the source's function. a
constant's value is the copy's function's value of the same constant.
each source result is bound in r to the copy's result.

| Parameter | |
| :--- | :--- |
| `b` | the builder |
| `from` | the function the source is in |
| `i` | the source |
| `r` | the values and blocks the copy stands for |
| **returns** | the copy, or a stand-in once a call is refused |

### bind_at

```mach
pub fun bind_at(b: *Builder, binding: Binding, reads: Reads)
```

bind a variable at the cursor's point, before the instruction the cursor
places next and after the records already there

no sticky attribute applies to it, and none is set. reading a value is no
use of it, so the record holds nothing alive.

| Parameter | |
| :--- | :--- |
| `b` | the builder |
| `binding` | the variable, an entry of the module's debug table |
| `reads` | what it gives the variable from this point on |

### bind_piece_at

```mach
pub fun bind_piece_at(b: *Builder, binding: Binding, piece: mirl.ir.point.Bits, reads: Reads)
```

bind part of a variable at the cursor's point, as `bind_at`, leaving its
other bits as the records before gave them

| Parameter | |
| :--- | :--- |
| `b` | the builder |
| `binding` | the variable, an entry of the module's debug table |
| `piece` | the bits it gives, point.WHOLE for all of them |
| `reads` | what gives them from this point on |

### copy_binding

```mach
pub fun copy_binding(b: *Builder, from: Function, pt: Point, r: *Remap)
```

copy a record of the module to the cursor's point, as `bind_at`

the value it reads is read through r as `copy` reads an operand, and an
unavailable record stays unavailable.

| Parameter | |
| :--- | :--- |
| `b` | the builder |
| `from` | the function the source record is in |
| `pt` | the source record |
| `r` | the values the copy stands for |

### block

```mach
pub fun block(b: *Builder, parameters: Slice[Declaration]) Block
```

make a block in the function

| Parameter | |
| :--- | :--- |
| `b` | the builder |
| `parameters` | its parameters, in order |
| **returns** | the block, or a stand-in once a call is refused |

### parameter

```mach
pub fun parameter(b: *Builder, k: Block, index: u32) Value
```

the parameter of a block at a position

### name

```mach
pub fun name(b: *Builder, v: Value, name: View) Value
```

name a value, a block parameter or a result, as the text form prints it

| Parameter | |
| :--- | :--- |
| `b` | the builder |
| `v` | the value, in the builder's function |
| `name` | the name, which is copied |
| **returns** | v, so a value can be named where it is made |

### label

```mach
pub fun label(b: *Builder, k: Block, name: View) Block
```

name a block, as the text form prints it

| Parameter | |
| :--- | :--- |
| `b` | the builder |
| `k` | the block, in the builder's function |
| `name` | the name, which is copied |
| **returns** | k, so a block can be named where it is made |

### constant

```mach
pub fun constant(b: *Builder, data: ConstantData) Constant
```

add a constant to the module

### use_constant

```mach
pub fun use_constant(b: *Builder, c: Constant) Value
```

the value that stands for a constant in the function

### symbol_name

```mach
pub fun symbol_name(b: *Builder, name: View) Id[Name]
```

the handle of a symbol name in the module's names, by which a function or global is declared

### global

```mach
pub fun global(b: *Builder, data: GlobalData) Global
```

add a global to the module

### initial

```mach
pub fun initial(b: *Builder, g: Global, c: Constant)
```

give a global its initial value, in place of any it had

a value that names symbols declared after the global is made this way, since
a constant can only name a symbol that exists.

### signature

```mach
pub fun signature(b: *Builder, f: mirl.ir.type.table.Function) Type
```

intern a function type in the module

the extension of each parameter and result is part of the type, so a call
through it and a function declared with it state them. a list of extensions
is empty, for none, or one to one with its types.

| Parameter | |
| :--- | :--- |
| `b` | the builder |
| `f` | the signature, whose lists are copied |
| **returns** | the type, or a stand-in once a call is refused |

### function

```mach
pub fun function(b: *Builder, data: FunctionData) Function
```

declare a function in the module, with an empty body

