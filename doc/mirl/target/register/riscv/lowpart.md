[mirl](../../../README.md) / [target](../../README.md) / [register](../README.md) / [riscv](README.md) / **lowpart**

# mirl.target.register.riscv.lowpart

risc-v's addresses in two halves: auipc, or lui where the address is absolute, forms the high part and addi the low
twelve bits, which a load takes as its offset in the i layout and a store in the s layout

Source: [`src/target/register/riscv/lowpart.mach`](../../../../../src/target/register/riscv/lowpart.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `LOW_PARTS` | `LowParts` | `LowParts{...}` | risc-v's low parts |

