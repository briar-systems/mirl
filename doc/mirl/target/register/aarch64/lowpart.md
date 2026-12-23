[mirl](../../../README.md) / [target](../../README.md) / [register](../README.md) / [aarch64](README.md) / **lowpart**

# mirl.target.register.aarch64.lowpart

aarch64's addresses in two halves: adrp forms the page and add its low twelve bits, which a load or store with a
scaled unsigned offset takes instead, by the relocation of its own width

Source: [`src/target/register/aarch64/lowpart.mach`](../../../../../src/target/register/aarch64/lowpart.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `LOW_PARTS` | `LowParts` | `LowParts{...}` | aarch64's low parts |

