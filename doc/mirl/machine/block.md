[mirl](../README.md) / [machine](README.md) / **block**

# mirl.machine.block

machine blocks: a list of instructions in order

before block layout every successor of a block is a block operand of one of
its instructions, so a conditional branch is followed by a jump, or by the
rest of its block as a jump table's bounds check is, and layout removes a
jump to the block after it. a jump table names the targets of the indirect
jump before it as its block operands.

Source: [`src/machine/block.mach`](../../../src/machine/block.mach)

| Type | | |
| :--- | :--- | :--- |
| [`BlockData`](#blockdata) | `rec` | one block |

---

## Types

### BlockData

```mach
pub rec BlockData {
    instructions: std.collections.vector.Vector[Instruction];
}
```

one block

| Field | Type | |
| :--- | :--- | :--- |
| `instructions` | `std.collections.vector.Vector[Instruction]` | the instructions placed in it, in order |

