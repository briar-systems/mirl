[mirl](../../../README.md) / [target](../../README.md) / [register](../README.md) / [riscv](README.md) / **lanes**

# mirl.target.register.riscv.lanes

the risc-v vector rules: the v extension's loads, stores, lanewise
operations, splat, extract, insert, slides, shuffles and reductions, the guards they read and
the immediates they compute

a vector the v unit holds is in one register at lmul 1, its lanes from lane
0 at the low bits, and the bits above it are undefined, so a rule reads no
lane past the vector's and may write any (rvv 1.0, section 4.5 "mapping for
lmul = 1"). its length is the build's vlen, which only a zvl extension
bounds, so every vector instruction a rule emits states the vtype and the
vector length it runs at as its configuration state (`Stated.matched`), the
length the lanes of the vector the root gives, reads or stores, one for a
move of lane 0 and the lane plus one for an insert. the configure step
establishes a state only where it differs from the one in force (section 6
"configuration-setting instructions", `mirl.target.register.riscv.vtype`),
so the rules of one block that run at one state share one vsetivli. the
vtype is tail and mask agnostic and lmul 1, but an insert
keeps the tail undisturbed and a narrowing runs at a fractional lmul. no
rule is masked.

on rv32 a 64-bit lane moves through two general registers in the words
forms of the wide legalisation. vmv.x.s gives a lane's low word and vsrl.vx
by 32 the high one, and the two words of a lane are built at sew 32 and
slid up or gathered into place at sew 64, since vmv.s.x and vmv.v.x sign
extend a word at sew 64 (section 16.1).

no rule reads or writes the mask register v0, so a comparison is packed only
as the sign extension of its mask to lanes as wide as those compared (the
unit's masks are widened), all ones where it holds, made of unmasked
integer instructions: equal and not equal from x = a ^ b, whose sign of
x | -x is set unless x is zero, spread over the lane by vsra by w - 1.
signed less from the sign of d ^ ((a ^ b) \& (d ^ a)), d = a - b. unsigned
less from the sign of (~a \& b) | ((~a | b) \& d) (hacker's delight 2-12).
less or equal as the complement of less with the operands exchanged. vsra
takes five bits of count, so a 64 bit lane spreads by vsra.vx of 63 set by
addi. a shift of every lane by one known count below w is one instruction, or
two where the count takes six bits. a shift by a count per lane shifts by the
count modulo w and fixes
the lanes whose count is w or more, read unsigned: (count >> log2 w) - 1 is
negative only where the count is below w, so its spread keeps the left and
logical right shifts through vand, and the spread of -(count >> log2 w), all
ones where the count is w or more, or-ed into the count makes an
arithmetic shift's count w - 1 there. no row is vminu or vmerge, which zvkt
does not hold independent or which read v0.

a load or a store is vle or vse at the lane width where the access is
aligned to a lane, and vle8 or vse8 of the vector's bytes otherwise, since a
misaligned element may trap (section 7.3). a lane's index is the root's
immediate, which the computed sources turn into the offset of vslidedown and
vslideup and the vector length an insert writes up to. an extract slides
the lane down to lane 0 and moves it out by vmv.x.s or vfmv.f.s, and an
insert moves the scalar into lane 0 of a temporary under a vector length of
one, tail agnostic, so the move reads nothing the temporary held, and slides
it up into the vector under a vector length of the lane plus one, tail
undisturbed (sections 16.1 to 16.3).

a reduction reads its seed from lane 0 of a register (section 14): the
vector itself where the operation is idempotent, a minimum, maximum, and or
or, and a lane of zero, or of negative zero for a float sum, made by vmv.s.x
and vfsgnjn.vv, which is mirl's choice of identity. a reduction of one lane
is that lane. vfredosum adds in lane order from the seed, as reduce.fadd.seq
does, and vfredusum in an order the implementation picks, which the ir
leaves free. vfredmin, vfredmax, vfmin and vfmax give the other operand for
one nan operand and the canonical nan for two (section 13.11), as fminnum and
fmaxnum do on risc-v. rvv has no product reduction and no ieee minimum or
maximum, so those stay lane by lane.

Source: [`src/target/register/riscv/lanes.mach`](../../../../../src/target/register/riscv/lanes.mach)

Uses types from [`mirl.machine.vstate`](../../../machine/vstate.md).

| Functions | |
| :--- | :--- |
| [`result_count`](#result_count) | the vector length a rule runs at: the lanes of the vector the root gives, reads or stores, or its bytes for a load or a store of bytes |
| [`operand_count`](#operand_count) | the lane count of the vector the root reads |
| [`stored_count`](#stored_count) | the lane count of the vector a store writes |
| [`result_bytes`](#result_bytes) | the bytes of the vector a load gives, the length of a load of bytes |
| [`stored_bytes`](#stored_bytes) | the bytes of the vector a store writes, the length of a store of bytes |
| [`lane`](#lane) | the lane, the offset of a slide |
| [`count`](#count) | the count a shift root shifts every lane by, where it is one known integer (`mirl.ir.uniform.bits`) below the lane's width, the range vsll, vsrl and vsra read a count in |
| [`one_count`](#one_count) | whether the root shifts every lane by one known count (`count`) |
| [`near_count`](#near_count) | whether the root shifts every lane by one known count (`count`) of five bits, the immediate of vsll.vi, vsrl.vi and vsra.vi |
| [`lane_after`](#lane_after) | the lane plus one, the vector length an insert writes up to |
| [`lane_zero`](#lane_zero) | the root names lane 0 |
| [`single`](#single) | the root reduces a vector of one lane, or of more |
| [`several`](#several) | the root reduces a vector of more than one lane |
| [`load_aligned`](#load_aligned) | the access is aligned to a lane of the vector it loads or stores |
| [`store_aligned`](#store_aligned) | the store is aligned to a lane of the vector it writes |
| [`built_count`](#built_count) | the state a vector constant a materialisation rule builds is made under: its lanes' width, from e8 to e64, and their count, none for a lane of any other width |
| [`slide_down`](#slide_down) | the lanes a slide moves its first operand down by, the offset of its vslidedown |
| [`slide_up`](#slide_up) | the lanes left of a slide's first operand once moved, the offset of the vslideup that puts the second above them |
| [`low_run`](#low_run) | a shuffle taking the first lanes of its first operand in order, which stand at the bottom of the register group as they are |
| [`low_run_at_1`](#low_run_at_1) | the second node is a shuffle taking the first lanes of its first operand in order (`low_run`) |
| [`high_run`](#high_run) | a shuffle taking lanes of its first operand in order from one vslidedown.vi moves to the bottom, whose offset holds five bits |
| [`low_from_a`](#low_from_a) | a result of two lanes, the low one from the first operand and the high one from the second |
| [`low_from_b`](#low_from_b) | a result of two lanes, the low one from the second operand and the high one from the first |
| [`spread_a`](#spread_a) | a result whose every lane is one lane of the first operand, which vrgather's immediate holds |
| [`spread_b`](#spread_b) | a result whose every lane is one lane of the second operand, which vrgather's immediate holds |
| [`gathers_w8`](#gathers_w8) | a shuffle of byte lanes |
| [`gathers_w8_single`](#gathers_w8_single) | a shuffle of byte lanes taking every lane from its first operand |
| [`gathers_w16`](#gathers_w16) | a shuffle of 16 bit lanes |
| [`gathers_w16_single`](#gathers_w16_single) | a shuffle of 16 bit lanes taking every lane from its first operand |
| [`gathers_w32`](#gathers_w32) | a shuffle of 32 bit lanes |
| [`gathers_w32_single`](#gathers_w32_single) | a shuffle of 32 bit lanes taking every lane from its first operand |
| [`gathers_w64`](#gathers_w64) | a shuffle of 64 bit lanes |
| [`gathers_w64_single`](#gathers_w64_single) | a shuffle of 64 bit lanes taking every lane from its first operand |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `N_ADD` | `[1]Node` | `[1]Node{...}` | the node patterns the lane rules match |
| `N_SMIN` | `[1]Node` | `[1]Node{...}` |  |
| `N_SMAX` | `[1]Node` | `[1]Node{...}` |  |
| `N_UMIN` | `[1]Node` | `[1]Node{...}` |  |
| `N_UMAX` | `[1]Node` | `[1]Node{...}` |  |
| `N_AND` | `[1]Node` | `[1]Node{...}` |  |
| `N_AND_NOT` | `[2]Node` | `[2]Node{...}` |  |
| `N_BITCAST` | `[1]Node` | `[1]Node{...}` |  |
| `N_DECLASSIFY` | `[1]Node` | `[1]Node{...}` |  |
| `N_EXT_S` | `[1]Node` | `[1]Node{...}` |  |
| `N_EXT_U` | `[1]Node` | `[1]Node{...}` |  |
| `N_FCOPYSIGN` | `[1]Node` | `[1]Node{...}` |  |
| `N_FABS` | `[1]Node` | `[1]Node{...}` |  |
| `N_FADD` | `[1]Node` | `[1]Node{...}` |  |
| `N_FDIV` | `[1]Node` | `[1]Node{...}` |  |
| `N_FMA` | `[1]Node` | `[1]Node{...}` |  |
| `N_FMAXNUM` | `[1]Node` | `[1]Node{...}` |  |
| `N_FMINNUM` | `[1]Node` | `[1]Node{...}` |  |
| `N_FMUL` | `[1]Node` | `[1]Node{...}` |  |
| `N_FNEG` | `[1]Node` | `[1]Node{...}` |  |
| `N_FSQRT` | `[1]Node` | `[1]Node{...}` |  |
| `N_FDEMOTE` | `[1]Node` | `[1]Node{...}` |  |
| `N_FPROMOTE` | `[1]Node` | `[1]Node{...}` |  |
| `N_FPROMOTE_LOW` | `[2]Node` | `[2]Node{...}` |  |
| `N_FTOI_U` | `[1]Node` | `[1]Node{...}` |  |
| `N_FTOI_S` | `[1]Node` | `[1]Node{...}` |  |
| `N_ITOF_U` | `[1]Node` | `[1]Node{...}` |  |
| `N_ITOF_S` | `[1]Node` | `[1]Node{...}` |  |
| `N_FSUB` | `[1]Node` | `[1]Node{...}` |  |
| `N_LOAD` | `[1]Node` | `[1]Node{...}` |  |
| `N_MUL` | `[1]Node` | `[1]Node{...}` |  |
| `N_NEG` | `[1]Node` | `[1]Node{...}` |  |
| `N_NOT` | `[1]Node` | `[1]Node{...}` |  |
| `N_OR` | `[1]Node` | `[1]Node{...}` |  |
| `N_REDUCE_ADD` | `[1]Node` | `[1]Node{...}` |  |
| `N_REDUCE_AND` | `[1]Node` | `[1]Node{...}` |  |
| `N_REDUCE_FADD_ANY` | `[1]Node` | `[1]Node{...}` |  |
| `N_REDUCE_FADD_SEQ` | `[1]Node` | `[1]Node{...}` |  |
| `N_REDUCE_FMAXNUM` | `[1]Node` | `[1]Node{...}` |  |
| `N_REDUCE_FMINNUM` | `[1]Node` | `[1]Node{...}` |  |
| `N_REDUCE_OR` | `[1]Node` | `[1]Node{...}` |  |
| `N_REDUCE_SMAX` | `[1]Node` | `[1]Node{...}` |  |
| `N_REDUCE_SMIN` | `[1]Node` | `[1]Node{...}` |  |
| `N_REDUCE_UMAX` | `[1]Node` | `[1]Node{...}` |  |
| `N_REDUCE_UMIN` | `[1]Node` | `[1]Node{...}` |  |
| `N_REDUCE_XOR` | `[1]Node` | `[1]Node{...}` |  |
| `N_STORE` | `[1]Node` | `[1]Node{...}` |  |
| `N_SUB` | `[1]Node` | `[1]Node{...}` |  |
| `N_TRUNC` | `[1]Node` | `[1]Node{...}` |  |
| `N_VEXTRACT` | `[1]Node` | `[1]Node{...}` |  |
| `N_VINSERT` | `[1]Node` | `[1]Node{...}` |  |
| `N_SPLAT` | `[1]Node` | `[1]Node{...}` |  |
| `N_VEXTRACT_WORDS` | `[1]Node` | `[1]Node{...}` |  |
| `N_VINSERT_WORDS` | `[1]Node` | `[1]Node{...}` |  |
| `N_VSPLAT_WORDS` | `[1]Node` | `[1]Node{...}` |  |
| `N_REDUCE_ADD_WORDS` | `[1]Node` | `[1]Node{...}` |  |
| `N_REDUCE_AND_WORDS` | `[1]Node` | `[1]Node{...}` |  |
| `N_REDUCE_OR_WORDS` | `[1]Node` | `[1]Node{...}` |  |
| `N_REDUCE_XOR_WORDS` | `[1]Node` | `[1]Node{...}` |  |
| `N_REDUCE_SMIN_WORDS` | `[1]Node` | `[1]Node{...}` |  |
| `N_REDUCE_SMAX_WORDS` | `[1]Node` | `[1]Node{...}` |  |
| `N_REDUCE_UMIN_WORDS` | `[1]Node` | `[1]Node{...}` |  |
| `N_REDUCE_UMAX_WORDS` | `[1]Node` | `[1]Node{...}` |  |
| `N_XOR` | `[1]Node` | `[1]Node{...}` |  |
| `T_O0FD_X0VEC` | `[2]Test` | `[2]Test{...}` | the tests those patterns are taken under |
| `T_O0FS_X0VEC` | `[2]Test` | `[2]Test{...}` |  |
| `T_O0LFD` | `[1]Test` | `[1]Test{...}` |  |
| `T_O0LFS` | `[1]Test` | `[1]Test{...}` |  |
| `T_O0LW16` | `[1]Test` | `[1]Test{...}` |  |
| `T_O0LW16_X0LW32` | `[2]Test` | `[2]Test{...}` |  |
| `T_O0LW16_X0LW64` | `[2]Test` | `[2]Test{...}` |  |
| `T_O0LW16_X0LW8` | `[2]Test` | `[2]Test{...}` |  |
| `T_O0LW32` | `[1]Test` | `[1]Test{...}` |  |
| `T_O0LW32_X0LW16` | `[2]Test` | `[2]Test{...}` |  |
| `T_O0LW32_X0LW64` | `[2]Test` | `[2]Test{...}` |  |
| `T_O0LW32_X0LW8` | `[2]Test` | `[2]Test{...}` |  |
| `T_O0LW64` | `[1]Test` | `[1]Test{...}` |  |
| `T_O0LW64_O1W64R` | `[2]Test` | `[2]Test{...}` |  |
| `T_O0LW64_X0LW16` | `[2]Test` | `[2]Test{...}` |  |
| `T_O0LW64_X0LW32` | `[2]Test` | `[2]Test{...}` |  |
| `T_O0LW64_X0LW8` | `[2]Test` | `[2]Test{...}` |  |
| `T_O0LW64_X0W64R` | `[2]Test` | `[2]Test{...}` |  |
| `T_O0LW8` | `[1]Test` | `[1]Test{...}` |  |
| `T_O0LW8_X0LW16` | `[2]Test` | `[2]Test{...}` |  |
| `T_O0LW8_X0LW32` | `[2]Test` | `[2]Test{...}` |  |
| `T_O0LW8_X0LW64` | `[2]Test` | `[2]Test{...}` |  |
| `T_O0VEC` | `[1]Test` | `[1]Test{...}` |  |
| `T_O0VEC_X0FD` | `[2]Test` | `[2]Test{...}` |  |
| `T_O0VEC_X0FS` | `[2]Test` | `[2]Test{...}` |  |
| `T_O0VEC_X0VEC` | `[2]Test` | `[2]Test{...}` |  |
| `T_O0VEC_X0W16` | `[2]Test` | `[2]Test{...}` |  |
| `T_O0VEC_X0W32` | `[2]Test` | `[2]Test{...}` |  |
| `T_O0VEC_X0W64R` | `[2]Test` | `[2]Test{...}` |  |
| `T_O0VEC_X0W8` | `[2]Test` | `[2]Test{...}` |  |
| `T_O0W16_X0VEC` | `[2]Test` | `[2]Test{...}` |  |
| `T_O0W32_X0VEC` | `[2]Test` | `[2]Test{...}` |  |
| `T_O0W64R_X0VEC` | `[2]Test` | `[2]Test{...}` |  |
| `T_O0W8_X0VEC` | `[2]Test` | `[2]Test{...}` |  |
| `T_O1LFD` | `[1]Test` | `[1]Test{...}` |  |
| `T_O1LFS` | `[1]Test` | `[1]Test{...}` |  |
| `T_O1LW16` | `[1]Test` | `[1]Test{...}` |  |
| `T_O1LW32` | `[1]Test` | `[1]Test{...}` |  |
| `T_O1LW64` | `[1]Test` | `[1]Test{...}` |  |
| `T_O1LW8` | `[1]Test` | `[1]Test{...}` |  |
| `T_O1VEC` | `[1]Test` | `[1]Test{...}` |  |
| `T_X0LFD` | `[1]Test` | `[1]Test{...}` |  |
| `T_X0LFS` | `[1]Test` | `[1]Test{...}` |  |
| `T_X0LW16` | `[1]Test` | `[1]Test{...}` |  |
| `T_X0LW32` | `[1]Test` | `[1]Test{...}` |  |
| `T_O0LW64_X01W32R` | `[3]Test` | `[3]Test{...}` |  |
| `T_O0LW64_O12W32R` | `[3]Test` | `[3]Test{...}` |  |
| `T_X0LW64_O01W32R` | `[3]Test` | `[3]Test{...}` |  |
| `T_X0LW64` | `[1]Test` | `[1]Test{...}` |  |
| `T_X0LW8` | `[1]Test` | `[1]Test{...}` |  |
| `T_X0VEC` | `[1]Test` | `[1]Test{...}` |  |
| `E_ADD_W8` | `[1]Emit` | `[1]Emit{...}` | what the lane rules emit |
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
| `E_AND_W8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_AND_W16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_AND_W32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_AND_W64` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_AND_NOT_W8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_AND_NOT_W16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_AND_NOT_W32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_AND_NOT_W64` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_OR_W8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_OR_W16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_OR_W32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_OR_W64` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_XOR_W8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_XOR_W16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_XOR_W32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_XOR_W64` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_MUL_W8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_MUL_W16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_MUL_W32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_MUL_W64` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_NEG_W8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_NOT_W8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_NEG_W16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_NOT_W16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_NEG_W32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_NOT_W32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_NEG_W64` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_NOT_W64` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_FADD_FS` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_FADD_FD` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_FSUB_FS` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_FSUB_FD` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_FMUL_FS` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_FMUL_FD` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_FDIV_FS` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_FDIV_FD` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_FMINNUM_FS` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_FMINNUM_FD` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_FMAXNUM_FS` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_FMAXNUM_FD` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_FSQRT_FS` | `[1]Emit` | `[1]Emit{...}` |  |
| `T_O0LW32_X0LFS` | `[2]Test` | `[2]Test{...}` |  |
| `T_O0LFS_X0LW32` | `[2]Test` | `[2]Test{...}` |  |
| `T_O0LW64_X0LFD` | `[2]Test` | `[2]Test{...}` |  |
| `T_O0LFD_X0LFS` | `[2]Test` | `[2]Test{...}` |  |
| `T_O0LFS_X0LFD` | `[2]Test` | `[2]Test{...}` |  |
| `T_O0LFD_X0LW64` | `[2]Test` | `[2]Test{...}` |  |
| `E_ITOF_S_W32_FS` | `[1]Emit` | `[1]Emit{...}` | the conversions between integer and float lanes of one width |
| `E_ITOF_U_W32_FS` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_FTOI_S_FS_W32` | `[8]Emit` | `[8]Emit{...}` |  |
| `E_FTOI_U_FS_W32` | `[8]Emit` | `[8]Emit{...}` |  |
| `E_ITOF_S_W64_FD` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_ITOF_U_W64_FD` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_FDEMOTE_FD_FS` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_FPROMOTE_FS_FD` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_FPROMOTE_FS_FD_LOW` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_FTOI_S_FD_W64` | `[10]Emit` | `[10]Emit{...}` |  |
| `E_FTOI_U_FD_W64` | `[10]Emit` | `[10]Emit{...}` |  |
| `E_FNEG_FS` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_FCOPYSIGN_FS` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_FABS_FS` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_FMA_FS` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_FSQRT_FD` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_FNEG_FD` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_FCOPYSIGN_FD` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_FABS_FD` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_FMA_FD` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_EXT_S_W8_W16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_EXT_S_W8_W16_HALF` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_EXT_U_W8_W16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_EXT_U_W8_W16_HALF` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_TRUNC_W16_W8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_EXT_S_W8_W32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_EXT_U_W8_W32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_TRUNC_W32_W8` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_EXT_S_W8_W64` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_EXT_U_W8_W64` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_TRUNC_W64_W8` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_EXT_S_W16_W32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_EXT_S_W16_W32_HALF` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_EXT_U_W16_W32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_EXT_U_W16_W32_HALF` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_TRUNC_W32_W16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_EXT_S_W16_W64` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_EXT_U_W16_W64` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_TRUNC_W64_W16` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_EXT_S_W32_W64` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_EXT_S_W32_W64_HALF` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_EXT_U_W32_W64` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_EXT_U_W32_W64_HALF` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_TRUNC_W64_W32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VZERO` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SPLAT_W8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VEXTRACT_W8_0` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VEXTRACT_W8` | `[2]Emit` | `[2]Emit{...}` |  |
| `N_EXT_LOW_U` | `[2]Node` | `[2]Node{...}` |  |
| `N_EXT_HIGH_U` | `[2]Node` | `[2]Node{...}` |  |
| `N_EXT_LOW_S` | `[2]Node` | `[2]Node{...}` |  |
| `N_EXT_HIGH_S` | `[2]Node` | `[2]Node{...}` |  |
| `N_MUL_EXT_U` | `[1]Node` | `[1]Node{...}` |  |
| `N_MUL_EXT_S` | `[1]Node` | `[1]Node{...}` |  |
| `E_MUL_EXT_U_W8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_MUL_EXT_U_W16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_MUL_EXT_U_W32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_MUL_EXT_S_W8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_MUL_EXT_S_W16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_MUL_EXT_S_W32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_HIGH_U_W8_W16` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_HIGH_S_W8_W16` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_HIGH_U_W16_W32` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_HIGH_S_W16_W32` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_HIGH_U_W32_W64` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_HIGH_S_W32_W64` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_HIGH_U_W8_W16_I` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_HIGH_S_W8_W16_I` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_HIGH_U_W16_W32_I` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_HIGH_S_W16_W32_I` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_HIGH_U_W32_W64_I` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_HIGH_S_W32_W64_I` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_VEXTRACT_W8_R` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_VINSERT_W8_0` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VINSERT_W8` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_VINSERT_W8_R` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_SPLAT_W16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VEXTRACT_W16_0` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VEXTRACT_W16` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_VEXTRACT_W16_R` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_VINSERT_W16_0` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VINSERT_W16` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_VINSERT_W16_R` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_SPLAT_W32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VEXTRACT_W32_0` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VEXTRACT_W32` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_VEXTRACT_W32_R` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_VINSERT_W32_0` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VINSERT_W32` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_VINSERT_W32_R` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_SPLAT_W64` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VEXTRACT_W64_0` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VEXTRACT_W64` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_VEXTRACT_W64_R` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_VINSERT_W64_0` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VINSERT_W64` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_VINSERT_W64_R` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_SPLAT_FS` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VEXTRACT_FS_0` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VEXTRACT_FS` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_VEXTRACT_FS_R` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_VINSERT_FS_0` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VINSERT_FS` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_VINSERT_FS_R` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_SPLAT_FD` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VEXTRACT_FD_0` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VEXTRACT_FD` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_VEXTRACT_FD_R` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_VINSERT_FD_0` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VINSERT_FD` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_VINSERT_FD_R` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_REDUCE_ADD_W8_1` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_ADD_W8` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_REDUCE_ADD_W16_1` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_ADD_W16` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_REDUCE_ADD_W32_1` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_ADD_W32` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_REDUCE_ADD_W64_1` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_ADD_W64` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_REDUCE_XOR_W8_1` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_XOR_W8` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_REDUCE_XOR_W16_1` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_XOR_W16` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_REDUCE_XOR_W32_1` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_XOR_W32` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_REDUCE_XOR_W64_1` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_XOR_W64` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_REDUCE_AND_W8_1` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_AND_W8` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_REDUCE_AND_W16_1` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_AND_W16` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_REDUCE_AND_W32_1` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_AND_W32` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_REDUCE_AND_W64_1` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_AND_W64` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_REDUCE_OR_W8_1` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_OR_W8` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_REDUCE_OR_W16_1` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_OR_W16` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_REDUCE_OR_W32_1` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_OR_W32` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_REDUCE_OR_W64_1` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_OR_W64` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_REDUCE_SMIN_W8_1` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_SMIN_W8` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_REDUCE_SMIN_W16_1` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_SMIN_W16` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_REDUCE_SMIN_W32_1` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_SMIN_W32` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_REDUCE_SMIN_W64_1` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_SMIN_W64` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_REDUCE_SMAX_W8_1` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_SMAX_W8` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_REDUCE_SMAX_W16_1` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_SMAX_W16` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_REDUCE_SMAX_W32_1` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_SMAX_W32` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_REDUCE_SMAX_W64_1` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_SMAX_W64` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_REDUCE_UMIN_W8_1` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_UMIN_W8` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_REDUCE_UMIN_W16_1` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_UMIN_W16` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_REDUCE_UMIN_W32_1` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_UMIN_W32` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_REDUCE_UMIN_W64_1` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_UMIN_W64` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_REDUCE_UMAX_W8_1` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_UMAX_W8` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_REDUCE_UMAX_W16_1` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_UMAX_W16` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_REDUCE_UMAX_W32_1` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_UMAX_W32` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_REDUCE_UMAX_W64_1` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_UMAX_W64` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_VEXTRACT_WORDS_0` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_VEXTRACT_WORDS` | `[5]Emit` | `[5]Emit{...}` |  |
| `E_VEXTRACT_WORDS_R` | `[6]Emit` | `[6]Emit{...}` |  |
| `E_VINSERT_WORDS` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_VINSERT_WORDS_R` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_VSPLAT_WORDS` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_REDUCE_ADD_WORDS_1` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_REDUCE_ADD_WORDS` | `[6]Emit` | `[6]Emit{...}` |  |
| `E_REDUCE_XOR_WORDS_1` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_REDUCE_XOR_WORDS` | `[6]Emit` | `[6]Emit{...}` |  |
| `E_REDUCE_AND_WORDS_1` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_REDUCE_AND_WORDS` | `[5]Emit` | `[5]Emit{...}` |  |
| `E_REDUCE_OR_WORDS_1` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_REDUCE_OR_WORDS` | `[5]Emit` | `[5]Emit{...}` |  |
| `E_REDUCE_SMIN_WORDS_1` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_REDUCE_SMIN_WORDS` | `[5]Emit` | `[5]Emit{...}` |  |
| `E_REDUCE_SMAX_WORDS_1` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_REDUCE_SMAX_WORDS` | `[5]Emit` | `[5]Emit{...}` |  |
| `E_REDUCE_UMIN_WORDS_1` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_REDUCE_UMIN_WORDS` | `[5]Emit` | `[5]Emit{...}` |  |
| `E_REDUCE_UMAX_WORDS_1` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_REDUCE_UMAX_WORDS` | `[5]Emit` | `[5]Emit{...}` |  |
| `E_REDUCE_FADD_ANY_FS_1` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_FADD_ANY_FS` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_REDUCE_FADD_ANY_FD_1` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_FADD_ANY_FD` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_REDUCE_FADD_SEQ_FS_1` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_FADD_SEQ_FS` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_REDUCE_FADD_SEQ_FD_1` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_FADD_SEQ_FD` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_REDUCE_FMINNUM_FS_1` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_FMINNUM_FS` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_REDUCE_FMINNUM_FD_1` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_FMINNUM_FD` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_REDUCE_FMAXNUM_FS_1` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_FMAXNUM_FS` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_REDUCE_FMAXNUM_FD_1` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_FMAXNUM_FD` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_LOAD_W8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_STORE_W8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_LOAD_W16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_STORE_W16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_LOAD_W32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_STORE_W32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_LOAD_W64` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_STORE_W64` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_LOAD_FS` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_STORE_FS` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_LOAD_FD` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_STORE_FD` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_LOAD_BYTES` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_STORE_BYTES` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_BITCAST_VEC` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_DECLASSIFY_VEC` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_BITCAST_VEC_W8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_BITCAST_W8_VEC` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_BITCAST_VEC_W16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_BITCAST_W16_VEC` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_BITCAST_VEC_W32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_BITCAST_W32_VEC` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_BITCAST_VEC_W64` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_BITCAST_W64_VEC` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_BITCAST_VEC_FS` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_BITCAST_FS_VEC` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_BITCAST_VEC_FD` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_BITCAST_FD_VEC` | `[1]Emit` | `[1]Emit{...}` |  |
| `N_EXT_S_EQP0O0` | `[2]Node` | `[2]Node{...}` |  |
| `N_EXT_S_NEP0O0` | `[2]Node` | `[2]Node{...}` |  |
| `N_EXT_S_LT_SP0O0` | `[2]Node` | `[2]Node{...}` |  |
| `N_EXT_S_LE_SP0O0` | `[2]Node` | `[2]Node{...}` |  |
| `N_EXT_S_LT_UP0O0` | `[2]Node` | `[2]Node{...}` |  |
| `N_EXT_S_LE_UP0O0` | `[2]Node` | `[2]Node{...}` |  |
| `N_SHL` | `[1]Node` | `[1]Node{...}` |  |
| `N_SHR_U` | `[1]Node` | `[1]Node{...}` |  |
| `N_SHR_S` | `[1]Node` | `[1]Node{...}` |  |
| `T_X0LW8_N10LW8` | `[2]Test` | `[2]Test{...}` |  |
| `T_X0LW16_N10LW16` | `[2]Test` | `[2]Test{...}` |  |
| `T_X0LW32_N10LW32` | `[2]Test` | `[2]Test{...}` |  |
| `T_X0LW64_N10LW64` | `[2]Test` | `[2]Test{...}` |  |
| `E_VCMP_EQ_W8` | `[5]Emit` | `[5]Emit{...}` |  |
| `E_VCMP_EQ_W16` | `[5]Emit` | `[5]Emit{...}` |  |
| `E_VCMP_EQ_W32` | `[5]Emit` | `[5]Emit{...}` |  |
| `E_VCMP_EQ_W64` | `[6]Emit` | `[6]Emit{...}` |  |
| `E_VCMP_NE_W8` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_VCMP_NE_W16` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_VCMP_NE_W32` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_VCMP_NE_W64` | `[5]Emit` | `[5]Emit{...}` |  |
| `E_VCMP_LT_S_W8` | `[6]Emit` | `[6]Emit{...}` |  |
| `E_VCMP_LT_S_W16` | `[6]Emit` | `[6]Emit{...}` |  |
| `E_VCMP_LT_S_W32` | `[6]Emit` | `[6]Emit{...}` |  |
| `E_VCMP_LT_S_W64` | `[7]Emit` | `[7]Emit{...}` |  |
| `E_VCMP_LE_S_W8` | `[7]Emit` | `[7]Emit{...}` |  |
| `E_VCMP_LE_S_W16` | `[7]Emit` | `[7]Emit{...}` |  |
| `E_VCMP_LE_S_W32` | `[7]Emit` | `[7]Emit{...}` |  |
| `E_VCMP_LE_S_W64` | `[8]Emit` | `[8]Emit{...}` |  |
| `E_VCMP_LT_U_W8` | `[7]Emit` | `[7]Emit{...}` |  |
| `E_VCMP_LT_U_W16` | `[7]Emit` | `[7]Emit{...}` |  |
| `E_VCMP_LT_U_W32` | `[7]Emit` | `[7]Emit{...}` |  |
| `E_VCMP_LT_U_W64` | `[8]Emit` | `[8]Emit{...}` |  |
| `E_VCMP_LE_U_W8` | `[8]Emit` | `[8]Emit{...}` |  |
| `E_VCMP_LE_U_W16` | `[8]Emit` | `[8]Emit{...}` |  |
| `E_VCMP_LE_U_W32` | `[8]Emit` | `[8]Emit{...}` |  |
| `E_VCMP_LE_U_W64` | `[9]Emit` | `[9]Emit{...}` |  |
| `E_SHL_W8` | `[5]Emit` | `[5]Emit{...}` |  |
| `E_SHL_W16` | `[5]Emit` | `[5]Emit{...}` |  |
| `E_SHL_W32` | `[5]Emit` | `[5]Emit{...}` |  |
| `E_SHL_W64` | `[6]Emit` | `[6]Emit{...}` |  |
| `E_SHR_U_W8` | `[5]Emit` | `[5]Emit{...}` |  |
| `E_SHR_U_W16` | `[5]Emit` | `[5]Emit{...}` |  |
| `E_SHR_U_W32` | `[5]Emit` | `[5]Emit{...}` |  |
| `E_SHR_U_W64` | `[6]Emit` | `[6]Emit{...}` |  |
| `E_SHR_S_W8` | `[5]Emit` | `[5]Emit{...}` |  |
| `E_SHR_S_W16` | `[5]Emit` | `[5]Emit{...}` |  |
| `E_SHR_S_W32` | `[5]Emit` | `[5]Emit{...}` |  |
| `E_SHR_S_W64` | `[6]Emit` | `[6]Emit{...}` |  |
| `E_SHL_ONE_W8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SHL_ONE_W16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SHL_ONE_W32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SHL_ONE_W64` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SHL_ONE_W64_R` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_SHR_U_ONE_W8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SHR_U_ONE_W16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SHR_U_ONE_W32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SHR_U_ONE_W64` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SHR_U_ONE_W64_R` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_SHR_S_ONE_W8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SHR_S_ONE_W16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SHR_S_ONE_W32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SHR_S_ONE_W64` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SHR_S_ONE_W64_R` | `[2]Emit` | `[2]Emit{...}` |  |
| `N_EXT_S_GT_UP0O0` | `[2]Node` | `[2]Node{...}` |  |
| `N_EXT_S_GT_SP0O0` | `[2]Node` | `[2]Node{...}` |  |
| `N_EXT_S_GE_UP0O0` | `[2]Node` | `[2]Node{...}` |  |
| `N_EXT_S_GE_SP0O0` | `[2]Node` | `[2]Node{...}` |  |
| `E_VCMP_GT_S_W8` | `[6]Emit` | `[6]Emit{...}` |  |
| `E_VCMP_GT_S_W16` | `[6]Emit` | `[6]Emit{...}` |  |
| `E_VCMP_GT_S_W32` | `[6]Emit` | `[6]Emit{...}` |  |
| `E_VCMP_GT_S_W64` | `[7]Emit` | `[7]Emit{...}` |  |
| `E_VCMP_GE_S_W8` | `[7]Emit` | `[7]Emit{...}` |  |
| `E_VCMP_GE_S_W16` | `[7]Emit` | `[7]Emit{...}` |  |
| `E_VCMP_GE_S_W32` | `[7]Emit` | `[7]Emit{...}` |  |
| `E_VCMP_GE_S_W64` | `[8]Emit` | `[8]Emit{...}` |  |
| `E_VCMP_GT_U_W8` | `[7]Emit` | `[7]Emit{...}` |  |
| `E_VCMP_GT_U_W16` | `[7]Emit` | `[7]Emit{...}` |  |
| `E_VCMP_GT_U_W32` | `[7]Emit` | `[7]Emit{...}` |  |
| `E_VCMP_GT_U_W64` | `[8]Emit` | `[8]Emit{...}` |  |
| `E_VCMP_GE_U_W8` | `[8]Emit` | `[8]Emit{...}` |  |
| `E_VCMP_GE_U_W16` | `[8]Emit` | `[8]Emit{...}` |  |
| `E_VCMP_GE_U_W32` | `[8]Emit` | `[8]Emit{...}` |  |
| `E_VCMP_GE_U_W64` | `[9]Emit` | `[9]Emit{...}` |  |
| `N_MUL_EXT_LOW_U` | `[1]Node` | `[1]Node{...}` | the patterns, tests and emits of the widening multiplies and what folds into them |
| `N_MUL_EXT_HIGH_U` | `[1]Node` | `[1]Node{...}` |  |
| `N_MUL_EXT_LOW_S` | `[1]Node` | `[1]Node{...}` |  |
| `N_MUL_EXT_HIGH_S` | `[1]Node` | `[1]Node{...}` |  |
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
| `T_O10LW8` | `[1]Test` | `[1]Test{...}` |  |
| `T_O10LW16` | `[1]Test` | `[1]Test{...}` |  |
| `T_O10LW32` | `[1]Test` | `[1]Test{...}` |  |
| `E_MUL_EXT_HIGH_U_W8` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_ADD0_MUL_EXT_U_W8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_ADD0_MUL_EXT_HIGH_U_W8` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_ADD1_MUL_EXT_U_W8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_ADD1_MUL_EXT_HIGH_U_W8` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_MUL_EXT_HIGH_U_W16` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_ADD0_MUL_EXT_U_W16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_ADD0_MUL_EXT_HIGH_U_W16` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_ADD1_MUL_EXT_U_W16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_ADD1_MUL_EXT_HIGH_U_W16` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_MUL_EXT_HIGH_U_W32` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_ADD0_MUL_EXT_U_W32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_ADD0_MUL_EXT_HIGH_U_W32` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_ADD1_MUL_EXT_U_W32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_ADD1_MUL_EXT_HIGH_U_W32` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_MUL_EXT_HIGH_S_W8` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_ADD0_MUL_EXT_S_W8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_ADD0_MUL_EXT_HIGH_S_W8` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_ADD1_MUL_EXT_S_W8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_ADD1_MUL_EXT_HIGH_S_W8` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_MUL_EXT_HIGH_S_W16` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_ADD0_MUL_EXT_S_W16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_ADD0_MUL_EXT_HIGH_S_W16` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_ADD1_MUL_EXT_S_W16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_ADD1_MUL_EXT_HIGH_S_W16` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_MUL_EXT_HIGH_S_W32` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_ADD0_MUL_EXT_S_W32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_ADD0_MUL_EXT_HIGH_S_W32` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_ADD1_MUL_EXT_S_W32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_ADD1_MUL_EXT_HIGH_S_W32` | `[4]Emit` | `[4]Emit{...}` |  |
| `N_FFLOOR` | `[1]Node` | `[1]Node{...}` | the roundings and the ieee minimum and maximum, which rvv has no instruction for and which read no v0 and no frm |
| `N_FCEIL` | `[1]Node` | `[1]Node{...}` |  |
| `N_FINT` | `[1]Node` | `[1]Node{...}` |  |
| `N_FNEAREST` | `[1]Node` | `[1]Node{...}` |  |
| `N_FMIN` | `[1]Node` | `[1]Node{...}` |  |
| `N_FMAX` | `[1]Node` | `[1]Node{...}` |  |
| `E_VFINT_FS` | `[12]Emit` | `[12]Emit{...}` |  |
| `E_VFNEAREST_FS` | `[12]Emit` | `[12]Emit{...}` |  |
| `E_VFFLOOR_FS` | `[18]Emit` | `[18]Emit{...}` |  |
| `E_VFCEIL_FS` | `[18]Emit` | `[18]Emit{...}` |  |
| `E_VFMIN_FS` | `[14]Emit` | `[14]Emit{...}` |  |
| `E_VFMAX_FS` | `[14]Emit` | `[14]Emit{...}` |  |
| `E_VFINT_FD` | `[14]Emit` | `[14]Emit{...}` |  |
| `E_VFNEAREST_FD` | `[14]Emit` | `[14]Emit{...}` |  |
| `E_VFFLOOR_FD` | `[20]Emit` | `[20]Emit{...}` |  |
| `E_VFCEIL_FD` | `[20]Emit` | `[20]Emit{...}` |  |
| `E_VFMIN_FD` | `[15]Emit` | `[15]Emit{...}` |  |
| `E_VFMAX_FD` | `[15]Emit` | `[15]Emit{...}` |  |
| `N_SLIDE` | `[1]Node` | `[1]Node{...}` | the patterns, tests and emits of a slide |
| `N_VSHUFFLE` | `[1]Node` | `[1]Node{...}` |  |
| `E_RUN` | `[1]Emit` | `[1]Emit{...}` | what a run of one operand's lanes emits |
| `E_SPREAD_A` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SPREAD_B` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_EACH_AB` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_EACH_BA` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_SHUFFLE_W8` | `[12]Emit` | `[12]Emit{...}` | what a shuffle emits, its lane numbers read from a datum |
| `E_SHUFFLE_SINGLE_W8` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_SHUFFLE_W16` | `[12]Emit` | `[12]Emit{...}` |  |
| `E_SHUFFLE_SINGLE_W16` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_SHUFFLE_W32` | `[12]Emit` | `[12]Emit{...}` |  |
| `E_SHUFFLE_SINGLE_W32` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_SHUFFLE_W64` | `[12]Emit` | `[12]Emit{...}` |  |
| `E_SHUFFLE_SINGLE_W64` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_SLIDE_I` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_SLIDE_X` | `[4]Emit` | `[4]Emit{...}` |  |

## Functions

### result_count

```mach
pub fun result_count(mt: *Match) opt[i64]
```

the vector length a rule runs at: the lanes of the vector the root gives,
reads or stores, or its bytes for a load or a store of bytes

### operand_count

```mach
pub fun operand_count(mt: *Match) opt[i64]
```

the lane count of the vector the root reads

| Parameter | |
| :--- | :--- |
| `mt` | the match the immediate is computed from |
| **returns** | the lanes of operand 0, none for a value that is no vector |

### stored_count

```mach
pub fun stored_count(mt: *Match) opt[i64]
```

the lane count of the vector a store writes

| Parameter | |
| :--- | :--- |
| `mt` | the match the immediate is computed from |
| **returns** | the lanes of operand 1, none for a value that is no vector |

### result_bytes

```mach
pub fun result_bytes(mt: *Match) opt[i64]
```

the bytes of the vector a load gives, the length of a load of bytes

| Parameter | |
| :--- | :--- |
| `mt` | the match the immediate is computed from |
| **returns** | the bytes of the result, none for a value that is no vector or whose lanes are not whole bytes |

### stored_bytes

```mach
pub fun stored_bytes(mt: *Match) opt[i64]
```

the bytes of the vector a store writes, the length of a store of bytes

| Parameter | |
| :--- | :--- |
| `mt` | the match the immediate is computed from |
| **returns** | the bytes of operand 1, none for a value that is no vector or whose lanes are not whole bytes |

### lane

```mach
pub fun lane(mt: *Match) opt[i64]
```

the lane, the offset of a slide

### count

```mach
pub fun count(mt: *Match) opt[i64]
```

the count a shift root shifts every lane by, where it is one known integer
(`mirl.ir.uniform.bits`) below the lane's width, the range vsll, vsrl and vsra
read a count in

| Parameter | |
| :--- | :--- |
| `mt` | the match the count is read from |
| **returns** | the count, none when it is no one known integer or shifts every bit out |

### one_count

```mach
pub fun one_count(mt: *Match) bool
```

whether the root shifts every lane by one known count (`count`)

### near_count

```mach
pub fun near_count(mt: *Match) bool
```

whether the root shifts every lane by one known count (`count`) of five bits,
the immediate of vsll.vi, vsrl.vi and vsra.vi

### lane_after

```mach
pub fun lane_after(mt: *Match) opt[i64]
```

the lane plus one, the vector length an insert writes up to

### lane_zero

```mach
pub fun lane_zero(mt: *Match) bool
```

the root names lane 0

### single

```mach
pub fun single(mt: *Match) bool
```

the root reduces a vector of one lane, or of more

### several

```mach
pub fun several(mt: *Match) bool
```

the root reduces a vector of more than one lane

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether the guard holds |

### load_aligned

```mach
pub fun load_aligned(mt: *Match) bool
```

the access is aligned to a lane of the vector it loads or stores

### store_aligned

```mach
pub fun store_aligned(mt: *Match) bool
```

the store is aligned to a lane of the vector it writes

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether the guard holds |

### built_count

```mach
pub fun built_count(mt: *Match) opt[mirl.machine.vstate.State]
```

the state a vector constant a materialisation rule builds is made under: its lanes' width, from e8 to e64, and their
count, none for a lane of any other width

### slide_down

```mach
pub fun slide_down(mt: *Match) opt[i64]
```

the lanes a slide moves its first operand down by, the offset of its vslidedown

### slide_up

```mach
pub fun slide_up(mt: *Match) opt[i64]
```

the lanes left of a slide's first operand once moved, the offset of the vslideup that puts the second above them

### low_run

```mach
pub fun low_run(s: *Shuffle) bool
```

a shuffle taking the first lanes of its first operand in order, which stand at the bottom of the register group as
they are

### low_run_at_1

```mach
pub fun low_run_at_1(mt: *Match) bool
```

the second node is a shuffle taking the first lanes of its first operand in order (`low_run`)

### high_run

```mach
pub fun high_run(s: *Shuffle) bool
```

a shuffle taking lanes of its first operand in order from one vslidedown.vi moves to the bottom, whose offset holds
five bits

### low_from_a

```mach
pub fun low_from_a(s: *Shuffle) bool
```

a result of two lanes, the low one from the first operand and the high one from the second

### low_from_b

```mach
pub fun low_from_b(s: *Shuffle) bool
```

a result of two lanes, the low one from the second operand and the high one from the first

### spread_a

```mach
pub fun spread_a(s: *Shuffle) bool
```

a result whose every lane is one lane of the first operand, which vrgather's immediate holds

### spread_b

```mach
pub fun spread_b(s: *Shuffle) bool
```

a result whose every lane is one lane of the second operand, which vrgather's immediate holds

### gathers_w8

```mach
pub fun gathers_w8(s: *Shuffle) bool
```

a shuffle of byte lanes

### gathers_w8_single

```mach
pub fun gathers_w8_single(s: *Shuffle) bool
```

a shuffle of byte lanes taking every lane from its first operand

### gathers_w16

```mach
pub fun gathers_w16(s: *Shuffle) bool
```

a shuffle of 16 bit lanes

### gathers_w16_single

```mach
pub fun gathers_w16_single(s: *Shuffle) bool
```

a shuffle of 16 bit lanes taking every lane from its first operand

### gathers_w32

```mach
pub fun gathers_w32(s: *Shuffle) bool
```

a shuffle of 32 bit lanes

### gathers_w32_single

```mach
pub fun gathers_w32_single(s: *Shuffle) bool
```

a shuffle of 32 bit lanes taking every lane from its first operand

### gathers_w64

```mach
pub fun gathers_w64(s: *Shuffle) bool
```

a shuffle of 64 bit lanes

### gathers_w64_single

```mach
pub fun gathers_w64_single(s: *Shuffle) bool
```

a shuffle of 64 bit lanes taking every lane from its first operand

