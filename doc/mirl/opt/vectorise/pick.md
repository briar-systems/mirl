[mirl](../../README.md) / [opt](../README.md) / [vectorise](README.md) / **pick**

# mirl.opt.vectorise.pick

steps that choose lanes by a mask

a mask is a vector of integer lanes, each all ones where its condition holds and zero where it does not, as a
comparison's step gives it. a target states its blends as patterns of the bitwise operations these steps make.

Source: [`src/opt/vectorise/pick.mach`](../../../../src/opt/vectorise/pick.mach)

Uses types from [`mirl.pass.refusal`](../../pass/refusal.md).

| Functions | |
| :--- | :--- |
| [`masked`](#masked) | the step of `value` where a mask's lane holds, zero where it does not, onto `p`: `and(value, keep)`, or `and(value, not(keep))` where the value is taken where the mask does not hold, each lane of `ty` |
| [`fitted`](#fitted) | the mask step `mask` gives at integer lanes as wide as those of `lane`, sign extended to wider lanes and truncated to narrower ones, either keeping all ones and zero |
| [`fitted_as`](#fitted_as) | the same for the mask any source is (`fitted`) |
| [`read_as`](#read_as) | the lanes of `s` read as integers of type `to`, as wide: a constant by its encoding, and any other source of another type by a reinterpretation, which every register target gives for nothing |
| [`constant`](#constant) | a constant of the plan, `bits` in every lane of integer type `lane` |
| [`picked`](#picked) | the steps of a choice by a mask as wide as its lanes, answering the last: `held ^ ((held ^ taken) & mask)`, which takes `taken` in each lane whose mask is all ones and keeps `held` in each whose mask is zero, or `masked` of the one where the other is zero |

---

## Functions

### masked

```mach
pub fun masked(x: *Run, c: u32, p: *Plan, keep: Source, value: Source, ty: Type, taken: bool, origin: Instruction) res[opt[u32], mirl.pass.refusal.Error]
```

the step of `value` where a mask's lane holds, zero where it does not, onto `p`: `and(value, keep)`, or
`and(value, not(keep))` where the value is taken where the mask does not hold, each lane of `ty`. none where the
function's code does not compute them packed

### fitted

```mach
pub fun fitted(x: *Run, p: *Plan, mask: u32, lane: Type, c: u32, origin: Instruction) res[opt[u32], mirl.pass.refusal.Error]
```

the mask step `mask` gives at integer lanes as wide as those of `lane`, sign extended to wider lanes and truncated to
narrower ones, either keeping all ones and zero. none where the function's code does not compute that packed

| Parameter | |
| :--- | :--- |
| `x` | the run |
| `p` | the plan the steps are added to |
| `mask` | the step giving the mask, by its position |
| `lane` | the lane type the mask is to choose |
| `c` | the lanes |
| `origin` | the instruction the steps read as |

### fitted_as

```mach
pub fun fitted_as(x: *Run, p: *Plan, mask: Source, lane: Type, c: u32, origin: Instruction) res[opt[Source], mirl.pass.refusal.Error]
```

the same for the mask any source is (`fitted`)

### read_as

```mach
pub fun read_as(x: *Run, p: *Plan, s: Source, to: Type, c: u32, origin: Instruction) res[Source, mirl.pass.refusal.Error]
```

the lanes of `s` read as integers of type `to`, as wide: a constant by its encoding, and any other source of another
type by a reinterpretation, which every register target gives for nothing

### constant

```mach
pub fun constant(p: *Plan, lane: Type, bits: u64) res[Source, mirl.pass.refusal.Error]
```

a constant of the plan, `bits` in every lane of integer type `lane`

### picked

```mach
pub fun picked(x: *Run, c: u32, p: *Plan, mask: Source, taken: Source, held: Source, ty: Type, origin: Instruction) res[opt[u32], mirl.pass.refusal.Error]
```

the steps of a choice by a mask as wide as its lanes, answering the last: `held ^ ((held ^ taken) & mask)`, which
takes `taken` in each lane whose mask is all ones and keeps `held` in each whose mask is zero, or `masked` of the one
where the other is zero. none where the function's code does not compute it packed

| Parameter | |
| :--- | :--- |
| `x` | the run |
| `c` | the lanes |
| `p` | the plan the steps are added to |
| `mask` | the mask |
| `taken` | the lanes where the mask holds |
| `held` | the lanes where it does not |
| `ty` | the integer lane type of all three |
| `origin` | the instruction the steps read as |

