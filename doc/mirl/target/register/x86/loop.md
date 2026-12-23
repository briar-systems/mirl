[mirl](../../../README.md) / [target](../../README.md) / [register](../README.md) / [x86](README.md) / **loop**

# mirl.target.register.x86.loop

the x86-64 loops: the read-modify-writes no locked instruction does, each
a compare and swap retried until it stores

x86 has a locked add, exchange and compare and exchange, which the rules
select as they stand, and no locked and, or, exclusive or, nand, minimum or
maximum that gives the value held before. each is a loop around lock
cmpxchg: the value held is loaded into the accumulator before the body, the
body computes the value to store from it in a scratch register and swaps,
and cmpxchg, which loads the value it found into the accumulator when the
swap fails, clears zf then, so the body runs again while zf is clear. the
value held before is the accumulator after the body. every loop shares its
operand positions:

  0  the value held before, written
  1  the address, read
  2  the operand, read
  3  a scratch register, the value stored, written

a field of 8 or 16 bits is swapped at its own width, so no loop works on a
word around it. the steps between the load and the swap are the general
instructions of the width rows, which the plain atoms admit, and the swap is
one of them too, so a body is one access, the swap, around rows that touch
no memory, which CAS states.

Source: [`src/target/register/x86/loop.mach`](../../../../../src/target/register/x86/loop.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `CAS` | `Constraint` | `Constraint{...}` |  |
| `AND_8` | `Loop` | `Loop{...}` | the and of the value held and the operand, of 8 bits |
| `OR_8` | `Loop` | `Loop{...}` | the or of the value held and the operand, of 8 bits |
| `XOR_8` | `Loop` | `Loop{...}` | the exclusive or of the value held and the operand, of 8 bits |
| `NAND_8` | `Loop` | `Loop{...}` | the and of the value held and the operand, inverted, of 8 bits |
| `SMAX_8` | `Loop` | `Loop{...}` | the greater of the value held and the operand, signed, of 8 bits |
| `SMIN_8` | `Loop` | `Loop{...}` | the lesser of the value held and the operand, signed, of 8 bits |
| `UMAX_8` | `Loop` | `Loop{...}` | the greater of the value held and the operand, unsigned, of 8 bits |
| `UMIN_8` | `Loop` | `Loop{...}` | the lesser of the value held and the operand, unsigned, of 8 bits |
| `AND_16` | `Loop` | `Loop{...}` | the and of the value held and the operand, of 16 bits |
| `OR_16` | `Loop` | `Loop{...}` | the or of the value held and the operand, of 16 bits |
| `XOR_16` | `Loop` | `Loop{...}` | the exclusive or of the value held and the operand, of 16 bits |
| `NAND_16` | `Loop` | `Loop{...}` | the and of the value held and the operand, inverted, of 16 bits |
| `SMAX_16` | `Loop` | `Loop{...}` | the greater of the value held and the operand, signed, of 16 bits |
| `SMIN_16` | `Loop` | `Loop{...}` | the lesser of the value held and the operand, signed, of 16 bits |
| `UMAX_16` | `Loop` | `Loop{...}` | the greater of the value held and the operand, unsigned, of 16 bits |
| `UMIN_16` | `Loop` | `Loop{...}` | the lesser of the value held and the operand, unsigned, of 16 bits |
| `AND_32` | `Loop` | `Loop{...}` | the and of the value held and the operand, of 32 bits |
| `OR_32` | `Loop` | `Loop{...}` | the or of the value held and the operand, of 32 bits |
| `XOR_32` | `Loop` | `Loop{...}` | the exclusive or of the value held and the operand, of 32 bits |
| `NAND_32` | `Loop` | `Loop{...}` | the and of the value held and the operand, inverted, of 32 bits |
| `SMAX_32` | `Loop` | `Loop{...}` | the greater of the value held and the operand, signed, of 32 bits |
| `SMIN_32` | `Loop` | `Loop{...}` | the lesser of the value held and the operand, signed, of 32 bits |
| `UMAX_32` | `Loop` | `Loop{...}` | the greater of the value held and the operand, unsigned, of 32 bits |
| `UMIN_32` | `Loop` | `Loop{...}` | the lesser of the value held and the operand, unsigned, of 32 bits |
| `AND_64` | `Loop` | `Loop{...}` | the and of the value held and the operand, of 64 bits |
| `OR_64` | `Loop` | `Loop{...}` | the or of the value held and the operand, of 64 bits |
| `XOR_64` | `Loop` | `Loop{...}` | the exclusive or of the value held and the operand, of 64 bits |
| `NAND_64` | `Loop` | `Loop{...}` | the and of the value held and the operand, inverted, of 64 bits |
| `SMAX_64` | `Loop` | `Loop{...}` | the greater of the value held and the operand, signed, of 64 bits |
| `SMIN_64` | `Loop` | `Loop{...}` | the lesser of the value held and the operand, signed, of 64 bits |
| `UMAX_64` | `Loop` | `Loop{...}` | the greater of the value held and the operand, unsigned, of 64 bits |
| `UMIN_64` | `Loop` | `Loop{...}` | the lesser of the value held and the operand, unsigned, of 64 bits |
| `LOOPS` | `Loops` | `Loops{...}` | the x86-64 loops |

