[mirl](../README.md) / [structure](README.md) / **subtrees**

# mirl.structure.subtrees

the dominator tree laid out in preorder, where a subtree is one run of blocks,
so a structurizing search gives a whole subtree to a region and reads where
its edges lead without visiting its blocks

a region takes the subtree of its head less the subtrees it prunes, which
belong to a region around it. two trees of ranges stand over the preorder.
one holds the region last given each range, so a block's holder is the last
given of those over it. the other holds the targets of the edges of each
range's blocks, those reaching furthest out first. a target that a subtree
does not hold has its immediate dominator above the subtree's root, so the
shallower that dominator is the more subtrees the edge leaves, and the few
shallowest of a range answer for every subtree around it.

Source: [`src/structure/subtrees.mach`](../../../src/structure/subtrees.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Exits`](#exits) | `rec` | where the edges leaving a subtree's blocks go |
| [`Subtrees`](#subtrees) | `rec` | one function's dominator tree laid out |

| Functions | |
| :--- | :--- |
| [`init`](#init) | nothing laid out |
| [`dnit`](#dnit) | give back the storage of a laid out tree |
| [`lay`](#lay) | lay out the dominator tree of a graph, every block the entry reaches held by region 0 |
| [`holder`](#holder) | the region holding a block, NONE for a block the entry does not reach |
| [`give`](#give) | give one block the entry reaches to a region |
| [`claim`](#claim) | give the subtree of a block to a region, less the subtrees of two blocks a region around it keeps |
| [`exits`](#exits-1) | where the edges of a subtree's blocks leave it for, the blocks of two pruned subtrees not among them |

---

## Types

### Exits

```mach
pub rec Exits {
    count: u32;
    to:    u32;
}
```

where the edges leaving a subtree's blocks go

| Field | Type | |
| :--- | :--- | :--- |
| `count` | `u32` | the targets outside the subtree: 0, 1, or 2 for two or more |
| `to` | `u32` | one of them, NONE when there is none |

### Subtrees

```mach
pub rec Subtrees {
    d:      *Dominance;
    size:   std.collections.vector.Vector[u32];
    given:  std.collections.vector.Vector[Given];
    led:    std.collections.vector.Vector[Targets];
    leaves: u32;
    clock:  u32;
}
```

one function's dominator tree laid out

| Field | Type | |
| :--- | :--- | :--- |
| `d` | `*Dominance` | the dominance it lays out |
| `size` | `std.collections.vector.Vector[u32]` | per block, the blocks of its subtree |
| `given` | `std.collections.vector.Vector[Given]` | the tree of ranges given, its leaves the blocks in preorder |
| `led` | `std.collections.vector.Vector[Targets]` | the tree of ranges' targets, over the same leaves |
| `leaves` | `u32` | how many leaves each tree has, a power of two |
| `clock` | `u32` | how many ranges have been given |

## Functions

### init

```mach
pub fun init(a: *std.allocator.Allocator) Subtrees
```

nothing laid out

### dnit

```mach
pub fun dnit(s: *Subtrees) err[std.allocator.Error]
```

give back the storage of a laid out tree

| Parameter | |
| :--- | :--- |
| `s` | the tree |
| **returns** | ok, or the first refusal |

### lay

```mach
pub fun lay(s: *Subtrees, g: *Graph, d: *Dominance) err[std.allocator.Error]
```

lay out the dominator tree of a graph, every block the entry reaches held by region 0

| Parameter | |
| :--- | :--- |
| `s` | a tree holding nothing |
| `g` | the graph |
| `d` | its dominance, arranged, which the tree reads as long as it is asked |
| **returns** | ok, or the allocator's refusal |

### holder

```mach
pub fun holder(s: *Subtrees, n: u32) u32
```

the region holding a block, NONE for a block the entry does not reach

### give

```mach
pub fun give(s: *Subtrees, n: u32, rid: u32)
```

give one block the entry reaches to a region

### claim

```mach
pub fun claim(s: *Subtrees, root: u32, cut: u32, other: u32, rid: u32)
```

give the subtree of a block to a region, less the subtrees of two blocks a region around it keeps

| Parameter | |
| :--- | :--- |
| `s` | the tree |
| `root` | the block, reached by the entry |
| `cut` | a block whose subtree is left as it is, NONE for none |
| `other` | another |
| `rid` | the region |

### exits

```mach
pub fun exits(s: *Subtrees, root: u32, cut: u32, other: u32) Exits
```

where the edges of a subtree's blocks leave it for, the blocks of two pruned subtrees not among them

| Parameter | |
| :--- | :--- |
| `s` | the tree |
| `root` | the subtree's root, reached by the entry |
| `cut` | a block whose subtree is not read, and which is no target here, NONE for none |
| `other` | another |
| **returns** | how many targets the subtree does not hold, and one of them |

