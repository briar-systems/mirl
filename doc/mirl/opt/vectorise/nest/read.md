[mirl](../../../README.md) / [opt](../../README.md) / [vectorise](../README.md) / [nest](README.md) / **read**

# mirl.opt.vectorise.nest.read

reading a loop as a nest whose outer trips may run in lanes

every part may read the outer counter, values the nest does not define, and outer parameters that step by a constant,
and only computes and loads, but for the stores of the suffix. a level loads for a lane before the suffixes of the
lanes ahead of it have stored, and stores for all its lanes at once, so each store lies apart from every access an
outer trip makes ahead of it, by where the two lie or by a test ahead of the nest

where the program stops in a trip, no later one runs, and what the trips before it stored is in memory (doc/ir.md 6.1).
the lanes keep that only where the program stops in the first trip or in none, and before the lanes have done more than
that trip has. so an operation that may stop it reads the same on every trip, and no store and no load of an element
for each lane comes ahead of it, as the one would be lost and the other may fault on an element no trip reaches
(`halting`). the fault of an access itself may come before or after any other access, so it holds none back. nothing
else may be seen of the lanes' order, as a call, a volatile or atomic access and a kept write are refused (`harmless`)

a nest those rules hold back may still be read as one whose lanes take turns at what runs after the inner loop
(`mirl.opt.vectorise.nest.ahead`, which states the rule for it)

Source: [`src/opt/vectorise/nest/read.mach`](../../../../../src/opt/vectorise/nest/read.mach)

Uses types from [`mirl.pass.refusal`](../../../pass/refusal.md).

| Functions | |
| :--- | :--- |
| [`bounded_ahead`](#bounded_ahead) | whether the start and the bound of the inner loop are known ahead of the nest, so one of each holds for every outer trip |
| [`read`](#read) | read loop `n` as a nest whose outer trips may run in lanes |

---

## Functions

### bounded_ahead

```mach
pub fun bounded_ahead(x: *Run, nest: *Nest) bool
```

whether the start and the bound of the inner loop are known ahead of the nest, so one of each holds for every outer trip

### read

```mach
pub fun read(x: *Run, ind: *Inductions, n: u32, turns: bool) res[Reading, mirl.pass.refusal.Error]
```

read loop `n` as a nest whose outer trips may run in lanes

| Parameter | |
| :--- | :--- |
| `x` | the run |
| `ind` | the function's inductions |
| `n` | the loop |
| `turns` | whether the lanes take turns at what runs after the inner loop (`mirl.opt.vectorise.nest.ahead`), and run it together as vectors otherwise |
| **returns** | the nest, or that the loop is none, or why its trips may not run side by side |

