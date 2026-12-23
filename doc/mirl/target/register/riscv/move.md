[mirl](../../../README.md) / [target](../../README.md) / [register](../README.md) / [riscv](README.md) / **move**

# mirl.target.register.riscv.move

the RISC-V moves: the whole value of one register into another of its class

a general register moves by adding zero to it, at every width. a float
register moves by taking its own sign, at the width its storage takes
through the selection, so a selection of f, d or q admits the one row that
moves all of it. a vector register moves whole, and so does an aligned group
of two, four or eight of them, a register of vg2, vg4 or vg8, by vmv\<n>r.v.
the set has no exchange of two registers, so it states no swap, and a cycle
of groups goes through a free group of the same size. it states no move
between classes, since no copy selection places is one.

Source: [`src/target/register/riscv/move.mach`](../../../../../src/target/register/riscv/move.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `MOVES` | `Table` | `Table{...}` | the RISC-V moves |

