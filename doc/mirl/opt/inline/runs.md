[mirl](../../README.md) / [opt](../README.md) / [inline](README.md) / **runs**

# mirl.opt.inline.runs

how often each call of a unit is expected to run, estimated before any of them is expanded

the graph gives a first count. a call runs as often as its block does (`mirl.ir.cfg.frequency`) for each time its
function is entered. a function is entered once for what the unit does not see, as calls of other units and through
pointers, and as often again as the calls naming it run. so the count is carried down the unit's call graph
(`mirl.pass.analysis.calls`), callers first. a recursion, a group of functions that reach one another, is entered as
one: each member as often as calls from outside the group enter any of it. the calls inside it carry nothing, so the
walk ends on every graph, and as every count is a sum that stops at one most (`frequency.sum`), none overflows or
depends on the order functions are met.

that count is right in which calls run more and wrong in by how much: each loop, branch and call it passes is a guess,
and the guesses multiply. counted over the mach compiler, LangArena, a document renderer and an interpreter, how often
calls really ran rose as the 0.35th, 0.37th, 0.64th and 0.10th power of it, 0.37 taken together, and no lower for
calls deeper in loops or further down the call graph, so it is no one step that overstates. the runs a call is
expected to have are therefore the cube root of its count (`expected`), and at most MOST, past which more guesses say
nothing more of it.

cost: one scan of each function that makes a call, its blocks weighed once.

Source: [`src/opt/inline/runs.mach`](../../../../src/opt/inline/runs.mach)

Uses types from [`mirl.pass.refusal`](../../pass/refusal.md).

| Type | | |
| :--- | :--- | :--- |
| [`Runs`](#runs) | `rec` | how often the calls of a unit are expected to run |

| Functions | |
| :--- | :--- |
| [`init`](#init) | no runs yet |
| [`dnit`](#dnit) | give back the storage of the runs |
| [`at`](#at) | the runs a call standing in block `k` of `f` is expected to have, `f` as it stood when they were estimated |
| [`of`](#of) | estimate how often each call of the unit runs |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `ONE` | `u64` | `1 << 10` | one run, which every expected number of them is relative to |

## Types

### Runs

```mach
pub rec Runs {
    first:    std.collections.vector.Vector[usize];
    often:    std.collections.vector.Vector[u64];
    entered:  std.collections.vector.Vector[u64];
    expected: std.collections.vector.Vector[u64];
    recurs:   std.collections.vector.Vector[bool];
}
```

how often the calls of a unit are expected to run

| Field | Type | |
| :--- | :--- | :--- |
| `first` | `std.collections.vector.Vector[usize]` | where the blocks of each function start in `often`, NONE for a function that makes no call |
| `often` | `std.collections.vector.Vector[u64]` | how often each block of those functions runs, by the count, for each `frequency.ONCE` the unit is entered |
| `entered` | `std.collections.vector.Vector[u64]` | how often the calls of each function in the unit run together, by the count, those from its own group aside |
| `expected` | `std.collections.vector.Vector[u64]` | the runs those calls are expected to have together, each call's taken by itself |
| `recurs` | `std.collections.vector.Vector[bool]` | whether each function that makes a call is in a recursion, a call it makes reaching it again |

## Functions

### init

```mach
pub fun init(a: *std.allocator.Allocator) Runs
```

no runs yet

### dnit

```mach
pub fun dnit(r: *Runs)
```

give back the storage of the runs

### at

```mach
pub fun at(r: *Runs, f: Function, k: Block) u64
```

the runs a call standing in block `k` of `f` is expected to have, `f` as it stood when they were estimated

### of

```mach
pub fun of(c: *Context, edges: *Calls, groups: *Groups, out: *Runs) err[mirl.pass.refusal.Error]
```

estimate how often each call of the unit runs

| Parameter | |
| :--- | :--- |
| `c` | the pass context |
| `edges` | the unit's calls |
| `groups` | their strongly connected groups, in closing order |
| `out` | the runs, empty |

