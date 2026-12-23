[mirl](../README.md) / [machine](README.md) / **shape**

# mirl.machine.shape

the shape of a selected machine function: its graph, dominance, loops and linear order

no step from selection through the frame adds or removes a block or an edge: pairing moves an instruction within
its block, constant sharing moves instructions between blocks the function has, allocation inserts instructions in
its blocks and on its edges' parallel copies, and the frame writes its prologue in the entry and an epilogue before
each exit. so the shape is made once after selection and read by each of those steps, and the compile step drops it
after the frame (doc/machine/alloc.md).

the linear order is the order liveness numbers instructions in: the blocks the entry reaches, each natural loop's
blocks standing together from its header on and each in reverse postorder within the loop, then every block the
entry does not reach in its own order. every edge but a back edge runs forward in it. it is one walk of the loop
forest: the reverse postorder lists each loop's header before its other blocks, since the header dominates them, so
listing each block under its innermost loop and each loop under its parent where its header comes, all in reverse
postorder, and then reading the lists depth first, gives that order in time linear in the blocks.

a block's frequency is an estimate of how often it runs for each run of the entry, made from sources each stating
what it knows, so a source is added without a change to its readers, which ask only a block's frequency. the static
source gives a block its predecessors' shares over every edge but a back edge, each block splitting its frequency
evenly among its successors, and a loop's header what enters it times the weight of one loop level. the stated
source is the cold blocks (`mirl.machine.cold`): a cold block takes no share of a block that is not, whose other
successors split it, and a cold block's own frequency is what its cold predecessors give it, so code reached only
through cold code stays cold. frequency is made by `weigh`, for the shape the compile step lends the allocation and
the frame, in one pass over the blocks in reverse postorder. a shape made only for its graph, as the checker's, has
none.

Source: [`src/machine/shape.mach`](../../../src/machine/shape.mach)

Uses types from [`mirl.machine.cold`](cold.md).

| Type | | |
| :--- | :--- | :--- |
| [`Shape`](#shape) | `rec` | the shape of a function |

| Functions | |
| :--- | :--- |
| [`weight`](#weight) | eight to the power of loop depth `depth`, capped at DEPTH_CAP levels: how much a block at that depth weighs against one at no depth |
| [`make`](#make) | the shape of function `f` |
| [`weigh`](#weigh) | fill the frequency of each block of `f`, whose shape `s` is, the cold blocks read from the declarations of `m` |
| [`often`](#often) | the frequency of block `k`, relative to the entry's ONCE |
| [`order`](#order) | the blocks in linear order |
| [`depth`](#depth) | the loop depth of block `k` |
| [`dnit`](#dnit) | give back a shape's storage |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `LEVEL_SHIFT` | `u32` | `3` | how many times one loop level weighs the level outside it, as a shift |
| `DEPTH_CAP` | `u32` | `8` | the deepest loop level a weight tells apart, which keeps a sum of weights far from overflow |
| `ONCE` | `u64` | `1 << 20` | the entry's frequency, which every block's is relative to |

## Types

### Shape

```mach
pub rec Shape {
    graph:  Graph;
    dom:    Dominance;
    nest:   Loops;
    order:  std.collections.vector.Vector[u32];
    depths: std.collections.vector.Vector[u32];
    often:  std.collections.vector.Vector[u64];
}
```

the shape of a function

| Field | Type | |
| :--- | :--- | :--- |
| `graph` | `Graph` | the blocks' edges |
| `dom` | `Dominance` | dominance over the graph |
| `nest` | `Loops` | the natural loops |
| `order` | `std.collections.vector.Vector[u32]` | the blocks in linear order |
| `depths` | `std.collections.vector.Vector[u32]` | each block's loop depth |
| `often` | `std.collections.vector.Vector[u64]` | each block's frequency, ONCE for the entry, empty until `weigh` fills it |

## Functions

### weight

```mach
pub fun weight(depth: u32) u64
```

eight to the power of loop depth `depth`, capped at DEPTH_CAP levels: how much a block at that depth weighs against
one at no depth

### make

```mach
pub fun make(a: *std.allocator.Allocator, f: *Function) res[Shape, std.allocator.Error]
```

the shape of function `f`

### weigh

```mach
pub fun weigh(a: *std.allocator.Allocator, s: *Shape, m: *Module, f: *Function) err[mirl.machine.cold.Error]
```

fill the frequency of each block of `f`, whose shape `s` is, the cold blocks read from the declarations of `m`

### often

```mach
pub fun often(s: *Shape, k: u32) u64
```

the frequency of block `k`, relative to the entry's ONCE

### order

```mach
pub fun order(s: *Shape) Slice[u32]
```

the blocks in linear order

### depth

```mach
pub fun depth(s: *Shape, k: u32) u32
```

the loop depth of block `k`

### dnit

```mach
pub fun dnit(s: *Shape) err[std.allocator.Error]
```

give back a shape's storage

