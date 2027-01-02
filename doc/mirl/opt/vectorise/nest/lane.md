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
| [`fill_lanes`](#fill_lanes) | make the lanes of value `v` of its scalar, where the level has one and no vector of it yet: a splat |
| [`lanes_of`](#lanes_of) | the vector of value `v`, made of its scalar where the level has none |
| [`twinned`](#twinned) | note that access `to` of the level stands for access `from` of the nest |
| [`stated`](#stated) | what the lanes state of the alignment of load `i`'s address: what it states, or what is proved where that is less (`Nest.aligned`) |
| [`copied`](#copied) | copy instruction `i` of the nest where the builder is, ahead of the lanes' turns, reading and giving the values of `r` |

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

### fill_lanes

```mach
pub fun fill_lanes(x: *Run, nest: *Nest, st: *Site, e: *Lanes, v: Value) err[mirl.pass.refusal.Error]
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

### stated

```mach
pub fun stated(x: *Run, nest: *Nest, i: Instruction) u64
```

what the lanes state of the alignment of load `i`'s address: what it states, or what is proved where that is less
(`Nest.aligned`)

### copied

```mach
pub fun copied(x: *Run, nest: *Nest, st: *Site, e: *Lanes, i: Instruction, r: *Remap) err[mirl.pass.refusal.Error]
```

copy instruction `i` of the nest where the builder is, ahead of the lanes' turns, reading and giving the values of `r`.
a copy in an inner loop the lanes part in runs for a lane past its last trip, which need not hold to what the source
states of its operands. so it states what an access does and nothing its operation alone takes
(`mirl.transform.emit.access_flags`), as the vectors do (`mirl.build.builder.derive`)

