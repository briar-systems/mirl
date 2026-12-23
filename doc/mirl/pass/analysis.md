[mirl](../README.md) / [pass](README.md) / **analysis**

# mirl.pass.analysis

the analysis registry: the analyses a pass may ask of a function

each analysis is a row, and its id is its position. an analysis reads only
the ones it needs through the cache, so a new analysis is a new row that
names what it needs, and the cache drops it whenever one of those drops.
each row states how it is brought up to date from the changes its body's
journal holds, the dirty part it derives from them, and how an update is
checked against a new compute (doc/analysis/journal.md).

Source: [`src/pass/analysis.mach`](../../../src/pass/analysis.mach)

Uses types from [`mirl.pass.refusal`](refusal.md).

| Functions | |
| :--- | :--- |
| [`rows`](#rows) | the registry |
| [`apart`](#apart) | the blocks of a function that must stay out of a loop they follow, as the shape of its graph asks: the ones holding an instruction the invocations run together, as a barrier, which some would reach before the others leave the loop |
| [`graph_of`](#graph_of) | the graph of a function, valid until the cache drops it |
| [`dominance_of`](#dominance_of) | the dominance of a function, valid until the cache drops it |
| [`ordered_of`](#ordered_of) | the dominance of a function with the order of its graph's walk and its tree arranged in it (`dominance.arrange`), valid until the body or the cache next changes |
| [`frontier_of`](#frontier_of) | the dominance of a function ordered as `ordered_of` gives it and with its frontiers listed, valid until the body or the cache next changes |
| [`loops_of`](#loops_of) | the loops of a function, valid until the cache drops it |
| [`ranges_of`](#ranges_of) | the value ranges of a function, valid until the cache drops them |
| [`addresses_of`](#addresses_of) | the addresses of a function's slots, valid until the cache drops them |
| [`slots_of`](#slots_of) | the slots of a function, valid until the cache drops them |
| [`fresh_of`](#fresh_of) | the fresh objects of a function, valid until the cache drops them |
| [`memory_of`](#memory_of) | the memory analysis of a function, valid until the cache drops it |
| [`structure_of`](#structure_of) | the structure of a function, valid until the cache drops it, or why its graph is not structured |
| [`inductions_of`](#inductions_of) | the inductions of a function, valid until the cache drops them |
| [`liveness_of`](#liveness_of) | the liveness of a function's values, valid until the cache drops it |
| [`trees`](#trees) | the region trees a cache's structure analysis holds, computing any it has dropped, for the verifier past legalisation |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `GRAPH` | `Analysis` | `0` | the graph view of the function's blocks, read from its edges alone |
| `DOMINANCE` | `Analysis` | `1` | the dominator tree and frontiers over the graph |
| `LOOPS` | `Analysis` | `2` | the natural loops over the graph and its dominator tree |
| `RANGES` | `Analysis` | `3` | the unsigned ranges of the function's integer values |
| `ADDRESSES` | `Analysis` | `4` | per stack slot: whether its address escapes, whether a secret offset moves it and whether a kept or volatile access touches it, read from the operands and edge arguments of the placed instructions alone (`mirl.pass.analysis.slots`), so it stands across any edit to blocks that reach no slot before or after |
| `SLOTS` | `Analysis` | `5` | per stack slot: the parts its accesses cut it into and whether a path reads it before a store writes it, read from the body, where each access stands, the graph and the addresses, so it stands across any edit to blocks that reach no slot, and across a change of edges where the function has no slot |
| `FRESH` | `Analysis` | `6` | per value: the fresh object it is the pointer to and the fresh objects it never points into (`mirl.pass.analysis.fresh`) |
| `MEMORY` | `Analysis` | `7` | the memory dependence and alias of the function's accesses |
| `STRUCTURE` | `Analysis` | `8` | the tree of regions a structured target's emitter reads, refused while the graph is not structured, standing while no edge or block changes |
| `LIVENESS` | `Analysis` | `9` | the values live into and out of each block, read from the body and the graph with no register file, computed again after any change |
| `INDUCTIONS` | `Analysis` | `10` | per loop: the header parameters that step by a constant and whether a compare against a bound counts the loop, read from the body and the loops, computed again after any change |
| `OF_GRAPH` | `Set` | `0x1` | each row alone as a set, for the `needs` of a pass record |
| `OF_DOMINANCE` | `Set` | `0x2` |  |
| `OF_LOOPS` | `Set` | `0x4` |  |
| `OF_RANGES` | `Set` | `0x8` |  |
| `OF_ADDRESSES` | `Set` | `0x10` |  |
| `OF_SLOTS` | `Set` | `0x20` |  |
| `OF_FRESH` | `Set` | `0x40` |  |
| `OF_MEMORY` | `Set` | `0x80` |  |
| `OF_STRUCTURE` | `Set` | `0x100` |  |
| `OF_LIVENESS` | `Set` | `0x200` |  |
| `OF_INDUCTIONS` | `Set` | `0x400` |  |
| `VERIFIER` | `Set` | `OF_STRUCTURE` | what the verifier reads past legalisation, a reader with its own rows: the region trees |

## Functions

### rows

```mach
pub fun rows() Slice[Row]
```

the registry

### apart

```mach
pub fun apart(c: *Cache, f: Function, out: *std.collections.vector.Vector[bool]) err[mirl.pass.refusal.Error]
```

the blocks of a function that must stay out of a loop they follow, as the shape of its graph asks: the ones holding
an instruction the invocations run together, as a barrier, which some would reach before the others leave the loop

| Parameter | |
| :--- | :--- |
| `c` | the cache |
| `f` | the function |
| `out` | an empty list, filled with a mark per block, or left empty for a target that holds no such instruction |
| **returns** | the refusal |

### graph_of

```mach
pub fun graph_of(c: *Cache, f: Function) res[*Graph, mirl.pass.refusal.Error]
```

the graph of a function, valid until the cache drops it

### dominance_of

```mach
pub fun dominance_of(c: *Cache, f: Function) res[*Dominance, mirl.pass.refusal.Error]
```

the dominance of a function, valid until the cache drops it

### ordered_of

```mach
pub fun ordered_of(c: *Cache, f: Function) res[*Dominance, mirl.pass.refusal.Error]
```

the dominance of a function with the order of its graph's walk and its tree arranged in it (`dominance.arrange`),
valid until the body or the cache next changes

### frontier_of

```mach
pub fun frontier_of(c: *Cache, f: Function) res[*Dominance, mirl.pass.refusal.Error]
```

the dominance of a function ordered as `ordered_of` gives it and with its frontiers listed, valid until the body or
the cache next changes

### loops_of

```mach
pub fun loops_of(c: *Cache, f: Function) res[*Loops, mirl.pass.refusal.Error]
```

the loops of a function, valid until the cache drops it

### ranges_of

```mach
pub fun ranges_of(c: *Cache, f: Function) res[*Ranges, mirl.pass.refusal.Error]
```

the value ranges of a function, valid until the cache drops them

### addresses_of

```mach
pub fun addresses_of(c: *Cache, f: Function) res[*Addresses, mirl.pass.refusal.Error]
```

the addresses of a function's slots, valid until the cache drops them

### slots_of

```mach
pub fun slots_of(c: *Cache, f: Function) res[*Slots, mirl.pass.refusal.Error]
```

the slots of a function, valid until the cache drops them

### fresh_of

```mach
pub fun fresh_of(c: *Cache, f: Function) res[*Fresh, mirl.pass.refusal.Error]
```

the fresh objects of a function, valid until the cache drops them

### memory_of

```mach
pub fun memory_of(c: *Cache, f: Function) res[*Memory, mirl.pass.refusal.Error]
```

the memory analysis of a function, valid until the cache drops it

### structure_of

```mach
pub fun structure_of(c: *Cache, f: Function) res[*Structure, mirl.pass.refusal.Error]
```

the structure of a function, valid until the cache drops it, or why its
graph is not structured

### inductions_of

```mach
pub fun inductions_of(c: *Cache, f: Function) res[*Inductions, mirl.pass.refusal.Error]
```

the inductions of a function, valid until the cache drops them

### liveness_of

```mach
pub fun liveness_of(c: *Cache, f: Function) res[*Liveness, mirl.pass.refusal.Error]
```

the liveness of a function's values, valid until the cache drops it

### trees

```mach
pub fun trees(c: *Cache) Trees
```

the region trees a cache's structure analysis holds, computing any it has
dropped, for the verifier past legalisation

