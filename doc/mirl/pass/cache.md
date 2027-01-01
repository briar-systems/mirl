[mirl](../README.md) / [pass](README.md) / **cache**

# mirl.pass.cache

the analysis cache: each analysis of a function computed on request, kept, and brought up to date from the body's
journal before it is read again

an analysis is a row of a registry, keyed by its position. a row may need rows before it, and dropping an analysis,
or computing it again, drops every analysis that needs it, so nothing is served that was computed from something
gone. each analysis held records the revision of the body it answers for (`mirl.ir.journal`). a query of one the
body has moved past brings the rows it needs up to date first, then hands the row the changes made since, which it
applies in place or turns down, and one turned down, or one whose changes the journal no longer holds, is computed
again. so every read answers for the body as it stands, and no pass forgets or keeps anything by hand.
doc/analysis/journal.md states the contract each row keeps.

Source: [`src/pass/cache.mach`](../../../src/pass/cache.mach)

Uses types from [`mirl.ir.journal`](../ir/journal.md), [`mirl.pass.refusal`](refusal.md).

| Type | | |
| :--- | :--- | :--- |
| [`Analysis`](#analysis) | `def` | an analysis, as its row in the registry |
| [`Set`](#set) | `def` | a set of analyses, bit i holding registry row i |
| [`Compute`](#compute) | `def` | compute an analysis of a function, asking the cache for the ones it needs |
| [`Release`](#release) | `def` | give back an analysis a compute made |
| [`Update`](#update) | `def` | bring an analysis of a function up to date in place with the changes its body's journal holds since the revision it answers for, the rows it needs up to date already: true where it now answers as a new compute would, false where it cannot, so it is computed again, or why it failed, which gives it up |
| [`Same`](#same) | `def` | whether two analyses of a function give the same answers, the first brought up to date and the second new |
| [`Stamped`](#stamped) | `def` | the stamp an analysis carries, which its reads vouch for (`mirl.ir.stamp`) |
| [`Row`](#row) | `rec` | one analysis of the registry |
| [`Activity`](#activity) | `rec` | optional per-function counters for one analysis |
| [`Cache`](#cache) | `rec` | the analyses of a module's functions |

| Functions | |
| :--- | :--- |
| [`one`](#one) | a set of one analysis |
| [`with`](#with) | a set with an analysis added |
| [`holds`](#holds) | whether a set holds an analysis |
| [`check`](#check) | the first registry row that needs itself or a row after it, or the row count when the registry is too large for a set |
| [`closed`](#closed) | the rows of `s` and every row they need, through the rows those need, over a registry `check` accepts |
| [`init`](#init) | an empty cache over a registry that `check` accepts, for a reader that asks for the rows `reads` and the rows they need |
| [`checks`](#checks) | check every update against a new compute from now on, where the build of mirl is a debug one and `on` holds |
| [`reader`](#reader) | let the reader that runs next ask for the rows `reads` and the rows they need, and no other, and forget the weights the last one read, as the unit has moved on from them |
| [`weighed`](#weighed) | the work of the unit's calls (`mirl.pass.analysis.weight`), found once for a reader, so every function it visits is weighed by the unit as it stood at the first question, whatever the reader has made of the functions before it |
| [`dnit`](#dnit) | give back every analysis held, and the cache's storage |
| [`get`](#get) | an analysis of a function as the body stands, computed now unless the cache holds it, and brought up to date where the body changed since it was found |
| [`pin`](#pin) | pin rows of a function and the rows they need: the reader reads them as of the body as it stands now, through edits it makes after, until it unpins them, and the cache brings none of them up to date meanwhile |
| [`unpin`](#unpin) | unpin the rows `pin` pinned past those pinned before it |
| [`drop`](#drop) | drop every analysis of a function outside kept, and every one that needs a dropped one, for a change to what the analyses read beside the body, which its journal does not hold: the call graph's facts (`arguments`) |
| [`drop_all`](#drop_all) | drop every analysis of every function outside kept, and every one that needs a dropped one |
| [`discard`](#discard) | erase every analysis before a function id can be reused |
| [`settle`](#settle) | after a pass changed a function: drop each analysis of it the body moved past whose row computes it again after any change, so nothing is held that only a compute could bring up to date, and where the cache checks, bring every other one up to date, so an update no pass read is compared to a new compute too |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `ROWS` | `u32` | `64` | the most rows a registry may have |
| `NONE` | `Set` | `0` | no analysis |
| `ALL` | `Set` | `0xffffffffffffffff` | every analysis |

## Types

### Analysis

```mach
pub def Analysis: u32
```

an analysis, as its row in the registry

### Set

```mach
pub def Set: u64
```

a set of analyses, bit i holding registry row i

### Compute

```mach
pub def Compute: fun(*Cache, Function) res[ptr, mirl.pass.refusal.Error]
```

compute an analysis of a function, asking the cache for the ones it needs

### Release

```mach
pub def Release: fun(*std.allocator.Allocator, ptr) err[std.allocator.Error]
```

give back an analysis a compute made

### Update

```mach
pub def Update: fun(*Cache, Function, ptr, Slice[mirl.ir.journal.Entry]) res[bool, mirl.pass.refusal.Error]
```

bring an analysis of a function up to date in place with the changes its body's journal holds since the revision it
answers for, the rows it needs up to date already: true where it now answers as a new compute would, false where it
cannot, so it is computed again, or why it failed, which gives it up

### Same

```mach
pub def Same: fun(*Cache, Function, ptr, ptr) bool
```

whether two analyses of a function give the same answers, the first brought up to date and the second new

### Stamped

```mach
pub def Stamped: fun(ptr) *Stamp
```

the stamp an analysis carries, which its reads vouch for (`mirl.ir.stamp`)

### Row

```mach
pub rec Row {
    name:    str;
    needs:   Set;
    compute: Compute;
    release: Release;
    update:  Update;
    same:    Same;
    stamp:   Stamped;
}
```

one analysis of the registry

| Field | Type | |
| :--- | :--- | :--- |
| `name` | `str` | its name |
| `needs` | `Set` | the analyses before it that it is computed from |
| `compute` | `Compute` | how it is computed |
| `release` | `Release` | how it is given back |
| `update` | `Update` | how it is brought up to date, nil for a row computed again after any change |
| `same` | `Same` | how an update is checked against a new compute, nil for a row whose updates hold nothing to compare |
| `stamp` | `Stamped` | the stamp of an analysis of the row, nil for a row that holds no fact of the body past a query, or follows the body's edits itself at each, and reads only analyses that carry one |

### Activity

```mach
pub rec Activity {
    builds:  u32;
    updates: u32;
    hits:    u32;
    drops:   u32;
}
```

optional per-function counters for one analysis

| Field | Type | |
| :--- | :--- | :--- |
| `builds` | `u32` | computations |
| `updates` | `u32` | changes brought in place in place of a computation |
| `hits` | `u32` | answers reused with nothing changed |
| `drops` | `u32` | analyses given up before cache teardown |

### Cache

```mach
pub rec Cache {
    m:         *Module;
    t:         *Target;
    basis:     opt[*Basis];
    rows:      Slice[Row];
    slots:     std.collections.vector.Vector[Held];
    arguments: std.collections.vector.Vector[Footprint];
    weights:   Weights;
    tracking:  bool;
    activity:  std.collections.vector.Vector[Activity];
    allowed:   Set;
    checking:  bool;
    pinned:    Set;
    held:      Function;
}
```

the analyses of a module's functions

| Field | Type | |
| :--- | :--- | :--- |
| `m` | `*Module` | the module, whose allocator the analyses take |
| `t` | `*Target` | the target the module is built for, which analyses of sizes read |
| `basis` | `opt[*Basis]` | the build's selection, none when no family opened a build, which analyses of sizes read for the layout of vectors |
| `rows` | `Slice[Row]` | the registry |
| `slots` | `std.collections.vector.Vector[Held]` | each function's analyses, a row's apart, grown by whole rows so a function past the first slot holds none |
| `arguments` | `std.collections.vector.Vector[Footprint]` | parameter effects from the latest call graph analysis |
| `weights` | `Weights` | the work of the unit's calls as the unit stood when the reader running now first asked, empty before it asks |
| `tracking` | `bool` | whether to collect analysis counters |
| `activity` | `std.collections.vector.Vector[Activity]` | counters in the same order as slots while tracking |
| `allowed` | `Set` | the rows the reader running now may ask for, closed over what each needs |
| `checking` | `bool` | whether every update is compared to a new compute before it is read, trapping on a difference |
| `pinned` | `Set` | the rows of function `held` the reader running now reads as of the revision it pinned them at (`pin`) |
| `held` | `Function` | the function whose rows are pinned |

## Functions

### one

```mach
pub fun one(a: Analysis) Set
```

a set of one analysis

### with

```mach
pub fun with(s: Set, a: Analysis) Set
```

a set with an analysis added

### holds

```mach
pub fun holds(s: Set, a: Analysis) bool
```

whether a set holds an analysis

### check

```mach
pub fun check(rows: Slice[Row]) opt[u32]
```

the first registry row that needs itself or a row after it, or the row
count when the registry is too large for a set

### closed

```mach
pub fun closed(rows: Slice[Row], s: Set) Set
```

the rows of `s` and every row they need, through the rows those need, over a registry `check` accepts

### init

```mach
pub fun init(m: *Module, t: *Target, basis: opt[*Basis], rows: Slice[Row], reads: Set) Cache
```

an empty cache over a registry that `check` accepts, for a reader that asks for the rows `reads` and the rows
they need. the driver names the rows of each pass as it runs it

### checks

```mach
pub fun checks(c: *Cache, on: bool)
```

check every update against a new compute from now on, where the build of mirl is a debug one and `on` holds

### reader

```mach
pub fun reader(c: *Cache, reads: Set)
```

let the reader that runs next ask for the rows `reads` and the rows they need, and no other, and forget the weights
the last one read, as the unit has moved on from them

### weighed

```mach
pub fun weighed(c: *Cache) res[*Weights, mirl.pass.refusal.Error]
```

the work of the unit's calls (`mirl.pass.analysis.weight`), found once for a reader, so every function it visits is
weighed by the unit as it stood at the first question, whatever the reader has made of the functions before it

| Parameter | |
| :--- | :--- |
| `c` | the cache |
| **returns** | the weights, valid until the next reader runs, or why they were refused |

### dnit

```mach
pub fun dnit(c: *Cache) err[std.allocator.Error]
```

give back every analysis held, and the cache's storage

### get

```mach
pub fun get(c: *Cache, f: Function, a: Analysis) res[ptr, mirl.pass.refusal.Error]
```

an analysis of a function as the body stands, computed now unless the cache holds it, and brought up to date
where the body changed since it was found

| Parameter | |
| :--- | :--- |
| `c` | the cache |
| `f` | the function |
| `a` | the analysis, a row of the registry |
| **returns** | the analysis, valid until the body or the cache next changes, or why it was refused: a row the reader did not name is a defect of its record |

### pin

```mach
pub fun pin(c: *Cache, f: Function, rows: Set) res[Set, mirl.pass.refusal.Error]
```

pin rows of a function and the rows they need: the reader reads them as of the body as it stands now, through edits
it makes after, until it unpins them, and the cache brings none of them up to date meanwhile. a reader pins what it
reads across its own edits where it knows those edits leave the facts it asks standing, and says why where it pins

| Parameter | |
| :--- | :--- |
| `c` | the cache |
| `f` | the function |
| `rows` | the rows, each one the reader names |
| **returns** | the rows pinned before, which `unpin` restores, or why one could not be read |

### unpin

```mach
pub fun unpin(c: *Cache, was: Set)
```

unpin the rows `pin` pinned past those pinned before it. a reader that reads one of them after an edit since reads
it again from the cache

| Parameter | |
| :--- | :--- |
| `c` | the cache |
| `was` | what `pin` gave |

### drop

```mach
pub fun drop(c: *Cache, f: Function, kept: Set) err[std.allocator.Error]
```

drop every analysis of a function outside kept, and every one that needs a dropped one, for a change to what the
analyses read beside the body, which its journal does not hold: the call graph's facts (`arguments`)

| Parameter | |
| :--- | :--- |
| `c` | the cache |
| `f` | the function |
| `kept` | the analyses that stay valid |
| **returns** | ok, or the first release the allocator refused |

### drop_all

```mach
pub fun drop_all(c: *Cache, kept: Set) err[std.allocator.Error]
```

drop every analysis of every function outside kept, and every one that
needs a dropped one

### discard

```mach
pub fun discard(c: *Cache, f: Function) err[std.allocator.Error]
```

erase every analysis before a function id can be reused

### settle

```mach
pub fun settle(c: *Cache, f: Function) err[mirl.pass.refusal.Error]
```

after a pass changed a function: drop each analysis of it the body moved past whose row computes it again after
any change, so nothing is held that only a compute could bring up to date, and where the cache checks, bring every
other one up to date, so an update no pass read is compared to a new compute too. one its row gives up is dropped,
never computed here

| Parameter | |
| :--- | :--- |
| `c` | the cache |
| `f` | the function |
| **returns** | ok, or why bringing one up to date failed |

