[mirl](../../README.md) / [ir](../README.md) / [cfg](README.md) / **loops**

# mirl.ir.cfg.loops

natural loops and their nesting over the graph view

a back edge enters a node that dominates its source. the back edges into one
header make one loop, however many latches it has, and its body is every
node that reaches a latch without passing the header. a cycle no node
dominates, as in an irreducible graph, is not a natural loop and is not
listed. loops are discovered innermost first, so an inner loop is folded
into the walk of the loop around it.

Source: [`src/ir/cfg/loops.mach`](../../../../src/ir/cfg/loops.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Loop`](#loop) | `rec` | one loop |
| [`Loops`](#loops) | `rec` | the loops of a graph, outer loops before the loops they hold |
| [`Scratch`](#scratch) | `rec` | the storage a finding of loops reuses |

| Functions | |
| :--- | :--- |
| [`remake`](#remake) | find the loops of a graph again in place of the ones held, their storage kept |
| [`cover`](#cover) | bring loops up to date with a graph whose reachable nodes and dominator tree are those they were found over, nodes made since holding no loop |
| [`compute`](#compute) | the loops of a graph |
| [`dnit`](#dnit) | give back the storage of loops |
| [`count`](#count) | the number of loops |
| [`loop`](#loop-1) | a loop |
| [`body`](#body) | a loop's nodes, the header first |
| [`latches`](#latches) | a loop's latches, the sources of its back edges |
| [`exits`](#exits) | a loop's edges from a node in it to a node outside it |
| [`children`](#children) | the loops immediately inside a loop, in the order the loops are listed |
| [`innermost`](#innermost) | the innermost loop holding a node, none when no loop holds it |
| [`outermost`](#outermost) | the outermost loop around a loop, itself where none holds it |
| [`depth`](#depth) | how many loops hold a node |
| [`contains`](#contains) | whether a loop holds a node |

---

## Types

### Loop

```mach
pub rec Loop {
    header: u32;
    parent: u32;
    depth:  u32;
}
```

one loop

| Field | Type | |
| :--- | :--- | :--- |
| `header` | `u32` | the node every back edge of the loop enters |
| `parent` | `u32` | the loop immediately around it, NONE when it is outermost |
| `depth` | `u32` | how many loops hold it, itself included |

### Loops

```mach
pub rec Loops {
    loops:     std.collections.vector.Vector[Loop];
    bodies:    Lists[u32];
    latches:   Lists[u32];
    exits:     Lists[Edge];
    children:  Lists[u32];
    innermost: std.collections.vector.Vector[u32];
    version:   u64;
    stamp:     Stamp;
    scratch:   Scratch;
}
```

the loops of a graph, outer loops before the loops they hold

| Field | Type | |
| :--- | :--- | :--- |
| `loops` | `std.collections.vector.Vector[Loop]` | each loop |
| `bodies` | `Lists[u32]` | each loop's nodes, the header first and then in reverse postorder |
| `latches` | `Lists[u32]` | each loop's sources of back edges into its header |
| `exits` | `Lists[Edge]` | each loop's edges from a node in it to a node outside it |
| `children` | `Lists[u32]` | each loop's loops immediately inside it |
| `innermost` | `std.collections.vector.Vector[u32]` | each node's innermost loop, NONE when it is in none |
| `version` | `u64` | the version of the dominance they were found over |
| `stamp` | `Stamp` | the revision it answers for, where the cache checks its reads |
| `scratch` | `Scratch` | storage every finding reuses |

### Scratch

```mach
pub rec Scratch {
    keys:  std.collections.vector.Vector[u32];
    items: std.collections.vector.Vector[u32];
    edges: std.collections.vector.Vector[Edge];
    stack: std.collections.vector.Vector[u32];
}
```

the storage a finding of loops reuses

| Field | Type | |
| :--- | :--- | :--- |
| `keys` | `std.collections.vector.Vector[u32]` | the loop of each item while lists are grouped |
| `items` | `std.collections.vector.Vector[u32]` | the items while lists are grouped |
| `edges` | `std.collections.vector.Vector[Edge]` | the exits while they are grouped |
| `stack` | `std.collections.vector.Vector[u32]` | the walk back from the latches |

## Functions

### remake

```mach
pub fun remake(g: *Graph, d: *Dominance, l: *Loops) err[std.allocator.Error]
```

find the loops of a graph again in place of the ones held, their storage kept

| Parameter | |
| :--- | :--- |
| `g` | the graph as it stands |
| `d` | its dominance, ranked |
| `l` | the loops |
| **returns** | ok, or the allocator's refusal, which leaves the loops to be found again |

### cover

```mach
pub fun cover(g: *Graph, l: *Loops) err[std.allocator.Error]
```

bring loops up to date with a graph whose reachable nodes and dominator tree are those they were found over, nodes
made since holding no loop

| Parameter | |
| :--- | :--- |
| `g` | the graph as it stands |
| `l` | the loops |
| **returns** | ok, or the allocator's refusal |

### compute

```mach
pub fun compute(a: *std.allocator.Allocator, g: *Graph, d: *Dominance) res[Loops, std.allocator.Error]
```

the loops of a graph

| Parameter | |
| :--- | :--- |
| `a` | the allocator the result takes |
| `g` | the graph |
| `d` | its dominance, ranked |
| **returns** | its loops, or the allocator's refusal |

### dnit

```mach
pub fun dnit(l: *Loops) err[std.allocator.Error]
```

give back the storage of loops

### count

```mach
pub fun count(l: *Loops) u32
```

the number of loops

### loop

```mach
pub fun loop(l: *Loops, i: u32) Loop
```

a loop

### body

```mach
pub fun body(l: *Loops, i: u32) Slice[u32]
```

a loop's nodes, the header first

### latches

```mach
pub fun latches(l: *Loops, i: u32) Slice[u32]
```

a loop's latches, the sources of its back edges

### exits

```mach
pub fun exits(l: *Loops, i: u32) Slice[Edge]
```

a loop's edges from a node in it to a node outside it

### children

```mach
pub fun children(l: *Loops, i: u32) Slice[u32]
```

the loops immediately inside a loop, in the order the loops are listed

### innermost

```mach
pub fun innermost(l: *Loops, n: u32) opt[u32]
```

the innermost loop holding a node, none when no loop holds it

### outermost

```mach
pub fun outermost(l: *Loops, i: u32) u32
```

the outermost loop around a loop, itself where none holds it

### depth

```mach
pub fun depth(l: *Loops, n: u32) u32
```

how many loops hold a node

### contains

```mach
pub fun contains(l: *Loops, i: u32, n: u32) bool
```

whether a loop holds a node

