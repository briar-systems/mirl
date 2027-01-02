[mirl](../../../README.md) / [opt](../../README.md) / [vectorise](../README.md) / [nest](README.md) / **apart**

# mirl.opt.vectorise.nest.apart

holding the accesses of a nest's lanes apart: whether what one lane makes ahead of an earlier one's write may meet it

Source: [`src/opt/vectorise/nest/apart.mach`](../../../../../src/opt/vectorise/nest/apart.mach)

Uses types from [`mirl.pass.refusal`](../../../pass/refusal.md), [`mirl.transform.reach`](../../../transform/reach.md).

| Functions | |
| :--- | :--- |
| [`place_of`](#place_of) | the one place an access lands, none for an effect with another count of places or ordered with others |
| [`reached`](#reached) | the nest as the runs of its accesses are asked about |
| [`hold`](#hold) | hold access `later` apart from write `write` of a lane before its own, and of its own where `own`, in `clashes` where a test does |

---

## Functions

### place_of

```mach
pub fun place_of(x: *Run, i: Instruction) res[opt[Place], mirl.pass.refusal.Error]
```

the one place an access lands, none for an effect with another count of places or ordered with others

### reached

```mach
pub fun reached(x: *Run, nest: *Nest) mirl.transform.reach.Nest
```

the nest as the runs of its accesses are asked about

### hold

```mach
pub fun hold(x: *Run, nest: *Nest, over: *mirl.transform.reach.Nest, write: Instruction, later: Instruction, own: bool) res[bool, mirl.pass.refusal.Error]
```

hold access `later` apart from write `write` of a lane before its own, and of its own where `own`, in `clashes` where a
test does. false where nothing does

