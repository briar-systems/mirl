[mirl](../../README.md) / [pass](../README.md) / [analysis](README.md) / **edits**

# mirl.pass.analysis.edits

which facts an analysis kept of a body still hold, by the blocks each was found from

an analysis that answers queries by reading a few blocks of a body keeps with each answer the blocks it read
(`Reads`) and the epoch it was found in. before each query it follows the body's journal (`follow`), which begins a
new epoch where the body changed, and an answer still holds where no block it read changed in a later epoch
(`stands`). an answer read what an instruction is, where it stands and what its edges pass from the instruction's
block, so the journal names that block for every edit of those. what a value is and the shape of the graph are read
from everywhere, so a change of either forgets every answer (`forget`). doc/analysis/journal.md states the contract
this leans on.

Source: [`src/pass/analysis/edits.mach`](../../../../src/pass/analysis/edits.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Reads`](#reads) | `def` | the blocks an answer read, bit i standing for every block whose id is i modulo 64 |
| [`Edits`](#edits) | `rec` | the edits of a body as an analysis that keeps answers follows them |

| Functions | |
| :--- | :--- |
| [`make`](#make) | the edits of a body from the revision it stands at on |
| [`dnit`](#dnit) | give back the room it took |
| [`reading`](#reading) | reads with block `k` added |
| [`stands`](#stands) | whether an answer found in epoch `found` from the blocks `reads` holds of the body as followed |
| [`forget`](#forget) | forget every answer found so far |
| [`follow`](#follow) | follow the body's journal up to where the body stands |
| [`rewired`](#rewired) | whether a run of changes leaves the body's edges other than they were: an edge taken away and put back, as a branch written again to the same blocks makes, changes nothing |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NOTHING` | `Reads` | `0` | the reads of an answer that read no block |

## Types

### Reads

```mach
pub def Reads: u64
```

the blocks an answer read, bit i standing for every block whose id is i modulo 64. two blocks that share a bit are
taken for one, which forgets an answer that holds and never keeps one that does not

### Edits

```mach
pub rec Edits {
    synced:  u64;
    epoch:   u64;
    forgot:  u64;
    changed: [SETS]u64;
    arcs:    std.collections.map.Map[u64, u32];
}
```

the edits of a body as an analysis that keeps answers follows them

| Field | Type | |
| :--- | :--- | :--- |
| `synced` | `u64` | the revision of the body followed up to |
| `epoch` | `u64` | counts the runs of edits followed, so an answer is found in the epoch after the edits it saw |
| `forgot` | `u64` | the epoch that last forgot every answer |
| `changed` | `[SETS]u64` | the epoch each set of blocks last changed in |
| `arcs` | `std.collections.map.Map[u64, u32]` | room to count the edges a run of edits took away (`rewired`) |

## Functions

### make

```mach
pub fun make(a: *std.allocator.Allocator, b: *Body) Edits
```

the edits of a body from the revision it stands at on

| Parameter | |
| :--- | :--- |
| `a` | the allocator its room comes from, given back by `dnit` |
| `b` | the body |

### dnit

```mach
pub fun dnit(e: *Edits) err[std.allocator.Error]
```

give back the room it took

### reading

```mach
pub fun reading(r: Reads, k: Block) Reads
```

reads with block `k` added

### stands

```mach
pub fun stands(e: *Edits, reads: Reads, found: u64) bool
```

whether an answer found in epoch `found` from the blocks `reads` holds of the body as followed

### forget

```mach
pub fun forget(e: *Edits)
```

forget every answer found so far

### follow

```mach
pub fun follow(e: *Edits, b: *Body)
```

follow the body's journal up to where the body stands

### rewired

```mach
pub fun rewired(e: *Edits, changes: Slice[Entry]) bool
```

whether a run of changes leaves the body's edges other than they were: an edge taken away and put back, as a branch
written again to the same blocks makes, changes nothing. taken to change them where there is no room to count

| Parameter | |
| :--- | :--- |
| `e` | the edits, whose room it counts in |
| `changes` | the run |

