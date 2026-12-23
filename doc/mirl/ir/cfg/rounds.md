[mirl](../../README.md) / [ir](../README.md) / [cfg](README.md) / **rounds**

# mirl.ir.cfg.rounds

the nodes a dataflow visits again, in the order rounds over all of them would reach them

a dataflow that sweeps its nodes in a fixed order, round after round until a
round changes nothing, visits again every node whose input did not change,
and when its meet is a semilattice's such a visit only gives the node's
successors what they already hold. this visits only the nodes whose input
changed since their last visit, in the order the rounds would: a node marked
while the sweep stands at an earlier position is visited later in this round,
one marked at or before it in the next round. so each node runs from the
input the rounds would give it, and the dataflow reaches the fixed point the
rounds reach, at the cost of a visit per change of a node's input and
O(log n) per mark, not the whole order per round. positions are the places
of the sweep's order, 0 to count - 1, which the dataflow maps to its nodes.

taking the earliest changed position instead (`earliest`), the sweep goes
back as soon as a node behind it changes. over an order that keeps each
loop's nodes together from its header on and every other edge forward, a
loop then settles before any node past its exits is visited, so a node
outside every loop is visited once its predecessors are settled, and a
change does not sweep on through the rest of the order once per loop it
leaves. a dataflow whose fixed point does not hang on the order it visits
its nodes in reaches the same one.

Source: [`src/ir/cfg/rounds.mach`](../../../../src/ir/cfg/rounds.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Rounds`](#rounds) | `rec` | the positions whose input changed since their last visit |

| Functions | |
| :--- | :--- |
| [`init`](#init) | no positions, holding no storage, visited in the order rounds would |
| [`earliest`](#earliest) | no positions, holding no storage, the earliest changed one visited first |
| [`dnit`](#dnit) | give back the storage |
| [`reset`](#reset) | `count` positions, none of them changed, the sweep before the first |
| [`mark`](#mark) | position `n`'s input changed |
| [`take`](#take) | the next position to visit, the sweep then standing at it, or none once no input changed |

---

## Types

### Rounds

```mach
pub rec Rounds {
    dirty: std.collections.vector.Vector[bool];
    round: std.collections.heap.Heap[u32, std.collections.heap.Min];
    next:  std.collections.vector.Vector[u32];
    at:    u32;
    least: bool;
}
```

the positions whose input changed since their last visit

| Field | Type | |
| :--- | :--- | :--- |
| `dirty` | `std.collections.vector.Vector[bool]` | whether each position's input changed since its last visit |
| `round` | `std.collections.heap.Heap[u32, std.collections.heap.Min]` | the changed positions after the one the sweep stands at, the least first |
| `next` | `std.collections.vector.Vector[u32]` | the changed positions at or before it, for the round after |
| `at` | `u32` | how many positions the sweep has passed, the one it stands at included, 0 before the first |
| `least` | `bool` | whether the earliest changed position is taken next, wherever the sweep stands |

## Functions

### init

```mach
pub fun init(a: *std.allocator.Allocator) Rounds
```

no positions, holding no storage, visited in the order rounds would

### earliest

```mach
pub fun earliest(a: *std.allocator.Allocator) Rounds
```

no positions, holding no storage, the earliest changed one visited first

### dnit

```mach
pub fun dnit(r: *Rounds) err[std.allocator.Error]
```

give back the storage

### reset

```mach
pub fun reset(r: *Rounds, count: u32) err[std.allocator.Error]
```

`count` positions, none of them changed, the sweep before the first

### mark

```mach
pub fun mark(r: *Rounds, n: u32) err[std.allocator.Error]
```

position `n`'s input changed

### take

```mach
pub fun take(r: *Rounds) res[opt[u32], std.allocator.Error]
```

the next position to visit, the sweep then standing at it, or none once no input changed

