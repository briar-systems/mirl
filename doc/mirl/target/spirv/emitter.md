[mirl](../../README.md) / [target](../README.md) / [spirv](README.md) / **emitter**

# mirl.target.spirv.emitter

what the code of one function is emitted with, and the steps every
instruction is made of

an operation over specialization constants alone is itself one, so while
one is emitted each step it is made of is held back. where every step has a
form among the module's constants the build admits, OpSpecConstantOp of the
opcode the step is or OpSpecConstantComposite for a composite it
constructs, the steps are placed there and the operation's results are
specialization constants. where any has none, as a float step under Shader,
the steps are the function's code as any other operation's.

every value a function defines has its id before any code is made, so a
block parameter's OpPhi names a value its back edge carries before the
value's instruction is reached. a pointer is no value logical addressing
holds in memory or passes through a phi: it is the variable or access
chain it was made by, with the type it points to, the layout that type is
held by and its storage class. a physical pointer is a value, its address,
which each access makes a pointer of to the type it reads or writes. one a
step makes is the pointer the step gives, and is made its address only
where a use reads it as one.

Source: [`src/target/spirv/emitter.mach`](../../../../src/target/spirv/emitter.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Over`](#over) | `rec` | a part of a payload of a tag in memory that holds it as integers (mirl.target.spirv.overlaid) |
| [`Pointer`](#pointer) | `rec` | a pointer as logical addressing holds it |
| [`Held`](#held) | `rec` | a step of an operation over specialization constants alone, held back |
| [`Frame`](#frame) | `rec` | a loop the code is within |
| [`Emitter`](#emitter) | `rec` | what one function's code is made with |

| Functions | |
| :--- | :--- |
| [`ok`](#ok) | whether nothing was refused yet |
| [`fail`](#fail) | keep a refusal, the unit's first kept and later ones dropped |
| [`at`](#at) | where an instruction of the function stands |
| [`unselected`](#unselected) | refuse an instruction spir-v has no form of yet |
| [`unstructured`](#unstructured) | refuse the function as one whose region tree the emitter cannot follow |
| [`fresh`](#fresh) | the module's next id |
| [`put`](#put) | hold an instruction of the function's code, or of the module's constants while an operation over specialization constants alone is emitted |
| [`specialize`](#specialize) | begin an operation over specialization constants alone, whose steps are held back until it is made |
| [`specialized`](#specialized) | make the operation begun: every step among the module's constants where each has a form there, else every step as the function's code |
| [`special`](#special) | whether a value is a specialization constant: one the module states, or one an operation over them alone gave |
| [`block_of`](#block_of) | the block an instruction is placed in |
| [`value_type`](#value_type) | the type of a value |
| [`varies`](#varies) | whether a value may differ between the invocations that read it together (`mirl.target.spirv.uniform`) |
| [`type_id`](#type_id) | the id of a value's type, plainly laid out |
| [`id_of`](#id_of) | the id of a value: its constant's, or the one it was given |
| [`integer`](#integer) | an integer type of a width and a lane count, made in the module's table |
| [`bool_of`](#bool_of) | the id of the bool type of a type's lanes |
| [`one`](#one) | an instruction of a row over a result type, a result and one operand |
| [`two`](#two) | an instruction of a row over a result type, a result and two operands |
| [`three`](#three) | an instruction of a row over a result type, a result and three operands |
| [`glsl`](#glsl) | the id of the GLSL.std.450 import, made when first asked for |
| [`glsl_one`](#glsl_one) | an instruction of a GLSL.std.450 row over one operand, with the import made when first asked for |
| [`glsl_two`](#glsl_two) | an instruction of a GLSL.std.450 row over two operands, with the import made when first asked for |
| [`glsl_three`](#glsl_three) | an instruction of a GLSL.std.450 row over three operands, with the import made when first asked for |
| [`splat`](#splat) | a constant of a type whose every lane is one value |
| [`push_slot`](#push_slot) | add a slot to a list of operand slots being made, the allocator's refusal kept by the unit |
| [`extract`](#extract) | a member of a composite by its index |
| [`construct`](#construct) | a composite of its members |
| [`copy`](#copy) | a value copied into the id another value was given |
| [`shaped`](#shaped) | a scalar type id, or the vector of n of it where n is more than one |
| [`word_of`](#word_of) | a value of an integer type of at most 32 bits, or of a vector of them, as one of 32 bits, its bits above the width zero |
| [`cut_to`](#cut_to) | the low bits of a 32-bit integer, or of a vector of them, as a value of an integer type of at most 32 bits |
| [`exact`](#exact) | a value of an integer type with every bit above its width zero, which one the build carries in 32 bits may not have |
| [`rewidened`](#rewidened) | a scalar or vector of one layout in another: one of a width the build carries is held in 32 bits in a plain layout and at its width in any other (`types.held_int`), a binary16 that is a float in a stage's interface and the integer of its bits elsewhere (`types.as_bits`) is converted through binary32, and every other is the same value in both |
| [`packed_halves`](#packed_halves) | the binary16 encodings of the binary32 lanes of `single`, each in the low half of a 32-bit lane, through PackHalf2x16 |
| [`unpacked_halves`](#unpacked_halves) | the binary32 values of the binary16 encodings in the low half of each 32-bit lane of `bits`, through UnpackHalf2x16 |
| [`callee_only`](#callee_only) | whether a value is used only as what calls call |
| [`lost`](#lost) | an allocator's refusal |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NO_ROW` | `u32` | `0xFFFF_FFFF` | no row |
| `NOWHERE` | `Instruction` | `0xFFFF_FFFF` | an instruction past every function's, for what is no instruction's |
| `UNKNOWN` | `Pointer` | `Pointer{...}` | the pointer of a value logical addressing states none for |

## Types

### Over

```mach
pub rec Over {
    type: Type;
    at:   u64;
    step: u32;
}
```

a part of a payload of a tag in memory that holds it as integers (mirl.target.spirv.overlaid)

| Field | Type | |
| :--- | :--- | :--- |
| `type` | `Type` | the type of the part |
| `at` | `u64` | the byte of the integers it is at |
| `step` | `u32` | the id of a number of integers known at run time it is past `at`, NONE for none |

### Pointer

```mach
pub rec Pointer {
    id:       u32;
    pointee:  Type;
    key:      u32;
    class:    u32;
    known:    bool;
    declared: bool;
    scope:    opt[u32];
    address:  bool;
    formed:   u32;
    over:     opt[Over];
}
```

a pointer as logical addressing holds it

| Field | Type | |
| :--- | :--- | :--- |
| `id` | `u32` | the variable or access chain it is |
| `pointee` | `Type` | the ir type it points to |
| `key` | `u32` | the layout that type is held by |
| `class` | `u32` | its storage class |
| `known` | `bool` | it is stated |
| `declared` | `bool` | it is a memory object declaration, a variable or a parameter, where an access chain or a copy is not |
| `scope` | `opt[u32]` | the scope an access through it makes its writes available or its reads visible at, under the vulkan memory model, none for an access that is private |
| `address` | `bool` | it is a physical pointer, whose value is an address, with no pointee until an access makes a pointer of it to the type it reaches, unless it is formed |
| `formed` | `u32` | for a physical pointer a step made, the type of the PhysicalStorageBuffer pointer to `pointee` that `id` is, which an access or a further step reads through with no conversion. NONE where `id` is the address |
| `over` | `opt[Over]` | where what it points to is a part of a payload of a tag, whose memory holds the integers `pointee` is, that part |

### Held

```mach
pub rec Held {
    row:   u32;
    spec:  u32;
    slots: Span;
}
```

a step of an operation over specialization constants alone, held back

| Field | Type | |
| :--- | :--- | :--- |
| `row` | `u32` | the row of the function's code it is |
| `spec` | `u32` | the row that computes it among the module's constants, NO_ROW for none the build admits |
| `slots` | `Span` | its operand slots, a run of the buffer's |

### Frame

```mach
pub rec Frame {
    header: u32;
    merge:  u32;
    latch:  u32;
}
```

a loop the code is within

| Field | Type | |
| :--- | :--- | :--- |
| `header` | `u32` | its header block |
| `merge` | `u32` | its merge block, NONE when control never leaves it |
| `latch` | `u32` | its latch block, NONE when the header is its own |

### Emitter

```mach
pub rec Emitter {
    u:        *Unit;
    f:        Function;
    b:        *Body;
    s:        *Structure;
    ids:      std.collections.vector.Vector[u32];
    pointers: std.collections.vector.Vector[Pointer];
    labels:   std.collections.vector.Vector[u32];
    bodies:   std.collections.vector.Vector[u32];
    cts:      std.collections.vector.Vector[u32];
    reached:  std.collections.vector.Vector[bool];
    loops:    std.collections.vector.Vector[Frame];
    line:     u32;
    specs:    std.collections.vector.Vector[bool];
    special:  Instruction;
    held:     std.collections.vector.Vector[Held];
    fuses:    bool;
    varied:   Slice[bool];
}
```

what one function's code is made with

| Field | Type | |
| :--- | :--- | :--- |
| `u` | `*Unit` | the module's unit |
| `f` | `Function` | the function |
| `b` | `*Body` | its body |
| `s` | `*Structure` | its region tree |
| `ids` | `std.collections.vector.Vector[u32]` | each value's id, NONE for one that is no value's of its own |
| `pointers` | `std.collections.vector.Vector[Pointer]` | each pointer value as logical addressing holds it |
| `labels` | `std.collections.vector.Vector[u32]` | each block's label, where its phis are |
| `bodies` | `std.collections.vector.Vector[u32]` | each block's label where its code is, its label but for a loop header, whose phis and loop merge stand in a block of their own |
| `cts` | `std.collections.vector.Vector[u32]` | a loop header that is its own latch's continue target, NONE for any other block |
| `reached` | `std.collections.vector.Vector[bool]` | each block the region tree holds |
| `loops` | `std.collections.vector.Vector[Frame]` | the loops the code is within, the innermost last |
| `line` | `u32` | the location the last line instruction stated, past every one for none |
| `specs` | `std.collections.vector.Vector[bool]` | each value an operation over specialization constants alone gave, which is one itself |
| `special` | `Instruction` | the operation over specialization constants alone being emitted, NOWHERE for none |
| `held` | `std.collections.vector.Vector[Held]` | the steps of that operation, held back until it is made |
| `fuses` | `bool` | whether the function permits `relaxation.FLOAT_CONTRACT` |
| `varied` | `Slice[bool]` | whether each value may differ between the invocations that read it together, empty where none was asked of |

## Functions

### ok

```mach
pub fun ok(e: *Emitter) bool
```

whether nothing was refused yet

| Parameter | |
| :--- | :--- |
| `e` | the emitter |
| **returns** | true while the unit holds no refusal |

### fail

```mach
pub fun fail(e: *Emitter, why: Error)
```

keep a refusal, the unit's first kept and later ones dropped

| Parameter | |
| :--- | :--- |
| `e` | the emitter |
| `why` | the refusal |

### at

```mach
pub fun at(e: *Emitter, i: Instruction) At
```

where an instruction of the function stands

| Parameter | |
| :--- | :--- |
| `e` | the emitter |
| `i` | the instruction |
| **returns** | the function, the instruction and its source location, none when the body holds none for it |

### unselected

```mach
pub fun unselected(e: *Emitter, i: Instruction)
```

refuse an instruction spir-v has no form of yet

| Parameter | |
| :--- | :--- |
| `e` | the emitter |
| `i` | the instruction |

### unstructured

```mach
pub fun unstructured(e: *Emitter)
```

refuse the function as one whose region tree the emitter cannot follow

| Parameter | |
| :--- | :--- |
| `e` | the emitter |

### fresh

```mach
pub fun fresh(e: *Emitter) u32
```

the module's next id

| Parameter | |
| :--- | :--- |
| `e` | the emitter |
| **returns** | an id no instruction was given before |

### put

```mach
pub fun put(e: *Emitter, row: u32, slots: *Slot, n: usize)
```

hold an instruction of the function's code, or of the module's constants
while an operation over specialization constants alone is emitted

| Parameter | |
| :--- | :--- |
| `e` | the emitter |
| `row` | the row |
| `slots` | its operand slots |
| `n` | the number of them |

### specialize

```mach
pub fun specialize(e: *Emitter, i: Instruction)
```

begin an operation over specialization constants alone, whose steps are
held back until it is made

| Parameter | |
| :--- | :--- |
| `e` | the emitter |
| `i` | the operation |

### specialized

```mach
pub fun specialized(e: *Emitter) bool
```

make the operation begun: every step among the module's constants where
each has a form there, else every step as the function's code

| Parameter | |
| :--- | :--- |
| `e` | the emitter |
| **returns** | whether its results are specialization constants |

### special

```mach
pub fun special(e: *Emitter, v: Value) bool
```

whether a value is a specialization constant: one the module states, or one
an operation over them alone gave

| Parameter | |
| :--- | :--- |
| `e` | the emitter |
| `v` | the value |
| **returns** | true for a specialization constant |

### block_of

```mach
pub fun block_of(d: *InstructionData) u32
```

the block an instruction is placed in

| Parameter | |
| :--- | :--- |
| `d` | the instruction |
| **returns** | the block, NONE for one placed in none |

### value_type

```mach
pub fun value_type(e: *Emitter, v: Value) Type
```

the type of a value

| Parameter | |
| :--- | :--- |
| `e` | the emitter |
| `v` | the value |
| **returns** | its type |

### varies

```mach
pub fun varies(e: *Emitter, v: Value) bool
```

whether a value may differ between the invocations that read it together (`mirl.target.spirv.uniform`)

| Parameter | |
| :--- | :--- |
| `e` | the emitter |
| `v` | the value |
| **returns** | true where it may differ, false where nothing was asked |

### type_id

```mach
pub fun type_id(e: *Emitter, v: Value) u32
```

the id of a value's type, plainly laid out

| Parameter | |
| :--- | :--- |
| `e` | the emitter |
| `v` | the value |
| **returns** | the id of the type |

### id_of

```mach
pub fun id_of(e: *Emitter, v: Value) u32
```

the id of a value: its constant's, or the one it was given

| Parameter | |
| :--- | :--- |
| `e` | the emitter |
| `v` | the value |
| **returns** | the id |

### integer

```mach
pub fun integer(e: *Emitter, width: u32, lanes: u32) Type
```

an integer type of a width and a lane count, made in the module's table

| Parameter | |
| :--- | :--- |
| `e` | the emitter |
| `width` | the width in bits |
| `lanes` | the lanes, a scalar for one or none |
| **returns** | the type, 0 where the table refused it |

### bool_of

```mach
pub fun bool_of(e: *Emitter, ty: Type) u32
```

the id of the bool type of a type's lanes

| Parameter | |
| :--- | :--- |
| `e` | the emitter |
| `ty` | the type whose lanes it takes |
| **returns** | the id of the bool type |

### one

```mach
pub fun one(e: *Emitter, row: u32, t: u32, r: u32, x: u32)
```

an instruction of a row over a result type, a result and one operand

| Parameter | |
| :--- | :--- |
| `e` | the emitter |
| `row` | the row |
| `t` | the id of the result type |
| `r` | the id of the result |
| `x` | the id of the operand |

### two

```mach
pub fun two(e: *Emitter, row: u32, t: u32, r: u32, x: u32, y: u32)
```

an instruction of a row over a result type, a result and two operands

| Parameter | |
| :--- | :--- |
| `e` | the emitter |
| `row` | the row |
| `t` | the id of the result type |
| `r` | the id of the result |
| `x` | the id of the first operand |
| `y` | the id of the second |

### three

```mach
pub fun three(e: *Emitter, row: u32, t: u32, r: u32, x: u32, y: u32, z: u32)
```

an instruction of a row over a result type, a result and three operands

| Parameter | |
| :--- | :--- |
| `e` | the emitter |
| `row` | the row |
| `t` | the id of the result type |
| `r` | the id of the result |
| `x` | the id of the first operand |
| `y` | the id of the second |
| `z` | the id of the third |

### glsl

```mach
pub fun glsl(e: *Emitter) u32
```

the id of the GLSL.std.450 import, made when first asked for

| Parameter | |
| :--- | :--- |
| `e` | the emitter |
| **returns** | the import's id |

### glsl_one

```mach
pub fun glsl_one(e: *Emitter, row: u32, t: u32, r: u32, x: u32)
```

an instruction of a GLSL.std.450 row over one operand, with the import
made when first asked for

| Parameter | |
| :--- | :--- |
| `e` | the emitter |
| `row` | the row |
| `t` | the id of the result type |
| `r` | the id of the result |
| `x` | the id of the operand |

### glsl_two

```mach
pub fun glsl_two(e: *Emitter, row: u32, t: u32, r: u32, x: u32, y: u32)
```

an instruction of a GLSL.std.450 row over two operands, with the import
made when first asked for

| Parameter | |
| :--- | :--- |
| `e` | the emitter |
| `row` | the row |
| `t` | the id of the result type |
| `r` | the id of the result |
| `x` | the id of the first operand |
| `y` | the id of the second |

### glsl_three

```mach
pub fun glsl_three(e: *Emitter, row: u32, t: u32, r: u32, x: u32, y: u32, z: u32)
```

an instruction of a GLSL.std.450 row over three operands, with the import
made when first asked for

| Parameter | |
| :--- | :--- |
| `e` | the emitter |
| `row` | the row |
| `t` | the id of the result type |
| `r` | the id of the result |
| `x` | the id of the first operand |
| `y` | the id of the second |
| `z` | the id of the third |

### splat

```mach
pub fun splat(e: *Emitter, ty: Type, value: u64) u32
```

a constant of a type whose every lane is one value

| Parameter | |
| :--- | :--- |
| `e` | the emitter |
| `ty` | the type, a scalar or a vector |
| `value` | the value of each lane |
| **returns** | the id of the constant |

### push_slot

```mach
pub fun push_slot(e: *Emitter, v: *std.collections.vector.Vector[Slot], s: Slot)
```

add a slot to a list of operand slots being made, the allocator's refusal kept by the unit

| Parameter | |
| :--- | :--- |
| `e` | the emitter |
| `v` | the list |
| `s` | the slot |

### extract

```mach
pub fun extract(e: *Emitter, t: u32, r: u32, composite: u32, index: u32)
```

a member of a composite by its index

| Parameter | |
| :--- | :--- |
| `e` | the emitter |
| `t` | the id of the member's type |
| `r` | the id of the result |
| `composite` | the id of the composite |
| `index` | the member's index |

### construct

```mach
pub fun construct(e: *Emitter, t: u32, r: u32, members: *u32, n: usize)
```

a composite of its members

| Parameter | |
| :--- | :--- |
| `e` | the emitter |
| `t` | the id of the composite's type |
| `r` | the id of the result |
| `members` | the ids of its members |
| `n` | the number of them |

### copy

```mach
pub fun copy(e: *Emitter, t: u32, r: u32, x: u32)
```

a value copied into the id another value was given

| Parameter | |
| :--- | :--- |
| `e` | the emitter |
| `t` | the id of the type |
| `r` | the id of the result |
| `x` | the id of the value |

### shaped

```mach
pub fun shaped(e: *Emitter, scalar: u32, n: u32) u32
```

a scalar type id, or the vector of n of it where n is more than one

| Parameter | |
| :--- | :--- |
| `e` | the emitter |
| `scalar` | the id of the scalar type |
| `n` | the number of lanes |
| **returns** | the id of the type |

### word_of

```mach
pub fun word_of(e: *Emitter, ty: Type, id: u32) u32
```

a value of an integer type of at most 32 bits, or of a vector of them, as one of 32 bits, its bits above the width
zero

| Parameter | |
| :--- | :--- |
| `e` | the emitter |
| `ty` | the value's type |
| `id` | the value |
| **returns** | the id of the 32-bit value |

### cut_to

```mach
pub fun cut_to(e: *Emitter, ty: Type, id: u32) u32
```

the low bits of a 32-bit integer, or of a vector of them, as a value of an integer type of at most 32 bits

| Parameter | |
| :--- | :--- |
| `e` | the emitter |
| `ty` | the type to cut to |
| `id` | the 32-bit value |
| **returns** | the id of the value of that type |

### exact

```mach
pub fun exact(e: *Emitter, ty: Type, id: u32) u32
```

a value of an integer type with every bit above its width zero, which one the build carries in 32 bits may not have

| Parameter | |
| :--- | :--- |
| `e` | the emitter |
| `ty` | the value's type |
| `id` | the value |
| **returns** | the id of the value with those bits zero |

### rewidened

```mach
pub fun rewidened(e: *Emitter, ty: Type, id: u32, from: u32, to: u32) u32
```

a scalar or vector of one layout in another: one of a width the build carries is held in 32 bits in a plain layout
and at its width in any other (`types.held_int`), a binary16 that is a float in a stage's interface and the integer
of its bits elsewhere (`types.as_bits`) is converted through binary32, and every other is the same value in both

| Parameter | |
| :--- | :--- |
| `e` | the emitter |
| `ty` | its type |
| `id` | the value |
| `from` | the layout it is in |
| `to` | the layout it is wanted in |
| **returns** | the value |

### packed_halves

```mach
pub fun packed_halves(e: *Emitter, single: u32, n: u32) u32
```

the binary16 encodings of the binary32 lanes of `single`, each in the low
half of a 32-bit lane, through PackHalf2x16

| Parameter | |
| :--- | :--- |
| `e` | the emitter |
| `single` | the id of a binary32 scalar or vector |
| `n` | its lanes, at most 4 |
| **returns** | the id of the 32-bit integer or vector |

### unpacked_halves

```mach
pub fun unpacked_halves(e: *Emitter, bits: u32, n: u32) u32
```

the binary32 values of the binary16 encodings in the low half of each
32-bit lane of `bits`, through UnpackHalf2x16

| Parameter | |
| :--- | :--- |
| `e` | the emitter |
| `bits` | the id of a 32-bit integer or vector |
| `n` | its lanes, at most 4 |
| **returns** | the id of the binary32 scalar or vector |

### callee_only

```mach
pub fun callee_only(e: *Emitter, v: Value) bool
```

whether a value is used only as what calls call

| Parameter | |
| :--- | :--- |
| `e` | the emitter |
| `v` | the value |
| **returns** | true where every use is the callee of a call that names it nowhere else |

### lost

```mach
pub fun lost(e: *Emitter, why: std.allocator.Error)
```

an allocator's refusal

| Parameter | |
| :--- | :--- |
| `e` | the emitter |
| `why` | the allocator's refusal |

