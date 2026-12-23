[mirl](../../README.md) / [ir](../README.md) / [cfg](README.md) / **flow**

# mirl.ir.cfg.flow

dataflow over the graph view: the backward solver every liveness reads, and its forward mirror, held sparsely

a problem numbers its facts below a count and gives each node two lists of
them: what the node makes hold (gen) and what it ends (kill). backward, the
facts live out of a node are the union of those live into its successors,
and the facts live into it are its gen and what is live out of it that it
does not kill. forward, the facts into a node are the union of those out of
its predecessors, and the facts out of it are its gen and what is into it
that it does not kill. the solution is the least that meets those
equations, so each node's sets are lists of the facts that hold there, and
their size is what holds across the nodes, not the nodes times the facts.

the least solution has a fact live into a node exactly where a path from
the node along successors reaches a node that gens the fact and no node the
path leaves before that one kills it, and live out of a node exactly where
it is live into a successor. those facts meet the equations, and the least
solution holds no other: a fact the equations put into a node comes from
its gen or from what is live out of it, so from a successor's, and
following that back reaches a gen through nodes that do not kill it. the
solver finds those paths backward, fact by fact: the fact is live into every
node that gens it, and from each node it is live into, it is live out of
each predecessor and live into that predecessor too unless it kills the
fact. a node is taken into once per fact, so the walk ends. a forward
problem walks the same way over the successors. a round-robin solve over
bit sets from empty sets, in any order of the nodes, reaches the same least
solution.

a node's lists come out in ascending order of fact, with no fact twice. a
problem's lists may name a fact twice. with f facts, n nodes, g and k
entries in the gen and kill lists and e the edges of every node a fact is
into, summed over the facts, a solve takes O(f + n + g + k + e), the size of
its input and its solution.

Source: [`src/ir/cfg/flow.mach`](../../../../src/ir/cfg/flow.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Problem`](#problem) | `rec` | a problem |
| [`Work`](#work) | `rec` | the storage a solve works in, kept between solves |

| Functions | |
| :--- | :--- |
| [`work`](#work-1) | storage for solves, holding none yet |
| [`work_dnit`](#work_dnit) | give back the storage of solves |
| [`rows`](#rows) | lists emptied, their storage kept, with the first node's list open for `fact` |
| [`fact`](#fact) | fact `f` added to the open node's list |
| [`next`](#next) | the open node's list closed and the next node's opened |
| [`row`](#row) | a node's list |
| [`backward`](#backward) | solve a backward problem |
| [`forward`](#forward) | solve a forward problem |

---

## Types

### Problem

```mach
pub rec Problem {
    facts: u32;
    gen:   *Lists[u32];
    kill:  *Lists[u32];
}
```

a problem

| Field | Type | |
| :--- | :--- | :--- |
| `facts` | `u32` | how many facts there are, each numbered below it |
| `gen` | `*Lists[u32]` | what each node makes hold: backward, what it reads before it writes. a list for every node of the graph |
| `kill` | `*Lists[u32]` | what each node ends: backward, what it writes. a list for every node of the graph |

### Work

```mach
pub rec Work {
    facts: std.collections.vector.Vector[Fact];
    gens:  std.collections.vector.Vector[u32];
    kills: std.collections.vector.Vector[u32];
    nodes: std.collections.vector.Vector[Node];
    at:    std.collections.vector.Vector[Found];
    by:    std.collections.vector.Vector[Found];
}
```

the storage a solve works in, kept between solves

| Field | Type | |
| :--- | :--- | :--- |
| `facts` | `std.collections.vector.Vector[Fact]` | where each fact's nodes start, then one past the last fact's |
| `gens` | `std.collections.vector.Vector[u32]` | each fact's nodes that gen it, ascending, fact by fact |
| `kills` | `std.collections.vector.Vector[u32]` | each fact's nodes that kill it, ascending, fact by fact |
| `nodes` | `std.collections.vector.Vector[Node]` | what the solve keeps of each node |
| `at` | `std.collections.vector.Vector[Found]` | each fact found where gen feeds, as the facts ascend |
| `by` | `std.collections.vector.Vector[Found]` | each fact found where the edges carry it to, as the facts ascend |

## Functions

### work

```mach
pub fun work(a: *std.allocator.Allocator) Work
```

storage for solves, holding none yet

### work_dnit

```mach
pub fun work_dnit(w: *Work) err[std.allocator.Error]
```

give back the storage of solves

### rows

```mach
pub fun rows(l: *Lists[u32]) err[std.allocator.Error]
```

lists emptied, their storage kept, with the first node's list open for `fact`

### fact

```mach
pub fun fact(l: *Lists[u32], f: u32) err[std.allocator.Error]
```

fact `f` added to the open node's list

### next

```mach
pub fun next(l: *Lists[u32]) err[std.allocator.Error]
```

the open node's list closed and the next node's opened

### row

```mach
pub fun row(l: *Lists[u32], n: u32) Slice[u32]
```

a node's list

### backward

```mach
pub fun backward(w: *Work, g: *Graph, p: Problem, live_in: *Lists[u32], live_out: *Lists[u32]) err[std.allocator.Error]
```

solve a backward problem

| Parameter | |
| :--- | :--- |
| `w` | the storage the solve works in |
| `g` | the graph |
| `p` | the problem, a gen and a kill list for every node of `g` |
| `live_in` | filled with what is live into each node, nil where the caller reads none of it |
| `live_out` | filled with what is live out of each node, nil where the caller reads none of it |
| **returns** | ok, or the allocator's refusal |

### forward

```mach
pub fun forward(w: *Work, g: *Graph, p: Problem, live_in: *Lists[u32], live_out: *Lists[u32]) err[std.allocator.Error]
```

solve a forward problem

| Parameter | |
| :--- | :--- |
| `w` | the storage the solve works in |
| `g` | the graph |
| `p` | the problem, a gen and a kill list for every node of `g` |
| `live_in` | filled with what holds into each node, nil where the caller reads none of it |
| `live_out` | filled with what holds out of each node, nil where the caller reads none of it |
| **returns** | ok, or the allocator's refusal |

