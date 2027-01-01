[mirl](../../../README.md) / [opt](../../README.md) / [vectorise](../README.md) / [nest](README.md) / **width**

# mirl.opt.vectorise.nest.width

how many outer trips of a nest run side by side

the lanes double for as long as a count pays: its steps are computed packed, an inner trip costs less for each lane
than at the count before and than the scalar loop's, and the vectors the inner loop holds at once fit the registers
the target has for them. a count whose vectors each fill at most one register holds as many as the scalar loop holds
scalars, so it is held to no such bound. every count that pays is a level, and the widest runs first. what the levels
save and what is ahead of them are told with them, each a count of instructions, as the loops' own counts are mostly
known only at run time

Source: [`src/opt/vectorise/nest/width.mach`](../../../../../src/opt/vectorise/nest/width.mach)

Uses types from [`mirl.pass.refusal`](../../../pass/refusal.md), [`mirl.target.remark`](../../../target/remark.md).

| Type | | |
| :--- | :--- | :--- |
| [`Chosen`](#chosen) | `rec` | what choosing the lanes of a nest found |

| Functions | |
| :--- | :--- |
| [`choose`](#choose) | choose the lanes of a nest: every count whose vectors take less for each lane than those of the count before it, from the least that takes less than the scalar nest, as what either makes once a trip says nothing between two counts |

---

## Types

### Chosen

```mach
pub rec Chosen {
    levels:  std.collections.vector.Vector[Level];
    refused: Instruction;
    cost:    opt[mirl.target.remark.Cost];
    entry:   i64;
    trip:    i64;
    around:  i64;
    bits:    u32;
}
```

what choosing the lanes of a nest found

| Field | Type | |
| :--- | :--- | :--- |
| `levels` | `std.collections.vector.Vector[Level]` | the levels, the widest first, none where no count pays |
| `refused` | `Instruction` | the operation of the inner loop the target computes no vector form of at any count tried, NO_INSTRUCTION for none |
| `cost` | `opt[mirl.target.remark.Cost]` | what the count that came first to being planned costs, none where none was |
| `entry` | `i64` | the instructions ahead of the levels, for as many outer trips as the narrowest of them runs at once, in the measure of `Work`, as the two after it are |
| `trip` | `i64` | what each inner trip saves that many outer trips at it |
| `around` | `i64` | what the rest of an outer trip saves them, below zero where it loses |
| `bits` | `u32` | the width the three are weighed at (`weighed_at`) |

## Functions

### choose

```mach
pub fun choose(x: *Run, nest: *Nest) res[Chosen, mirl.pass.refusal.Error]
```

choose the lanes of a nest: every count whose vectors take less for each lane than those of the count before it, from
the least that takes less than the scalar nest, as what either makes once a trip says nothing between two counts

| Parameter | |
| :--- | :--- |
| `x` | the run |
| `nest` | the nest |
| **returns** | the levels, or what stands against any |

