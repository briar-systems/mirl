[mirl](../../../README.md) / [machine](../../README.md) / [select](../README.md) / [engine](README.md) / **choose**

# mirl.machine.select.engine.choose

choosing how each instruction of a block is made

`choose_block` walks a block from its last instruction to its first, so a later match has covered what it reads before
an earlier instruction is chosen for. an instruction is made by a rule of the table or in one of the ways of `Making`
no table states, and `unruled` alone tells which. one that every reader makes for itself, as a match that repeats it or
an access that names its slot, is consumed and gets no code where it stands.

Source: [`src/machine/select/engine/choose.mach`](../../../../../src/machine/select/engine/choose.mach)

Uses types from [`mirl.ir.id`](../../../ir/id.md).

| Functions | |
| :--- | :--- |
| [`choose_block`](#choose_block) | plan how every instruction of an ir block is made, its last first: by the rule chosen for it, or as `unruled` says where no rule makes it |

---

## Functions

### choose_block

```mach
pub fun choose_block(st: *State, k: mirl.ir.id.Block) err[*Error]
```

plan how every instruction of an ir block is made, its last first: by the rule chosen for it, or as `unruled` says
where no rule makes it

| Parameter | |
| :--- | :--- |
| `st` | the selection, whose plan becomes the block's |
| `k` | the block |
| **returns** | ok, or why an instruction no rule takes, or a division left untested, is refused |

