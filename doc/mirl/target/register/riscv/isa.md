[mirl](../../../README.md) / [target](../../README.md) / [register](../README.md) / [riscv](README.md) / **isa**

# mirl.target.register.riscv.isa

what mirl writes for RISC-V, one of each for RV32 and RV64: the selection
table, the frame code, the moves and the loops its record in
mirl.target.register.isa joins to masc's set

the table names the masc rows it emits, guards on the target's declared
register width and on the extensions masc admits for a row, and states
which operations it leaves to a legalisation that comes before selection.
its loops, in mirl.target.register.riscv.loop, are the read-modify-writes no
instruction does, which its rules select to.

Source: [`src/target/register/riscv/isa.mach`](../../../../../src/target/register/riscv/isa.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `RELAXING` | `Relaxing` | `Relaxing{...}` | the relax mode of masc's set, whose relax value marks each relocation the linker may relax with R_RISCV_RELAX and whose norelax value marks none |

