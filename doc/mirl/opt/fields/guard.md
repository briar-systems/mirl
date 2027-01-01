[mirl](../../README.md) / [opt](../README.md) / [fields](README.md) / **guard**

# mirl.opt.fields.guard

the guard of a versioned loop: whether the test is worth its cost (`plan`), and the values it forms ahead of the loop,
the bytes each access of a root covers over every trip (doc/analysis/fields.md)

Source: [`src/opt/fields/guard.mach`](../../../../src/opt/fields/guard.mach)

Uses types from [`mirl.pass.refusal`](../../pass/refusal.md), [`mirl.transform.overlap`](../../transform/overlap.md).

| Type | | |
| :--- | :--- | :--- |
| [`Plan`](#plan) | `rec` | the records the guard tests, each with the accesses it covers |

| Functions | |
| :--- | :--- |
| [`entering`](#entering) | what a value holds where the guard stands: itself where the loop does not define it, else a copy of the loads and operations that form it (`formable`), each made once |
| [`run_of`](#run_of) | the run of a moving access over every trip the guard enters the loop for, from the start up to the bound less one |
| [`guarded`](#guarded) | the run of each record, which the loop does not define |
| [`plan`](#plan-1) | judge the test worth it, and group the shape's accesses by root into the records the guard tests: it frees an access of each trip (`gain.freed`), two comparisons per pair and one setup per run are charged against those it frees, and a loop of known trips must run at least the fewest worth that |
| [`runs_of`](#runs_of) | the runs of a vector as a slice |

---

## Types

### Plan

```mach
pub rec Plan {
    fixed:   std.collections.vector.Vector[Record];
    fields:  std.collections.vector.Vector[Record];
    held:    std.collections.vector.Vector[Record];
    minimum: u64;
}
```

the records the guard tests, each with the accesses it covers

| Field | Type | |
| :--- | :--- | :--- |
| `fixed` | `std.collections.vector.Vector[Record]` | the fixed accesses by root |
| `fields` | `std.collections.vector.Vector[Record]` | the fields by root |
| `held` | `std.collections.vector.Vector[Record]` | the held loads by root |
| `minimum` | `u64` | the fewest trips worth the test |

## Functions

### entering

```mach
pub fun entering(x: *Run, st: *Site, s: *Shape, r: *Remap, v: Value) res[Value, mirl.pass.refusal.Error]
```

what a value holds where the guard stands: itself where the loop does not define it, else a copy of the loads and
operations that form it (`formable`), each made once

| Parameter | |
| :--- | :--- |
| `x` | the pass's run over the function |
| `st` | where the guard's instructions go |
| `s` | the loop's shape |
| `r` | what the guard made of each value the loop defines so far, which this adds to |
| `v` | the value |
| **returns** | the guard's value, or the allocator's refusal |

### run_of

```mach
pub fun run_of(x: *Run, st: *Site, s: *Shape, r: *Remap, w: *Moving, bound: Value) res[mirl.transform.overlap.Run, mirl.pass.refusal.Error]
```

the run of a moving access over every trip the guard enters the loop for, from the start up to the bound less one

| Parameter | |
| :--- | :--- |
| `x` | the pass's run over the function |
| `st` | where the guard's instructions go |
| `s` | the loop's shape |
| `r` | what the guard made of each value the loop defines (`entering`) |
| `w` | the access |
| `bound` | the bound as the guard read it |
| **returns** | the bytes the access covers over those trips, or the allocator's refusal |

### guarded

```mach
pub fun guarded(x: *Run, st: *Site, word: Type, records: *std.collections.vector.Vector[Record], runs: *std.collections.vector.Vector[mirl.transform.overlap.Run]) err[mirl.pass.refusal.Error]
```

the run of each record, which the loop does not define

| Parameter | |
| :--- | :--- |
| `x` | the pass's run over the function |
| `st` | where the guard's instructions go |
| `word` | the integer type the guard compares addresses as |
| `records` | the records |
| `runs` | where each record's run goes |
| **returns** | ok, or the allocator's refusal |

### plan

```mach
pub fun plan(x: *Run, s: *Shape, p: *Plan) res[bool, mirl.pass.refusal.Error]
```

judge the test worth it, and group the shape's accesses by root into the records the guard tests: it frees an access
of each trip (`gain.freed`), two comparisons per pair and one setup per run are charged against those it frees, and a
loop of known trips must run at least the fewest worth that

| Parameter | |
| :--- | :--- |
| `x` | the pass's run over the function |
| `s` | the loop's shape |
| `p` | the plan, filled with the records and the fewest trips worth the test |
| **returns** | whether the test is worth it, or the allocator's refusal |

### runs_of

```mach
pub fun runs_of(v: *std.collections.vector.Vector[mirl.transform.overlap.Run]) Slice[mirl.transform.overlap.Run]
```

the runs of a vector as a slice

| Parameter | |
| :--- | :--- |
| `v` | the vector |
| **returns** | its items |

