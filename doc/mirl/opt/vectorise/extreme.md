[mirl](../../README.md) / [opt](../README.md) / [vectorise](README.md) / **extreme**

# mirl.opt.vectorise.extreme

minimums and maximums of a loop's lanes

the ir states a minimum or a maximum of two integers as a select between the two values an ordering compares. the
vector loop makes one operation of the two (`smin`, `smax`, `umin`, `umax`) where the function's code computes it
packed, in place of the comparison, its mask and the choice by it (`mirl.opt.vectorise.pick`), which are what is
left where no unit packs it.

Source: [`src/opt/vectorise/extreme.mach`](../../../../src/opt/vectorise/extreme.mach)

Uses types from [`mirl.pass.refusal`](../../pass/refusal.md).

| Type | | |
| :--- | :--- | :--- |
| [`Kept`](#kept) | `rec` | how the vector loop keeps the lesser or the greater of an accumulator's lanes and the trip's |

| Functions | |
| :--- | :--- |
| [`kept`](#kept-1) | how an accumulator that reduces by `reduce`, a minimum or maximum of integers, keeps `c` lanes of `lane` by one operation in the fewest instructions: its own, or the one of the other signedness where that, the flip of the trip's lanes and the reduction of flipped lanes are computed packed |
| [`extreme_code`](#extreme_code) | the lanewise operation select `i` of the trip is: the minimum or maximum of the two values it chooses between, where its condition is the ordering of the two, or of one and what the other holds to a bound (`bounded`), and the function's code computes the operation packed at `c` lanes |
| [`only_extremes`](#only_extremes) | whether every reader of condition `v` is a select of the trip that is one operation of what `v` orders (`extreme_code`), so the vector loop forms no mask of it |

---

## Types

### Kept

```mach
pub rec Kept {
    code:   Opcode;
    turned: bool;
}
```

how the vector loop keeps the lesser or the greater of an accumulator's lanes and the trip's

| Field | Type | |
| :--- | :--- | :--- |
| `code` | `Opcode` | the lanewise operation that keeps it |
| `turned` | `bool` | the operation is the one of the other signedness, of lanes with their sign bits flipped (`mirl.transform.reduction.turned`) |

## Functions

### kept

```mach
pub fun kept(x: *Run, reduce: Opcode, lane: Type, c: u32) res[opt[Kept], mirl.pass.refusal.Error]
```

how an accumulator that reduces by `reduce`, a minimum or maximum of integers, keeps `c` lanes of `lane` by one
operation in the fewest instructions: its own, or the one of the other signedness where that, the flip of the trip's
lanes and the reduction of flipped lanes are computed packed

| Parameter | |
| :--- | :--- |
| `x` | the run over the loop's function |
| `reduce` | the accumulator's reduction |
| `lane` | the lane type |
| `c` | how many lanes |
| **returns** | how it keeps them, none where no one operation does, or why a condition could not be read |

### extreme_code

```mach
pub fun extreme_code(x: *Run, acc: *Accesses, c: u32, i: Instruction) res[opt[Opcode], mirl.pass.refusal.Error]
```

the lanewise operation select `i` of the trip is: the minimum or maximum of the two values it chooses between, where
its condition is the ordering of the two, or of one and what the other holds to a bound (`bounded`), and the
function's code computes the operation packed at `c` lanes

| Parameter | |
| :--- | :--- |
| `x` | the run over the loop's function |
| `acc` | the operations of a trip |
| `c` | how many lanes |
| `i` | the select |
| **returns** | the operation, none where it is not one, or why a condition could not be read |

### only_extremes

```mach
pub fun only_extremes(x: *Run, acc: *Accesses, c: u32, v: Value) res[bool, mirl.pass.refusal.Error]
```

whether every reader of condition `v` is a select of the trip that is one operation of what `v` orders
(`extreme_code`), so the vector loop forms no mask of it

| Parameter | |
| :--- | :--- |
| `x` | the run over the loop's function |
| `acc` | the operations of a trip |
| `c` | how many lanes |
| `v` | the condition |
| **returns** | whether every reader is, false where it has none, or why a condition could not be read |

