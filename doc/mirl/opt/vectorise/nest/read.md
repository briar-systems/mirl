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

Source: [`src/opt/vectorise/nest/read.mach`](../../../../../src/opt/vectorise/nest/read.mach)

Uses types from [`mirl.pass.refusal`](../../../pass/refusal.md), [`mirl.transform.reach`](../../../transform/reach.md).

| Functions | |
| :--- | :--- |
| [`push`](#push) | add an entry to a list |
| [`reached`](#reached) | the nest as the runs of its accesses are asked about |
| [`read`](#read) | read loop `n` as a nest whose outer trips may run in lanes |

---

## Functions

### push

```mach
pub fun push[T](into: *std.collections.vector.Vector[T], t: T) err[mirl.pass.refusal.Error]
```

add an entry to a list

### reached

```mach
pub fun reached(x: *Run, nest: *Nest) mirl.transform.reach.Nest
```

the nest as the runs of its accesses are asked about

### read

```mach
pub fun read(x: *Run, ind: *Inductions, n: u32) res[Reading, mirl.pass.refusal.Error]
```

read loop `n` as a nest whose outer trips may run in lanes

| Parameter | |
| :--- | :--- |
| `x` | the run |
| `ind` | the function's inductions |
| `n` | the loop |
| **returns** | the nest, or that the loop is none, or why its trips may not run side by side |

