[mirl](../../../README.md) / [target](../../README.md) / [register](../README.md) / [aarch64](README.md) / **loop**

# mirl.target.register.aarch64.loop

the aarch64 loops: the read-modify-writes the base set has no instruction
for, each an exclusive pair, selected where lse is not admitted

a body opens with the load-acquire exclusive, computes the value to store
with the base integer rows, stores it with the store-release exclusive and
runs again while the store reports it failed, its status register nonzero.
no load, store or taken branch stands between the pair but a compare and
exchange's branch out, so the body keeps the architecture's rules for an
exclusive monitor's forward progress (arm arm, "load-exclusive and
store-exclusive instruction usage restrictions"), which LLSC states and the
loop check holds every body to. the acquire and release forms serve every
ordering of the ir, the strongest of them included.

a byte and a halfword have exclusives of their own, so no loop works on a
field of a word. a minimum or maximum of a narrow value compares the low
bits alone, extended as the order reads them, and the value it keeps is
the one held or the operand whole, whose low bits the store writes.

every read-modify-write shares its operand positions:

  0  the value held, written
  1  the address, read
  2  the operand, read
  3  the value stored, written
  4  the status of the store, written

and a compare and exchange its own:

  0  the value held, written
  1  the address, read
  2  the value expected, read
  3  the value stored where it is held, read
  4  the status of the store, written

and a compare and exchange of two words, low word first, its own again:

  0, 1  the words held, written
  2     the address, read
  3, 4  the words expected, read
  5, 6  the words stored where they are held, read
  7, 8  the words stored, written
  9     the status of the store, written

an exclusive pair of two words is single-copy atomic only where its store
succeeds (arm arm, "ldxp"), so that loop stores in every case: the desired
words where the words held are the expected ones and the words held again
otherwise, chosen by csel after a compare and ccmp, and has no branch out.

Source: [`src/target/register/aarch64/loop.mach`](../../../../../src/target/register/aarch64/loop.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `LLSC` | `Constraint` | `Constraint{...}` | the exclusive pair and the base integer rows, sixteen instructions at most, a bound of mirl's own since the architecture states none |
| `ADD_B` | `Loop` | `Loop{...}` | the sum of the value held and the operand stored, of 8 bits |
| `SUB_B` | `Loop` | `Loop{...}` | the difference of the value held and the operand stored, of 8 bits |
| `AND_B` | `Loop` | `Loop{...}` | the and of the value held and the operand stored, of 8 bits |
| `OR_B` | `Loop` | `Loop{...}` | the or of the value held and the operand stored, of 8 bits |
| `XOR_B` | `Loop` | `Loop{...}` | the exclusive or of the value held and the operand stored, of 8 bits |
| `NAND_B` | `Loop` | `Loop{...}` | the and inverted of the value held and the operand stored, of 8 bits |
| `XCHG_B` | `Loop` | `Loop{...}` | the operand of the value held and the operand stored, of 8 bits |
| `SMAX_B` | `Loop` | `Loop{...}` | the signed greater of the value held and the operand stored, of 8 bits |
| `SMIN_B` | `Loop` | `Loop{...}` | the signed lesser of the value held and the operand stored, of 8 bits |
| `UMAX_B` | `Loop` | `Loop{...}` | the unsigned greater of the value held and the operand stored, of 8 bits |
| `UMIN_B` | `Loop` | `Loop{...}` | the unsigned lesser of the value held and the operand stored, of 8 bits |
| `CMPXCHG_B` | `Loop` | `Loop{...}` | the value stored only where the one held is the one expected, of 8 bits, leaving as soon as they differ |
| `ADD_H` | `Loop` | `Loop{...}` | the sum of the value held and the operand stored, of 16 bits |
| `SUB_H` | `Loop` | `Loop{...}` | the difference of the value held and the operand stored, of 16 bits |
| `AND_H` | `Loop` | `Loop{...}` | the and of the value held and the operand stored, of 16 bits |
| `OR_H` | `Loop` | `Loop{...}` | the or of the value held and the operand stored, of 16 bits |
| `XOR_H` | `Loop` | `Loop{...}` | the exclusive or of the value held and the operand stored, of 16 bits |
| `NAND_H` | `Loop` | `Loop{...}` | the and inverted of the value held and the operand stored, of 16 bits |
| `XCHG_H` | `Loop` | `Loop{...}` | the operand of the value held and the operand stored, of 16 bits |
| `SMAX_H` | `Loop` | `Loop{...}` | the signed greater of the value held and the operand stored, of 16 bits |
| `SMIN_H` | `Loop` | `Loop{...}` | the signed lesser of the value held and the operand stored, of 16 bits |
| `UMAX_H` | `Loop` | `Loop{...}` | the unsigned greater of the value held and the operand stored, of 16 bits |
| `UMIN_H` | `Loop` | `Loop{...}` | the unsigned lesser of the value held and the operand stored, of 16 bits |
| `CMPXCHG_H` | `Loop` | `Loop{...}` | the value stored only where the one held is the one expected, of 16 bits, leaving as soon as they differ |
| `ADD_W` | `Loop` | `Loop{...}` | the sum of the value held and the operand stored, of 32 bits |
| `SUB_W` | `Loop` | `Loop{...}` | the difference of the value held and the operand stored, of 32 bits |
| `AND_W` | `Loop` | `Loop{...}` | the and of the value held and the operand stored, of 32 bits |
| `OR_W` | `Loop` | `Loop{...}` | the or of the value held and the operand stored, of 32 bits |
| `XOR_W` | `Loop` | `Loop{...}` | the exclusive or of the value held and the operand stored, of 32 bits |
| `NAND_W` | `Loop` | `Loop{...}` | the and inverted of the value held and the operand stored, of 32 bits |
| `XCHG_W` | `Loop` | `Loop{...}` | the operand of the value held and the operand stored, of 32 bits |
| `SMAX_W` | `Loop` | `Loop{...}` | the signed greater of the value held and the operand stored, of 32 bits |
| `SMIN_W` | `Loop` | `Loop{...}` | the signed lesser of the value held and the operand stored, of 32 bits |
| `UMAX_W` | `Loop` | `Loop{...}` | the unsigned greater of the value held and the operand stored, of 32 bits |
| `UMIN_W` | `Loop` | `Loop{...}` | the unsigned lesser of the value held and the operand stored, of 32 bits |
| `CMPXCHG_W` | `Loop` | `Loop{...}` | the value stored only where the one held is the one expected, of 32 bits, leaving as soon as they differ |
| `ADD_X` | `Loop` | `Loop{...}` | the sum of the value held and the operand stored, of 64 bits |
| `SUB_X` | `Loop` | `Loop{...}` | the difference of the value held and the operand stored, of 64 bits |
| `AND_X` | `Loop` | `Loop{...}` | the and of the value held and the operand stored, of 64 bits |
| `OR_X` | `Loop` | `Loop{...}` | the or of the value held and the operand stored, of 64 bits |
| `XOR_X` | `Loop` | `Loop{...}` | the exclusive or of the value held and the operand stored, of 64 bits |
| `NAND_X` | `Loop` | `Loop{...}` | the and inverted of the value held and the operand stored, of 64 bits |
| `XCHG_X` | `Loop` | `Loop{...}` | the operand of the value held and the operand stored, of 64 bits |
| `SMAX_X` | `Loop` | `Loop{...}` | the signed greater of the value held and the operand stored, of 64 bits |
| `SMIN_X` | `Loop` | `Loop{...}` | the signed lesser of the value held and the operand stored, of 64 bits |
| `UMAX_X` | `Loop` | `Loop{...}` | the unsigned greater of the value held and the operand stored, of 64 bits |
| `UMIN_X` | `Loop` | `Loop{...}` | the unsigned lesser of the value held and the operand stored, of 64 bits |
| `CMPXCHG_X` | `Loop` | `Loop{...}` | the value stored only where the one held is the one expected, of 64 bits, leaving as soon as they differ |
| `CMPXCHG_XP` | `Loop` | `Loop{...}` | the words stored where the two held are the two expected, of 64 bits each, and the words held stored again otherwise |
| `LOOPS` | `Loops` | `Loops{...}` | the aarch64 loops |

