[mirl](../../README.md) / [opt](../README.md) / [vectorise](README.md) / **tail**

# mirl.opt.vectorise.tail

emit packed loops and reconnect scalar exits

Source: [`src/opt/vectorise/tail.mach`](../../../../src/opt/vectorise/tail.mach)

Uses types from [`mirl.pass.refusal`](../../pass/refusal.md).

| Functions | |
| :--- | :--- |
| [`level_body`](#level_body) | emit a trip with the level's inputs already in `into` |
| [`level`](#level) | run level `lv` from `from`, the index the levels before it reached, up to `end`, the start plus the trips its count rounds down to, which it answers, with no test where it is `sure` to run a vector |
| [`in_loop`](#in_loop) | whether a block is the loop's: its header or a block of its trip |
| [`leaving`](#leaving) | the edge of the header's branch that leaves the loop, none where no one edge does |
| [`passable`](#passable) | whether code after the loop reads none of its values but the header's parameters, so the loop can be passed by |
| [`as_left`](#as_left) | what a value the header's leaving edge passes holds where the header is entered with `leave`: a parameter of the header what `leave` passes it, any other value itself |
| [`passed_by`](#passed_by) | take out a loop the code now passes by: each read of a header parameter reads what `leave` passes it, and the header and its trip, which nothing enters, go |

---

## Functions

### level_body

```mach
pub fun level_body(x: *Run, st: *Site, s: *Shape, acc: *Accesses, lv: *Level, at: Value, phased: bool, vectors: *Value, into: *Made, hit: Hit, cr: *Carrying) err[mirl.pass.refusal.Error]
```

emit a trip with the level's inputs already in `into`

| Parameter | |
| :--- | :--- |
| `x` | pass state |
| `st` | site of the trip |
| `s` | loop shape |
| `acc` | accesses of a trip |
| `lv` | level to emit |
| `at` | index of the first lane |
| `phased` | the index is a whole number of vectors from the start |
| `vectors` | current vector of each accumulator |
| `into` | the level's splats, extended with the vectors made on this trip |
| `hit` | where to leave on an early exit |
| `cr` | streams carried from the preceding trip |
| **returns** | why a vector could not be made, if any |

### level

```mach
pub fun level(x: *Run, n: u32, st: *Site, s: *Shape, acc: *Accesses, lv: *Level, end: Value, from: Value, sure: bool, held: *Value, bail: Block) res[Value, mirl.pass.refusal.Error]
```

run level `lv` from `from`, the index the levels before it reached, up to `end`, the start plus the trips its count
rounds down to, which it answers, with no test where it is `sure` to run a vector. `held` holds what each accumulator holds
before the level and is given what it holds after: the level's vectors reduced and combined with it. the builder is
at the block the level is entered from and is left at the block after it. where the loop has exits, a vector a lane
of which takes one leaves to `bail`, given the vector's index and what each accumulator held before the vector: its
vector before the vector reduced and combined with what it held before the level

### in_loop

```mach
pub fun in_loop(s: *Shape, k: Block) bool
```

whether a block is the loop's: its header or a block of its trip

### leaving

```mach
pub fun leaving(x: *Run, s: *Shape) opt[usize]
```

the edge of the header's branch that leaves the loop, none where no one edge does

### passable

```mach
pub fun passable(x: *Run, s: *Shape) bool
```

whether code after the loop reads none of its values but the header's parameters, so the loop can be passed by

### as_left

```mach
pub fun as_left(b: *Body, s: *Shape, leave: Slice[Value], v: Value) Value
```

what a value the header's leaving edge passes holds where the header is entered with `leave`: a parameter of the
header what `leave` passes it, any other value itself

### passed_by

```mach
pub fun passed_by(x: *Run, s: *Shape, leave: Slice[Value]) err[mirl.pass.refusal.Error]
```

take out a loop the code now passes by: each read of a header parameter reads what `leave` passes it, and the
header and its trip, which nothing enters, go

