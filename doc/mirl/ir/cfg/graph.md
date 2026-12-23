[mirl](../../README.md) / [ir](../README.md) / [cfg](README.md) / **graph**

# mirl.ir.cfg.graph

the graph view the analyses read: nodes, an entry, and the edges between them

nodes are numbered 0 to count - 1. every edge is listed once among its
source's successors and once among its target's predecessors, so two edges
between the same nodes are listed twice. any form of code with numbered
blocks gives its graph by listing its edges, and the analyses read nothing
else of it.

Source: [`src/ir/cfg/graph.mach`](../../../../src/ir/cfg/graph.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Edge`](#edge) | `rec` | an edge between two nodes |
| [`Lists`](#lists) | `rec` | items grouped by node, each node's items in the order they were given |
| [`Graph`](#graph) | `rec` | a graph |

| Functions | |
| :--- | :--- |
| [`lists_dnit`](#lists_dnit) | give back the storage of grouped lists |
| [`lists_clear`](#lists_clear) | empty grouped lists of their nodes, their storage kept, so no node may be asked of until they are grouped again |
| [`lists_init`](#lists_init) | no lists, holding no storage |
| [`group`](#group) | group items by node into lists, in place of what they held, their storage kept |
| [`lists`](#lists-1) | group items by node |
| [`list`](#list) | the items of one node |
| [`init`](#init) | a graph of its edges |
| [`remake`](#remake) | list a graph's edges again in place of the ones it held, its storage kept and its entry left as it was |
| [`dnit`](#dnit) | give back a graph's storage |
| [`entry`](#entry) | the entry node |
| [`successors`](#successors) | the successors of a node, an entry per edge |
| [`predecessors`](#predecessors) | the predecessors of a node, an entry per edge |
| [`repeats`](#repeats) | whether a nonempty path leads back to a node, including cycles with multiple entries |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NONE` | `u32` | `0xffffffff` | no node |

## Types

### Edge

```mach
pub rec Edge {
    from: u32;
    to:   u32;
}
```

an edge between two nodes

| Field | Type | |
| :--- | :--- | :--- |
| `from` | `u32` | its source |
| `to` | `u32` | its target |

### Lists

```mach
pub rec Lists[T] {
    first: std.collections.vector.Vector[u32];
    items: std.collections.vector.Vector[T];
}
```

items grouped by node, each node's items in the order they were given

| Field | Type | |
| :--- | :--- | :--- |
| `first` | `std.collections.vector.Vector[u32]` | where each node's items start, then one past the last node's |
| `items` | `std.collections.vector.Vector[T]` | every node's items, node by node |

### Graph

```mach
pub rec Graph {
    count:        u32;
    entry:        u32;
    successors:   Lists[u32];
    predecessors: Lists[u32];
    stamp:        Stamp;
    edges:        std.collections.vector.Vector[Edge];
    dirty:        std.collections.vector.Vector[bool];
}
```

a graph

| Field | Type | |
| :--- | :--- | :--- |
| `count` | `u32` | the number of nodes |
| `entry` | `u32` | the node control enters by, below count unless count is 0 |
| `successors` | `Lists[u32]` | each node's successors, an entry per edge |
| `predecessors` | `Lists[u32]` | each node's predecessors, an entry per edge |
| `stamp` | `Stamp` | the revision it answers for, where the cache checks its reads |
| `edges` | `std.collections.vector.Vector[Edge]` | storage a listing again reuses |
| `dirty` | `std.collections.vector.Vector[bool]` | storage a listing again reuses, per node |

## Functions

### lists_dnit

```mach
pub fun lists_dnit[T](l: *Lists[T]) err[std.allocator.Error]
```

give back the storage of grouped lists

### lists_clear

```mach
pub fun lists_clear[T](l: *Lists[T])
```

empty grouped lists of their nodes, their storage kept, so no node may be asked of until they are grouped again

### lists_init

```mach
pub fun lists_init[T](a: *std.allocator.Allocator) Lists[T]
```

no lists, holding no storage

### group

```mach
pub fun group[T](l: *Lists[T], count: u32, keys: Slice[u32], items: Slice[T]) err[std.allocator.Error]
```

group items by node into lists, in place of what they held, their storage
kept

| Parameter | |
| :--- | :--- |
| `l` | the lists |
| `count` | the number of nodes |
| `keys` | the node of each item, each below count |
| `items` | the items, as many as keys |
| **returns** | ok, or the allocator's refusal, which leaves the lists empty |

### lists

```mach
pub fun lists[T](a: *std.allocator.Allocator, count: u32, keys: Slice[u32], items: Slice[T]) res[Lists[T], std.allocator.Error]
```

group items by node

| Parameter | |
| :--- | :--- |
| `a` | the allocator the lists take |
| `count` | the number of nodes |
| `keys` | the node of each item, each below count |
| `items` | the items, as many as keys |
| **returns** | the lists, or the allocator's refusal |

### list

```mach
pub fun list[T](l: *Lists[T], n: u32) Slice[T]
```

the items of one node

### init

```mach
pub fun init(a: *std.allocator.Allocator, count: u32, entry: u32, edges: Slice[Edge]) res[Graph, std.allocator.Error]
```

a graph of its edges

| Parameter | |
| :--- | :--- |
| `a` | the allocator the graph takes |
| `count` | the number of nodes |
| `entry` | the entry node |
| `edges` | every edge, each naming nodes below count, in the order each node's successors and predecessors are listed |
| **returns** | the graph, or the allocator's refusal |

### remake

```mach
pub fun remake(g: *Graph, count: u32, edges: Slice[Edge]) err[std.allocator.Error]
```

list a graph's edges again in place of the ones it held, its storage kept and its entry left as it was

| Parameter | |
| :--- | :--- |
| `g` | the graph |
| `count` | the number of nodes from now on |
| `edges` | every edge, as `init` takes them |
| **returns** | ok, or the allocator's refusal, which leaves the graph empty |

### dnit

```mach
pub fun dnit(g: *Graph) err[std.allocator.Error]
```

give back a graph's storage

### entry

```mach
pub fun entry(g: *Graph) u32
```

the entry node

### successors

```mach
pub fun successors(g: *Graph, n: u32) Slice[u32]
```

the successors of a node, an entry per edge

### predecessors

```mach
pub fun predecessors(g: *Graph, n: u32) Slice[u32]
```

the predecessors of a node, an entry per edge

### repeats

```mach
pub fun repeats(a: *std.allocator.Allocator, g: *Graph, start: u32) res[bool, std.allocator.Error]
```

whether a nonempty path leads back to a node, including cycles with multiple entries

| Parameter | |
| :--- | :--- |
| `a` | scratch allocator |
| `g` | control flow graph |
| `start` | node to check |
| **returns** | whether the node can execute again |

