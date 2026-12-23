[mirl](../README.md) / [machine](README.md) / **view**

# mirl.machine.view

the graph view of a machine function

a node per block, numbered as the blocks are, the first block the entry, and
an edge for every block operand of every instruction placed in a block. the
analyses of mirl.ir.cfg read it unchanged.

Source: [`src/machine/view.mach`](../../../src/machine/view.mach)

| Functions | |
| :--- | :--- |
| [`of`](#of) | the graph of a function's blocks, valid until its blocks next change |

---

## Functions

### of

```mach
pub fun of(a: *std.allocator.Allocator, blocks: Slice[BlockData], instructions: Slice[InstructionData]) res[Graph, std.allocator.Error]
```

the graph of a function's blocks, valid until its blocks next change

| Parameter | |
| :--- | :--- |
| `a` | the allocator the graph takes |
| `blocks` | the function's blocks |
| `instructions` | the function's instructions |
| **returns** | its graph, or the allocator's refusal |

