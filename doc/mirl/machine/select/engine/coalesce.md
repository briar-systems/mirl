[mirl](../../../README.md) / [machine](../../README.md) / [select](../README.md) / [engine](README.md) / **coalesce**

# mirl.machine.select.engine.coalesce

coalescing block parameters before an edge's parallel assignment is ordered

ordering two parallel assignments between distinct sets of registers can
make a destination interfere with every source still to be read on either
edge. give the parameters one virtual register where they can share. the
order then follows the registers, including where a cycle needs a save.
the allocator can spill any of them, the save included, as ordinary copies

Source: [`src/machine/select/engine/coalesce.mach`](../../../../../src/machine/select/engine/coalesce.mach)

| Functions | |
| :--- | :--- |
| [`coalesce`](#coalesce) | give each ring one virtual register before ordering any edge's copies |

---

## Functions

### coalesce

```mach
pub fun coalesce(st: *State, stale: *std.collections.vector.Vector[bool]) err[*Error]
```

give each ring one virtual register before ordering any edge's copies

| Parameter | |
| :--- | :--- |
| `st` | the selection, whose register map takes the assignments |
| `stale` | receives flags for ir records that may read a different value, empty where none can |
| **returns** | ok, or why an analysis or a register was refused |

