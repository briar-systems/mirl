[mirl](../../README.md) / [opt](../README.md) / [vectorise](README.md) / **generate**

# mirl.opt.vectorise.generate

emit vector operations and exit masks

Source: [`src/opt/vectorise/generate.mach`](../../../../src/opt/vectorise/generate.mach)

Uses types from [`mirl.pass.refusal`](../../pass/refusal.md).

| Functions | |
| :--- | :--- |
| [`vector_type`](#vector_type) | the vector of a lane type and count |
| [`as_origin`](#as_origin) | the next instructions read as `origin` and carry its flags |
| [`laned`](#laned) | scalar `one`, which stands for value `v`, as a lane holds `v` (`held_of`), made where the builder is |
| [`filled`](#filled) | `c` lanes of scalar `one`, which stands for value `v`, each held as the vector loop holds `v` (`held_of`), made where the builder is |
| [`splat`](#splat) | a splat of `v` at `c` lanes where the loop does not define it and none was made, made where the builder is |
| [`constants`](#constants) | the vector of each constant of a plan at `c` lanes, in its order, made where the builder is |
| [`splats_read`](#splats_read) | a splat of each value the loop does not define that a step of a plan reads (`splat`), made where the builder is |
| [`splats`](#splats) | start a level with one splat per invariant operand or stored value and the plan's constants in order |
| [`vector_align`](#vector_align) | the alignment a vector of `c` lanes of stream `a` states at an index the loop's start plus a whole number of `c` lanes: the stream's safe element alignment (`Stream.align`), raised to what the base's alignment, the index's constant and a constant start prove of the vector's first byte, at most the vector's size |
| [`load_vector`](#load_vector) | the vector of `c` lanes load `a` reads at index `at`, made where the builder is, `phased` as `lanes_body` reads it |
| [`shuffle`](#shuffle) | the shuffle giving a vector of type `to`, of `c` lanes, every `step`-th lane of `low` and `high` joined from lane `first` on |
| [`slide`](#slide) | the shuffle taking lanes `by` onward of `low` and `high` joined, `c` of them: the slide of `mirl.ir.form` |
| [`steps_made`](#steps_made) | the steps of a plan at `c` lanes, made where the builder is, each vector noted for the value it stands for |
| [`lanes_body`](#lanes_body) | the vector form of the trip's loads, the plan's steps and the trip's stores at index `at`, made where the builder is |

---

## Functions

### vector_type

```mach
pub fun vector_type(x: *Run, lane: Type, lanes: u32) res[Type, mirl.pass.refusal.Error]
```

the vector of a lane type and count

### as_origin

```mach
pub fun as_origin(x: *Run, st: *Site, origin: Instruction)
```

the next instructions read as `origin` and carry its flags

### laned

```mach
pub fun laned(x: *Run, st: *Site, v: Value, one: Value) Value
```

scalar `one`, which stands for value `v`, as a lane holds `v` (`held_of`), made where the builder is

### filled

```mach
pub fun filled(x: *Run, st: *Site, v: Value, one: Value, c: u32) res[Value, mirl.pass.refusal.Error]
```

`c` lanes of scalar `one`, which stands for value `v`, each held as the vector loop holds `v` (`held_of`), made where
the builder is

### splat

```mach
pub fun splat(x: *Run, n: u32, st: *Site, v: Value, c: u32, into: *Made) err[mirl.pass.refusal.Error]
```

a splat of `v` at `c` lanes where the loop does not define it and none was made, made where the builder is

### constants

```mach
pub fun constants(x: *Run, st: *Site, p: *Plan, c: u32) res[std.collections.vector.Vector[Value], mirl.pass.refusal.Error]
```

the vector of each constant of a plan at `c` lanes, in its order, made where the builder is

### splats_read

```mach
pub fun splats_read(x: *Run, n: u32, st: *Site, p: *Plan, c: u32, into: *Made) err[mirl.pass.refusal.Error]
```

a splat of each value the loop does not define that a step of a plan reads (`splat`), made where the builder is

### splats

```mach
pub fun splats(x: *Run, n: u32, st: *Site, acc: *Accesses, lv: *Level, into: *Made) err[mirl.pass.refusal.Error]
```

start a level with one splat per invariant operand or stored value and the plan's constants in order

| Parameter | |
| :--- | :--- |
| `x` | pass state |
| `n` | loop number |
| `st` | entry of the level or the overlapping tail |
| `acc` | accesses of a trip |
| `lv` | level giving the plan and lane count |
| `into` | fresh mapping from the scalar values to their vectors |
| **returns** | why a vector could not be made, if any |

### vector_align

```mach
pub fun vector_align(x: *Run, s: *Shape, a: *Stream, c: u32) res[u64, mirl.pass.refusal.Error]
```

the alignment a vector of `c` lanes of stream `a` states at an index the loop's start plus a whole number of `c`
lanes: the stream's safe element alignment (`Stream.align`), raised to what the base's alignment, the index's
constant and a constant start prove of the vector's first byte, at most the vector's size. an index with a term
of a value the loop does not define proves nothing more

### load_vector

```mach
pub fun load_vector(x: *Run, st: *Site, s: *Shape, a: *Access, c: u32, at: Value, phased: bool) res[Value, mirl.pass.refusal.Error]
```

the vector of `c` lanes load `a` reads at index `at`, made where the builder is, `phased` as `lanes_body` reads it

### shuffle

```mach
pub fun shuffle(x: *Run, st: *Site, low: Value, high: Value, to: Type, c: u32, first: u32, step: u32) res[Value, mirl.pass.refusal.Error]
```

the shuffle giving a vector of type `to`, of `c` lanes, every `step`-th lane of `low` and `high` joined from lane `first` on

### slide

```mach
pub fun slide(x: *Run, st: *Site, low: Value, high: Value, c: u32, by: u32) res[Value, mirl.pass.refusal.Error]
```

the shuffle taking lanes `by` onward of `low` and `high` joined, `c` of them: the slide of `mirl.ir.form`

### steps_made

```mach
pub fun steps_made(x: *Run, st: *Site, p: *Plan, c: u32, at: Value, into: *Made) err[mirl.pass.refusal.Error]
```

the steps of a plan at `c` lanes, made where the builder is, each vector noted for the value it stands for. the vectors
of the plan's constants, of those it carries and of every value a step reads are in `into`, which is given what each
carried one is on the next trip, and a ramp is made at index `at`

### lanes_body

```mach
pub fun lanes_body(x: *Run, st: *Site, s: *Shape, acc: *Accesses, p: *Plan, c: u32, at: Value, phased: bool, into: *Made, hit: Hit, cr: *Carrying) err[mirl.pass.refusal.Error]
```

the vector form of the trip's loads, the plan's steps and the trip's stores at index `at`, made where the builder
is. `at` is the loop's start plus a whole number of `c` lanes where `phased` holds, and each access states what that
proves of its alignment (`vector_align`). a load `cr` slides is formed from its carried stream's vector of this trip
and of the trip before in place of a load. where the loop has exits and `hit` names a block, the vector leaves to it
after the steps and before the stores when any lane takes an exit (`any_exit`), so a vector a lane of which leaves
stores nothing and adds to no accumulator

