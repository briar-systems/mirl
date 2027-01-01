[mirl](../../README.md) / [opt](../README.md) / [unroll](README.md) / **saving**

# mirl.opt.unroll.saving

what copying a loop saves (doc/analysis/unroll.md): the instructions a pass of its copies takes fewer than the trips it
stands for, read off the loop as it stands, and whether that pays for the code the copies add

Source: [`src/opt/unroll/saving.mach`](../../../../src/opt/unroll/saving.mach)

Uses types from [`mirl.pass.refusal`](../../pass/refusal.md), [`mirl.transform.region`](../../transform/region.md).

| Type | | |
| :--- | :--- | :--- |
| [`Trip`](#trip) | `rec` | a trip of a loop, as its copies are weighed |
| [`Room`](#room) | `rec` | the values a loop holds past the registers, found once a loop hands a value along |
| [`At`](#at) | `rec` | a copy of a loop that knows its stepping parameter |

| Functions | |
| :--- | :--- |
| [`pays`](#pays) | whether copies pay for the code they add: whether the share of a trip's work they save is at least `LEAST` in `PASS` of the loop's relative growth |
| [`whole`](#whole) | whether one copy per trip pays over the loop, which goes |
| [`measured`](#measured) | measure a trip of a loop, its blocks as the rules that run once the code is legal leave them (`mirl.opt.algebraic.shortened`) |
| [`passed`](#passed) | whether every trip of loop `n` runs its block `k` |
| [`steered`](#steered) | the instructions each copy but the first of a counted loop saves where its trip's test is known: the test, the step of each stepping parameter whose readers take the steps of the trips before in their own instruction (`readers`), and the sums with another value on the way from one to such readers (`shared`) |
| [`spelled`](#spelled) | the instructions each trip of the full form saves: what the constants its copy knows make constant or decide (`settled`), from each stepping parameter every edge into the loop passes one constant, and for each other stepping parameter what `steered` counts but the test |
| [`moved`](#moved) | the moves a pass of copies saves, as a copy reads the values handed along under the names the trip before gave them and only the pass's end moves those still held as another parameter |
| [`handed_over`](#handed_over) | the moves every trip of a loop makes that runs as one copy per trip, which makes none of them: each copy reads what it is handed under the names the copy before gave them, where the branches its trip's number decides lead |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `TEST` | `usize` | `2` | the instructions that test a counted loop's trip, a compare and a branch, which a copy whose outcome is known drops |
| `TRIPS` | `u64` | `(PASS / LEAST)::u64 + 1` | the most trips a loop may run and have a copy for each |

## Types

### Trip

```mach
pub rec Trip {
    size: usize;
    work: opt[usize];
}
```

a trip of a loop, as its copies are weighed

| Field | Type | |
| :--- | :--- | :--- |
| `size` | `usize` | the instructions of its blocks, which a copy adds |
| `work` | `opt[usize]` | those and the ones the calls every trip makes run (`behind`), a share of which is saved, none where the unit does not show what they run |

### Room

```mach
pub rec Room {
    read:      bool;
    registers: [2]u32;
}
```

the values a loop holds past the registers, found once a loop hands a value along

| Field | Type | |
| :--- | :--- | :--- |
| `read` | `bool` | whether the registers were counted |
| `registers` | `[2]u32` | those of each bank a value may be held in (`mirl.opt.hoist.registers`) |

### At

```mach
pub rec At {
    value: Value;
    known: Known;
}
```

a copy of a loop that knows its stepping parameter

| Field | Type | |
| :--- | :--- | :--- |
| `value` | `Value` | the parameter |
| `known` | `Known` | what the copy knows of it |

## Functions

### pays

```mach
pub fun pays(saved: usize, trips: usize, growth: usize, trip: Trip) bool
```

whether copies pay for the code they add: whether the share of a trip's work they save is at least `LEAST` in `PASS` of
the loop's relative growth. one rule for every form whose copies run on each pass, as the saving is made on each pass
and the growth is held once

| Parameter | |
| :--- | :--- |
| `saved` | the instructions a pass of the copies takes fewer than what they replace, over as many trips |
| `trips` | the trips a pass runs |
| `growth` | how many times the loop's own length the code grows by |
| `trip` | a trip of the loop |
| **returns** | whether they do, never where they save nothing or no share of the work is known to be saved |

### whole

```mach
pub fun whole(saved: usize, trips: usize, trip: Trip) bool
```

whether one copy per trip pays over the loop, which goes. a copy of a pass form runs as often as a pass does, while
each of these runs once an entry, so the trips cancel out of what an added instruction earns: the share of the work
saved has to be that of the pair form over as many trips, however many copies there are. copies that leave the code no
longer than the loop was pay whatever the work

| Parameter | |
| :--- | :--- |
| `saved` | the instructions an entry takes fewer |
| `trips` | the loop's trips |
| `trip` | one of them |
| **returns** | whether they do, never where they save nothing |

### measured

```mach
pub fun measured(x: *mirl.transform.region.Run, l: *Loops, n: u32) res[opt[Trip], mirl.pass.refusal.Error]
```

measure a trip of a loop, its blocks as the rules that run once the code is legal leave them
(`mirl.opt.algebraic.shortened`)

| Parameter | |
| :--- | :--- |
| `x` | the run over the function |
| `l` | the function's loops |
| `n` | the loop |
| **returns** | the trip, none for a loop that holds a slot or an inline assembly item or whose two copies pass `BUDGET`, or why the target could not be read |

### passed

```mach
pub fun passed(l: *Loops, n: u32, dom: *Dominance, k: u32) bool
```

whether every trip of loop `n` runs its block `k`

### steered

```mach
pub fun steered(x: *mirl.transform.region.Run, l: *Loops, ind: *Inductions, n: u32) usize
```

the instructions each copy but the first of a counted loop saves where its trip's test is known: the test, the step of
each stepping parameter whose readers take the steps of the trips before in their own instruction (`readers`), and the
sums with another value on the way from one to such readers (`shared`)

| Parameter | |
| :--- | :--- |
| `x` | the run over the function, the loop marked |
| `l` | the function's loops |
| `ind` | their inductions |
| `n` | the loop, counted |
| **returns** | how many |

### spelled

```mach
pub fun spelled(x: *mirl.transform.region.Run, l: *Loops, ind: *Inductions, n: u32, entries: Slice[Source]) res[usize, std.allocator.Error]
```

the instructions each trip of the full form saves: what the constants its copy knows make constant or decide
(`settled`), from each stepping parameter every edge into the loop passes one constant, and for each other stepping
parameter what `steered` counts but the test

| Parameter | |
| :--- | :--- |
| `x` | the run over the function, the loop marked |
| `l` | the function's loops |
| `ind` | their inductions |
| `n` | the loop |
| `entries` | the edges into its header from outside it, one or more |
| **returns** | how many, or the allocator's refusal |

### moved

```mach
pub fun moved(x: *mirl.transform.region.Run, room: *Room, l: *Loops, n: u32, ways: usize) res[usize, mirl.pass.refusal.Error]
```

the moves a pass of copies saves, as a copy reads the values handed along under the names the trip before gave them and
only the pass's end moves those still held as another parameter

| Parameter | |
| :--- | :--- |
| `x` | the run over the function, the loop marked |
| `room` | the registers |
| `l` | the function's loops |
| `n` | the loop |
| `ways` | the copies of a pass |
| **returns** | what they cost, none for a loop of several latches, or why it could not be told |

### handed_over

```mach
pub fun handed_over(x: *mirl.transform.region.Run, room: *Room, l: *Loops, p: *Spread) res[usize, mirl.pass.refusal.Error]
```

the moves every trip of a loop makes that runs as one copy per trip, which makes none of them: each copy reads what it
is handed under the names the copy before gave them, where the branches its trip's number decides lead

| Parameter | |
| :--- | :--- |
| `x` | the run over the function, the loop marked |
| `room` | the registers |
| `l` | the function's loops |
| `p` | the plan |
| **returns** | what they cost together, none for a loop of several latches, or why it could not be told |

