[mirl](../../../README.md) / [opt](../../README.md) / [vectorise](../README.md) / [nest](README.md) / **mask**

# mirl.opt.vectorise.nest.mask

the mask of the lanes still in the inner loop of a nest whose lanes part (`mirl.opt.vectorise.nest.model.Parting`)

a trip ands the mask with what each way out each lane takes for itself leaves of it. a value of a lane that is out goes
on being computed and is read by nobody, so only what a turn reads of the trip a lane left on is held (`Frozen`), by a
choice the mask makes at the trip's end: a parameter keeps what it was at the start of that trip, and what the trip
made is taken on every trip the lane started.

these are vectors the loop carries from trip to trip beside its own parameters (`Carried`), in this order: the mask,
one for each frozen value, and where the ways out lead to more than one place the number of each lane's.

Source: [`src/opt/vectorise/nest/mask.mach`](../../../../../src/opt/vectorise/nest/mask.mach)

Uses types from [`mirl.pass.refusal`](../../../pass/refusal.md).

| Type | | |
| :--- | :--- | :--- |
| [`Extra`](#extra) | `rec` | the vectors a level carries beside the inner loop's parameters, and whether the loop's header takes each: a frozen parameter every lane has one of already is its own |

| Functions | |
| :--- | :--- |
| [`uncounted`](#uncounted) | whether the trips of an inner loop cannot be counted ahead of the nest: each lane has a count of its own |
| [`shared`](#shared) | the position in the inner header of the parameter that is vector `k` of those carried itself, none for one of its own |
| [`numbered`](#numbered) | whether each lane keeps the number of the place it left to |
| [`extras`](#extras) | the vectors a level carries where its lanes part, in order, none where no lane leaves for itself |
| [`plan`](#plan) | add the mask's steps to the plan of an inner trip, false where the target does not compute one of them packed |
| [`test_length`](#test_length) | the instructions the test that two lanes are still in takes at `c` lanes (`going`) past its compare and branch: the sums of the pieces the mask is held in and of the lanes of the last, none where the target does not compute it packed |
| [`going`](#going) | whether two lanes or more are in by mask `live`, made where the builder is: a lane in is minus one, so their sum is below minus one |
| [`begun`](#begun) | what each vector the header takes for `list` is on the first trip, made where the builder is: every lane is in, a parameter is what the loop is entered with, and the rest is read on no trip before it is made |

---

## Types

### Extra

```mach
pub rec Extra {
    lane:   Type;
    own:    bool;
    secret: bool;
}
```

the vectors a level carries beside the inner loop's parameters, and whether the loop's header takes each: a frozen
parameter every lane has one of already is its own

| Field | Type | |
| :--- | :--- | :--- |
| `lane` | `Type` | the type of its lanes |
| `own` | `bool` | the header takes it |
| `secret` | `bool` | it holds a secret |

## Functions

### uncounted

```mach
pub fun uncounted(nest: *Nest) bool
```

whether the trips of an inner loop cannot be counted ahead of the nest: each lane has a count of its own

### shared

```mach
pub fun shared(p: *Parting, k: usize) opt[usize]
```

the position in the inner header of the parameter that is vector `k` of those carried itself, none for one of its own

### numbered

```mach
pub fun numbered(p: *Parting) bool
```

whether each lane keeps the number of the place it left to

### extras

```mach
pub fun extras(x: *Run, p: *Parting) res[std.collections.vector.Vector[Extra], mirl.pass.refusal.Error]
```

the vectors a level carries where its lanes part, in order, none where no lane leaves for itself. a value whose lanes
are no integers is held as their encodings, which a choice by a mask reads

### plan

```mach
pub fun plan(x: *Run, nest: *Nest, p: *Parting, by: *Plan, c: u32) res[bool, mirl.pass.refusal.Error]
```

add the mask's steps to the plan of an inner trip, false where the target does not compute one of them packed

| Parameter | |
| :--- | :--- |
| `x` | the run |
| `nest` | the nest |
| `p` | how its lanes part |
| `by` | the plan, which holds the trip's own steps. its `passed` is given what each vector carried is on the next trip, and where a step is not computed it tells of the way out it was reached at |
| `c` | the lanes |
| **returns** | whether they can be made |

### test_length

```mach
pub fun test_length(x: *Run, p: *Parting, c: u32) res[opt[u64], mirl.pass.refusal.Error]
```

the instructions the test that two lanes are still in takes at `c` lanes (`going`) past its compare and branch: the
sums of the pieces the mask is held in and of the lanes of the last, none where the target does not compute it packed

### going

```mach
pub fun going(x: *Run, st: *Site, p: *Parting, live: Value) res[Value, mirl.pass.refusal.Error]
```

whether two lanes or more are in by mask `live`, made where the builder is: a lane in is minus one, so their sum is
below minus one. a lane alone goes round faster as a scalar, whatever the trips it has left: one of its trips is never
more work than the vectors' trip that holds it, while two lanes one after the other may take twice what they do
together. so one is the most that may be left to the turns with nothing known of the data

### begun

```mach
pub fun begun(x: *Run, nest: *Nest, st: *Site, e: *Lanes, p: *Parting, list: *std.collections.vector.Vector[Extra], enter: Slice[Value], out: *std.collections.vector.Vector[Value]) err[mirl.pass.refusal.Error]
```

what each vector the header takes for `list` is on the first trip, made where the builder is: every lane is in, a
parameter is what the loop is entered with, and the rest is read on no trip before it is made

| Parameter | |
| :--- | :--- |
| `enter` | what the inner header is entered with |
| `out` | given the values, those the header takes alone |

