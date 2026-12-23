[mirl](../../../README.md) / [target](../../README.md) / [register](../README.md) / [aarch64](README.md) / **move**

# mirl.target.register.aarch64.move

the aarch64 moves: the whole value of one register into another of its class

an x register moves by or-ing it into the zero register, the form a core may
rename away. the stack pointer is a class of its own that no copy names, and
the frame code adds to it. a v register moves whole by or-ing it with itself,
so a float in its s or d view and a vector move alike, and z and p, under sve,
the same way at the vector length. the set has no exchange of two registers,
so it states no swap, and no copy selection places is a move between classes.

Source: [`src/target/register/aarch64/move.mach`](../../../../../src/target/register/aarch64/move.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `MOVES` | `Table` | `Table{...}` | the aarch64 moves |

