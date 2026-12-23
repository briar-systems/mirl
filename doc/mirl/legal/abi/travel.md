[mirl](../../README.md) / [legal](../README.md) / [abi](README.md) / **travel**

# mirl.legal.abi.travel

how a value is cut into the pieces it travels in: which way it moves
(`Travel`), the type and width each piece has, its conversion to and from
that type, and where it lies whole in the argument area

Source: [`src/legal/abi/travel.mach`](../../../../src/legal/abi/travel.mach)

Uses types from [`mirl.ir.type.table`](../../ir/type/table.md), [`mirl.pass.refusal`](../../pass/refusal.md), [`mirl.target.abi.carry`](../../target/abi/carry.md).

| Type | | |
| :--- | :--- | :--- |
| [`Travel`](#travel) | `tag` | how a value by value moves between its pieces and the function's code |

| Functions | |
| :--- | :--- |
| [`travel`](#travel-1) | how a value travels: through memory an aggregate, a vector the function's code holds whole on no unit of the build, on a target that states its units, a vector in one piece whose place holds it as no scalar of its size (`one_scalar`), and a vector in more than one piece that is neither runs of its lanes in vector registers (`in_runs`) nor one lane a piece (`lane_pieces`) |
| [`run_type`](#run_type) | the type of one run of a vector's lanes of `bytes` bytes |
| [`cut_run`](#cut_run) | the run of vector `x` piece `p` carries, by a shuffle of its lanes |
| [`joined_runs`](#joined_runs) | a vector of type `ty` joined from its runs in order, pair by pair, each pair's lanes side by side by a shuffle, until one is left |
| [`width_for`](#width_for) | the least legal integer width that holds this many bytes |
| [`piece_type`](#piece_type) | the type of a piece: the value's own when it carries the scalar whole in a place that holds it as it is, the narrowest float that holds its bytes in a float or vector register, the place's other bytes undefined, or a vector of that size a unit holds (`register_vector`) for a vector register's 16 bytes or a wider power of two, the member an operand carries whole (`carried`) where that is no integer, and otherwise the integer that holds its bytes, as a tag's case in a flag is its discriminant's integer, 0 or 1 (doc/machine/convention.md), and a record's truth value is its byte |
| [`laid`](#laid) | where a value by value lies whole in the argument area: one that travels as its memory image (`imaged`), every piece of which is a fixed stack place, one after the other from its first byte to its last |
| [`laid_as`](#laid_as) | the type an argument laid whole in the outgoing area is laid at: its own, or a structure of it at the alignment its convention keeps it at past that, to which the frame aligns the area |
| [`area`](#area) | the address of a value laid whole in the argument area at an offset, the function's own incoming one or the outgoing one of the call the builder stands ahead of |
| [`lane_type`](#lane_type) | the lane type of a vector type |
| [`as_bits`](#as_bits) | the bits of a scalar as the integer of its width: an integer as it is, a pointer by its conversion and a float by its encoding |
| [`convert`](#convert) | a scalar as another scalar of the same size: an integer and a pointer by their conversion, any other pair by its bits |
| [`carry_refused`](#carry_refused) | why a carrier could not be read, as the pass refuses it |
| [`crossing`](#crossing) | the type a value of type `ty` crosses a boundary as: its carrier where it is a vector of conditions the build keeps in a register file of its own (`carry.carrier`), and itself otherwise |
| [`from_carrier`](#from_carrier) | a vector of conditions of type `ty` from its carrier `v`, the bits of its lanes cut from it |
| [`place_bits`](#place_bits) | the bits of a place, the width a piece extended to fill it is made, 0 for a place no extension fills |
| [`widened`](#widened) | the width an integer piece of a width is extended to, which its fill says how to fill, none when it travels as it is |
| [`placed_as`](#placed_as) | a piece's place, its fill exact once the pass made the extension it states |
| [`place_of`](#place_of) | add the place of a piece to a list |
| [`carried_out`](#carried_out) | a value that travels out as the type it crosses as (`crossing`), made at the builder where that is its carrier |

---

## Types

### Travel

```mach
pub tag Travel: u8 {
    memory;
    bits;
    lanes: Type;
    runs:  mirl.ir.type.table.Vector;
}
```

how a value by value moves between its pieces and the function's code

| Case | Payload | |
| :--- | :--- | :--- |
| `memory` |  | through a slot of its type |
| `bits` |  | as the integer of its bits, each piece shifted and cut out of it, or as itself where one piece carries it whole |
| `lanes` | `Type` | a vector in two or more pieces, as its reinterpretation as the vector of the type carried, one lane a piece, built from them and taken apart into them lane by lane |
| `runs` | `mirl.ir.type.table.Vector` | a vector of this shape in two or more vector registers, each a run of its lanes (`in_runs`), cut into them and joined from them by shuffles |

## Functions

### travel

```mach
pub fun travel(w: *Work, s: *mirl.ir.type.table.Shape, passed: Passed, asg: *Assignment) res[Travel, mirl.pass.refusal.Error]
```

how a value travels: through memory an aggregate, a vector the function's
code holds whole on no unit of the build, on a target that states its units,
a vector in one piece whose place holds it as no scalar of its size
(`one_scalar`), and a vector in more than one piece that is neither runs of
its lanes in vector registers (`in_runs`) nor one lane a piece
(`lane_pieces`). any other vector in pieces travels as its runs or lanes, and
any other value as bits

| Parameter | |
| :--- | :--- |
| `w` | the function's work |
| `s` | the value's shape |
| `passed` | how the value travels |
| `asg` | the assignment its pieces are in |
| **returns** | how it travels |

### run_type

```mach
pub fun run_type(w: *Work, v: mirl.ir.type.table.Vector, bytes: u64) res[Type, mirl.pass.refusal.Error]
```

the type of one run of a vector's lanes of `bytes` bytes

| Parameter | |
| :--- | :--- |
| `w` | the function's work |
| `v` | the vector's shape |
| `bytes` | the run's bytes |
| **returns** | the vector type of the run |

### cut_run

```mach
pub fun cut_run(w: *Work, bld: *Builder, x: Value, v: mirl.ir.type.table.Vector, p: Piece) res[Value, mirl.pass.refusal.Error]
```

the run of vector `x` piece `p` carries, by a shuffle of its lanes

| Parameter | |
| :--- | :--- |
| `w` | the function's work |
| `bld` | the builder |
| `x` | the vector |
| `v` | its shape |
| `p` | the piece |
| **returns** | the run |

### joined_runs

```mach
pub fun joined_runs(w: *Work, bld: *Builder, ty: Type, v: mirl.ir.type.table.Vector, runs: Slice[Value]) res[Value, mirl.pass.refusal.Error]
```

a vector of type `ty` joined from its runs in order, pair by pair, each pair's
lanes side by side by a shuffle, until one is left

| Parameter | |
| :--- | :--- |
| `w` | the function's work |
| `bld` | the builder |
| `ty` | the vector's type |
| `v` | its shape |
| `runs` | the run values in order |
| **returns** | the vector |

### width_for

```mach
pub fun width_for(bytes: u64) u32
```

the least legal integer width that holds this many bytes

| Parameter | |
| :--- | :--- |
| `bytes` | the bytes to hold |
| **returns** | the width in bits, 0 past the widest |

### piece_type

```mach
pub fun piece_type(w: *Work, side: Side, p: Piece, of: Type, whole: bool) res[Type, mirl.pass.refusal.Error]
```

the type of a piece: the value's own when it carries the scalar whole in a
place that holds it as it is, the narrowest float that holds its bytes in a
float or vector register, the place's other bytes undefined, or a vector
of that size a unit holds (`register_vector`) for a vector register's 16
bytes or a wider power of two, the member an operand carries whole
(`carried`) where that is no integer, and otherwise the integer that holds
its bytes, as a tag's case in a flag is its discriminant's integer, 0 or 1
(doc/machine/convention.md), and a record's truth value is its byte

| Parameter | |
| :--- | :--- |
| `w` | the function's work |
| `side` | which value it is, for a refusal |
| `p` | the piece |
| `of` | the type of the value the piece is cut from |
| `whole` | whether the piece is all of the value |
| **returns** | the type |

### laid

```mach
pub fun laid(w: *Work, ty: Type, passed: Passed, asg: *Assignment) res[opt[u64], mirl.pass.refusal.Error]
```

where a value by value lies whole in the argument area: one that travels as
its memory image (`imaged`), every piece of which is a fixed stack place, one
after the other from its first byte to its last. such a value travels as one
block on every target, copied to the area once by the caller and read in
place by the callee, with no piece in the signature. the copy is
`copy`'s: word moves, or one `mem.copy` of a known length the bulk
legalisation makes a line or a loop of where the target has no instruction
for it. either may stand between the area's address and the call, its
blocks too: the area lies at the stack pointer, which nothing between them
moves, and what writes it besides the call's own argument moves is another
call, which the pass places none of there and which a copy of a known length
never becomes (mirl.legal.bulk)

| Parameter | |
| :--- | :--- |
| **returns** | the offset of its first byte in the area, or none when it travels in pieces |

### laid_as

```mach
pub fun laid_as(w: *Work, ty: Type, align: u64) res[Type, mirl.pass.refusal.Error]
```

the type an argument laid whole in the outgoing area is laid at: its own, or
a structure of it at the alignment its convention keeps it at past that, to
which the frame aligns the area

| Parameter | |
| :--- | :--- |
| `w` | the function's work |
| `ty` | the argument's type |
| `align` | the alignment past its type's it is kept at, 0 for its type's |
| **returns** | the type, or why it was not made |

### area

```mach
pub fun area(w: *Work, bld: *Builder, ty: Type, offset: u64, incoming: bool) Value
```

the address of a value laid whole in the argument area at an offset, the
function's own incoming one or the outgoing one of the call the builder
stands ahead of

| Parameter | |
| :--- | :--- |
| `w` | the function's work |
| `bld` | the builder |
| `ty` | the value's type |
| `offset` | the bytes into the area it lies at |
| `incoming` | whether the area is the function's own incoming one |
| **returns** | the address |

### lane_type

```mach
pub fun lane_type(w: *Work, ty: Type) res[Type, mirl.pass.refusal.Error]
```

the lane type of a vector type

| Parameter | |
| :--- | :--- |
| `w` | the function's work |
| `ty` | the vector type |
| **returns** | the element type |

### as_bits

```mach
pub fun as_bits(w: *Work, bld: *Builder, v: Value) res[Value, mirl.pass.refusal.Error]
```

the bits of a scalar as the integer of its width: an integer as it is, a
pointer by its conversion and a float by its encoding

| Parameter | |
| :--- | :--- |
| `w` | the function's work |
| `bld` | the builder |
| `v` | the scalar |
| **returns** | the integer |

### convert

```mach
pub fun convert(w: *Work, bld: *Builder, v: Value, from: Type, to: Type) res[Value, mirl.pass.refusal.Error]
```

a scalar as another scalar of the same size: an integer and a pointer by
their conversion, any other pair by its bits

| Parameter | |
| :--- | :--- |
| `w` | the function's work |
| `bld` | the builder |
| `v` | the scalar |
| `from` | its type |
| `to` | the type wanted |
| **returns** | the value as the other type |

### carry_refused

```mach
pub fun carry_refused(e: mirl.target.abi.carry.Error) mirl.pass.refusal.Error
```

why a carrier could not be read, as the pass refuses it

| Parameter | |
| :--- | :--- |
| `e` | why the carrier was not read |
| **returns** | the pass's refusal |

### crossing

```mach
pub fun crossing(w: *Work, ty: Type) res[Type, mirl.pass.refusal.Error]
```

the type a value of type `ty` crosses a boundary as: its carrier where it is a vector of conditions the build keeps
in a register file of its own (`carry.carrier`), and itself otherwise

| Parameter | |
| :--- | :--- |
| `w` | the function's work |
| `ty` | the value's type |
| **returns** | the type it crosses as |

### from_carrier

```mach
pub fun from_carrier(w: *Work, bld: *Builder, v: Value, ty: Type) res[Value, mirl.pass.refusal.Error]
```

a vector of conditions of type `ty` from its carrier `v`, the bits of its lanes cut from it

| Parameter | |
| :--- | :--- |
| `w` | the function's work |
| `bld` | the builder |
| `v` | the carrier |
| `ty` | the vector's type |
| **returns** | the vector |

### place_bits

```mach
pub fun place_bits(w: *Work, p: Place) u32
```

the bits of a place, the width a piece extended to fill it is made, 0 for
a place no extension fills

| Parameter | |
| :--- | :--- |
| `w` | the function's work |
| `p` | the place |
| **returns** | the bits, or 0 |

### widened

```mach
pub fun widened(w: *Work, p: Piece, width: u32) opt[u32]
```

the width an integer piece of a width is extended to, which its fill says
how to fill, none when it travels as it is

| Parameter | |
| :--- | :--- |
| `w` | the function's work |
| `p` | the piece |
| `width` | the bits of the integer |
| **returns** | the width, or none |

### placed_as

```mach
pub fun placed_as(p: Piece, extended: bool) Placed
```

a piece's place, its fill exact once the pass made the extension it states

| Parameter | |
| :--- | :--- |
| `p` | the piece |
| `extended` | whether the pass made its extension |
| **returns** | the place as piece form states it |

### place_of

```mach
pub fun place_of(places: *Vector[Placed], p: Piece) err[mirl.pass.refusal.Error]
```

add the place of a piece to a list

| Parameter | |
| :--- | :--- |
| `places` | the list |
| `p` | the piece |
| **returns** | nothing, or why it was refused |

### carried_out

```mach
pub fun carried_out(w: *Work, bld: *Builder, v: Value) res[Value, mirl.pass.refusal.Error]
```

a value that travels out as the type it crosses as (`crossing`), made at the builder where that is its carrier

| Parameter | |
| :--- | :--- |
| `w` | the function's work |
| `bld` | the builder |
| `v` | the value |
| **returns** | the value as it crosses |

