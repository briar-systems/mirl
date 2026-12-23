[mirl](../../README.md) / [ir](../README.md) / [cfg](README.md) / **dominance**

# mirl.ir.cfg.dominance

dominators, the dominator tree and dominance frontiers over the graph view

immediate dominators come from the iterative algorithm of cooper, harvey and
kennedy over reverse postorder, which assumes nothing of the graph's shape
and so is right on irreducible graphs. a node the entry does not reach has
no dominator and dominates nothing.

a dominance holds two kinds of facts. the immediate dominators, each node's
depth in the tree and a labelling of the tree that answers `dominates` are
its own, and `update` brings them up to date after edges change by finding
again only the subtree the changes reach. the reverse postorder, the tree's
children in it, its preorder and the frontiers follow the whole graph's
walk, so they are listed apart (`arrange`, `frontiers`), on request, and
reading one that is not listed traps.

Source: [`src/ir/cfg/dominance.mach`](../../../../src/ir/cfg/dominance.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Dominance`](#dominance) | `rec` | the dominance of a graph |
| [`Scratch`](#scratch) | `rec` | the storage the walks of a dominance reuse |

| Functions | |
| :--- | :--- |
| [`ordered`](#ordered) | find the order of the graph's walk where it does not hold |
| [`arrange`](#arrange) | list the tree's children in reverse postorder and number its preorder, the order found first where it does not hold |
| [`frontiers`](#frontiers) | list each join's frontier entries, walked up from its predecessors to its dominator, the tree arranged first where it is not |
| [`dominance`](#dominance-1) | the immediate dominators of a graph, its tree and its order, unarranged |
| [`compute`](#compute) | the dominance of a graph, arranged and with its frontiers listed |
| [`update`](#update) | bring the immediate dominators, depths, tree and labels of a graph up to date after its edges changed, finding again only the subtree they reach, and leave its order, arrangement and frontiers unlisted where a reachable node's edges changed |
| [`dnit`](#dnit) | give back a dominance's storage |
| [`order`](#order) | the reachable nodes in reverse postorder, the entry first |
| [`rank`](#rank) | a reachable node's position in reverse postorder, so a node comes after every node that dominates it |
| [`preorder`](#preorder) | a reachable node's position in a preorder walk of the dominator tree, so a node's subtree follows it unbroken |
| [`reachable`](#reachable) | whether the entry reaches a node |
| [`idom`](#idom) | a node's immediate dominator, none for the entry and an unreachable node |
| [`depth`](#depth) | a reachable node's depth in the dominator tree, the entry's 0 |
| [`dominates`](#dominates) | whether every path from the entry to b passes through a, a node dominating itself |
| [`children`](#children) | the nodes a node immediately dominates, in reverse postorder |
| [`frontier`](#frontier) | a node's dominance frontier, each node once |
| [`same`](#same) | whether a dominance brought up to date answers as a new compute of the same graph does: the same dominators and depths, labels that nest as the tree does, and the same listings where it holds them |

---

## Types

### Dominance

```mach
pub rec Dominance {
    idom:     std.collections.vector.Vector[u32];
    depth:    std.collections.vector.Vector[u32];
    lo:       std.collections.vector.Vector[u32];
    hi:       std.collections.vector.Vector[u32];
    first:    std.collections.vector.Vector[u32];
    next:     std.collections.vector.Vector[u32];
    version:  u64;
    ranked:   bool;
    order:    std.collections.vector.Vector[u32];
    rank:     std.collections.vector.Vector[u32];
    arranged: bool;
    children: Lists[u32];
    enter:    std.collections.vector.Vector[u32];
    leave:    std.collections.vector.Vector[u32];
    fronted:  bool;
    frontier: Lists[u32];
    stamp:    Stamp;
    scratch:  Scratch;
}
```

the dominance of a graph

| Field | Type | |
| :--- | :--- | :--- |
| `idom` | `std.collections.vector.Vector[u32]` | each node's immediate dominator, the entry its own, NONE when unreachable |
| `depth` | `std.collections.vector.Vector[u32]` | each node's depth in the dominator tree, the entry's 0 |
| `lo` | `std.collections.vector.Vector[u32]` | each node's label, every node it dominates labelled within lo to hi |
| `hi` | `std.collections.vector.Vector[u32]` | the last label of each node's subtree's range |
| `first` | `std.collections.vector.Vector[u32]` | each node's first child in the dominator tree, NONE for none |
| `next` | `std.collections.vector.Vector[u32]` | each node's next sibling, NONE for the last |
| `version` | `u64` | counts every change of the tree or the reachable nodes, so a fact found over one dominance knows whether it still holds |
| `ranked` | `bool` | whether order and rank hold for the graph as it stands |
| `order` | `std.collections.vector.Vector[u32]` | the reachable nodes in reverse postorder, the entry first |
| `rank` | `std.collections.vector.Vector[u32]` | each node's position in order, NONE when unreachable |
| `arranged` | `bool` | whether children, enter and leave hold for the graph as it stands |
| `children` | `Lists[u32]` | each node's children in the dominator tree, in reverse postorder |
| `enter` | `std.collections.vector.Vector[u32]` | each node's position in a preorder walk of the tree over children |
| `leave` | `std.collections.vector.Vector[u32]` | the last preorder position within each node's subtree |
| `fronted` | `bool` | whether frontier holds for the graph as it stands |
| `frontier` | `Lists[u32]` | each node's dominance frontier |
| `stamp` | `Stamp` | the revision it answers for, where the cache checks its reads |
| `scratch` | `Scratch` | storage every walk reuses |

### Scratch

```mach
pub rec Scratch {
    gen:    u32;
    seen:   std.collections.vector.Vector[u32];
    old:    std.collections.vector.Vector[u32];
    at:     std.collections.vector.Vector[u32];
    local:  std.collections.vector.Vector[u32];
    stack:  std.collections.vector.Vector[u32];
    region: std.collections.vector.Vector[u32];
    keys:   std.collections.vector.Vector[u32];
    items:  std.collections.vector.Vector[u32];
}
```

the storage the walks of a dominance reuse

| Field | Type | |
| :--- | :--- | :--- |
| `gen` | `u32` | the generation the marks of the current walk hold |
| `seen` | `std.collections.vector.Vector[u32]` | per node, the generation of the walk that reached it |
| `old` | `std.collections.vector.Vector[u32]` | per node, the generation of the update whose old subtree held it |
| `at` | `std.collections.vector.Vector[u32]` | per node, how far a walk has gone through its successors or children |
| `local` | `std.collections.vector.Vector[u32]` | per node, its position in the order of the subtree an update finds again |
| `stack` | `std.collections.vector.Vector[u32]` | the walk's stack |
| `region` | `std.collections.vector.Vector[u32]` | the nodes a walk reached, in postorder |
| `keys` | `std.collections.vector.Vector[u32]` | the node of each item while lists are grouped |
| `items` | `std.collections.vector.Vector[u32]` | the items while lists are grouped |

## Functions

### ordered

```mach
pub fun ordered(g: *Graph, d: *Dominance) err[std.allocator.Error]
```

find the order of the graph's walk where it does not hold

| Parameter | |
| :--- | :--- |
| `g` | the graph |
| `d` | its dominance |
| **returns** | ok, or the allocator's refusal, which leaves it unranked |

### arrange

```mach
pub fun arrange(g: *Graph, d: *Dominance) err[std.allocator.Error]
```

list the tree's children in reverse postorder and number its preorder, the order found first where it does not
hold

| Parameter | |
| :--- | :--- |
| `g` | the graph |
| `d` | its dominance |
| **returns** | ok, or the allocator's refusal, which leaves it unarranged |

### frontiers

```mach
pub fun frontiers(g: *Graph, d: *Dominance) err[std.allocator.Error]
```

list each join's frontier entries, walked up from its predecessors to its dominator, the tree arranged first where
it is not

| Parameter | |
| :--- | :--- |
| `g` | the graph |
| `d` | its dominance |
| **returns** | ok, or the allocator's refusal, which leaves the frontiers unlisted |

### dominance

```mach
pub fun dominance(a: *std.allocator.Allocator, g: *Graph) res[Dominance, std.allocator.Error]
```

the immediate dominators of a graph, its tree and its order, unarranged

| Parameter | |
| :--- | :--- |
| `a` | the allocator the result takes |
| `g` | the graph |
| **returns** | its dominance, or the allocator's refusal |

### compute

```mach
pub fun compute(a: *std.allocator.Allocator, g: *Graph) res[Dominance, std.allocator.Error]
```

the dominance of a graph, arranged and with its frontiers listed

| Parameter | |
| :--- | :--- |
| `a` | the allocator the result takes |
| `g` | the graph |
| **returns** | its dominance, or the allocator's refusal |

### update

```mach
pub fun update(g: *Graph, d: *Dominance, changes: Slice[Entry]) err[std.allocator.Error]
```

bring the immediate dominators, depths, tree and labels of a graph up to date after its edges changed, finding again
only the subtree they reach, and leave its order, arrangement and frontiers unlisted where a reachable node's edges
changed.

an edge from a node the entry did not reach changes no path from the entry until another change reaches its source.
let r be the nearest node that dominated both ends the entry reached of every other edge added or removed. every
path the changes add or take away runs through r, as its first changed edge leaves a node r dominated, so r and every
node outside its subtree keep their dominators, every node of its subtree the entry still reaches stays in it, and
every node the entry newly reaches joins it. each node of the subtree as it stands is reached from r through nodes of
the subtree alone. so a walk from r through the nodes of its old subtree and the nodes no dominator was found for
finds the new subtree, and its dominators are found over that walk's order with r keeping its own. an edge out of a
node the entry newly reaches adds a path as an added edge does, and one out of a node it no longer reaches takes one
away, so where such an edge leaves the old subtree, r is raised over its far end and the walk made again.

| Parameter | |
| :--- | :--- |
| `g` | the graph as it stands, no fewer nodes than before |
| `d` | its dominance before the edges changed |
| `changes` | the body's changes since, every edge added or removed among them (`mirl.ir.journal`) |
| **returns** | ok, or the allocator's refusal, which leaves the dominance to be computed again |

### dnit

```mach
pub fun dnit(d: *Dominance) err[std.allocator.Error]
```

give back a dominance's storage

### order

```mach
pub fun order(d: *Dominance) Slice[u32]
```

the reachable nodes in reverse postorder, the entry first

### rank

```mach
pub fun rank(d: *Dominance, n: u32) u32
```

a reachable node's position in reverse postorder, so a node comes after
every node that dominates it

### preorder

```mach
pub fun preorder(d: *Dominance, n: u32) u32
```

a reachable node's position in a preorder walk of the dominator tree, so a
node's subtree follows it unbroken

### reachable

```mach
pub fun reachable(d: *Dominance, n: u32) bool
```

whether the entry reaches a node

### idom

```mach
pub fun idom(d: *Dominance, n: u32) opt[u32]
```

a node's immediate dominator, none for the entry and an unreachable node

### depth

```mach
pub fun depth(d: *Dominance, n: u32) u32
```

a reachable node's depth in the dominator tree, the entry's 0

### dominates

```mach
pub fun dominates(d: *Dominance, a: u32, b: u32) bool
```

whether every path from the entry to b passes through a, a node dominating itself

### children

```mach
pub fun children(d: *Dominance, n: u32) Slice[u32]
```

the nodes a node immediately dominates, in reverse postorder

### frontier

```mach
pub fun frontier(d: *Dominance, n: u32) Slice[u32]
```

a node's dominance frontier, each node once

### same

```mach
pub fun same(x: *Dominance, y: *Dominance, count: u32) bool
```

whether a dominance brought up to date answers as a new compute of the same graph does: the same dominators and
depths, labels that nest as the tree does, and the same listings where it holds them

| Parameter | |
| :--- | :--- |
| `x` | the dominance brought up to date |
| `y` | a new compute |
| `count` | the graph's nodes |
| **returns** | whether they answer alike |

