[mirl](../../README.md) / [opt](../README.md) / [unroll](README.md) / **saving**

# mirl.opt.unroll.saving

what copying a loop saves (doc/analysis/unroll.md): the instructions a pass of its copies takes fewer than the trips it
stands for, read off the loop as it stands, and whether that pays for the code the copies add

Source: [`src/opt/unroll/saving.mach`](../../../../src/opt/unroll/saving.mach)

Uses types from [`mirl.pass.refusal`](../../pass/refusal.md), [`mirl.transform.region`](../../transform/region.md).

| Functions | |
| :--- | :--- |
| [`pays`](#pays) | whether copies pay for the code they add: whether the share of a trip's work they save is at least `LEAST` in `PASS` of the loop's relative growth |
| [`length`](#length) | the instructions of a loop's blocks as the rules that run once the code is legal leave them (`mirl.opt.algebraic.shortened`) |
| [`steered`](#steered) | the instructions each copy but the first of a counted loop saves where its trip's test is known: the test, the step of each stepping parameter whose readers take the steps of the trips before in their own instruction (`readers`), and the sums with another value on the way from one to such readers (`shared`) |
| [`spelled`](#spelled) | the instructions each trip of the full form saves: what the constants its copy knows make constant or decide (`settled`), from each stepping parameter every edge into the loop passes one constant, and for each other stepping parameter what `steered` counts but the test |
| [`moved`](#moved) | the moves a pass of copies saves that hand one parameter of a loop's header another's value, as `b = a` does in a loop that shifts its state along: a trip moves each, while a copy reads the values under the names the trip before gave them and only the pass's end moves those still held as another parameter |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `TEST` | `usize` | `2` | the instructions that test a counted loop's trip, a compare and a branch, which a copy whose outcome is known drops |
| `TRIPS` | `u64` | `(PASS / LEAST)::u64 + 1` | the most trips one copy each may pay for (`pays`), where they leave nothing of the loop's body |

## Functions

### pays

```mach
pub fun pays(saved: usize, trips: usize, growth: usize, length: usize) bool
```

whether copies pay for the code they add: whether the share of a trip's work they save is at least `LEAST` in `PASS` of
the loop's relative growth. one rule for every form, as the saving is made on each trip and the growth is held once

| Parameter | |
| :--- | :--- |
| `saved` | the instructions a pass of the copies takes fewer than what they replace, over as many trips |
| `trips` | the trips a pass runs |
| `growth` | how many times the loop's own length the code grows by |
| `length` | the instructions of the loop |
| **returns** | whether they do, never where they save nothing |

### length

```mach
pub fun length(x: *mirl.transform.region.Run, blocks: Slice[u32]) res[opt[usize], mirl.pass.refusal.Error]
```

the instructions of a loop's blocks as the rules that run once the code is legal leave them
(`mirl.opt.algebraic.shortened`)

| Parameter | |
| :--- | :--- |
| `x` | the run over the function |
| `blocks` | the loop's blocks |
| **returns** | how many, none for a loop that holds a slot or an inline assembly item, or whose two copies pass `BUDGET`, or why the target could not be read |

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
pub fun moved(x: *mirl.transform.region.Run, l: *Loops, n: u32, ways: usize) usize
```

the moves a pass of copies saves that hand one parameter of a loop's header another's value, as `b = a` does in a loop
that shifts its state along: a trip moves each, while a copy reads the values under the names the trip before gave
them and only the pass's end moves those still held as another parameter

| Parameter | |
| :--- | :--- |
| `x` | the run over the function |
| `l` | the function's loops |
| `n` | the loop |
| `ways` | the copies of a pass |
| **returns** | how many, none for a loop of several latches |

