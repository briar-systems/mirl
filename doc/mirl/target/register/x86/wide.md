[mirl](../../../README.md) / [target](../../README.md) / [register](../README.md) / [x86](README.md) / **wide**

# mirl.target.register.x86.wide

the 256 bit emits of the x86-64 table: avx2's integer lanes and avx's float lanes in a ymm register

every rule over them reads and writes a vector of 32 bytes (`mirl.target.register.x86.hook.bytes_32`,
`lanes.operand_32`) through the vex encoded rows, three operands and none tied but fma's addend. a lane is extracted or
inserted through the xmm half holding it, moved out by vextract and back by vinsert, the half and the
lane within it computed from the root's lane (`lanes.upper`, `lanes.within`), but a float lane of the low half is read
where it lies (`lanes.lane_near`). a shuffle taking the high half of a ymm register in order is the vextract of that
half (`lanes.half_32`), vextracti128 of integer lanes and vextractf128 of float ones, and the low half is the
register as it lies (`lanes.low_half`). a comparison gives its mask widened, an unsigned one of bytes, words or doublewords by the unsigned minimum or maximum, of
quadwords by flipping the sign of both before the signed compare. a row no one instruction serves is a
sequence: bytes multiply through words and quadwords through vpmuludq, bytes shift one bit of the count at
a time, words through doubleword shifts of each half and an arithmetic shift of quadwords as the logical
shift of the value flipped by its sign, those two also at 16 bytes in an xmm register, and the conversions
between doublewords and binary32 saturate as the scalar ones do. the rules are in the table's list.

Source: [`src/target/register/x86/wide.mach`](../../../../../src/target/register/x86/wide.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `E_ADD_W8` | `[1]Emit` | `[1]Emit{...}` | what the 256 bit lane rules emit |
| `E_ADD_W16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_ADD_W32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_ADD_W64` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SMIN_W8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SMIN_W16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SMIN_W32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SMIN_W64` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SMAX_W8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SMAX_W16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SMAX_W32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SMAX_W64` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_UMIN_W8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_UMIN_W16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_UMIN_W32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_UMIN_W64` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_UMAX_W8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_UMAX_W16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_UMAX_W32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_UMAX_W64` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SUB_W8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SUB_W16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SUB_W32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SUB_W64` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_AND` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_AND_NOT` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_OR` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_XOR` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_NOT` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_MUL_W16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_MUL_W32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SHL_W32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SHL_W64` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SHR_U_W32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SHR_U_W64` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SHR_S_W32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_EXT_S_BW` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_EXT_U_BW` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_EXT_S_BD` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_EXT_U_BD` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_EXT_S_BQ` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_EXT_U_BQ` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_EXT_S_WD` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_EXT_U_WD` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_EXT_S_WQ` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_EXT_U_WQ` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_EXT_S_DQ` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_EXT_U_DQ` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_EQ_W8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_NE_W8` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_LT_S_W8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_LE_S_W8` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_LE_U_W8` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_LT_U_W8` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_EQ_W16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_NE_W16` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_LT_S_W16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_LE_S_W16` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_LE_U_W16` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_LT_U_W16` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_EQ_W32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_NE_W32` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_LT_S_W32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_LE_S_W32` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_LE_U_W32` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_LT_U_W32` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_EQ_W64` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_NE_W64` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_LT_S_W64` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_LE_S_W64` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_LT_U_W64` | `[5]Emit` | `[5]Emit{...}` |  |
| `E_LE_U_W64` | `[7]Emit` | `[7]Emit{...}` |  |
| `E_SPLAT_W8` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_JOIN_I` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_JOIN_F` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_HALF_I` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_HALF_F` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VEXTRACT_W8` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_VINSERT_W8` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_SPLAT_W16` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_VEXTRACT_W16` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_VINSERT_W16` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_SPLAT_W32` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_VEXTRACT_W32` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_VINSERT_W32` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_SPLAT_W64` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_VEXTRACT_W64` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_VINSERT_W64` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_FADD_FS` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_FADD_FD` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_FSUB_FS` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_FSUB_FD` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_FMUL_FS` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_FMUL_FD` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_FMA_FS_231` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_FMA_FS_213` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_FMA_FD_231` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_FMA_FD_213` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_FDIV_FS` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_FDIV_FD` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_FSQRT_FS` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_FSQRT_FD` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_FFLOOR_FS` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_FCEIL_FS` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_FINT_FS` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_FNEAREST_FS` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_FFLOOR_FD` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_FCEIL_FD` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_FINT_FD` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_FNEAREST_FD` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_FEQ_O_FS` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_FEQ_O_FD` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_FLT_O_FS` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_FLT_O_FD` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_FLE_O_FS` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_FLE_O_FD` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_FNE_U_FS` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_FNE_U_FD` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_NOT_FEQ_O_FS` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_NOT_FEQ_O_FD` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_NOT_FLT_O_FS` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_NOT_FLT_O_FD` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_NOT_FLE_O_FS` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_NOT_FLE_O_FD` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_NOT_FNE_U_FS` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_NOT_FNE_U_FD` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SPLAT_FS_AVX2` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SPLAT_FD_AVX2` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SPLAT_FS` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_SPLAT_FD` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_VEXTRACT_FS` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_VEXTRACT_FD` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_VINSERT_FS` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_VINSERT_FD_LOW` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_VINSERT_FD_HIGH` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_SHL_W16` | `[9]Emit` | `[9]Emit{...}` |  |
| `E_SHR_U_W16` | `[9]Emit` | `[9]Emit{...}` |  |
| `E_SHR_S_W16` | `[10]Emit` | `[10]Emit{...}` |  |
| `E_SHR_S_W64` | `[5]Emit` | `[5]Emit{...}` |  |
| `E_SHL_W16_128` | `[9]Emit` | `[9]Emit{...}` |  |
| `E_SHR_U_W16_128` | `[9]Emit` | `[9]Emit{...}` |  |
| `E_SHR_S_W16_128` | `[10]Emit` | `[10]Emit{...}` |  |
| `E_SHR_S_W64_128` | `[5]Emit` | `[5]Emit{...}` |  |
| `E_MUL_W8` | `[9]Emit` | `[9]Emit{...}` |  |
| `E_MUL_W64` | `[8]Emit` | `[8]Emit{...}` |  |
| `E_SHL_W8` | `[31]Emit` | `[31]Emit{...}` |  |
| `E_SHR_U_W8` | `[39]Emit` | `[39]Emit{...}` |  |
| `E_SHR_S_W8` | `[43]Emit` | `[43]Emit{...}` |  |
| `E_ITOF_S_W32_FS` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_FPROMOTE_FS_FD` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_FTOI_S_FS_W32` | `[8]Emit` | `[8]Emit{...}` |  |
| `E_ITOF_U_W32_FS` | `[10]Emit` | `[10]Emit{...}` |  |
| `E_FTOI_U_FS_W32` | `[16]Emit` | `[16]Emit{...}` |  |
| `E_GT_S_W8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_GE_S_W8` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_GE_U_W8` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_GT_U_W8` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_GT_S_W16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_GE_S_W16` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_GE_U_W16` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_GT_U_W16` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_GT_S_W32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_GE_S_W32` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_GE_U_W32` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_GT_U_W32` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_GT_S_W64` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_GE_S_W64` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_GT_U_W64` | `[5]Emit` | `[5]Emit{...}` |  |
| `E_GE_U_W64` | `[7]Emit` | `[7]Emit{...}` |  |
| `E_SUM_U_BQ` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_MUL_EXT_U_DQ` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_MUL_EXT_S_DQ` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_MUL_SUM_U_DQ` | `[5]Emit` | `[5]Emit{...}` | what a sum of widened products emits |
| `E_MUL_SUM_S_DQ` | `[5]Emit` | `[5]Emit{...}` |  |
| `E_MUL_SUM_S_WD` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_LOGIC` | `[1]Emit` | `[1]Emit{...}` | what the three operand logic rules emit |
| `E_SLIDE_HALF` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SLIDE_LOW` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_SLIDE_HIGH` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_SLIDE_DWORDS` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SHUFFLE_QUADS` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_SHUFFLE_QUADS_A` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SHUFFLE_QUADS_B` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SHUFFLE_DWORDS` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_SHUFFLE_DWORDS_A` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_SHUFFLE_DWORDS_B` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_VINSERT_FS_TIMED` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_VINSERT_FD_HIGH_TIMED` | `[3]Emit` | `[3]Emit{...}` |  |

