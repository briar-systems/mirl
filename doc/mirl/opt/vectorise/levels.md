[mirl](../../README.md) / [opt](../README.md) / [vectorise](README.md) / **levels**

# mirl.opt.vectorise.levels

width and tail eligibility

Source: [`src/opt/vectorise/levels.mach`](../../../../src/opt/vectorise/levels.mach)

Uses types from [`mirl.pass.refusal`](../../pass/refusal.md).

| Functions | |
| :--- | :--- |
| [`rounding_mask`](#rounding_mask) | the word a mask of the stepping parameter's bits holds with the low bits of a lane count clear |
| [`narrowest`](#narrowest) | the narrowest lane type of the loop's elements, operations and accumulators, a condition aside, none where one is no type a lane is |
| [`narrower`](#narrower) | the next count of the chain of units below `c` for a lane type (`mirl.target.vector.narrower_for`), zero for none |
| [`accs_copy`](#accs_copy) | a copy of the accumulators, which `plan` gives the lanes of its count |
| [`level_ok`](#level_ok) | whether level `lv` is taken at its count: a loop that only converts, selects and reduces fills some unit's register there (`reduces_only`), and no two of its accesses lie a constant distance apart that a vector of the count would cross (`mirl.opt.vectorise.pairs.crossed`) |
| [`loads_faultless`](#loads_faultless) | whether every load of a loop with exits stays inside memory it cannot fault on for every trip of its span, as a vector reads lanes past one that takes an exit, which the scalar loop never reaches: each stream indexes the stepping parameter and a constant alone, the start and the bound are constants (`Counter.span`), and every element from the start's to the one before the bound's lies inside a global `mirl.pass.analysis.memory.spans` takes |

---

## Functions

### rounding_mask

```mach
pub fun rounding_mask(bits: u32, lanes: u32) u64
```

the word a mask of the stepping parameter's bits holds with the low bits of a lane count clear

### narrowest

```mach
pub fun narrowest(x: *Run, acc: *Accesses, accs: *std.collections.vector.Vector[Accumulator]) opt[Type]
```

the narrowest lane type of the loop's elements, operations and accumulators, a condition aside, none where one is
no type a lane is

### narrower

```mach
pub fun narrower(x: *Run, ty: Type, c: u32) res[u32, mirl.pass.refusal.Error]
```

the next count of the chain of units below `c` for a lane type (`mirl.target.vector.narrower_for`), zero for none

### accs_copy

```mach
pub fun accs_copy(x: *Run, from: *std.collections.vector.Vector[Accumulator]) res[std.collections.vector.Vector[Accumulator], mirl.pass.refusal.Error]
```

a copy of the accumulators, which `plan` gives the lanes of its count

### level_ok

```mach
pub fun level_ok(x: *Run, s: *Shape, acc: *Accesses, list: *std.collections.vector.Vector[Pair], narrow: Type, top: u32, lv: *Level) res[bool, mirl.pass.refusal.Error]
```

whether level `lv` is taken at its count: a loop that only converts, selects and reduces fills some unit's register
there (`reduces_only`), and no two of its accesses lie a constant distance apart that a vector of the count would
cross (`mirl.opt.vectorise.pairs.crossed`)

### loads_faultless

```mach
pub fun loads_faultless(x: *Run, acc: *Accesses) res[bool, mirl.pass.refusal.Error]
```

whether every load of a loop with exits stays inside memory it cannot fault on for every trip of its span, as a vector
reads lanes past one that takes an exit, which the scalar loop never reaches: each stream indexes the stepping
parameter and a constant alone, the start and the bound are constants (`Counter.span`), and every element from the
start's to the one before the bound's lies inside a global `mirl.pass.analysis.memory.spans` takes

