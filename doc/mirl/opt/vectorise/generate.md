[mirl](../../README.md) / [opt](../README.md) / [vectorise](README.md) / **generate**

# mirl.opt.vectorise.generate

emit vector operations and exit masks

Source: [`src/opt/vectorise/generate.mach`](../../../../src/opt/vectorise/generate.mach)

Uses types from [`mirl.pass.refusal`](../../pass/refusal.md).

| Functions | |
| :--- | :--- |
| [`vector_type`](#vector_type) | the vector of a lane type and count |
| [`as_origin`](#as_origin) | the next instructions read as `origin` and carry its flags |
| [`splats`](#splats) | start a level with one splat per invariant operand or stored value and the plan's constants in order |
| [`vector_align`](#vector_align) | the alignment a vector of `c` lanes of stream `a` states at an index the loop's start plus a whole number of `c` lanes: the stream's safe element alignment (`Stream.align`), raised to what the base's alignment, the index's constant and a constant start prove of the vector's first byte, at most the vector's size |
| [`load_vector`](#load_vector) | the vector of `c` lanes load `a` reads at index `at`, made where the builder is, `phased` as `lanes_body` reads it |
| [`slide`](#slide) | the shuffle taking lanes `by` onward of `low` and `high` joined, `c` of them: the slide of `mirl.ir.form` |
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

### slide

```mach
pub fun slide(x: *Run, st: *Site, low: Value, high: Value, c: u32, by: u32) res[Value, mirl.pass.refusal.Error]
```

the shuffle taking lanes `by` onward of `low` and `high` joined, `c` of them: the slide of `mirl.ir.form`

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

