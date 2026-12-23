[mirl](../README.md) / [debug](README.md) / **rows**

# mirl.debug.rows

the debug producer rows: the kinds of location a producer of `Where` writes

the dwarf producer admits each location through its row before it writes
one, so a kind the row does not state is refused, never approximated.

Source: [`src/debug/rows.mach`](../../../src/debug/rows.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `DWARF` | `Producer` | `Producer{...}` | dwarf 5: registers, frame slots, constants and pieces, and the webassembly local and operand stack locations |

