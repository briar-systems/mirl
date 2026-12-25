[mirl](../../../README.md) / [target](../../README.md) / [register](../README.md) / [aarch64](README.md) / **lanes**

# mirl.target.register.aarch64.lanes

the aarch64 lane rules: build, shuffle, extract, insert and the reductions
beyond a sum, the guards they read and the immediates they compute

a lane moves to a general register by umov, lane 0 among them, never by fmov
(general): umov is a data-independent-time instruction (DDI 0487, "About
PSTATE.DIT", umov_advsimd.xml) and fmov (general) is not, so a reduction of
64-bit lanes is timed for a constant-time function under dit=on (masc's
aarch64 timing table, gen/data/aarch64/timing.txt).

a vector of 2, 4, 8 or 16 bytes is held in the low bytes of a v register and
the bytes above it are undefined, so a rule reads no lane past the vector's
and a build or a shuffle may write any. a lane's index and a shuffle's lanes
are the root's immediates, which the computed sources turn into the lane
immediates of umov, ins and dup, the byte count of ext, and the selector tbl
looks each byte of its result up by. a selector is built in a general
register by movz and movk and moved across, as the table builds every other
constant an expansion needs.

a shuffle that is a broadcast of one lane is dup, one that takes consecutive
lanes of one operand or of the two joined is ext, the interleavings and
deinterleavings of whole vectors are zip, uzp and trn, a reversal within
groups is rev16, rev32 or rev64, and any other is tbl on one operand and tbx
on the other, so a shuffle of every lane type and count is selected. an
integer reduction is addv, smaxv, sminv, umaxv or uminv across the lanes
where neon has one, the pairwise form for two lanes of 32 bits, and
otherwise a tree that folds the upper half of what is left onto the lower by
ext. a reduction of two doublewords that neon has no form for is taken in
the general registers. a reassociable float sum is faddp, a float product
fmul by element, and a sequential one adds or multiplies the lanes in order,
faddp giving the first lane plus the second as fadd does. a vector wider than
a scalar register is never read through the scalar's view of its register,
so a product or a sequential sum takes its first lane across by dup. a float
minimum or maximum is fminp or fminv, which combine as fmin and fmax do.
fminnm and fmaxnm give a nan for a signalling nan operand where fminnum and
fmaxnum give the other operand, so neither reduces packed.

Source: [`src/target/register/aarch64/lanes.mach`](../../../../../src/target/register/aarch64/lanes.mach)

| Functions | |
| :--- | :--- |
| [`operand_2`](#operand_2) | the root reads a vector of 2, 4, 8 or 16 bytes |
| [`operand_4`](#operand_4) | the root reads a vector of 4 bytes |
| [`operand_8`](#operand_8) | the root reads a vector of 8 bytes |
| [`operand_16`](#operand_16) | the root reads a vector of 16 bytes |
| [`result_2`](#result_2) | the root gives a vector of 2, 4, 8 or 16 bytes |
| [`result_4`](#result_4) | the root gives a vector of 4 bytes |
| [`result_8`](#result_8) | the root gives a vector of 8 bytes |
| [`result_16`](#result_16) | the root gives a vector of 16 bytes |
| [`lane`](#lane) | the lane the root names, the immediate of umov, ins and dup |
| [`count_below`](#count_below) | the root shifts left by one known count below its lane width, the range of shl's immediate |
| [`count_within`](#count_within) | the root shifts right by one known count from 1 to its lane width, the range of ushr's and sshr's immediate |
| [`count`](#count) | the count, the immediate of shl, ushr and sshr |
| [`dup_a_8`](#dup_a_8) | a broadcast of a lane of the first or the second operand, into a result of at most 8 bytes or of 16 |
| [`dup_a_16`](#dup_a_16) | a broadcast of a lane of the first operand into a result of 16 bytes |
| [`dup_b_8`](#dup_b_8) | a broadcast of a lane of the second operand into a result of at most 8 bytes |
| [`dup_b_16`](#dup_b_16) | a broadcast of a lane of the second operand into a result of 16 bytes |
| [`dup_lane_a`](#dup_lane_a) | the lane dup broadcasts |
| [`dup_lane_b`](#dup_lane_b) | the lane of the second operand dup broadcasts |
| [`low_a`](#low_a) | a run of the first operand's lanes from its lane 0, which stands at the bottom of the register as it is |
| [`low_at_1`](#low_at_1) | the second node takes the low half of a vector of 16 bytes |
| [`high_at_1`](#high_at_1) | the second node takes the high half of a vector of 16 bytes |
| [`ext_a_8`](#ext_a_8) | a run of the first operand's lanes moved to the bottom by ext, the operand of at most 8 bytes |
| [`ext_a_16`](#ext_a_16) | a run of the first operand's lanes moved to the bottom by ext, the operand of 16 bytes |
| [`ext_b_8`](#ext_b_8) | a run of the second operand's lanes moved to the bottom by ext, the operand of at most 8 bytes |
| [`ext_b_16`](#ext_b_16) | a run of the second operand's lanes moved to the bottom by ext, the operand of 16 bytes |
| [`ext_a_bytes`](#ext_a_bytes) | the bytes ext moves the run down by |
| [`ext_b_bytes`](#ext_b_bytes) | the bytes ext moves a run of the second operand's lanes down by |
| [`ext_ab_8`](#ext_ab_8) | a run of the lanes of two operands of 8 bytes joined, which ext of the two takes |
| [`ext_ab_16`](#ext_ab_16) | a run of the lanes of two operands of 16 bytes joined, which ext of the two takes |
| [`ext_ab_bytes`](#ext_ab_bytes) | the bytes ext of two joined operands moves the run down by |
| [`zip1_8`](#zip1_8) | a shuffle of two vectors of 8 bytes that zip1 gives |
| [`zip1_16`](#zip1_16) | a shuffle of two vectors of 16 bytes that zip1 gives |
| [`zip2_8`](#zip2_8) | a shuffle of two vectors of 8 bytes that zip2 gives |
| [`zip2_16`](#zip2_16) | a shuffle of two vectors of 16 bytes that zip2 gives |
| [`uzp1_8`](#uzp1_8) | a shuffle of two vectors of 8 bytes that uzp1 gives |
| [`uzp1_16`](#uzp1_16) | a shuffle of two vectors of 16 bytes that uzp1 gives |
| [`uzp2_8`](#uzp2_8) | a shuffle of two vectors of 8 bytes that uzp2 gives |
| [`uzp2_16`](#uzp2_16) | a shuffle of two vectors of 16 bytes that uzp2 gives |
| [`trn1_8`](#trn1_8) | a shuffle of two vectors of 8 bytes that trn1 gives |
| [`trn1_16`](#trn1_16) | a shuffle of two vectors of 16 bytes that trn1 gives |
| [`trn2_8`](#trn2_8) | a shuffle of two vectors of 8 bytes that trn2 gives |
| [`trn2_16`](#trn2_16) | a shuffle of two vectors of 16 bytes that trn2 gives |
| [`rev16_8`](#rev16_8) | a reversal of the first operand's lanes within each group of 16 bits, in vectors of at most 8 bytes |
| [`rev16_16`](#rev16_16) | a reversal of the first operand's lanes within each group of 16 bits, in vectors of 16 bytes |
| [`rev32_8`](#rev32_8) | a reversal of the first operand's lanes within each group of 32 bits, in vectors of at most 8 bytes |
| [`rev32_16`](#rev32_16) | a reversal of the first operand's lanes within each group of 32 bits, in vectors of 16 bytes |
| [`rev64_8`](#rev64_8) | a reversal of the first operand's lanes within each group of 64 bits, in vectors of at most 8 bytes |
| [`rev64_16`](#rev64_16) | a reversal of the first operand's lanes within each group of 64 bits, in vectors of 16 bytes |
| [`single_a_8`](#single_a_8) | a shuffle tbl looks up in one operand, a result of at most 8 bytes or of 16 |
| [`single_a_16`](#single_a_16) | a shuffle tbl looks up in the first operand, a result of 16 bytes |
| [`single_b_8`](#single_b_8) | a shuffle tbl looks up in the second operand, a result of at most 8 bytes |
| [`single_b_16`](#single_b_16) | a shuffle tbl looks up in the second operand, a result of 16 bytes |
| [`pair_8`](#pair_8) | a shuffle tbl and tbx look up in both operands |
| [`pair_16`](#pair_16) | a shuffle tbl and tbx look up in both operands, a result of 16 bytes |
| [`sel_a_low_0`](#sel_a_low_0) | chunk 0 of the low doubleword of the selector tbl looks the first operand's bytes up by |
| [`sel_a_low_1`](#sel_a_low_1) | chunk 1 of the low doubleword of the selector tbl looks the first operand's bytes up by |
| [`sel_a_low_2`](#sel_a_low_2) | chunk 2 of the low doubleword of the selector tbl looks the first operand's bytes up by |
| [`sel_a_low_3`](#sel_a_low_3) | chunk 3 of the low doubleword of the selector tbl looks the first operand's bytes up by |
| [`sel_b_low_0`](#sel_b_low_0) | chunk 0 of the low doubleword of the selector tbl looks the second operand's bytes up by |
| [`sel_b_low_1`](#sel_b_low_1) | chunk 1 of the low doubleword of the selector tbl looks the second operand's bytes up by |
| [`sel_b_low_2`](#sel_b_low_2) | chunk 2 of the low doubleword of the selector tbl looks the second operand's bytes up by |
| [`sel_b_low_3`](#sel_b_low_3) | chunk 3 of the low doubleword of the selector tbl looks the second operand's bytes up by |
| [`sel_a_high_0`](#sel_a_high_0) | chunk 0 of the high doubleword of the selector tbl looks the first operand's bytes up by |
| [`sel_a_high_1`](#sel_a_high_1) | chunk 1 of the high doubleword of the selector tbl looks the first operand's bytes up by |
| [`sel_a_high_2`](#sel_a_high_2) | chunk 2 of the high doubleword of the selector tbl looks the first operand's bytes up by |
| [`sel_a_high_3`](#sel_a_high_3) | chunk 3 of the high doubleword of the selector tbl looks the first operand's bytes up by |
| [`sel_b_high_0`](#sel_b_high_0) | chunk 0 of the high doubleword of the selector tbl looks the second operand's bytes up by |
| [`sel_b_high_1`](#sel_b_high_1) | chunk 1 of the high doubleword of the selector tbl looks the second operand's bytes up by |
| [`sel_b_high_2`](#sel_b_high_2) | chunk 2 of the high doubleword of the selector tbl looks the second operand's bytes up by |
| [`sel_b_high_3`](#sel_b_high_3) | chunk 3 of the high doubleword of the selector tbl looks the second operand's bytes up by |
| [`operand_2_at_1`](#operand_2_at_1) | the shuffle a half form halves reads a vector of 2, 4 or 8 bytes |
| [`operand_4_at_1`](#operand_4_at_1) | the same of 4 bytes |
| [`operand_8_at_1`](#operand_8_at_1) | the same of 8 bytes |
| [`operand_16_at_1`](#operand_16_at_1) | the second node reads a vector of 16 bytes |
| [`any_8`](#any_8) | a branch on whether any lane of a vector is not zero (`cbr(ne(reduce.or(v), 0))`), with the vector at node 2 of 8 or 16 bytes: the vectoriser's test of whether a lane of a vector takes an exit, or a source's test of a lane mask |
| [`any_16`](#any_16) | the same branch on a vector of 16 bytes (`any_8`) |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `N_EXT_S` | `[1]Node` | `[1]Node{...}` | the node patterns the lane rules match |
| `N_EXT_U` | `[1]Node` | `[1]Node{...}` |  |
| `N_REDUCE_ADD` | `[1]Node` | `[1]Node{...}` |  |
| `N_REDUCE_AND` | `[1]Node` | `[1]Node{...}` |  |
| `N_REDUCE_FADD_ANY` | `[1]Node` | `[1]Node{...}` |  |
| `N_REDUCE_FADD_SEQ` | `[1]Node` | `[1]Node{...}` |  |
| `N_REDUCE_FMAX` | `[1]Node` | `[1]Node{...}` |  |
| `N_REDUCE_FMIN` | `[1]Node` | `[1]Node{...}` |  |
| `N_REDUCE_FMUL_ANY` | `[1]Node` | `[1]Node{...}` |  |
| `N_REDUCE_FMUL_SEQ` | `[1]Node` | `[1]Node{...}` |  |
| `N_REDUCE_MUL` | `[1]Node` | `[1]Node{...}` |  |
| `N_REDUCE_OR` | `[1]Node` | `[1]Node{...}` |  |
| `N_REDUCE_SMAX` | `[1]Node` | `[1]Node{...}` |  |
| `N_REDUCE_SMIN` | `[1]Node` | `[1]Node{...}` |  |
| `N_REDUCE_UMAX` | `[1]Node` | `[1]Node{...}` |  |
| `N_REDUCE_UMIN` | `[1]Node` | `[1]Node{...}` |  |
| `N_REDUCE_XOR` | `[1]Node` | `[1]Node{...}` |  |
| `N_VBUILD` | `[1]Node` | `[1]Node{...}` |  |
| `N_VEXTRACT` | `[1]Node` | `[1]Node{...}` |  |
| `N_VINSERT` | `[1]Node` | `[1]Node{...}` |  |
| `N_VSHUFFLE` | `[1]Node` | `[1]Node{...}` |  |
| `T_O00_LFD` | `[1]Test` | `[1]Test{...}` | the tests those patterns are taken under |
| `T_O00_LFS` | `[1]Test` | `[1]Test{...}` |  |
| `T_O00_LW16` | `[1]Test` | `[1]Test{...}` |  |
| `T_O00_LW32` | `[1]Test` | `[1]Test{...}` |  |
| `T_O00_LW64` | `[1]Test` | `[1]Test{...}` |  |
| `T_O00_LW8` | `[1]Test` | `[1]Test{...}` |  |
| `T_X00_LFD` | `[1]Test` | `[1]Test{...}` |  |
| `T_X00_LFS` | `[1]Test` | `[1]Test{...}` |  |
| `T_X00_LW16` | `[1]Test` | `[1]Test{...}` |  |
| `T_X00_LW32` | `[1]Test` | `[1]Test{...}` |  |
| `T_X00_LW64` | `[1]Test` | `[1]Test{...}` |  |
| `T_X00_LW8` | `[1]Test` | `[1]Test{...}` |  |
| `T_X00_VEC` | `[1]Test` | `[1]Test{...}` |  |
| `E_EXT_S_W16` | `[1]Emit` | `[1]Emit{...}` | what the lane rules emit |
| `E_EXT_S_W32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_EXT_S_W8` | `[1]Emit` | `[1]Emit{...}` |  |
| `N_EXT_LOW_U` | `[2]Node` | `[2]Node{...}` |  |
| `N_EXT_HIGH_U` | `[2]Node` | `[2]Node{...}` |  |
| `N_EXT_LOW_S` | `[2]Node` | `[2]Node{...}` |  |
| `N_EXT_HIGH_S` | `[2]Node` | `[2]Node{...}` |  |
| `N_FPROMOTE_HALF` | `[2]Node` | `[2]Node{...}` |  |
| `N_EXT_SUM_U` | `[1]Node` | `[1]Node{...}` |  |
| `N_EXT_SUM_S` | `[1]Node` | `[1]Node{...}` |  |
| `N_MUL_EXT_U` | `[1]Node` | `[1]Node{...}` |  |
| `N_MUL_EXT_S` | `[1]Node` | `[1]Node{...}` |  |
| `T_O00_LW8_X00_LW16` | `[2]Test` | `[2]Test{...}` |  |
| `T_O00_LW16_X00_LW32` | `[2]Test` | `[2]Test{...}` |  |
| `T_O00_LW32_X00_LW64` | `[2]Test` | `[2]Test{...}` |  |
| `E_MUL_EXT_U_W8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_MUL_EXT_U_W16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_MUL_EXT_U_W32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_MUL_EXT_S_W8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_MUL_EXT_S_W16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_MUL_EXT_S_W32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_LOW_U_W8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_HIGH_U_W8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_HIGH_U_W8_8` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_HIGH_U_W8_4` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_HIGH_U_W8_2` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_SUM_U_W8_16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SUM_U_W8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_LOW_S_W8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_HIGH_S_W8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_HIGH_S_W8_8` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_HIGH_S_W8_4` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_HIGH_S_W8_2` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_SUM_S_W8_16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SUM_S_W8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_LOW_U_W16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_HIGH_U_W16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_HIGH_U_W16_8` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_HIGH_U_W16_4` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_HIGH_U_W16_2` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_SUM_U_W16_16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SUM_U_W16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_LOW_S_W16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_HIGH_S_W16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_HIGH_S_W16_8` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_HIGH_S_W16_4` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_HIGH_S_W16_2` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_SUM_S_W16_16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SUM_S_W16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_LOW_U_W32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_HIGH_U_W32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_HIGH_U_W32_8` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_HIGH_U_W32_4` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_HIGH_U_W32_2` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_SUM_U_W32_16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SUM_U_W32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_LOW_S_W32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_HIGH_S_W32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_HIGH_S_W32_8` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_HIGH_S_W32_4` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_HIGH_S_W32_2` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_LOW_FPROMOTE` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_HIGH_FPROMOTE` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SUM_S_W32_16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SUM_S_W32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_EXT_U_W16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_EXT_U_W32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_EXT_U_W8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_ADD_W16_2` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_ADD_W16_4` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_REDUCE_ADD_W32_4` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_ADD_W64_8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_ADD_W8_2` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_REDUCE_ADD_W8_4` | `[5]Emit` | `[5]Emit{...}` |  |
| `E_REDUCE_AND_W16_16` | `[7]Emit` | `[7]Emit{...}` |  |
| `E_REDUCE_AND_W16_2` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_AND_W16_4` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_REDUCE_AND_W16_8` | `[5]Emit` | `[5]Emit{...}` |  |
| `E_REDUCE_AND_W32_16` | `[5]Emit` | `[5]Emit{...}` |  |
| `E_REDUCE_AND_W32_4` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_AND_W32_8` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_REDUCE_AND_W64_16` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_REDUCE_AND_W64_8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_AND_W8_16` | `[9]Emit` | `[9]Emit{...}` |  |
| `E_REDUCE_AND_W8_2` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_REDUCE_AND_W8_4` | `[5]Emit` | `[5]Emit{...}` |  |
| `E_REDUCE_AND_W8_8` | `[7]Emit` | `[7]Emit{...}` |  |
| `E_REDUCE_FADD_ANY_FD_16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_FADD_ANY_FD_8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_FADD_ANY_FS_16` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_REDUCE_FADD_ANY_FS_4` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_FADD_ANY_FS_8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_FADD_SEQ_FD_16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_FADD_SEQ_FD_8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_FADD_SEQ_FS_16` | `[6]Emit` | `[6]Emit{...}` |  |
| `E_REDUCE_FADD_SEQ_FS_4` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_FADD_SEQ_FS_8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_FMAX_FD_16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_FMAX_FD_8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_FMAX_FS_16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_FMAX_FS_4` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_FMAX_FS_8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_FMIN_FD_16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_FMIN_FD_8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_FMIN_FS_16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_FMIN_FS_4` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_FMIN_FS_8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_FMUL_ANY_FD_16` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_REDUCE_FMUL_ANY_FD_8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_FMUL_ANY_FS_16` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_REDUCE_FMUL_ANY_FS_4` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_FMUL_ANY_FS_8` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_REDUCE_FMUL_SEQ_FD_16` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_REDUCE_FMUL_SEQ_FD_8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_FMUL_SEQ_FS_16` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_REDUCE_FMUL_SEQ_FS_4` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_FMUL_SEQ_FS_8` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_REDUCE_MUL_W16_16` | `[7]Emit` | `[7]Emit{...}` |  |
| `E_REDUCE_MUL_W16_2` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_MUL_W16_4` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_REDUCE_MUL_W16_8` | `[5]Emit` | `[5]Emit{...}` |  |
| `E_REDUCE_MUL_W32_16` | `[5]Emit` | `[5]Emit{...}` |  |
| `E_REDUCE_MUL_W32_4` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_MUL_W32_8` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_REDUCE_MUL_W64_16` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_REDUCE_MUL_W64_8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_MUL_W8_16` | `[9]Emit` | `[9]Emit{...}` |  |
| `E_REDUCE_MUL_W8_2` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_REDUCE_MUL_W8_4` | `[5]Emit` | `[5]Emit{...}` |  |
| `E_REDUCE_MUL_W8_8` | `[7]Emit` | `[7]Emit{...}` |  |
| `E_REDUCE_OR_W16_16` | `[7]Emit` | `[7]Emit{...}` |  |
| `E_REDUCE_OR_W16_2` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_OR_W16_4` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_REDUCE_OR_W16_8` | `[5]Emit` | `[5]Emit{...}` |  |
| `E_REDUCE_OR_W32_16` | `[5]Emit` | `[5]Emit{...}` |  |
| `E_REDUCE_OR_W32_4` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_OR_W32_8` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_REDUCE_OR_W64_16` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_REDUCE_OR_W64_8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_OR_W8_16` | `[9]Emit` | `[9]Emit{...}` |  |
| `E_REDUCE_OR_W8_2` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_REDUCE_OR_W8_4` | `[5]Emit` | `[5]Emit{...}` |  |
| `E_REDUCE_OR_W8_8` | `[7]Emit` | `[7]Emit{...}` |  |
| `E_REDUCE_SMAX_W16_16` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_REDUCE_SMAX_W16_2` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_SMAX_W16_4` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_REDUCE_SMAX_W16_8` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_REDUCE_SMAX_W32_16` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_REDUCE_SMAX_W32_4` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_SMAX_W32_8` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_REDUCE_SMAX_W64_16` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_REDUCE_SMAX_W64_8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_SMAX_W8_16` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_REDUCE_SMAX_W8_2` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_REDUCE_SMAX_W8_4` | `[5]Emit` | `[5]Emit{...}` |  |
| `E_REDUCE_SMAX_W8_8` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_REDUCE_SMIN_W16_16` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_REDUCE_SMIN_W16_2` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_SMIN_W16_4` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_REDUCE_SMIN_W16_8` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_REDUCE_SMIN_W32_16` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_REDUCE_SMIN_W32_4` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_SMIN_W32_8` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_REDUCE_SMIN_W64_16` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_REDUCE_SMIN_W64_8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_SMIN_W8_16` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_REDUCE_SMIN_W8_2` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_REDUCE_SMIN_W8_4` | `[5]Emit` | `[5]Emit{...}` |  |
| `E_REDUCE_SMIN_W8_8` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_REDUCE_UMAX_W16_16` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_REDUCE_UMAX_W16_2` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_UMAX_W16_4` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_REDUCE_UMAX_W16_8` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_REDUCE_UMAX_W32_16` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_REDUCE_UMAX_W32_4` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_UMAX_W32_8` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_REDUCE_UMAX_W64_16` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_REDUCE_UMAX_W64_8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_UMAX_W8_16` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_REDUCE_UMAX_W8_2` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_REDUCE_UMAX_W8_4` | `[5]Emit` | `[5]Emit{...}` |  |
| `E_REDUCE_UMAX_W8_8` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_REDUCE_UMIN_W16_16` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_REDUCE_UMIN_W16_2` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_UMIN_W16_4` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_REDUCE_UMIN_W16_8` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_REDUCE_UMIN_W32_16` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_REDUCE_UMIN_W32_4` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_UMIN_W32_8` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_REDUCE_UMIN_W64_16` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_REDUCE_UMIN_W64_8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_UMIN_W8_16` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_REDUCE_UMIN_W8_2` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_REDUCE_UMIN_W8_4` | `[5]Emit` | `[5]Emit{...}` |  |
| `E_REDUCE_UMIN_W8_8` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_REDUCE_XOR_W16_16` | `[7]Emit` | `[7]Emit{...}` |  |
| `E_REDUCE_XOR_W16_2` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_XOR_W16_4` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_REDUCE_XOR_W16_8` | `[5]Emit` | `[5]Emit{...}` |  |
| `E_REDUCE_XOR_W32_16` | `[5]Emit` | `[5]Emit{...}` |  |
| `E_REDUCE_XOR_W32_4` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_XOR_W32_8` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_REDUCE_XOR_W64_16` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_REDUCE_XOR_W64_8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_XOR_W8_16` | `[9]Emit` | `[9]Emit{...}` |  |
| `E_REDUCE_XOR_W8_2` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_REDUCE_XOR_W8_4` | `[5]Emit` | `[5]Emit{...}` |  |
| `E_REDUCE_XOR_W8_8` | `[7]Emit` | `[7]Emit{...}` |  |
| `E_VBUILD_FD_16` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_VBUILD_FD_8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VBUILD_FS_16` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_VBUILD_FS_4` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VBUILD_FS_8` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_VBUILD_W16_16` | `[8]Emit` | `[8]Emit{...}` |  |
| `E_VBUILD_W16_2` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VBUILD_W16_4` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_VBUILD_W16_8` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_VBUILD_W32_16` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_VBUILD_W32_4` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VBUILD_W32_8` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_VBUILD_W64_16` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_VBUILD_W64_8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VBUILD_W8_16` | `[16]Emit` | `[16]Emit{...}` |  |
| `E_VBUILD_W8_2` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_VBUILD_W8_4` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_VBUILD_W8_8` | `[8]Emit` | `[8]Emit{...}` |  |
| `E_VEXTRACT_FD` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VEXTRACT_FS` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VEXTRACT_W16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VEXTRACT_W32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VEXTRACT_W64` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VEXTRACT_W8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VINSERT_FD` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VINSERT_FS` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VINSERT_W16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VINSERT_W32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VINSERT_W64` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VINSERT_W8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHL_IMM_W8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHL_IMM_W16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHL_IMM_W32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHL_IMM_W64` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHR_U_IMM_W8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHR_U_IMM_W16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHR_U_IMM_W32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHR_U_IMM_W64` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHR_S_IMM_W8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHR_S_IMM_W16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHR_S_IMM_W32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHR_S_IMM_W64` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_DUP_A_FD_16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_DUP_A_FD_8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_DUP_A_FS_16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_DUP_A_FS_8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_DUP_A_W16_16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_DUP_A_W16_8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_DUP_A_W32_16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_DUP_A_W32_8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_DUP_A_W64_16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_DUP_A_W64_8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_DUP_A_W8_16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_DUP_A_W8_8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_DUP_B_FD_16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_DUP_B_FD_8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_DUP_B_FS_16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_DUP_B_FS_8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_DUP_B_W16_16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_DUP_B_W16_8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_DUP_B_W32_16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_DUP_B_W32_8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_DUP_B_W64_16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_DUP_B_W64_8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_DUP_B_W8_16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_DUP_B_W8_8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_EXT_AB_16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_EXT_AB_8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_EXT_A_16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_EXT_A_8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_EXT_B_16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_EXT_B_8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_REV16_W8_16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_REV16_W8_8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_REV32_W16_16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_REV32_W16_8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_REV32_W8_16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_REV32_W8_8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_REV64_FS_16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_REV64_FS_8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_REV64_W16_16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_REV64_W16_8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_REV64_W32_16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_REV64_W32_8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_REV64_W8_16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_REV64_W8_8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_TBL_A_16` | `[11]Emit` | `[11]Emit{...}` |  |
| `E_VSHUFFLE_TBL_A_8` | `[6]Emit` | `[6]Emit{...}` |  |
| `E_VSHUFFLE_TBL_B_16` | `[11]Emit` | `[11]Emit{...}` |  |
| `E_VSHUFFLE_TBL_B_8` | `[6]Emit` | `[6]Emit{...}` |  |
| `E_VSHUFFLE_TBL_TBX_16` | `[22]Emit` | `[22]Emit{...}` |  |
| `E_VSHUFFLE_TBL_TBX_8` | `[12]Emit` | `[12]Emit{...}` |  |
| `E_VSHUFFLE_TRN1_FD_16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_TRN1_FS_16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_TRN1_FS_8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_TRN1_W16_16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_TRN1_W16_8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_TRN1_W32_16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_TRN1_W32_8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_TRN1_W64_16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_TRN1_W8_16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_TRN1_W8_8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_TRN2_FD_16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_TRN2_FS_16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_TRN2_FS_8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_TRN2_W16_16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_TRN2_W16_8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_TRN2_W32_16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_TRN2_W32_8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_TRN2_W64_16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_TRN2_W8_16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_TRN2_W8_8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_UZP1_FD_16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_UZP1_FS_16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_UZP1_FS_8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_UZP1_W16_16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_UZP1_W16_8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_UZP1_W32_16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_UZP1_W32_8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_UZP1_W64_16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_UZP1_W8_16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_UZP1_W8_8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_UZP2_FD_16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_UZP2_FS_16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_UZP2_FS_8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_UZP2_W16_16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_UZP2_W16_8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_UZP2_W32_16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_UZP2_W32_8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_UZP2_W64_16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_UZP2_W8_16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_UZP2_W8_8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_ZIP1_FD_16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_ZIP1_FS_16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_ZIP1_FS_8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_ZIP1_W16_16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_ZIP1_W16_8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_ZIP1_W32_16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_ZIP1_W32_8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_ZIP1_W64_16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_ZIP1_W8_16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_ZIP1_W8_8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_ZIP2_FD_16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_ZIP2_FS_16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_ZIP2_FS_8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_ZIP2_W16_16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_ZIP2_W16_8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_ZIP2_W32_16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_ZIP2_W32_8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_ZIP2_W64_16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_ZIP2_W8_16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_ZIP2_W8_8` | `[1]Emit` | `[1]Emit{...}` |  |
| `N_MUL_EXT_LOW_U` | `[1]Node` | `[1]Node{...}` | the patterns, tests and emits of the widening multiplies and what folds into them |
| `N_MUL_EXT_HIGH_U` | `[1]Node` | `[1]Node{...}` |  |
| `N_MUL_EXT_LOW_S` | `[1]Node` | `[1]Node{...}` |  |
| `N_MUL_EXT_HIGH_S` | `[1]Node` | `[1]Node{...}` |  |
| `N_MUL_SUM_U` | `[1]Node` | `[1]Node{...}` |  |
| `N_MUL_SUM_S` | `[1]Node` | `[1]Node{...}` |  |
| `N_ADD_MUL_EXT_U_O1` | `[2]Node` | `[2]Node{...}` |  |
| `N_ADD_MUL_EXT_U_O0` | `[2]Node` | `[2]Node{...}` |  |
| `N_ADD_MUL_EXT_S_O1` | `[2]Node` | `[2]Node{...}` |  |
| `N_ADD_MUL_EXT_S_O0` | `[2]Node` | `[2]Node{...}` |  |
| `N_ADD_MUL_EXT_LOW_U_O1` | `[2]Node` | `[2]Node{...}` |  |
| `N_ADD_MUL_EXT_LOW_U_O0` | `[2]Node` | `[2]Node{...}` |  |
| `N_ADD_MUL_EXT_LOW_S_O1` | `[2]Node` | `[2]Node{...}` |  |
| `N_ADD_MUL_EXT_LOW_S_O0` | `[2]Node` | `[2]Node{...}` |  |
| `N_ADD_MUL_EXT_HIGH_U_O1` | `[2]Node` | `[2]Node{...}` |  |
| `N_ADD_MUL_EXT_HIGH_U_O0` | `[2]Node` | `[2]Node{...}` |  |
| `N_ADD_MUL_EXT_HIGH_S_O1` | `[2]Node` | `[2]Node{...}` |  |
| `N_ADD_MUL_EXT_HIGH_S_O0` | `[2]Node` | `[2]Node{...}` |  |
| `N_ADD_MUL_SUM_U_O1` | `[2]Node` | `[2]Node{...}` |  |
| `N_ADD_MUL_SUM_U_O0` | `[2]Node` | `[2]Node{...}` |  |
| `N_ADD_MUL_SUM_S_O1` | `[2]Node` | `[2]Node{...}` |  |
| `N_ADD_MUL_SUM_S_O0` | `[2]Node` | `[2]Node{...}` |  |
| `T_O10_LW8` | `[1]Test` | `[1]Test{...}` |  |
| `T_O10_LW16` | `[1]Test` | `[1]Test{...}` |  |
| `T_O10_LW32` | `[1]Test` | `[1]Test{...}` |  |
| `T_O10_LW8_X10_LW32` | `[2]Test` | `[2]Test{...}` |  |
| `T_O00_LW8_X00_LW32` | `[2]Test` | `[2]Test{...}` |  |
| `E_MUL_EXT_HIGH_U_W8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_MUL_EXT_HIGH_U_W16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_MUL_EXT_HIGH_U_W32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_MUL_EXT_HIGH_U_W8_8` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_MUL_EXT_HIGH_U_W8_4` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_MUL_EXT_HIGH_U_W8_2` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_MUL_EXT_HIGH_U_W16_8` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_MUL_EXT_HIGH_U_W16_4` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_MUL_EXT_HIGH_U_W32_8` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_MUL_EXT_HIGH_S_W8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_MUL_EXT_HIGH_S_W16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_MUL_EXT_HIGH_S_W32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_MUL_EXT_HIGH_S_W8_8` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_MUL_EXT_HIGH_S_W8_4` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_MUL_EXT_HIGH_S_W8_2` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_MUL_EXT_HIGH_S_W16_8` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_MUL_EXT_HIGH_S_W16_4` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_MUL_EXT_HIGH_S_W32_8` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_ADD00_MUL_EXT_U_W8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_ADD00_MUL_EXT_HIGH_U_W8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_ADD01_MUL_EXT_U_W8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_ADD01_MUL_EXT_HIGH_U_W8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_ADD00_MUL_EXT_U_W16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_ADD00_MUL_EXT_HIGH_U_W16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_ADD01_MUL_EXT_U_W16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_ADD01_MUL_EXT_HIGH_U_W16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_ADD00_MUL_EXT_U_W32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_ADD00_MUL_EXT_HIGH_U_W32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_ADD01_MUL_EXT_U_W32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_ADD01_MUL_EXT_HIGH_U_W32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_ADD00_MUL_EXT_S_W8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_ADD00_MUL_EXT_HIGH_S_W8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_ADD01_MUL_EXT_S_W8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_ADD01_MUL_EXT_HIGH_S_W8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_ADD00_MUL_EXT_S_W16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_ADD00_MUL_EXT_HIGH_S_W16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_ADD01_MUL_EXT_S_W16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_ADD01_MUL_EXT_HIGH_S_W16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_ADD00_MUL_EXT_S_W32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_ADD00_MUL_EXT_HIGH_S_W32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_ADD01_MUL_EXT_S_W32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_ADD01_MUL_EXT_HIGH_S_W32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_ADD00_MUL_SUM_U_B16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_ADD01_MUL_SUM_U_B16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_MUL_SUM_U_B16` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_ADD00_MUL_SUM_U_B8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_ADD01_MUL_SUM_U_B8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_MUL_SUM_U_B8` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_ADD00_MUL_SUM_S_B16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_ADD01_MUL_SUM_S_B16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_MUL_SUM_S_B16` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_ADD00_MUL_SUM_S_B8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_ADD01_MUL_SUM_S_B8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_MUL_SUM_S_B8` | `[3]Emit` | `[3]Emit{...}` |  |
| `N_CBR_NE_REDUCE_OR` | `[3]Node` | `[3]Node{...}` | the patterns, tests and emits of a branch on a reduced vector |
| `N_CBR_EQ_REDUCE_OR` | `[3]Node` | `[3]Node{...}` |  |
| `T_O20_LW8` | `[1]Test` | `[1]Test{...}` |  |
| `T_O20_LW16` | `[1]Test` | `[1]Test{...}` |  |
| `T_O20_LW32` | `[1]Test` | `[1]Test{...}` |  |
| `T_O20_LW64` | `[1]Test` | `[1]Test{...}` |  |
| `E_ANY_8` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_ANY_8_EQ` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_ANY_16` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_ANY_16_EQ` | `[4]Emit` | `[4]Emit{...}` |  |

## Functions

### operand_2

```mach
pub fun operand_2(mt: *Match) bool
```

the root reads a vector of 2, 4, 8 or 16 bytes

### operand_4

```mach
pub fun operand_4(mt: *Match) bool
```

the root reads a vector of 4 bytes

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether operand 0 of the root is a vector of exactly 4 bytes |

### operand_8

```mach
pub fun operand_8(mt: *Match) bool
```

the root reads a vector of 8 bytes

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether operand 0 of the root is a vector of exactly 8 bytes |

### operand_16

```mach
pub fun operand_16(mt: *Match) bool
```

the root reads a vector of 16 bytes

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether operand 0 of the root is a vector of exactly 16 bytes |

### result_2

```mach
pub fun result_2(mt: *Match) bool
```

the root gives a vector of 2, 4, 8 or 16 bytes

### result_4

```mach
pub fun result_4(mt: *Match) bool
```

the root gives a vector of 4 bytes

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether the root's result is a vector of exactly 4 bytes |

### result_8

```mach
pub fun result_8(mt: *Match) bool
```

the root gives a vector of 8 bytes

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether the root's result is a vector of exactly 8 bytes |

### result_16

```mach
pub fun result_16(mt: *Match) bool
```

the root gives a vector of 16 bytes

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether the root's result is a vector of exactly 16 bytes |

### lane

```mach
pub fun lane(mt: *Match) opt[i64]
```

the lane the root names, the immediate of umov, ins and dup

### count_below

```mach
pub fun count_below(mt: *Match) bool
```

the root shifts left by one known count below its lane width, the range of
shl's immediate

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether every lane shifts by one count from 0 to the lane's bits less one |

### count_within

```mach
pub fun count_within(mt: *Match) bool
```

the root shifts right by one known count from 1 to its lane width, the range
of ushr's and sshr's immediate

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether every lane shifts by one count from 1 to the lane's bits |

### count

```mach
pub fun count(mt: *Match) opt[i64]
```

the count, the immediate of shl, ushr and sshr

| Parameter | |
| :--- | :--- |
| `mt` | the match the immediate is computed from |
| **returns** | the count, none when the count is no one known integer |

### dup_a_8

```mach
pub fun dup_a_8(mt: *Match) bool
```

a broadcast of a lane of the first or the second operand, into a result of
at most 8 bytes or of 16

### dup_a_16

```mach
pub fun dup_a_16(mt: *Match) bool
```

a broadcast of a lane of the first operand into a result of 16 bytes

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether every lane of a result of more than 8 bytes is one lane of operand 0 |

### dup_b_8

```mach
pub fun dup_b_8(mt: *Match) bool
```

a broadcast of a lane of the second operand into a result of at most 8 bytes

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether every lane of a result of at most 8 bytes is one lane of operand 1 |

### dup_b_16

```mach
pub fun dup_b_16(mt: *Match) bool
```

a broadcast of a lane of the second operand into a result of 16 bytes

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether every lane of a result of more than 8 bytes is one lane of operand 1 |

### dup_lane_a

```mach
pub fun dup_lane_a(mt: *Match) opt[i64]
```

the lane dup broadcasts

### dup_lane_b

```mach
pub fun dup_lane_b(mt: *Match) opt[i64]
```

the lane of the second operand dup broadcasts

| Parameter | |
| :--- | :--- |
| `mt` | the match the immediate is computed from |
| **returns** | the lane, none when the shuffle is no broadcast of one lane of operand 1 |

### low_a

```mach
pub fun low_a(mt: *Match) bool
```

a run of the first operand's lanes from its lane 0, which stands at the bottom of the register as it is

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether the result is the first lanes of operand 0 in order |

### low_at_1

```mach
pub fun low_at_1(mt: *Match) bool
```

the second node takes the low half of a vector of 16 bytes

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether node 1 is the lower 8 bytes of its operand 0 in order |

### high_at_1

```mach
pub fun high_at_1(mt: *Match) bool
```

the second node takes the high half of a vector of 16 bytes

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether node 1 is the upper 8 bytes of its operand 0 in order |

### ext_a_8

```mach
pub fun ext_a_8(mt: *Match) bool
```

a run of the first operand's lanes moved to the bottom by ext, the operand of at most 8 bytes

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether the result is consecutive lanes of operand 0, which holds at most 8 bytes |

### ext_a_16

```mach
pub fun ext_a_16(mt: *Match) bool
```

a run of the first operand's lanes moved to the bottom by ext, the operand of 16 bytes

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether the result is consecutive lanes of operand 0, which holds 16 bytes |

### ext_b_8

```mach
pub fun ext_b_8(mt: *Match) bool
```

a run of the second operand's lanes moved to the bottom by ext, the operand of at most 8 bytes

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether the result is consecutive lanes of operand 1, which holds at most 8 bytes |

### ext_b_16

```mach
pub fun ext_b_16(mt: *Match) bool
```

a run of the second operand's lanes moved to the bottom by ext, the operand of 16 bytes

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether the result is consecutive lanes of operand 1, which holds 16 bytes |

### ext_a_bytes

```mach
pub fun ext_a_bytes(mt: *Match) opt[i64]
```

the bytes ext moves the run down by

### ext_b_bytes

```mach
pub fun ext_b_bytes(mt: *Match) opt[i64]
```

the bytes ext moves a run of the second operand's lanes down by

| Parameter | |
| :--- | :--- |
| `mt` | the match the immediate is computed from |
| **returns** | the run's first lane in bytes, none when the result is no run of operand 1 |

### ext_ab_8

```mach
pub fun ext_ab_8(mt: *Match) bool
```

a run of the lanes of two operands of 8 bytes joined, which ext of the two takes

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether the result is consecutive lanes of the joined operands of exactly 8 bytes |

### ext_ab_16

```mach
pub fun ext_ab_16(mt: *Match) bool
```

a run of the lanes of two operands of 16 bytes joined, which ext of the two takes

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether the result is consecutive lanes of the joined operands of exactly 16 bytes |

### ext_ab_bytes

```mach
pub fun ext_ab_bytes(mt: *Match) opt[i64]
```

the bytes ext of two joined operands moves the run down by

| Parameter | |
| :--- | :--- |
| `mt` | the match the immediate is computed from |
| **returns** | the run's first lane in bytes, read for operands of 8 bytes and then of 16, none when the result is no such run |

### zip1_8

```mach
pub fun zip1_8(mt: *Match) bool
```

a shuffle of two vectors of 8 bytes that zip1 gives

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether each lane of the result, of the operands' type, is the lane zip1 takes |

### zip1_16

```mach
pub fun zip1_16(mt: *Match) bool
```

a shuffle of two vectors of 16 bytes that zip1 gives

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether each lane of the result, of the operands' type, is the lane zip1 takes |

### zip2_8

```mach
pub fun zip2_8(mt: *Match) bool
```

a shuffle of two vectors of 8 bytes that zip2 gives

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether each lane of the result, of the operands' type, is the lane zip2 takes |

### zip2_16

```mach
pub fun zip2_16(mt: *Match) bool
```

a shuffle of two vectors of 16 bytes that zip2 gives

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether each lane of the result, of the operands' type, is the lane zip2 takes |

### uzp1_8

```mach
pub fun uzp1_8(mt: *Match) bool
```

a shuffle of two vectors of 8 bytes that uzp1 gives

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether each lane of the result, of the operands' type, is the lane uzp1 takes |

### uzp1_16

```mach
pub fun uzp1_16(mt: *Match) bool
```

a shuffle of two vectors of 16 bytes that uzp1 gives

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether each lane of the result, of the operands' type, is the lane uzp1 takes |

### uzp2_8

```mach
pub fun uzp2_8(mt: *Match) bool
```

a shuffle of two vectors of 8 bytes that uzp2 gives

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether each lane of the result, of the operands' type, is the lane uzp2 takes |

### uzp2_16

```mach
pub fun uzp2_16(mt: *Match) bool
```

a shuffle of two vectors of 16 bytes that uzp2 gives

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether each lane of the result, of the operands' type, is the lane uzp2 takes |

### trn1_8

```mach
pub fun trn1_8(mt: *Match) bool
```

a shuffle of two vectors of 8 bytes that trn1 gives

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether each lane of the result, of the operands' type, is the lane trn1 takes |

### trn1_16

```mach
pub fun trn1_16(mt: *Match) bool
```

a shuffle of two vectors of 16 bytes that trn1 gives

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether each lane of the result, of the operands' type, is the lane trn1 takes |

### trn2_8

```mach
pub fun trn2_8(mt: *Match) bool
```

a shuffle of two vectors of 8 bytes that trn2 gives

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether each lane of the result, of the operands' type, is the lane trn2 takes |

### trn2_16

```mach
pub fun trn2_16(mt: *Match) bool
```

a shuffle of two vectors of 16 bytes that trn2 gives

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether each lane of the result, of the operands' type, is the lane trn2 takes |

### rev16_8

```mach
pub fun rev16_8(mt: *Match) bool
```

a reversal of the first operand's lanes within each group of 16 bits, in vectors of at most 8 bytes

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether operand and result hold at most 8 bytes and each lane of the result is the lane rev16 places there |

### rev16_16

```mach
pub fun rev16_16(mt: *Match) bool
```

a reversal of the first operand's lanes within each group of 16 bits, in vectors of 16 bytes

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether operand and result hold more than 8 bytes and each lane of the result is the lane rev16 places there |

### rev32_8

```mach
pub fun rev32_8(mt: *Match) bool
```

a reversal of the first operand's lanes within each group of 32 bits, in vectors of at most 8 bytes

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether operand and result hold at most 8 bytes and each lane of the result is the lane rev32 places there |

### rev32_16

```mach
pub fun rev32_16(mt: *Match) bool
```

a reversal of the first operand's lanes within each group of 32 bits, in vectors of 16 bytes

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether operand and result hold more than 8 bytes and each lane of the result is the lane rev32 places there |

### rev64_8

```mach
pub fun rev64_8(mt: *Match) bool
```

a reversal of the first operand's lanes within each group of 64 bits, in vectors of at most 8 bytes

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether operand and result hold at most 8 bytes and each lane of the result is the lane rev64 places there |

### rev64_16

```mach
pub fun rev64_16(mt: *Match) bool
```

a reversal of the first operand's lanes within each group of 64 bits, in vectors of 16 bytes

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether operand and result hold more than 8 bytes and each lane of the result is the lane rev64 places there |

### single_a_8

```mach
pub fun single_a_8(mt: *Match) bool
```

a shuffle tbl looks up in one operand, a result of at most 8 bytes or of 16

### single_a_16

```mach
pub fun single_a_16(mt: *Match) bool
```

a shuffle tbl looks up in the first operand, a result of 16 bytes

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether every lane of a result of more than 8 bytes comes from operand 0 |

### single_b_8

```mach
pub fun single_b_8(mt: *Match) bool
```

a shuffle tbl looks up in the second operand, a result of at most 8 bytes

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether every lane of a result of at most 8 bytes comes from operand 1 |

### single_b_16

```mach
pub fun single_b_16(mt: *Match) bool
```

a shuffle tbl looks up in the second operand, a result of 16 bytes

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether every lane of a result of more than 8 bytes comes from operand 1 |

### pair_8

```mach
pub fun pair_8(mt: *Match) bool
```

a shuffle tbl and tbx look up in both operands

### pair_16

```mach
pub fun pair_16(mt: *Match) bool
```

a shuffle tbl and tbx look up in both operands, a result of 16 bytes

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether the root states a shuffle and its result holds more than 8 bytes |

### sel_a_low_0

```mach
pub fun sel_a_low_0(mt: *Match) opt[i64]
```

chunk 0 of the low doubleword of the selector tbl looks the first operand's bytes up by

| Parameter | |
| :--- | :--- |
| `mt` | the match the immediate is computed from |
| **returns** | the chunk's sixteen bits, none when the root states no shuffle |

### sel_a_low_1

```mach
pub fun sel_a_low_1(mt: *Match) opt[i64]
```

chunk 1 of the low doubleword of the selector tbl looks the first operand's bytes up by

| Parameter | |
| :--- | :--- |
| `mt` | the match the immediate is computed from |
| **returns** | the chunk's sixteen bits, none when the root states no shuffle |

### sel_a_low_2

```mach
pub fun sel_a_low_2(mt: *Match) opt[i64]
```

chunk 2 of the low doubleword of the selector tbl looks the first operand's bytes up by

| Parameter | |
| :--- | :--- |
| `mt` | the match the immediate is computed from |
| **returns** | the chunk's sixteen bits, none when the root states no shuffle |

### sel_a_low_3

```mach
pub fun sel_a_low_3(mt: *Match) opt[i64]
```

chunk 3 of the low doubleword of the selector tbl looks the first operand's bytes up by

| Parameter | |
| :--- | :--- |
| `mt` | the match the immediate is computed from |
| **returns** | the chunk's sixteen bits, none when the root states no shuffle |

### sel_b_low_0

```mach
pub fun sel_b_low_0(mt: *Match) opt[i64]
```

chunk 0 of the low doubleword of the selector tbl looks the second operand's bytes up by

| Parameter | |
| :--- | :--- |
| `mt` | the match the immediate is computed from |
| **returns** | the chunk's sixteen bits, none when the root states no shuffle |

### sel_b_low_1

```mach
pub fun sel_b_low_1(mt: *Match) opt[i64]
```

chunk 1 of the low doubleword of the selector tbl looks the second operand's bytes up by

| Parameter | |
| :--- | :--- |
| `mt` | the match the immediate is computed from |
| **returns** | the chunk's sixteen bits, none when the root states no shuffle |

### sel_b_low_2

```mach
pub fun sel_b_low_2(mt: *Match) opt[i64]
```

chunk 2 of the low doubleword of the selector tbl looks the second operand's bytes up by

| Parameter | |
| :--- | :--- |
| `mt` | the match the immediate is computed from |
| **returns** | the chunk's sixteen bits, none when the root states no shuffle |

### sel_b_low_3

```mach
pub fun sel_b_low_3(mt: *Match) opt[i64]
```

chunk 3 of the low doubleword of the selector tbl looks the second operand's bytes up by

| Parameter | |
| :--- | :--- |
| `mt` | the match the immediate is computed from |
| **returns** | the chunk's sixteen bits, none when the root states no shuffle |

### sel_a_high_0

```mach
pub fun sel_a_high_0(mt: *Match) opt[i64]
```

chunk 0 of the high doubleword of the selector tbl looks the first operand's bytes up by

| Parameter | |
| :--- | :--- |
| `mt` | the match the immediate is computed from |
| **returns** | the chunk's sixteen bits, none when the root states no shuffle |

### sel_a_high_1

```mach
pub fun sel_a_high_1(mt: *Match) opt[i64]
```

chunk 1 of the high doubleword of the selector tbl looks the first operand's bytes up by

| Parameter | |
| :--- | :--- |
| `mt` | the match the immediate is computed from |
| **returns** | the chunk's sixteen bits, none when the root states no shuffle |

### sel_a_high_2

```mach
pub fun sel_a_high_2(mt: *Match) opt[i64]
```

chunk 2 of the high doubleword of the selector tbl looks the first operand's bytes up by

| Parameter | |
| :--- | :--- |
| `mt` | the match the immediate is computed from |
| **returns** | the chunk's sixteen bits, none when the root states no shuffle |

### sel_a_high_3

```mach
pub fun sel_a_high_3(mt: *Match) opt[i64]
```

chunk 3 of the high doubleword of the selector tbl looks the first operand's bytes up by

| Parameter | |
| :--- | :--- |
| `mt` | the match the immediate is computed from |
| **returns** | the chunk's sixteen bits, none when the root states no shuffle |

### sel_b_high_0

```mach
pub fun sel_b_high_0(mt: *Match) opt[i64]
```

chunk 0 of the high doubleword of the selector tbl looks the second operand's bytes up by

| Parameter | |
| :--- | :--- |
| `mt` | the match the immediate is computed from |
| **returns** | the chunk's sixteen bits, none when the root states no shuffle |

### sel_b_high_1

```mach
pub fun sel_b_high_1(mt: *Match) opt[i64]
```

chunk 1 of the high doubleword of the selector tbl looks the second operand's bytes up by

| Parameter | |
| :--- | :--- |
| `mt` | the match the immediate is computed from |
| **returns** | the chunk's sixteen bits, none when the root states no shuffle |

### sel_b_high_2

```mach
pub fun sel_b_high_2(mt: *Match) opt[i64]
```

chunk 2 of the high doubleword of the selector tbl looks the second operand's bytes up by

| Parameter | |
| :--- | :--- |
| `mt` | the match the immediate is computed from |
| **returns** | the chunk's sixteen bits, none when the root states no shuffle |

### sel_b_high_3

```mach
pub fun sel_b_high_3(mt: *Match) opt[i64]
```

chunk 3 of the high doubleword of the selector tbl looks the second operand's bytes up by

| Parameter | |
| :--- | :--- |
| `mt` | the match the immediate is computed from |
| **returns** | the chunk's sixteen bits, none when the root states no shuffle |

### operand_2_at_1

```mach
pub fun operand_2_at_1(mt: *Match) bool
```

the shuffle a half form halves reads a vector of 2, 4 or 8 bytes

### operand_4_at_1

```mach
pub fun operand_4_at_1(mt: *Match) bool
```

the same of 4 bytes

### operand_8_at_1

```mach
pub fun operand_8_at_1(mt: *Match) bool
```

the same of 8 bytes

### operand_16_at_1

```mach
pub fun operand_16_at_1(mt: *Match) bool
```

the second node reads a vector of 16 bytes

### any_8

```mach
pub fun any_8(mt: *Match) bool
```

a branch on whether any lane of a vector is not zero (`cbr(ne(reduce.or(v), 0))`), with the vector at node 2 of 8
or 16 bytes: the vectoriser's test of whether a lane of a vector takes an exit, or a source's test of a lane mask.
a branch on whether every lane is zero (`eq`) is the same test, branching on `cbz`

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether the or is compared with zero and reads a vector of that many bytes |

### any_16

```mach
pub fun any_16(mt: *Match) bool
```

the same branch on a vector of 16 bytes (`any_8`)

