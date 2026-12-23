[mirl](../../../README.md) / [target](../../README.md) / [register](../README.md) / [riscv](README.md) / **frame**

# mirl.target.register.riscv.frame

the RISC-V frame code: the instructions of each move the frame makes

an offset of twelve signed bits is an immediate. a larger one up to 31 bits
is built with lui and addi in the scratch register, or in the destination
when it is not the source and not the stack pointer, whose value a signal
must always find valid. a load or store is the row of the width the frame
code's binding chose for the register and the slot's size, from the widths
below: the base loads and stores of x at each size, f's at each float
width, and the whole register load and store of v and of its aligned
groups of two, four and eight, the tuple classes vg2, vg4 and vg8, which
take their address in a register alone, so an offset is added into the
scratch first. a group's slot is its registers' storage together, scaled as
vlen is, so vs\<n>r.v and vl\<n>re8.v move all of it.

an offset that scales is formed through the register masc names on the
scale's quantity as measuring it, vlenb for the v registers' vlen: `csrrs`
reads it, its system register at the row's id position, and the bytes it
reads are scaled by the offset's share of each, negated below the base, and
the fixed part is added after. a share that is a power of two is one shift
of the temporary. any other is a sum of powers of two, the value read into
a second register of the scratches and shifted up to each set bit in turn,
each added into the temporary, so it takes no multiply. a fixed part past
twelve bits is built in that second register, or in the temporary once the
scaled part is added out of it, and added. an offset that
needs a second register where the scratches hold none is refused `reach`.

Source: [`src/target/register/riscv/frame.mach`](../../../../../src/target/register/riscv/frame.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `FRAME` | `Code` | `Code{...}` | the RISC-V frame code |

