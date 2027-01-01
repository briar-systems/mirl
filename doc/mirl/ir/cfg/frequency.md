[mirl](../../README.md) / [ir](../README.md) / [cfg](README.md) / **frequency**

# mirl.ir.cfg.frequency

how often each node of a graph runs, estimated for each run of its entry

no count is known, so the estimate is made of what the graph shows. a node's frequency is the shares its predecessors
hand it. a node in a loop hands the ways out of that loop one part in LOOP between them, and splits the rest evenly
among its other successors, as a node in no loop splits all of it. a loop's header takes what enters the loop LOOP
times over, so what leaves a loop by one way is what entered it, and code after a loop is no hotter than code before.

cold nodes are the ones a client knows to run rarely, as those that end in a fault. a cold node takes no share of a
node that is not, whose other successors split it, and a cold node's own frequency is what its cold predecessors give
it, so code reached only through cold code stays cold.

the walk is one pass over the nodes in reverse postorder, and reads only the edges that run forward in it. an edge
that runs back into a node that does not dominate its source, as one closing a loop with two ways in, hands on
nothing, so the walk ends on every graph and its answer depends only on the graph.

Source: [`src/ir/cfg/frequency.mach`](../../../../src/ir/cfg/frequency.mach)

| Functions | |
| :--- | :--- |
| [`weight`](#weight) | how much a node at loop depth `depth` weighs against one at no depth, by its depth alone, which is capped at DEPTH_CAP levels |
| [`sum`](#sum) | two frequencies together, at most MOST |
| [`weigh`](#weigh) | estimate the frequency of each node |
| [`close`](#close) | close the marks over the rules: a node is cold when it is marked, when it has successors and every one is cold, so every path from it reaches a mark, or when it has predecessors and every one is cold, so only cold code reaches it |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `LOOP_SHIFT` | `u32` | `3` | how many times a loop is taken to run its header for each time it is entered, as a shift |
| `DEPTH_CAP` | `u32` | `8` | the deepest loop level a weight tells apart, which keeps a sum of weights far from overflow |
| `ONCE_SHIFT` | `u32` | `20` | the entry's frequency, which every node's is relative to, and its place as a shift |
| `ONCE` | `u64` | `1 << ONCE_SHIFT::u64` |  |
| `MOST` | `u64` | `1 << 60` | the largest frequency told apart, which the sum of two stays far from overflow at |

## Functions

### weight

```mach
pub fun weight(depth: u32) u64
```

how much a node at loop depth `depth` weighs against one at no depth, by its depth alone, which is capped at
DEPTH_CAP levels

### sum

```mach
pub fun sum(a: u64, b: u64) u64
```

two frequencies together, at most MOST

### weigh

```mach
pub fun weigh(a: *std.allocator.Allocator, g: *Graph, d: *Dominance, l: *Loops, colds: Slice[bool], often: *std.collections.vector.Vector[u64]) err[std.allocator.Error]
```

estimate the frequency of each node

| Parameter | |
| :--- | :--- |
| `a` | the allocator the walk's own storage takes |
| `g` | the graph |
| `d` | its dominance, with the order of its walk |
| `l` | its loops |
| `colds` | per node, whether it is cold (`close`) |
| `often` | left the frequency of each node, ONCE for the entry and none for a node the entry does not reach |

### close

```mach
pub fun close(a: *std.allocator.Allocator, g: *Graph, marks: *std.collections.vector.Vector[bool]) err[std.allocator.Error]
```

close the marks over the rules: a node is cold when it is marked, when it has successors and every one is cold, so every
path from it reaches a mark, or when it has predecessors and every one is cold, so only cold code reaches it. the cold
nodes are the least set those rules close over, so a loop is cold only where a rule makes it so from outside it, and a
loop no mark leaves stays hot

| Parameter | |
| :--- | :--- |
| `a` | the allocator the walk's own storage takes |
| `g` | the graph |
| `marks` | per node, whether the client knows it cold, left whether it is |

