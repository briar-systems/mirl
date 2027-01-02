[mirl](../../../README.md) / [machine](../../README.md) / [alloc](../README.md) / [scan](README.md) / **earn**

# mirl.machine.alloc.scan.earn

whether each preserved register a round uses earns its save: once the round has placed every value and carries none in
pieces that it did not already, the values placed in one register are weighed together against the save and the
restore the frame makes for it. a value saves its stores and loads there, less the moves that stay because it is kept.
a register that earns less is given up, and the next round carries its values in pieces. that round starts over from
this decision alone (`plan.restart`), as the values spilled until then were spilled while these held their registers.

the walk places one value at a time and can not ask this, as it does not know then which values will share the
register after this one, nor at which locations the other ends of its copies will lie.

Source: [`src/machine/alloc/scan/earn.mach`](../../../../../src/machine/alloc/scan/earn.mach)

| Functions | |
| :--- | :--- |
| [`close_saves`](#close_saves) | give up the preserved registers whose values save less by being kept in them than the saves and restores that go with them cost |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `UNUSED` | `u8` | `0` | a preserved register nothing of the round uses |
| `OFFERED` | `u8` | `1` | one whose every value may be carried in pieces |
| `HELD` | `u8` | `2` | one the frame saves whatever becomes of the values placed in it |

## Functions

### close_saves

```mach
pub fun close_saves(s: *Scan) err[Error]
```

give up the preserved registers whose values save less by being kept in them than the saves and restores that go with
them cost

| Parameter | |
| :--- | :--- |
| `s` | the scan, every bundle placed |
| **returns** | ok, or why a value could not be carried in pieces |

