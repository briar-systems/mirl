[mirl](../../../README.md) / [target](../../README.md) / [register](../README.md) / [x86](README.md) / **evex**

# mirl.target.register.x86.evex

the 512 bit emits of the x86-64 table: avx-512's lanes in a zmm register, in evex form

every rule over them reads or writes a vector of 64 bytes (`mirl.target.register.x86.hook.bytes_64`,
`lanes.operand_64`), each the counterpart of an avx2 rule over 32 bytes (`mirl.target.register.x86.wide`), through
the evex rows with the opmask and `{z}` left out (`Source.absent`), so a row writes every lane and reads its
destination only where the instruction does, as fma's addend (masc's role rules). the rows require avx-512f for
doublewords, quadwords and floats, avx-512bw for bytes and words and avx-512dq for vpmullq and vpmovm2d, which
selection reads off each row, so a rule is taken only on a build that holds its rows, a sequence of avx-512f's
standing in where avx-512dq's one instruction is not held. a comparison writes an opmask scratch by its predicate,
a signed one of doublewords by vpcmpeqd or vpcmpgtd and knotw, as intel lists those data operand independent and not
vpcmpd, widened to the lanes by vpmovm2, or by vpternlog setting every bit of the lanes the opmask keeps and zeroing
the rest. bytes multiply and shift through words, avx-512bw's per-word shifts taking each byte's own count. a lane is
extracted or inserted through the xmm quarter holding it (`lanes.quarter`), a float lane of the low quarter read
where it lies (`lanes.lane_near`), and a half is vextracti64x4 or vextractf64x4 of it (`lanes.half_64`). a reduction combines the four quarters in an xmm register and goes on as the
16 byte one does. the conversions between doublewords and binary32 saturate as the scalar ones do. the rules are in
the table's list.

Source: [`src/target/register/x86/evex.mach`](../../../../../src/target/register/x86/evex.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `E_ADD_W8` | `[1]Emit` | `[1]Emit{...}` | what the 512 bit lane rules emit |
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
| `E_NOT` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_MUL_W16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_MUL_W32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_MUL_W64_DQ` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SHL_W16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SHL_W32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SHL_W64` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SHR_U_W16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SHR_U_W32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SHR_U_W64` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SHR_S_W16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SHR_S_W32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SHR_S_W64` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_FADD_FS` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_FADD_FD` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_FSUB_FS` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_FSUB_FD` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_FMUL_FS` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_FMUL_FD` | `[1]Emit` | `[1]Emit{...}` |  |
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
| `E_FMA_FS_231` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_FMA_FS_213` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_FMA_FD_231` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_FMA_FD_213` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SPLAT_W8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SPLAT_W16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SPLAT_W32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SPLAT_W64` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SPLAT_FS` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SPLAT_FD` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_MUL_W8` | `[8]Emit` | `[8]Emit{...}` |  |
| `E_MUL_W64` | `[8]Emit` | `[8]Emit{...}` |  |
| `E_SHL_W8` | `[9]Emit` | `[9]Emit{...}` |  |
| `E_SHR_U_W8` | `[9]Emit` | `[9]Emit{...}` |  |
| `E_SHR_S_W8` | `[9]Emit` | `[9]Emit{...}` |  |
| `E_EQ_W8` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_NE_W8` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_LT_S_W8` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_GT_S_W8` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_LE_S_W8` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_GE_S_W8` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_LT_U_W8` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_GT_U_W8` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_LE_U_W8` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_GE_U_W8` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_EQ_W16` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_NE_W16` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_LT_S_W16` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_GT_S_W16` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_LE_S_W16` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_GE_S_W16` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_LT_U_W16` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_GT_U_W16` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_LE_U_W16` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_GE_U_W16` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_EQ_W32` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_EQ_W32_DQ` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_NE_W32` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_NE_W32_DQ` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_LT_S_W32` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_LT_S_W32_DQ` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_GT_S_W32` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_GT_S_W32_DQ` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_LE_S_W32` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_LE_S_W32_DQ` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_GE_S_W32` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_GE_S_W32_DQ` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_LT_U_W32` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_LT_U_W32_DQ` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_GT_U_W32` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_GT_U_W32_DQ` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_LE_U_W32` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_LE_U_W32_DQ` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_GE_U_W32` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_GE_U_W32_DQ` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_EQ_W64` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_EQ_W64_DQ` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_NE_W64` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_NE_W64_DQ` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_LT_S_W64` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_LT_S_W64_DQ` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_GT_S_W64` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_GT_S_W64_DQ` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_LE_S_W64` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_LE_S_W64_DQ` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_GE_S_W64` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_GE_S_W64_DQ` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_LT_U_W64` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_LT_U_W64_DQ` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_GT_U_W64` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_GT_U_W64_DQ` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_LE_U_W64` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_LE_U_W64_DQ` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_GE_U_W64` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_GE_U_W64_DQ` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_FEQ_O_FS` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_FEQ_O_FS_DQ` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_FLT_O_FS` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_FLT_O_FS_DQ` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_FLE_O_FS` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_FLE_O_FS_DQ` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_FNE_U_FS` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_FNE_U_FS_DQ` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_FEQ_O_FD` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_FEQ_O_FD_DQ` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_FLT_O_FD` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_FLT_O_FD_DQ` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_FLE_O_FD` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_FLE_O_FD_DQ` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_FNE_U_FD` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_FNE_U_FD_DQ` | `[2]Emit` | `[2]Emit{...}` |  |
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
| `E_SUM_U_BQ` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_MUL_EXT_S_DQ` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_MUL_EXT_U_DQ` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_MUL_SUM_S_WD` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_MUL_SUM_U_DQ` | `[5]Emit` | `[5]Emit{...}` |  |
| `E_MUL_SUM_S_DQ` | `[5]Emit` | `[5]Emit{...}` |  |
| `E_ITOF_S_W32_FS` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_FPROMOTE_FS_FD` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_ITOF_U_W32_FS` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_FTOI_S_FS_W32` | `[7]Emit` | `[7]Emit{...}` |  |
| `E_FTOI_U_FS_W32` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_HALF_I` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_HALF_F` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VEXTRACT_W8` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_VEXTRACT_W16` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_VEXTRACT_W32` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_VEXTRACT_W64` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_VEXTRACT_FS` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_VEXTRACT_FD` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_VINSERT_W8` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_VINSERT_W16` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_VINSERT_W32` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_VINSERT_W64` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_VINSERT_FS` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_VINSERT_FD_LOW` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_VINSERT_FD_HIGH` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_REDUCE_ADD_W8_64` | `[16]Emit` | `[16]Emit{...}` |  |
| `E_REDUCE_AND_W8_64` | `[16]Emit` | `[16]Emit{...}` |  |
| `E_REDUCE_OR_W8_64` | `[16]Emit` | `[16]Emit{...}` |  |
| `E_REDUCE_XOR_W8_64` | `[16]Emit` | `[16]Emit{...}` |  |
| `E_REDUCE_ADD_W16_64` | `[13]Emit` | `[13]Emit{...}` |  |
| `E_REDUCE_AND_W16_64` | `[13]Emit` | `[13]Emit{...}` |  |
| `E_REDUCE_OR_W16_64` | `[13]Emit` | `[13]Emit{...}` |  |
| `E_REDUCE_XOR_W16_64` | `[13]Emit` | `[13]Emit{...}` |  |
| `E_REDUCE_MUL_W16_64` | `[13]Emit` | `[13]Emit{...}` |  |
| `E_REDUCE_ADD_W32_64` | `[11]Emit` | `[11]Emit{...}` |  |
| `E_REDUCE_AND_W32_64` | `[11]Emit` | `[11]Emit{...}` |  |
| `E_REDUCE_OR_W32_64` | `[11]Emit` | `[11]Emit{...}` |  |
| `E_REDUCE_XOR_W32_64` | `[11]Emit` | `[11]Emit{...}` |  |
| `E_REDUCE_MUL_W32_SSE41_64` | `[11]Emit` | `[11]Emit{...}` |  |
| `E_REDUCE_ADD_W64_64` | `[9]Emit` | `[9]Emit{...}` |  |
| `E_JOIN_I` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_JOIN_F` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_AND_W64_64` | `[9]Emit` | `[9]Emit{...}` | what a bitwise reduction to 64 bits emits |
| `E_REDUCE_OR_W64_64` | `[9]Emit` | `[9]Emit{...}` |  |
| `E_REDUCE_XOR_W64_64` | `[9]Emit` | `[9]Emit{...}` |  |
| `E_LOGIC` | `[1]Emit` | `[1]Emit{...}` | what the three operand logic rules emit |
| `E_SLIDE_DWORDS` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SLIDE_NEAR` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_SLIDE_FIRST` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_SLIDE_TOP` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_SHUFFLE_DWORDS` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_SHUFFLE_QWORDS` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_VINSERT_FS_TIMED` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_VINSERT_FD_HIGH_TIMED` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_SIGNS_W8_64` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_SIGNS_W16_64` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_SIGNS_W32_64` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_SIGNS_W64_64` | `[2]Emit` | `[2]Emit{...}` |  |

