[mirl](../README.md) / [structure](README.md) / **shape**

# mirl.structure.shape

the shape of a structured graph: its tree of regions, or the first flaw that
keeps it from having one, with each flaw past it that mending it leaves as it is

it reads only the graph view, its dominance and its loops, so any form of
code with numbered blocks is structured by it. a region is a set of blocks
whose entry dominates them all and that edges from outside enter only at its
entry. the function is one, a loop's body and its continue sequence are
each one, a selection's arm is every block of the region its head
dominates, and what is left of a region after a selection or a loop is the
rest of its sequence, entered only at that construct's merge.

a graph is structured when it is reducible, every loop has one latch and
leaves only to one block of the region around it, and every selection's
arms leave only to one block of its region, which is its merge, besides a
break, a continue or a return. a selection one of whose arms alone goes on
to the merge around it, the others ending, has that arm's head as its merge,
as `if (c) { ret; } rest`: the arm is the rest of its sequence, so the
selection's merge is a block of its own and the edge a block's to take. a
flaw names where this first fails, and the edges a rewrite moves to mend it.

Source: [`src/structure/shape.mach`](../../../src/structure/shape.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Site`](#site) | `rec` | an edge, as its source and its position among the source's successors |
| [`Flaw`](#flaw) | `tag` | what keeps a graph from being structured |
| [`Work`](#work) | `rec` | the edges a flaw is mended by moving |
| [`Mending`](#mending) | `rec` | a flaw and the edges it is mended by |

| Functions | |
| :--- | :--- |
| [`dnit`](#dnit) | give back the storage of a list of flaws |
| [`clear`](#clear) | empty a list of flaws, giving back the storage of their work and keeping its own |
| [`why`](#why) | what a flaw is, in a few words |
| [`find`](#find) | the structure of a graph, or the first flaw that keeps it from having one and those that may be mended with it, each of which stands as it is found once the ones before it are mended: every twin, or one tangle, or every loop of more than one latch, or the loops and selections the walk finds unsettled, a construct ahead of those in its arms and past it |

---

## Types

### Site

```mach
pub rec Site {
    from: u32;
    edge: u32;
}
```

an edge, as its source and its position among the source's successors

| Field | Type | |
| :--- | :--- | :--- |
| `from` | `u32` | the source |
| `edge` | `u32` | the position |

### Flaw

```mach
pub tag Flaw: u8 {
    twin: Site;
    tangle;
    latches: u32;
    exits:   u32;
    merge:   u32;
    stray:   u32;
}
```

what keeps a graph from being structured

| Case | Payload | |
| :--- | :--- | :--- |
| `twin` | `Site` | a block that branches to one block by two edges, the second named |
| `tangle` |  | a cycle entered at more than one block, an irreducible region |
| `latches` | `u32` | a loop, by its header, entered back by more than one edge |
| `exits` | `u32` | a loop, by its header, left to more than one block or to a block outside the region around it |
| `merge` | `u32` | a selection, by its header, whose arms reconverge on more than one block or on the merge of a construct around it |
| `stray` | `u32` | an edge from this block to a block of no region it may reach, a defect of the shape |

### Work

```mach
pub rec Work {
    edges:   std.collections.vector.Vector[Site];
    targets: std.collections.vector.Vector[u32];
    blocks:  std.collections.vector.Vector[u32];
}
```

the edges a flaw is mended by moving

| Field | Type | |
| :--- | :--- | :--- |
| `edges` | `std.collections.vector.Vector[Site]` | the edges to move |
| `targets` | `std.collections.vector.Vector[u32]` | the blocks they enter, each once, in the order a dispatch tests them: by first edge, and a tangle's entries in reverse postorder |
| `blocks` | `std.collections.vector.Vector[u32]` | a tangle's blocks, and otherwise the blocks whose branches choose among the edges |

### Mending

```mach
pub rec Mending {
    flaw: Flaw;
    work: Work;
}
```

a flaw and the edges it is mended by

| Field | Type | |
| :--- | :--- | :--- |
| `flaw` | `Flaw` | the flaw |
| `work` | `Work` | its edges, targets and blocks, empty for a twin, which names its one edge itself |

## Functions

### dnit

```mach
pub fun dnit(list: *std.collections.vector.Vector[Mending]) err[std.allocator.Error]
```

give back the storage of a list of flaws

| Parameter | |
| :--- | :--- |
| `list` | the flaws, left empty |
| **returns** | ok, or the first refusal |

### clear

```mach
pub fun clear(list: *std.collections.vector.Vector[Mending]) err[std.allocator.Error]
```

empty a list of flaws, giving back the storage of their work and keeping its own

| Parameter | |
| :--- | :--- |
| `list` | the flaws |
| **returns** | ok, or the first refusal |

### why

```mach
pub fun why(f: Flaw) str
```

what a flaw is, in a few words

### find

```mach
pub fun find(a: *std.allocator.Allocator, g: *Graph, d: *Dominance, l: *Loops, apart: Slice[bool], flaws: *std.collections.vector.Vector[Mending], s: *Structure) err[std.allocator.Error]
```

the structure of a graph, or the first flaw that keeps it from having one and those that may be mended with it, each
of which stands as it is found once the ones before it are mended: every twin, or one tangle, or every loop of more
than one latch, or the loops and selections the walk finds unsettled, a construct ahead of those in its arms and past
it. an unsettled loop's own body is not read, and the walk stops where what follows a flaw is not known until it is
mended

| Parameter | |
| :--- | :--- |
| `a` | the allocator the walk's storage takes |
| `g` | the graph |
| `d` | its dominance |
| `l` | its loops |
| `apart` | per block, whether it must stay out of a loop it follows, empty where none must |
| `flaws` | an empty list, given the flaws in the order found, none when the graph is structured |
| `s` | an empty structure, filled with the regions when no flaw is found |
| **returns** | ok, or the allocator's refusal |

