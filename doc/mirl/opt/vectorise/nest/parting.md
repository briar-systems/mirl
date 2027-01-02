[mirl](../../../README.md) / [opt](../../README.md) / [vectorise](../README.md) / [nest](README.md) / **parting**

# mirl.opt.vectorise.nest.parting

how the lanes of a nest part: each may leave its inner loop on a trip of its own

the ways out are read in the order a trip tests them, and each either is taken by all lanes at once or by each for
itself (`Departure`). what runs after the inner loop then reads what a lane left with (`Frozen`).

a count of each lane's own is one such way out, the header's. the ranges known of the inner counter then hold for the
trips its own lane runs and not for a lane past them, so no analysis is asked about such a lane: a load whose address
differs by lane, a table's even where its index is bounded, is refused in a loop the lanes part in.

Source: [`src/opt/vectorise/nest/parting.mach`](../../../../../src/opt/vectorise/nest/parting.mach)

Uses types from [`mirl.pass.refusal`](../../../pass/refusal.md), [`mirl.target.remark`](../../../target/remark.md).

| Functions | |
| :--- | :--- |
| [`none`](#none) | a parting that holds nothing yet |
| [`parts`](#parts) | whether the lanes of a nest may leave its inner loop on different trips, or anywhere but at its header: how each of its values differs is known |
| [`read`](#read) | read how the lanes of a nest part onto `nest.parting`, how each value of its inner loop differs known |
| [`decided`](#decided) | the way out a lane takes for itself by a secret, none where each tests what is public |
| [`stray`](#stray) | why a lane past its last trip may not go round with the others, none where it may: it computes what nobody reads, which no operation of the trip but two kinds tells |

---

## Functions

### none

```mach
pub fun none(x: *Run) Parting
```

a parting that holds nothing yet

### parts

```mach
pub fun parts(x: *Run, nest: *Nest) bool
```

whether the lanes of a nest may leave its inner loop on different trips, or anywhere but at its header: how each of its
values differs is known

### read

```mach
pub fun read(x: *Run, nest: *Nest) err[mirl.pass.refusal.Error]
```

read how the lanes of a nest part onto `nest.parting`, how each value of its inner loop differs known. where they do,
a value of that loop that steps by outer trip is one of each lane's own from then on (`mirl.opt.vectorise.nest.way`)

### decided

```mach
pub fun decided(x: *Run, p: *Parting) opt[mirl.target.remark.Cause]
```

the way out a lane takes for itself by a secret, none where each tests what is public

what a lane left with is chosen by a mask of every such test, and a choice by a secret is a secret, whatever the source
has it be. and the nest would keep the mask and the place the lane left to in the frame, where the loop as it was keeps
neither. a way out all lanes take at once chooses nothing: the nest tests it as the loop does

### stray

```mach
pub fun stray(x: *Run, nest: *Nest, p: *Parting) opt[mirl.target.remark.Cause]
```

why a lane past its last trip may not go round with the others, none where it may: it computes what nobody reads,
which no operation of the trip but two kinds tells. a load is one every lane makes at once, at one address, ahead of
every way out but one of the header's all take at once, so a lane still in the loop makes it too. and nothing divides,
as what kept the divisor from zero may have been the way out. it ends the trip's facts too: what the trip's operations
state of their operands is not stated of the lanes' (`mirl.opt.vectorise.nest.lane.copied`), as one past its last trip
need not hold to it

| Parameter | |
| :--- | :--- |
| `x` | the run |
| `nest` | the nest, its parts read |
| `p` | how its lanes part |
| **returns** | why it may not, none where it may |

