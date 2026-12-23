[mirl](../../../README.md) / [target](../../README.md) / [register](../README.md) / [x86](README.md) / **narrow**

# mirl.target.register.x86.narrow

the narrowing of a vector's lanes on x86-64, which keeps the low bits of every integer lane and rounds a binary64 one
to binary32, in the rounding mode, by cvtpd2ps alone

every pack instruction of integers saturates, so none narrows a lane as it stands. a byte shuffle takes the low
bytes of each lane of an xmm register together under ssse3, its indices a datum of the table
(`mirl.machine.select.datum`), and sse2 alone takes doublewords and words together by pshufd, pshuflw and pshufhw,
and bytes by a pack of lanes whose high bits a mask cleared first, so nothing is left to saturate. avx2 shuffles
bytes within each half of a ymm register, so vpermq, or the high half taken out and unpacked with the low one, puts
the halves' lanes in order. avx-512 has the truncation itself, vpmov, of every pair of widths, that of words under
avx-512bw. the lanes given are the low bytes of an xmm register, or of a ymm one from a zmm one, and the bytes above
them hold no lane.

Source: [`src/target/register/x86/narrow.mach`](../../../../../src/target/register/x86/narrow.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `T_FDS` | `[2]Test` | `[2]Test{...}` |  |
| `T_QD` | `[2]Test` | `[2]Test{...}` |  |
| `T_QW` | `[2]Test` | `[2]Test{...}` |  |
| `T_QB` | `[2]Test` | `[2]Test{...}` |  |
| `T_DW` | `[2]Test` | `[2]Test{...}` |  |
| `T_DB` | `[2]Test` | `[2]Test{...}` |  |
| `T_WB` | `[2]Test` | `[2]Test{...}` |  |
| `E_FDS` | `[1]Emit` | `[1]Emit{...}` | a vector of 16 bytes or fewer in an xmm register |
| `E_FDS_32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_FDS_64` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_QD` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_QW` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_DW` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_DB` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_WB` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_QW_SSSE3` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_DW_SSSE3` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_DB_SSSE3` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_WB_SSSE3` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_QD_32` | `[2]Emit` | `[2]Emit{...}` | a vector of 32 bytes in a ymm register |
| `E_DW_32` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_WB_32` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_QW_32` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_QB_32` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_DB_32` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_QD_64` | `[1]Emit` | `[1]Emit{...}` | a vector of 64 bytes in a zmm register, in evex form with the opmask and `{z}` left out |
| `E_QW_64` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_QB_64` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_DW_64` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_DB_64` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_WB_64` | `[1]Emit` | `[1]Emit{...}` |  |

