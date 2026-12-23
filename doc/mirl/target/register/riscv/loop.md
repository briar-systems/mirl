[mirl](../../../README.md) / [target](../../README.md) / [register](../README.md) / [riscv](README.md) / **loop**

# mirl.target.register.riscv.loop

the RISC-V loops: the read-modify-writes no instruction does, each a
load-reserved and store-conditional pair, or with Zacas a compare and swap

a body of a reserved pair is the pair and the base integer instructions
between them, with no load, store or taken backward branch inside the
reserved region but the body's own branch back, so it keeps the forward
progress rules of the A extension, which LLSC states and the loop check
holds every body to. a loop takes the aq and rl bits of its load reserved
and of its store conditional as two parameters, which the rule selecting it
maps from the ir's ordering, so one loop serves every ordering. a store
conditional writes 0 to its destination when it stores, so the body runs
again while that register is nonzero.

a body of a compare and swap, for a selection with Zacas and no Zalrsc, is
one amocas and the base integer instructions around it, which CAS states.
the value held is loaded plainly before the body, the swap expects it and
gives the value it found in the same register, and the body runs again
while that is not the one expected. the aq and rl bits of the swap are one
parameter, as an amo's are.

an operation on a field narrower than a word, an i8 or i16 with no direct
narrow instruction admitted, works on the aligned word holding it. every
such loop shares its operand positions, the steps that find the field and
the steps that give it back:

  0  the word held, then the field it held, sign extended, written
  1  the address of the field, read
  2  the operand, or the value a compare and exchange expects, read
  3  the width of the field in bits, a parameter
  4  the width of the register in bits, a parameter
  5  the aq and rl bits of the load reserved, or of the one word amo of a
     straight sequence, a parameter
  6  the aq and rl bits of the store conditional, a parameter a straight
     sequence, which has none, does not read
  7  the address of the aligned word, written
  8  the field's shift within the word, written
  9  the mask of the field within the word, written
 10  the operand shifted to the field and masked, written
 11  a scratch register, written
 12  a second scratch register of a minimum or maximum, or the value a
     compare and exchange stores, read

the shifts are by register, so a step's row is one row at either register
width, and the register width enters only as a parameter. the operand is
held sign extended, as every narrow integer is, and the field given back is
sign extended from its width.

Source: [`src/target/register/riscv/loop.mach`](../../../../../src/target/register/riscv/loop.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `LLSC` | `Constraint` | `Constraint{...}` |  |
| `CAS` | `Constraint` | `Constraint{...}` | a loop around one amocas of Zacas, the base integer rows of either width and base around it, which needs no guarantee of the core, so its bound of sixteen instructions is mirl's own, the same as the reserved pair's |
| `NAND_W` | `Loop` | `Loop{...}` | the and of the value held and the operand, inverted and stored, of a word |
| `NAND_D` | `Loop` | `Loop{...}` | the and of the value held and the operand, inverted and stored, of a doubleword |
| `CMPXCHG_W` | `Loop` | `Loop{...}` | a word stored only where the one held is the one expected, which leaves the body for the block after it as soon as they differ |
| `CMPXCHG_D` | `Loop` | `Loop{...}` | a doubleword stored only where the one held is the one expected |
| `CAS_NAND_W` | `Loop` | `Loop{...}` | the and of the value held and the operand, inverted and swapped in, of a word |
| `CAS_NAND_D` | `Loop` | `Loop{...}` | the and of the value held and the operand, inverted and swapped in, of a doubleword |
| `RESERVED_ADD_W` | `Loop` | `Loop{...}` | the sum of the value held and the operand stored by a reserved pair, of a word |
| `RESERVED_XCHG_W` | `Loop` | `Loop{...}` | the operand of the value held and the operand stored by a reserved pair, of a word |
| `RESERVED_AND_W` | `Loop` | `Loop{...}` | the and of the value held and the operand stored by a reserved pair, of a word |
| `RESERVED_OR_W` | `Loop` | `Loop{...}` | the or of the value held and the operand stored by a reserved pair, of a word |
| `RESERVED_XOR_W` | `Loop` | `Loop{...}` | the exclusive or of the value held and the operand stored by a reserved pair, of a word |
| `RESERVED_SMAX_W` | `Loop` | `Loop{...}` | the signed greater of the value held and the operand stored by a reserved pair, of a word |
| `RESERVED_SMIN_W` | `Loop` | `Loop{...}` | the signed lesser of the value held and the operand stored by a reserved pair, of a word |
| `RESERVED_UMAX_W` | `Loop` | `Loop{...}` | the unsigned greater of the value held and the operand stored by a reserved pair, of a word |
| `RESERVED_UMIN_W` | `Loop` | `Loop{...}` | the unsigned lesser of the value held and the operand stored by a reserved pair, of a word |
| `RESERVED_ADD_D` | `Loop` | `Loop{...}` | the sum of the value held and the operand stored by a reserved pair, of a doubleword |
| `RESERVED_XCHG_D` | `Loop` | `Loop{...}` | the operand of the value held and the operand stored by a reserved pair, of a doubleword |
| `RESERVED_AND_D` | `Loop` | `Loop{...}` | the and of the value held and the operand stored by a reserved pair, of a doubleword |
| `RESERVED_OR_D` | `Loop` | `Loop{...}` | the or of the value held and the operand stored by a reserved pair, of a doubleword |
| `RESERVED_XOR_D` | `Loop` | `Loop{...}` | the exclusive or of the value held and the operand stored by a reserved pair, of a doubleword |
| `RESERVED_SMAX_D` | `Loop` | `Loop{...}` | the signed greater of the value held and the operand stored by a reserved pair, of a doubleword |
| `RESERVED_SMIN_D` | `Loop` | `Loop{...}` | the signed lesser of the value held and the operand stored by a reserved pair, of a doubleword |
| `RESERVED_UMAX_D` | `Loop` | `Loop{...}` | the unsigned greater of the value held and the operand stored by a reserved pair, of a doubleword |
| `RESERVED_UMIN_D` | `Loop` | `Loop{...}` | the unsigned lesser of the value held and the operand stored by a reserved pair, of a doubleword |
| `RESERVED_SUB_W` | `Loop` | `Loop{...}` | the value held less the operand stored by a reserved pair, of a word |
| `RESERVED_SUB_D` | `Loop` | `Loop{...}` | the value held less the operand stored by a reserved pair, of a doubleword |
| `FIELD_XCHG` | `Loop` | `Loop{...}` | the operand stored to a field |
| `FIELD_ADD` | `Loop` | `Loop{...}` | the sum of the field and the operand stored to it |
| `FIELD_SUB` | `Loop` | `Loop{...}` | the field less the operand stored to it |
| `FIELD_NAND` | `Loop` | `Loop{...}` | the and of the field and the operand, inverted, stored to it |
| `FIELD_UMAX` | `Loop` | `Loop{...}` | the unsigned greater of the field and the operand stored to it |
| `FIELD_UMIN` | `Loop` | `Loop{...}` | the unsigned lesser of the field and the operand stored to it |
| `FIELD_SMAX` | `Loop` | `Loop{...}` | the signed greater of the field and the operand stored to it |
| `FIELD_SMIN` | `Loop` | `Loop{...}` | the signed lesser of the field and the operand stored to it |
| `FIELD_CMPXCHG` | `Loop` | `Loop{...}` | the value at position 12 stored to the field only where the field holds the one expected, leaving the body as soon as it does not |
| `FIELD_AND` | `Loop` | `Loop{...}` | the and of the field and the operand by one and of the word, a straight sequence |
| `FIELD_OR` | `Loop` | `Loop{...}` | the or of the field and the operand by one or of the word, a straight sequence |
| `FIELD_XOR` | `Loop` | `Loop{...}` | the exclusive or of the field and the operand by one of the word, a straight sequence |
| `RESERVED_FIELD_AND` | `Loop` | `Loop{...}` | the and of the field and the operand stored to it by a reserved pair |
| `RESERVED_FIELD_OR` | `Loop` | `Loop{...}` | the or of the field and the operand stored to it by a reserved pair |
| `RESERVED_FIELD_XOR` | `Loop` | `Loop{...}` | the exclusive or of the field and the operand stored to it by a reserved pair |
| `SWAPPED_FIELD_XCHG` | `Loop` | `Loop{...}` | the operand stored to a field, by a compare and swap of its word |
| `SWAPPED_FIELD_ADD` | `Loop` | `Loop{...}` | the sum of the field and the operand stored to it, by a compare and swap of its word |
| `SWAPPED_FIELD_SUB` | `Loop` | `Loop{...}` | the field less the operand stored to it, by a compare and swap of its word |
| `SWAPPED_FIELD_NAND` | `Loop` | `Loop{...}` | the and of the field and the operand, inverted, stored to it, by a compare and swap of its word |
| `SWAPPED_FIELD_UMAX` | `Loop` | `Loop{...}` | the unsigned greater of the field and the operand stored to it, by a compare and swap of its word |
| `SWAPPED_FIELD_UMIN` | `Loop` | `Loop{...}` | the unsigned lesser of the field and the operand stored to it, by a compare and swap of its word |
| `SWAPPED_FIELD_SMAX` | `Loop` | `Loop{...}` | the signed greater of the field and the operand stored to it, by a compare and swap of its word |
| `SWAPPED_FIELD_SMIN` | `Loop` | `Loop{...}` | the signed lesser of the field and the operand stored to it, by a compare and swap of its word |
| `SWAPPED_FIELD_CMPXCHG` | `Loop` | `Loop{...}` | the value at position 12 stored to the field only where the field holds the one expected, by a compare and swap of its word |
| `LOOPS` | `Loops` | `Loops{...}` | the RISC-V loops |

