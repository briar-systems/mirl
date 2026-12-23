[mirl](../README.md) / [ir](README.md) / **block**

# mirl.ir.block

blocks: parameters in place of phi, and a list of instructions

a block declares parameters, and every edge into it passes one argument per
parameter. its predecessor list names the instruction of every such edge,
once per edge, so a change to its parameters reaches every argument list.
each instruction holds the run of value binding records standing just
before it, and the block the run at its end, so no instruction walk meets
them. an erased block keeps its record, so the ids given out stay valid.

Source: [`src/ir/block.mach`](../../../src/ir/block.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Predecessor`](#predecessor) | `rec` | an edge into a block: the instruction and the edge's position among its edges, so taking another edge out moves this one's entry by its own back-pointer |
| [`BlockData`](#blockdata) | `rec` | one block |

---

## Types

### Predecessor

```mach
pub rec Predecessor {
    instruction: Instruction;
    edge:        u32;
}
```

an edge into a block: the instruction and the edge's position among its
edges, so taking another edge out moves this one's entry by its own
back-pointer

| Field | Type | |
| :--- | :--- | :--- |
| `instruction` | `Instruction` | the instruction |
| `edge` | `u32` | the edge's position among the instruction's edges |

### BlockData

```mach
pub rec BlockData {
    parameters:   std.collections.vector.Vector[Value];
    first:        Instruction;
    last:         Instruction;
    predecessors: std.collections.vector.Vector[Predecessor];
    ending:       Run;
    erased:       bool;
    name:         opt[View];
}
```

one block

| Field | Type | |
| :--- | :--- | :--- |
| `parameters` | `std.collections.vector.Vector[Value]` | its parameters, in order |
| `first` | `Instruction` | the first instruction placed in it, `NO_INSTRUCTION` for none |
| `last` | `Instruction` | the last instruction placed in it, `NO_INSTRUCTION` for none |
| `predecessors` | `std.collections.vector.Vector[Predecessor]` | every edge into it. each edge holds the position of its entry and each entry the edge, and an entry taken out takes the last one in its place, so the order is the edits' and means nothing |
| `ending` | `Run` | the value binding records at its end, after its last instruction |
| `erased` | `bool` | taken out of the body, with no edge into it, no instruction and no parameter in use |
| `name` | `opt[View]` | the name the text form prints it by, owned by its module, or none. it carries no meaning |

