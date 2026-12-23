[mirl](../README.md) / [structure](README.md) / **region**

# mirl.structure.region

the structure of a function: a tree of regions over its blocks

a region is a block, a sequence of regions run one after another, a
selection or a loop. a selection is its header block, whose terminator picks
one arm per target in edge order, so a branch of any number of targets has
its arms, and then its merge. a loop is its header, a body that starts at
the header, a continue sequence that starts at its latch, and then its
merge. an arm or a body ends by reaching its construct's merge, by a break
to the innermost loop's merge, by a continue to its latch, or by leaving the
function, and never by reaching a block of any other construct. every block
is the merge of at most one construct, and no merge is a latch.

the tree is first child, next sibling: region 0 is the function's sequence.
blocks the entry does not reach are in no region.

Source: [`src/structure/region.mach`](../../../src/structure/region.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Kind`](#kind) | `tag` | what a region is |
| [`Region`](#region) | `rec` | one region |
| [`Structure`](#structure) | `rec` | the regions of one function |

| Functions | |
| :--- | :--- |
| [`init`](#init) | an empty structure |
| [`dnit`](#dnit) | give back a structure's storage |
| [`add`](#add) | add a region of a kind with no children, giving its index |
| [`append`](#append) | put a region after the last child of a parent, given that last child |
| [`count`](#count) | the number of regions |
| [`region`](#region-1) | a region |
| [`root`](#root) | the function's sequence |

---

## Types

### Kind

```mach
pub tag Kind: u8 {
    block;
    sequence;
    selection;
    loop;
}
```

what a region is

| Case | Payload | |
| :--- | :--- | :--- |
| `block` |  | one block that is no construct's header |
| `sequence` |  | its children, run in order |
| `selection` |  | its header, then one arm per target of the header's terminator, in edge order, each a sequence that is empty when the edge goes straight to the merge, a break or a continue |
| `loop` |  | its header, then its body, a sequence that starts with the header, and its continue sequence, which starts at its latch and is absent when the header is its own latch |

### Region

```mach
pub rec Region {
    kind:  Kind;
    block: u32;
    merge: u32;
    latch: u32;
    child: u32;
    next:  u32;
}
```

one region

| Field | Type | |
| :--- | :--- | :--- |
| `kind` | `Kind` | what it is |
| `block` | `u32` | a block's block, a selection's or a loop's header, NONE for a sequence |
| `merge` | `u32` | where a selection or a loop goes on, NONE when control never does |
| `latch` | `u32` | a loop's continue target, the one block that branches back to its header, NONE for any other region |
| `child` | `u32` | its first child, NONE when it has none |
| `next` | `u32` | the region after it among its parent's children, NONE for the last |

### Structure

```mach
pub rec Structure {
    regions: std.collections.vector.Vector[Region];
    stamp:   Stamp;
}
```

the regions of one function

| Field | Type | |
| :--- | :--- | :--- |
| `regions` | `std.collections.vector.Vector[Region]` | every region, the function's sequence first |
| `stamp` | `Stamp` | the revision it answers for, where the cache checks its reads |

## Functions

### init

```mach
pub fun init(a: *std.allocator.Allocator) Structure
```

an empty structure

### dnit

```mach
pub fun dnit(s: *Structure) err[std.allocator.Error]
```

give back a structure's storage

### add

```mach
pub fun add(s: *Structure, kind: Kind, block: u32) res[u32, std.allocator.Error]
```

add a region of a kind with no children, giving its index

### append

```mach
pub fun append(s: *Structure, parent: u32, last: u32, r: u32)
```

put a region after the last child of a parent, given that last child

### count

```mach
pub fun count(s: *Structure) u32
```

the number of regions

### region

```mach
pub fun region(s: *Structure, r: u32) Region
```

a region

### root

```mach
pub fun root() u32
```

the function's sequence

