[mirl](../../README.md) / [target](../README.md) / [register](README.md) / **isa**

# mirl.target.register.isa

the instruction sets the register family carries, one record each

this is the one registry of mirl.machine.isa records. the family hands it to
the compilation, which hands it to the selection engine and the machine
text, so none of them imports a set, and the compilation states the build's
selection table on it, so no legalisation does either. a record names masc's
set by the record masc's registry holds, the one the target's machine selects
from, and a second set is a record beside the first.

Source: [`src/target/register/isa.mach`](../../../../src/target/register/isa.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `ISAS` | `Isas` | `Isas{...}` | every carried set |

