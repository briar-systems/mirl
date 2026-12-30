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
| [`level_ok`](#level_ok) | whether a level of `count` lanes is taken at its count: no two of the loop's accesses lie a constant distance apart that a vector of the count would cross (`mirl.opt.vectorise.pairs.crossed`) |
| [`fixed_loads`](#fixed_loads) | mark loads no store can reach on any trip, before either a bulk copy or the lanes compare streams |
| [`loads_faultless`](#loads_faultless) | whether every load stays in readable bytes even in lanes past an early exit |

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
pub fun level_ok(x: *Run, s: *Shape, list: *std.collections.vector.Vector[Pair], count: u32) bool
```

whether a level of `count` lanes is taken at its count: no two of the loop's accesses lie a constant distance apart
that a vector of the count would cross (`mirl.opt.vectorise.pairs.crossed`)

### fixed_loads

```mach
pub fun fixed_loads(x: *Run, s: *Shape, acc: *Accesses) err[mirl.pass.refusal.Error]
```

mark loads no store can reach on any trip, before either a bulk copy or the lanes compare streams. use the
actual span of a counted loop, never the speculative cover of `load_extent`

| Parameter | |
| :--- | :--- |
| `x` | pass state |
| `s` | loop shape |
| `acc` | ordered accesses |
| **returns** | why a memory query was refused, if any |

### loads_faultless

```mach
pub fun loads_faultless(x: *Run, s: *Shape, acc: *Accesses) res[bool, mirl.pass.refusal.Error]
```

whether every load stays in readable bytes even in lanes past an early exit. check each unit stride stream's
base, address chain and entire byte interval against its global or parameter promise (`mirl.pass.analysis.memory.spans`)

| Parameter | |
| :--- | :--- |
| `x` | pass state |
| `s` | loop shape |
| `acc` | ordered accesses |
| **returns** | whether the loads cannot fault, or why the query was refused |

