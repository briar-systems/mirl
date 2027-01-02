[mirl](../../../README.md) / [opt](../../README.md) / [vectorise](../README.md) / [nest](README.md) / **lane**

# mirl.opt.vectorise.nest.lane

the values of a level of a nest as its parts are emitted (`mirl.opt.vectorise.nest.model.Lanes`)

a value that is one on every outer trip or a step further on each is kept as the first lane's scalar, and its vector is
made of it only where a step reads one.

Source: [`src/opt/vectorise/nest/lane.mach`](../../../../../src/opt/vectorise/nest/lane.mach)

Uses types from [`mirl.pass.refusal`](../../../pass/refusal.md).

| Functions | |
| :--- | :--- |
| [`unmade`](#unmade) | the refusal of a value the form reads and never made |
| [`room`](#room) | storage for `count` values |
| [`bind`](#bind) | bind a value of the nest to its copy |
| [`scalar_of`](#scalar_of) | the first lane's scalar of value `v`, `v` itself where the nest does not define it, none where the level made none |
| [`moved`](#moved) | `v` and `by` more: an integer of a word or less, as no wider one is known to step, wrapped to its type, or an address, which moves by a number as wide as it is and not by one of the outer counter's type, as that may be too narrow to hold the steps of every lane |
| [`spread`](#spread) | make the lanes of value `v` of its scalar, where the level has one and no vector of it yet: a splat |
| [`lanes_of`](#lanes_of) | the vector of value `v`, made of its scalar where the level has none |
| [`twinned`](#twinned) | note that access `to` of the level stands for access `from` of the nest |
| [`copied`](#copied) | copy instruction `i` of the nest where the builder is, reading and giving the values of `r` |

---

## Functions

### unmade

```mach
pub fun unmade() mirl.pass.refusal.Error
```

the refusal of a value the form reads and never made

### room

```mach
pub fun room(x: *Run, count: usize) res[Slice[Value], mirl.pass.refusal.Error]
```

storage for `count` values

### bind

```mach
pub fun bind(r: *Remap, from: Value, to: Value) err[mirl.pass.refusal.Error]
```

bind a value of the nest to its copy

### scalar_of

```mach
pub fun scalar_of(x: *Run, nest: *Nest, e: *Lanes, v: Value) opt[Value]
```

the first lane's scalar of value `v`, `v` itself where the nest does not define it, none where the level made none

### moved

```mach
pub fun moved(x: *Run, st: *Site, v: Value, by: i64) res[Value, mirl.pass.refusal.Error]
```

`v` and `by` more: an integer of a word or less, as no wider one is known to step, wrapped to its type, or an address,
which moves by a number as wide as it is and not by one of the outer counter's type, as that may be too narrow to hold
the steps of every lane

### spread

```mach
pub fun spread(x: *Run, nest: *Nest, st: *Site, e: *Lanes, v: Value) err[mirl.pass.refusal.Error]
```

make the lanes of value `v` of its scalar, where the level has one and no vector of it yet: a splat

### lanes_of

```mach
pub fun lanes_of(x: *Run, nest: *Nest, st: *Site, e: *Lanes, v: Value) res[Value, mirl.pass.refusal.Error]
```

the vector of value `v`, made of its scalar where the level has none

### twinned

```mach
pub fun twinned(e: *Lanes, from: Instruction, to: Instruction) err[mirl.pass.refusal.Error]
```

note that access `to` of the level stands for access `from` of the nest

### copied

```mach
pub fun copied(x: *Run, st: *Site, e: *Lanes, i: Instruction, r: *Remap) err[mirl.pass.refusal.Error]
```

copy instruction `i` of the nest where the builder is, reading and giving the values of `r`

