[mirl](../../../README.md) / [target](../../README.md) / [register](../README.md) / [x86](README.md) / **mask**

# mirl.target.register.x86.mask

the masks of a float's sign and of the rest of its bits, which the x86-64 sign rules read from read-only data

neg is the xor of a value with its sign mask, abs the and with its magnitude mask, and copysign the and of one
operand with the sign mask or'ed with the and of the other with the magnitude mask, every lane alike. each mask is
a datum of the table (`mirl.machine.select.datum`), the memory operand of the one and or xor that applies it, as
wide as the register the rule reads and aligned to it: 16 bytes for an xmm register, which the legacy packed form a
scalar shares reads whole and faults below 16 on, 32 for a ymm one and 64 for a zmm one. a mask of one format holds
the same bytes at every width, so the three widths read the same run of bytes, each its own global.

Source: [`src/target/register/x86/mask.mach`](../../../../../src/target/register/x86/mask.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `E_FNEG_FS` | `[1]Emit` | `[1]Emit{...}` | neg, abs and copysign: of a scalar or 16 bytes of lanes in an xmm register, which vex encodes under avx, of 32 bytes in a ymm register, and of 64 bytes in a zmm register by the integer and, or and xor of avx-512f, which every float of the unit holds |
| `E_FABS_FS` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_FCOPYSIGN_FS` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_FNEG_FD` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_FABS_FD` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_FCOPYSIGN_FD` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_WFNEG_FS` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_WFABS_FS` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_WFCOPYSIGN_FS` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_WFNEG_FD` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_WFABS_FD` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_WFCOPYSIGN_FD` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_ZFNEG_FS` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_ZFABS_FS` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_ZFCOPYSIGN_FS` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_ZFNEG_FD` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_ZFABS_FD` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_ZFCOPYSIGN_FD` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_FNEG_FH` | `[1]Emit` | `[1]Emit{...}` | neg, abs and copysign of binary16: of a scalar in an xmm register, and of lanes in a zmm register whatever the vector's bytes |
| `E_FABS_FH` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_FCOPYSIGN_FH` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_ZFNEG_FH` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_ZFABS_FH` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_ZFCOPYSIGN_FH` | `[3]Emit` | `[3]Emit{...}` |  |

