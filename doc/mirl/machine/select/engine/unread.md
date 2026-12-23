[mirl](../../../README.md) / [machine](../../README.md) / [select](../README.md) / [engine](README.md) / **unread**

# mirl.machine.select.engine.unread

finding the instructions whose results nothing reads, before any is chosen for, so no code is made for them

Source: [`src/machine/select/engine/unread.mach`](../../../../../src/machine/select/engine/unread.mach)

| Functions | |
| :--- | :--- |
| [`mark_unread`](#mark_unread) | mark every instruction that computes values nothing reads (`State.unread`), so no code is made for it: one that may go (`droppable`) and whose every read is by another so marked, as a comparison only an unread extension of its mask reads |

---

## Functions

### mark_unread

```mach
pub fun mark_unread(st: *State) err[*Error]
```

mark every instruction that computes values nothing reads (`State.unread`), so no code is made for it: one that may
go (`droppable`) and whose every read is by another so marked, as a comparison only an unread extension of its mask
reads. each instruction is marked once and each read of it counted once, so the cost is linear in the function

| Parameter | |
| :--- | :--- |
| `st` | the selection, whose `unread` is filled |
| **returns** | ok, or why the room for the marks could not be made |

