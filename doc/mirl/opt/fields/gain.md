[mirl](../../README.md) / [opt](../README.md) / [fields](README.md) / **gain**

# mirl.opt.fields.gain

what the test of a loop takes out of each trip (`freed`): the accesses that stay in the loop without it and leave the
loop it guards, so the guard is priced by what it buys and no loop is versioned for a test that frees nothing
(doc/analysis/fields.md)

Source: [`src/opt/fields/gain.mach`](../../../../src/opt/fields/gain.mach)

Uses types from [`mirl.pass.refusal`](../../pass/refusal.md).

| Functions | |
| :--- | :--- |
| [`early`](#early) | the plain loads the first trip of a loop runs ahead of anything that writes or traps but plain reads that may only fault (`instance.past`), so each of them may run once ahead of the loop where the loop runs a trip |
| [`freed`](#freed) | the accesses the test takes out of each trip, leaving in the shape only the near accesses whose test frees one |

---

## Functions

### early

```mach
pub fun early(x: *Run, s: *Shape, out: *std.collections.vector.Vector[Instruction]) err[mirl.pass.refusal.Error]
```

the plain loads the first trip of a loop runs ahead of anything that writes or traps but plain reads that may only
fault (`instance.past`), so each of them may run once ahead of the loop where the loop runs a trip

| Parameter | |
| :--- | :--- |
| `x` | the pass's run over the function |
| `s` | the loop's shape |
| `out` | where the loads go, in the order the trip runs them |
| **returns** | ok, or the allocator's refusal |

### freed

```mach
pub fun freed(x: *Run, s: *Shape) res[usize, mirl.pass.refusal.Error]
```

the accesses the test takes out of each trip, leaving in the shape only the near accesses whose test frees one

a field leaves where it may run ahead of the loop, and a load a run is formed from leaves as the guard ran it. a load
of a fixed store's record leaves where a store the loop moves is all that holds it (`unheld`), and a fixed store
where the accesses the test covers are all that hold it (`leaves`). a load the loop moves stays whatever it is held
apart from, so it is tested only against a store that leaves. held loads alone are not worth a test on each entry of
an inner loop.

| Parameter | |
| :--- | :--- |
| `x` | the pass's run over the function |
| `s` | the loop's shape, whose near accesses this drops where their test frees nothing |
| **returns** | how many accesses of a trip the test frees, or the allocator's refusal |

