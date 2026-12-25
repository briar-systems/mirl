[mirl](../../../README.md) / [target](../../README.md) / [register](../README.md) / [x86](README.md) / **sse**

# mirl.target.register.x86.sse

the sse2 to sse4.2 sequences of the x86-64 table that the admission rule gains: rows with no one instruction,
each correct for every input and made of instructions whose timing reads no lane's value

bytes multiply through words and shift one bit of the count at a time, quadwords multiply through pmuludq and
shift right arithmetically as the logical shift of the value flipped by its sign, an ordered comparison of
quadwords below sse4.2 is a doubleword comparison of the high halves joined with an unsigned one of the low
halves, and the conversions between doublewords and floats saturate
as the scalar ones do. the rules are in the table's list.

Source: [`src/target/register/x86/sse.mach`](../../../../../src/target/register/x86/sse.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `E_MUL_W8` | `[12]Emit` | `[12]Emit{...}` |  |
| `E_MUL_W64` | `[11]Emit` | `[11]Emit{...}` |  |
| `E_SHL_W8` | `[41]Emit` | `[41]Emit{...}` |  |
| `E_SHR_U_W8` | `[49]Emit` | `[49]Emit{...}` |  |
| `E_SHR_S_W8` | `[53]Emit` | `[53]Emit{...}` |  |
| `E_SHR_S_W64` | `[14]Emit` | `[14]Emit{...}` |  |
| `E_LT_S_W64` | `[15]Emit` | `[15]Emit{...}` |  |
| `E_LE_S_W64` | `[17]Emit` | `[17]Emit{...}` |  |
| `E_LT_U_W64` | `[15]Emit` | `[15]Emit{...}` |  |
| `E_LE_U_W64` | `[17]Emit` | `[17]Emit{...}` |  |
| `E_ITOF_S_W32_FS` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_FTOI_S_FS_W32` | `[9]Emit` | `[9]Emit{...}` |  |
| `E_ITOF_U_W32_FS` | `[12]Emit` | `[12]Emit{...}` |  |
| `E_FTOI_U_FS_W32` | `[18]Emit` | `[18]Emit{...}` |  |
| `E_ITOF_S_W32_FD` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_FPROMOTE_FS_FD` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_FPROMOTE_FS_FD_LOW` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_FTOI_S_FD_W32` | `[11]Emit` | `[11]Emit{...}` |  |
| `E_GT_S_W64` | `[15]Emit` | `[15]Emit{...}` |  |
| `E_GE_S_W64` | `[17]Emit` | `[17]Emit{...}` |  |
| `E_GT_U_W64` | `[15]Emit` | `[15]Emit{...}` |  |
| `E_GE_U_W64` | `[17]Emit` | `[17]Emit{...}` |  |

