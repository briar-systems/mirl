[mirl](../../../README.md) / [target](../../README.md) / [register](../README.md) / [riscv](README.md) / **vtype**

# mirl.target.register.riscv.vtype

how risc-v establishes its vector type and vector length

a vector instruction's register groups follow the vtype in force and it
runs over the vl in force, which vsetivli, vsetvli and vsetvl set, together
masc's configuration state (`masc.isa.riscv.config`). the configure stage
writes `vsetivli x0, n, vtype` for a length that fits its five bits,
`addi t, x0, n` and `vsetvli x0, t, vtype` for a longer one, and
`vsetvli t, x0, vtype` for vlmax, t a free register (unprivileged spec,
chapter "Vector Extension", section "vsetvli/vsetivli/vsetvl instructions":
rs1 = x0 with rd != x0 sets vl to vlmax).

Source: [`src/target/register/riscv/vtype.mach`](../../../../../src/target/register/riscv/vtype.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `STATE` | `StateRules` | `StateRules{...}` | how the configure stage establishes a vector state: the first form whose length fits, vsetivli, addi and vsetvli, or vsetvli for vlmax |

