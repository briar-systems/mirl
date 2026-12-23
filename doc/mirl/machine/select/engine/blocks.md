[mirl](../../../README.md) / [machine](../../README.md) / [select](../README.md) / [engine](README.md) / **blocks**

# mirl.machine.select.engine.blocks

emitting the plan of a block, one instruction after the other, and the edges that leave it

Source: [`src/machine/select/engine/blocks.mach`](../../../../../src/machine/select/engine/blocks.mach)

Uses types from [`mirl.ir.id`](../../../ir/id.md).

| Functions | |
| :--- | :--- |
| [`emit_block`](#emit_block) | emit the instructions of an ir block in order, each as its plan says |

---

## Functions

### emit_block

```mach
pub fun emit_block(st: *State, k: mirl.ir.id.Block) err[*Error]
```

emit the instructions of an ir block in order, each as its plan says

| Parameter | |
| :--- | :--- |
| `st` | the selection |
| `k` | the block |
| **returns** | ok, or why an instruction was refused |

