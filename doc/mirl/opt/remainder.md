[mirl](../README.md) / [opt](README.md) / **remainder**

# mirl.opt.remainder

a remainder whose quotient is made too read from that quotient

a division and a remainder of the same operands, both signed or both
unsigned, are one machine division each, and the remainder is the dividend
less the quotient times the divisor. so where a quotient dominates a
remainder the remainder becomes that multiply and subtract, and where the
remainder dominates the quotient the quotient first moves up to it. each
traps for exactly the operands the other does, so a quotient made at the
remainder's place traps where the remainder did. a pair neither of which
dominates the other stays as it is, since no path need run both.

it runs past the last merging of the neutral rows, so equal operands are
one value, and past every row that reads a remainder as a remainder.

a division marked kept or volatile, or in a function that requires constant
time marked secret or of a secret operand, is left alone. the pass adds no
branch, no memory access and no edge, so it keeps constant time.

Source: [`src/opt/remainder.mach`](../../../src/opt/remainder.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `REMAINDER` | `Pass` | `Pass{...}` | the pass: it rewrites instructions in place and moves divisions up, never an edge |

