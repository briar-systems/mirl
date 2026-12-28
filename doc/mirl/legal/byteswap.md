[mirl](../README.md) / [legal](README.md) / **byteswap**

# mirl.legal.byteswap

byte swaps of a single byte, taken out

a swap of an integer of eight bits, or of a vector of them, reverses one byte, so it is its operand on every target
and no target computes one. every family runs the pass ahead of its legalisations of vectors and widths, so none of
them splits or widens a swap that does nothing.

the swap's readers read its operand instead, so nothing is computed and nothing is timed, and what was secret of the
result is secret as the operand is. the pass keeps constant time.

Source: [`src/legal/byteswap.mach`](../../../src/legal/byteswap.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `BYTE_SWAPS` | `Pass` | `Pass{...}` | the pass: it takes out swaps of one byte and never touches an edge or a block |

