[mirl](../../README.md) / [legal](../README.md) / [vector](README.md) / **lanes**

# mirl.legal.vector.lanes

the lanes of a vector being legalised: where each value's lanes are, and how
a run of them is read or put together

a vector type a unit the build meets holds whole stays one value. any other
is laid out by `mirl.target.vector.split`: in pieces a unit holds, lane order
kept, each remainder split again by its own count, and a lane no unit packs,
or a remainder of one lane, as a scalar of the lane type. a value split
holds parts, each a run of its lanes and the value holding them, and the
parts an operation gives need not be its type's layout, since a reader cuts
the run it wants from whatever parts there are. only a block parameter holds
the layout, and every edge into it passes the layout's runs.

a run is read from the part holding it as that part, from a constant as the
constant run, from a held piece by a shuffle or a lane extract where a unit
computes one, from smaller packed parts that tile it by a build of them as
lanes as wide (`joined`), and otherwise through a stack slot of the vector's type: the
parts covering the run are stored at their lanes' offsets, lanes being packed
in memory, and the run is loaded back. a held vector is put together from parts by a build where a unit computes
one, of their lanes, of each half of them (`gather`) or of the parts themselves as lanes as wide, and otherwise
through a slot the same way, the later of two parts that cover a lane writing it. a vector a function's boundary
keeps whole on the first run, which no unit holds, is read by a shuffle or an extract of it as it stands, one of
floats through its reinterpretation as integers so a lane of a format no unit computes is made by a reinterpretation
the half precision legalisation reads, and put together through a slot, all of which the run after the abi
legalisation takes apart. a slot is read and written at offsets the type alone fixes, so nothing here branches
or reads a value to decide anything, and every value made reads as the
instruction or the operand it stands in for, its secrecy included. a slot is
the rewrite's own, so its pointer is public, each store to it is marked
secret where the value it writes is, and a load back where any value stored
is, so a secret lane reads back secret whatever the instruction rewritten.

a failure is kept, the first one, and every call after it answers a stand-in,
as the builder does, so a rewrite reads it once at its end.

Source: [`src/legal/vector/lanes.mach`](../../../../src/legal/vector/lanes.mach)

Uses types from [`mirl.ir.type.table`](../../ir/type/table.md), [`mirl.pass.refusal`](../../pass/refusal.md), [`mirl.target.shuffled`](../../target/shuffled.md).

| Type | | |
| :--- | :--- | :--- |
| [`Part`](#part) | `rec` | a run of a value's lanes and the value that holds it |
| [`Laid`](#laid) | `tag` | how a type is laid out |
| [`Work`](#work) | `rec` | a function whose vectors are being legalised |
| [`Spill`](#spill) | `rec` | a value the open rewrite stored to a slot |

| Functions | |
| :--- | :--- |
| [`begin`](#begin) | start a rewrite of origin, a placed instruction: what is made goes ahead of it, and no slot of an earlier rewrite is read again, since it may not stand ahead of this one |
| [`operand`](#operand) | start a rewrite of operand x of origin, as `begin` does, whose values are as secret as x |
| [`fail`](#fail) | keep the first failure |
| [`finished`](#finished) | the end of one rewrite: ok, or its first failure, the builder's included |
| [`unplanned`](#unplanned) | fail with why a shuffle could not be planned |
| [`type_of`](#type_of) | the type of a value |
| [`vector_of`](#vector_of) | the vector a type is, none for any other type |
| [`intern`](#intern) | the type a shape interns as |
| [`run_type`](#run_type) | the vector type of a count of lanes of a lane type, or the lane type for a scalar run |
| [`integer`](#integer) | the integer type of a width |
| [`lane_bits`](#lane_bits) | the bits of a lane type: an integer's width, a float's format width and a pointer's size, zero for any other |
| [`lane_type`](#lane_type) | the same for a lane type |
| [`any_unit`](#any_unit) | whether the build meets any vector unit of the target |
| [`whole`](#whole) | whether a function's code holds a vector whole on a unit of its build, read before any walk of the function, as the abi legalisation reads it, so it keeps whole at a boundary only what the vector legalisation keeps whole |
| [`holder`](#holder) | the unit of its build a function's code holds a vector whole on, none where it holds it on none, its arguments as `whole` takes them |
| [`laid`](#laid-1) | how a type is laid out, whole for one that is no vector |
| [`held`](#held) | whether a type is held whole: a vector a unit holds, or no vector |
| [`runs_of`](#runs_of) | the runs of a type's layout, one whole run for a held vector |
| [`packed`](#packed) | whether a unit the build meets computes an operation over packed lanes at a count, holding that many lanes of every lane type the operation reads and gives |
| [`packed_each`](#packed_each) | whether one unit the build meets computes an operation over packed lanes, holding each vector it reads and gives at its own count, as a shuffle reads one count and gives another |
| [`halved`](#halved) | whether selection takes either half of a vector of `count` lanes of a lane type, in order, into a vector of half its lanes, and puts two such halves together: a unit the build meets holds the vector and states its halves (`Unit.halves`), and a unit holds the half |
| [`half_run`](#half_run) | whether a run of `count` lanes from `from` of a vector of `lanes` lanes is one of its halves, which selection takes (`halved`) |
| [`packed_at`](#packed_at) | whether a unit computes an operation, as the form `named`, that reads and gives only one lane type |
| [`widened`](#widened) | the width of the integer lanes a comparison of `count` lanes of `lane` and the sign extension of its mask are computed at as one operation, as wide as those compared, or as those a lane of a format the build computes elsewhere is compared in (`mirl.target.lowered.mask_lanes`) |
| [`regrouped`](#regrouped) | whether a unit the build meets computes a conversion packed that reads `from` lanes of `lane` and gives `count` lanes of `to`, as a half extension or a widening sum does (`units.regroups_for`) |
| [`staged`](#staged) | whether the function being legalised takes an extension `code` of `count` lanes of `from` to `to` stage by stage (`units.staged_for`) |
| [`timed`](#timed) | whether the function being legalised takes an operation `code` at the vector type `ty` lane by lane as it requires constant time, by its basis's verdict on the lanes of the type or the operation at them |
| [`asked`](#asked) | what the function's code asks of the units |
| [`fresh`](#fresh) | room for n parts that live until the visit ends |
| [`hold`](#hold) | record the parts a value is split into |
| [`parts_of`](#parts_of) | the parts a value was split into, empty when it was not |
| [`shuffle`](#shuffle) | a vector of type ty of lanes from..from+count of a vector, by the ir's shuffle |
| [`shuffle_of`](#shuffle_of) | a vector of type ty of the lanes a list names of two vectors, by the ir's shuffle |
| [`build`](#build) | a vector of type ty of scalar lanes, by the ir's build |
| [`at_offset`](#at_offset) | the address at a byte offset from an address |
| [`encoding`](#encoding) | the integer a scalar float of a format the build holds no unit for is accessed as, none for any other type |
| [`load`](#load) | a load of a type at an address, with the flags of the access it stands for, a float no unit holds loaded as its encoding and reinterpreted |
| [`as_stored`](#as_stored) | the value a store of x writes: a float no unit holds as its encoding, the integer it was made from where it was made from one, and x otherwise |
| [`store`](#store) | a store of a value at an address, with the flags of the access it stands for, the value as `as_stored` gives it |
| [`slot`](#slot) | a slot of the target's stack slot space for a type, ahead of the rewrite, and its alignment |
| [`slot_store`](#slot_store) | a store of a value to a slot of `slot`, marked secret where the value is |
| [`slot_parts`](#slot_parts) | store parts into a slot of `slot`, each at its first lane's offset, in order, so a later part writes a lane an earlier one covers, each marked secret where its value is |
| [`slot_load`](#slot_load) | a load from a slot of `slot`, marked secret where what was stored there is |
| [`takes_order`](#takes_order) | whether the function being legalised takes a shuffle by a rule that depends on no value it reads (`mirl.target.vector.takes_order`), true of every shuffle for one that requires no constant time |
| [`run`](#run) | the run of a value's lanes from..from+count, a vector of them or the scalar lane where the run is scalar |
| [`assemble`](#assemble) | a whole value of a vector type put together from parts that cover its lanes, the later of two covering a lane giving it: the one part where it covers them all, a build of scalar lanes where units compute one of the vector or of its halves (`gathers`), a splat of lane 0 with each other lane inserted where a unit computes those, and otherwise through a slot of the type |
| [`cut`](#cut) | the parts of a value by a type's layout: the runs it holds each read from it |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `MOST_LANES` | `usize` | `8` | the most lane types one operation reads and gives |

## Types

### Part

```mach
pub rec Part {
    run:   Run;
    value: Value;
}
```

a run of a value's lanes and the value that holds it

| Field | Type | |
| :--- | :--- | :--- |
| `run` | `Run` | the run |
| `value` | `Value` | a vector of the run's lanes, or the scalar lane |

### Laid

```mach
pub tag Laid: u8 {
    unknown;
    whole;
    runs: Slice[Run];
}
```

how a type is laid out

| Case | Payload | |
| :--- | :--- | :--- |
| `unknown` |  | not laid out yet |
| `whole` |  | one value, which a unit holds or which is no vector |
| `runs` | `Slice[Run]` | its runs in lane order |

### Work

```mach
pub rec Work {
    site:    Site;
    basis:   opt[*Basis];
    ctx:     opt[*masc.core.state.Context];
    caps:    *Capabilities;
    t:       *Target;
    layout:  Layout;
    keep:    *std.allocator.Allocator;
    parts:   std.collections.vector.Vector[Slice[Part]];
    layouts: std.collections.vector.Vector[Laid];
    spills:  std.collections.vector.Vector[Spill];
    failed:  opt[mirl.pass.refusal.Error];
    lowers:  bool;
}
```

a function whose vectors are being legalised

| Field | Type | |
| :--- | :--- | :--- |
| `site` | `Site` | where its instructions are made, the scratch storage one rewrite's constants are read in |
| `basis` | `opt[*Basis]` | the function's basis, none when the build has none |
| `ctx` | `opt[*masc.core.state.Context]` | the context the function's selection opened |
| `caps` | `*Capabilities` | the target's declarations |
| `t` | `*Target` | the target |
| `layout` | `Layout` | the data layout |
| `keep` | `*std.allocator.Allocator` | storage the parts and layouts live in until the visit ends |
| `parts` | `std.collections.vector.Vector[Slice[Part]]` | the parts of each value split so far, by its index, empty for one not split |
| `layouts` | `std.collections.vector.Vector[Laid]` | the layout of each type asked of, by its index |
| `spills` | `std.collections.vector.Vector[Spill]` | the slots the open rewrite stored a value to, read again for its other runs |
| `failed` | `opt[mirl.pass.refusal.Error]` | the first failure |
| `lowers` | `bool` | whether the half precision legalisation is still to run, so a lane of a format the build computes elsewhere is packed where that computes it packed (`mirl.target.lowered.packed`) |

### Spill

```mach
pub rec Spill {
    of:    Value;
    at:    Value;
    align: u64;
}
```

a value the open rewrite stored to a slot

| Field | Type | |
| :--- | :--- | :--- |
| `of` | `Value` | the value |
| `at` | `Value` | the slot |
| `align` | `u64` | the slot's alignment |

## Functions

### begin

```mach
pub fun begin(w: *Work, origin: Instruction)
```

start a rewrite of origin, a placed instruction: what is made goes ahead of
it, and no slot of an earlier rewrite is read again, since it may not stand
ahead of this one

### operand

```mach
pub fun operand(w: *Work, origin: Instruction, x: Value)
```

start a rewrite of operand x of origin, as `begin` does, whose values are as
secret as x

### fail

```mach
pub fun fail(w: *Work, why: mirl.pass.refusal.Error)
```

keep the first failure

### finished

```mach
pub fun finished(w: *Work) err[mirl.pass.refusal.Error]
```

the end of one rewrite: ok, or its first failure, the builder's included

### unplanned

```mach
pub fun unplanned(w: *Work, e: mirl.target.shuffled.Error)
```

fail with why a shuffle could not be planned

### type_of

```mach
pub fun type_of(w: *Work, x: Value) Type
```

the type of a value

### vector_of

```mach
pub fun vector_of(w: *Work, ty: Type) opt[mirl.ir.type.table.Vector]
```

the vector a type is, none for any other type

### intern

```mach
pub fun intern(w: *Work, s: mirl.ir.type.table.Shape) Type
```

the type a shape interns as

### run_type

```mach
pub fun run_type(w: *Work, lane: Type, count: u32, scalar: bool) Type
```

the vector type of a count of lanes of a lane type, or the lane type for a
scalar run

### integer

```mach
pub fun integer(w: *Work, width: u32) Type
```

the integer type of a width

### lane_bits

```mach
pub fun lane_bits(w: *Work, lane: Type) u32
```

the bits of a lane type: an integer's width, a float's format width and a
pointer's size, zero for any other

### lane_type

```mach
pub fun lane_type(w: *Work, lane: Type, format: *Format) opt[LaneType]
```

the same for a lane type

### any_unit

```mach
pub fun any_unit(w: *Work) bool
```

whether the build meets any vector unit of the target. a unit whose
condition cannot be read is refused as `split` refuses it

### whole

```mach
pub fun whole(t: *mirl.ir.type.table.Table, b: opt[*Basis], time: ConstantTime, caps: *Capabilities, v: mirl.ir.type.table.Vector) res[bool, mirl.pass.refusal.Error]
```

whether a function's code holds a vector whole on a unit of its build, read
before any walk of the function, as the abi legalisation reads it, so it
keeps whole at a boundary only what the vector legalisation keeps whole

| Parameter | |
| :--- | :--- |
| `t` | the types |
| `b` | the function's basis, none when the build has none |
| `time` | how the function requires constant time |
| `caps` | the target's declarations |
| `v` | the vector |
| **returns** | whether one does, or why the build's units could not be read |

### holder

```mach
pub fun holder(t: *mirl.ir.type.table.Table, b: opt[*Basis], time: ConstantTime, caps: *Capabilities, v: mirl.ir.type.table.Vector) res[opt[*Unit], mirl.pass.refusal.Error]
```

the unit of its build a function's code holds a vector whole on, none where
it holds it on none, its arguments as `whole` takes them

| Parameter | |
| :--- | :--- |
| `t` | the types |
| `b` | the function's basis, none when the build has none |
| `time` | how the function requires constant time |
| `caps` | the target's declarations |
| `v` | the vector |
| **returns** | the unit, or why the build's units could not be read |

### laid

```mach
pub fun laid(w: *Work, ty: Type) Laid
```

how a type is laid out, whole for one that is no vector

### held

```mach
pub fun held(w: *Work, ty: Type) bool
```

whether a type is held whole: a vector a unit holds, or no vector

### runs_of

```mach
pub fun runs_of(w: *Work, ty: Type) Slice[Run]
```

the runs of a type's layout, one whole run for a held vector

### packed

```mach
pub fun packed(w: *Work, code: Opcode, named: Form, lane: Type, to: Type, count: u32, lanes: Slice[Type]) bool
```

whether a unit the build meets computes an operation over packed lanes at a
count, holding that many lanes of every lane type the operation reads and
gives

| Parameter | |
| :--- | :--- |
| `w` | the legalisation at hand |
| `code` | the operation |
| `named` | the form it computes the operation as, `form.WHOLE` for the opcode itself |
| `lane` | the lane type of the vector it reads |
| `to` | the lane type a conversion gives, lane for any other operation |
| `count` | the lanes of each vector it reads and gives |
| `lanes` | every lane type it reads and gives, at most MOST_LANES |

### packed_each

```mach
pub fun packed_each(w: *Work, code: Opcode, named: Form, lane: Type, to: Type, lanes: Slice[Type], counts: Slice[u32]) bool
```

whether one unit the build meets computes an operation over packed lanes, holding each vector it reads and gives at
its own count, as a shuffle reads one count and gives another

| Parameter | |
| :--- | :--- |
| `w` | the legalisation at hand |
| `code` | the operation |
| `named` | the form it computes the operation as, `form.WHOLE` for the opcode itself |
| `lane` | the lane type of the vector it reads |
| `to` | the lane type a conversion gives, lane for any other operation |
| `lanes` | the lane type of each vector it reads and gives, at most MOST_LANES |
| `counts` | the lane count of each, one for each lane type |

### halved

```mach
pub fun halved(w: *Work, lane: Type, count: u32) bool
```

whether selection takes either half of a vector of `count` lanes of a lane type, in order, into a vector of half
its lanes, and puts two such halves together: a unit the build meets holds the vector and states its halves
(`Unit.halves`), and a unit holds the half

### half_run

```mach
pub fun half_run(w: *Work, lane: Type, lanes: u32, from: u32, count: u32) bool
```

whether a run of `count` lanes from `from` of a vector of `lanes` lanes is one of its halves, which selection takes
(`halved`)

### packed_at

```mach
pub fun packed_at(w: *Work, code: Opcode, named: Form, lane: Type, count: u32) bool
```

whether a unit computes an operation, as the form `named`, that reads and gives only one lane type

### widened

```mach
pub fun widened(w: *Work, code: Opcode, lane: Type, count: u32) opt[u32]
```

the width of the integer lanes a comparison of `count` lanes of `lane` and the
sign extension of its mask are computed at as one operation, as wide as those
compared, or as those a lane of a format the build computes elsewhere is
compared in (`mirl.target.lowered.mask_lanes`). none where no unit does

### regrouped

```mach
pub fun regrouped(w: *Work, code: Opcode, named: Form, lane: Type, to: Type, from: u32, count: u32) bool
```

whether a unit the build meets computes a conversion packed that reads
`from` lanes of `lane` and gives `count` lanes of `to`, as a half extension
or a widening sum does (`units.regroups_for`)

### staged

```mach
pub fun staged(w: *Work, code: Opcode, from: Type, to: Type, count: u32) bool
```

whether the function being legalised takes an extension `code` of `count`
lanes of `from` to `to` stage by stage (`units.staged_for`)

### timed

```mach
pub fun timed(w: *Work, code: Opcode, ty: Type) bool
```

whether the function being legalised takes an operation `code` at the
vector type `ty` lane by lane as it requires constant time, by its basis's
verdict on the lanes of the type or the operation at them

### asked

```mach
pub fun asked(w: *Work) Asked
```

what the function's code asks of the units

### fresh

```mach
pub fun fresh(w: *Work, n: usize) Slice[Part]
```

room for n parts that live until the visit ends

### hold

```mach
pub fun hold(w: *Work, x: Value, parts: Slice[Part])
```

record the parts a value is split into

### parts_of

```mach
pub fun parts_of(w: *Work, x: Value) Slice[Part]
```

the parts a value was split into, empty when it was not

### shuffle

```mach
pub fun shuffle(w: *Work, x: Value, ty: Type, from: u32, count: u32) Value
```

a vector of type ty of lanes from..from+count of a vector, by the ir's shuffle

### shuffle_of

```mach
pub fun shuffle_of(w: *Work, a: Value, b: Value, ty: Type, lanes: Slice[u32]) Value
```

a vector of type ty of the lanes a list names of two vectors, by the ir's
shuffle

### build

```mach
pub fun build(w: *Work, ty: Type, lanes: Slice[Value]) Value
```

a vector of type ty of scalar lanes, by the ir's build

### at_offset

```mach
pub fun at_offset(w: *Work, address: Value, offset: u64) Value
```

the address at a byte offset from an address

### encoding

```mach
pub fun encoding(w: *Work, ty: Type) opt[Type]
```

the integer a scalar float of a format the build holds no unit for is
accessed as, none for any other type. the half precision legalisation has
run, so no later rule reads or writes such a float, only its encoding

### load

```mach
pub fun load(w: *Work, address: Value, ty: Type, align: u64, flags: Flags) Value
```

a load of a type at an address, with the flags of the access it stands for,
a float no unit holds loaded as its encoding and reinterpreted

### as_stored

```mach
pub fun as_stored(w: *Work, x: Value) Value
```

the value a store of x writes: a float no unit holds as its encoding, the
integer it was made from where it was made from one, and x otherwise. what it
makes goes ahead of the store, so a rewrite whose last store stands in the
place of the instruction it replaces makes it before `emit.end`

### store

```mach
pub fun store(w: *Work, address: Value, x: Value, align: u64, flags: Flags)
```

a store of a value at an address, with the flags of the access it stands for,
the value as `as_stored` gives it

### slot

```mach
pub fun slot(w: *Work, ty: Type, align: *u64) Value
```

a slot of the target's stack slot space for a type, ahead of the rewrite,
and its alignment

### slot_store

```mach
pub fun slot_store(w: *Work, address: Value, x: Value, align: u64)
```

a store of a value to a slot of `slot`, marked secret where the value is

### slot_parts

```mach
pub fun slot_parts(w: *Work, address: Value, align: u64, lane: Type, parts: Slice[Part])
```

store parts into a slot of `slot`, each at its first lane's offset, in order,
so a later part writes a lane an earlier one covers, each marked secret where
its value is

### slot_load

```mach
pub fun slot_load(w: *Work, address: Value, ty: Type, align: u64, secret: bool) Value
```

a load from a slot of `slot`, marked secret where what was stored there is

### takes_order

```mach
pub fun takes_order(w: *Work, lane: Type, named: Form, list: Slice[u32], same: bool, reads: u32) bool
```

whether the function being legalised takes a shuffle by a rule that depends on no value it reads
(`mirl.target.vector.takes_order`), true of every shuffle for one that requires no constant time

| Parameter | |
| :--- | :--- |
| `w` | the legalisation at hand |
| `lane` | the lane type |
| `named` | the form the shuffle is computed as |
| `list` | its lane list |
| `same` | whether its two operands are one value |
| `reads` | the lanes of one operand |

### run

```mach
pub fun run(w: *Work, x: Value, r: Run) Value
```

the run of a value's lanes from..from+count, a vector of them or the scalar
lane where the run is scalar

| Parameter | |
| :--- | :--- |
| `w` | the legalisation at hand |
| `x` | the value, a vector |
| `r` | the run, within its lanes |

### assemble

```mach
pub fun assemble(w: *Work, ty: Type, parts: Slice[Part]) Value
```

a whole value of a vector type put together from parts that cover its
lanes, the later of two covering a lane giving it: the one part where it
covers them all, a build of scalar lanes where units compute one of the
vector or of its halves (`gathers`), a splat of lane 0 with each other lane
inserted where a unit computes those, and otherwise through a slot of the type

| Parameter | |
| :--- | :--- |
| `w` | the legalisation at hand |
| `ty` | the vector type |
| `parts` | the parts, at least one |

### cut

```mach
pub fun cut(w: *Work, x: Value, layout: Slice[Run]) Slice[Part]
```

the parts of a value by a type's layout: the runs it holds each read from it

