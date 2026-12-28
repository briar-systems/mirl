[mirl](../../../README.md) / [target](../../README.md) / [register](../README.md) / [x86](README.md) / **lanes**

# mirl.target.register.x86.lanes

the x86-64 lane rules: splat, build, shuffle, extract, insert and the
reductions, the guards they read and the immediates they compute

a vector of 4, 8 or 16 bytes is held in the low bytes of an xmm register and
the bytes above it are undefined, so a rule reads no lane past the vector's
and a splat or a shuffle may write any. a lane's index and a shuffle's lanes
are the root's immediates, which the computed sources turn into the
immediates of pextr, pinsr, pshufd and insertps, and into the selector
pshufb looks each byte of its result up by. a selector or a blend mask is
built in a general register and moved across, as the table builds every
other constant an expansion needs.

sse2 serves every lane type of each operation but a shuffle of bytes or
words, which needs ssse3's pshufb, and the minimum, maximum and product of
doublewords and the signed minimum and maximum of bytes and unsigned of
words, which sse4.1 reduces packed where sse2 biases the lanes or reduces in
the general registers. sse4.1's pextr and pinsr and avx2's vpbroadcast are
cheaper rules over the same operations. a reduction is a tree that folds
the upper half of what is left onto the lower, and a sequential float
reduction adds or multiplies the lanes in order. no float minimum or maximum
reduces packed, since minps and maxps give the second operand for a nan or
two zeros.

Source: [`src/target/register/x86/lanes.mach`](../../../../../src/target/register/x86/lanes.mach)

| Functions | |
| :--- | :--- |
| [`operand_4`](#operand_4) | the root reads a vector of 4, 8, 16 or 32 bytes |
| [`operand_8`](#operand_8) | the root reads a vector of 8 bytes |
| [`operand_16`](#operand_16) | the root reads a vector of 16 bytes |
| [`operand_4_at_1`](#operand_4_at_1) | the second node reads a vector of 4 bytes |
| [`operand_8_at_1`](#operand_8_at_1) | the second node reads a vector of 8 bytes |
| [`operand_16_at_1`](#operand_16_at_1) | the second node reads a vector of 16 bytes |
| [`operand_32`](#operand_32) | the root reads a vector of 32 bytes |
| [`operand_64`](#operand_64) | the root reads a vector of 64 bytes |
| [`half_taken`](#half_taken) | the half of a vector a shuffle of it with itself takes in order into a vector of half its lanes, 0 for the low half and 1 for the high, none for any other shuffle |
| [`low_half_at_1`](#low_half_at_1) | the second node takes the low half of a vector an xmm register holds in order (`low_half`) |
| [`half_32`](#half_32) | the root is a shuffle of a vector of 32 bytes with itself taking its low or its high half in order, which vextracti128 and vextractf128 take out |
| [`taken_half`](#taken_half) | the immediate of vextracti128 and vextractf128 naming the half a shuffle takes (`half_32`) |
| [`half_64`](#half_64) | the root is a shuffle of a vector of 64 bytes with itself taking its low or its high half in order, which vextracti64x4 and vextractf64x4 take out |
| [`taken_half_64`](#taken_half_64) | the immediate of vextracti64x4 and vextractf64x4 naming the half a shuffle takes (`half_64`) |
| [`low_half`](#low_half) | the root is a shuffle of a vector with itself taking its low half in order, which stands in the register's low bytes as it is, whatever register holds the vector |
| [`high_half`](#high_half) | the root is a shuffle of a vector an xmm register holds with itself taking its high half in order, which psrldq moves to the register's low bytes |
| [`half_bytes`](#half_bytes) | the immediate of psrldq that moves the high half of operand 0 of the root to the bottom (`high_half`) |
| [`uniform_count`](#uniform_count) | the root is a shift whose count is one value in every lane, which sse2's shifts by a register take from the count's low quadword |
| [`truth`](#truth) | the truth table the root, a `logic`, names: vpternlog's immediate, whose bit `4a + 2b + c` is the function at destination bit a, second source bit b and third source bit c, the root's first, second and third operand |
| [`lane_zero`](#lane_zero) | the root names lane 0 or lane 1 |
| [`lane_first`](#lane_first) | the root names lane 0 of a vector an xmm register holds, which stands where a scalar of it does |
| [`lane_near`](#lane_near) | the root names a lane in the low 16 bytes of its vector, which an xmm position reads of any register holding it |
| [`lane_one`](#lane_one) | the root names lane 1 |
| [`lane`](#lane) | the lane, the immediate of pextr and pinsr, and the doubleword pshufd moves to the bottom |
| [`half`](#half) | the word holding a byte lane |
| [`byte_shift`](#byte_shift) | how far a byte lane sits above the bottom of its word |
| [`byte_keep`](#byte_keep) | the byte of its word a byte lane leaves as it was |
| [`word_low`](#word_low) | the low and the high word of a doubleword lane |
| [`word_high`](#word_high) | the high word of a doubleword lane |
| [`quad`](#quad) | the pshufd immediate that moves a quadword lane to the bottom |
| [`upper`](#upper) | the half of a vector of 32 bytes the root's lane lies in, 1 for the upper, the immediate of vextract and vinsert |
| [`within`](#within) | that lane, the immediate of pextr and pinsr, and the doubleword pshufd moves to the bottom |
| [`within_quad`](#within_quad) | the pshufd immediate that moves that quadword lane to the bottom |
| [`within_insertps`](#within_insertps) | the insertps immediate that writes that binary32 lane from the bottom of its source |
| [`wide_low`](#wide_low) | the root's lane is the low quadword of its half of a vector of 32 bytes |
| [`wide_high`](#wide_high) | the root's lane is the high quadword of its half of a vector of 32 bytes |
| [`quarter`](#quarter) | the quarter of a vector of 64 bytes the root's lane lies in, the immediate of vextracti32x4 and vinserti32x4 |
| [`within_quarter`](#within_quarter) | that lane, the immediate of pextr and pinsr, and the doubleword pshufd moves to the bottom |
| [`within_quarter_quad`](#within_quarter_quad) | the pshufd immediate that moves that quadword lane to the bottom |
| [`within_quarter_insertps`](#within_quarter_insertps) | the insertps immediate that writes that binary32 lane from the bottom of its source |
| [`quarter_low`](#quarter_low) | the root's lane is the low quadword of its quarter of a vector of 64 bytes |
| [`quarter_high`](#quarter_high) | the root's lane is the high quadword of its quarter of a vector of 64 bytes |
| [`insertps`](#insertps) | the insertps immediate that writes a binary32 lane from the bottom of its source |
| [`narrow`](#narrow) | the result fits the low quadword, so a selector or a mask needs no upper half |
| [`single_a`](#single_a) | every lane of the shuffle's result comes from the first operand |
| [`single_b`](#single_b) | every lane of the shuffle's result comes from the second operand |
| [`single_a_narrow`](#single_a_narrow) | every lane of the result comes from the first operand and the result fits the low quadword |
| [`single_b_narrow`](#single_b_narrow) | every lane of the result comes from the second operand and the result fits the low quadword |
| [`wide`](#wide) | a shuffle avx2 permutes across its halves (`wide_shuffle`) |
| [`wide_single_a`](#wide_single_a) | a shuffle avx2 permutes whose every lane comes from the first operand |
| [`wide_single_b`](#wide_single_b) | a shuffle avx2 permutes whose every lane comes from the second operand |
| [`wide_quads_a`](#wide_quads_a) | the vpermq immediate over the first operand |
| [`wide_quads_b`](#wide_quads_b) | the vpermq immediate over the second operand |
| [`wide_index`](#wide_index) | the vpermd indices, one byte each, low byte first: the doubleword of its operand each lane of the result is, 0 for a lane past the result |
| [`wide_blend_a`](#wide_blend_a) | the vpblendd immediate taking from its second source each doubleword of a lane of the result from the first operand |
| [`full`](#full) | a shuffle avx-512 permutes from two tables (`full_shuffle`) |
| [`full_index_low`](#full_index_low) | the indices of the result's low eight lanes |
| [`full_index_high`](#full_index_high) | the indices of the result's lanes from the eighth |
| [`slide_16`](#slide_16) | a slide of vectors of 16 bytes, which palignr of the second operand over the first takes |
| [`slide_16_shifted`](#slide_16_shifted) | a slide of vectors of 16 bytes where palignr is not, the first operand shifted down by psrldq and or'd with the second shifted up by pslldq |
| [`slide_8`](#slide_8) | a slide of vectors of 8 bytes, which the two joined by punpcklqdq and shifted down by psrldq takes |
| [`slide_4`](#slide_4) | a slide of vectors of 4 bytes, which the two joined by punpckldq and shifted down by psrldq takes |
| [`slide_quads`](#slide_quads) | a slide of two quadword lanes by one, which shufpd takes |
| [`slide_dwords_2`](#slide_dwords_2) | a slide of four doubleword lanes by two, which one shufps takes |
| [`slide_dwords_1`](#slide_dwords_1) | a slide of four doubleword lanes by one, the first operand's top lane and the second's bottom one paired by a shufps and the result taken from the first and that pair by another |
| [`slide_dwords_3`](#slide_dwords_3) | a slide of four doubleword lanes by three, the first operand's top lane and the second's bottom one paired by a shufps and the result taken from that pair and the second by another |
| [`slide_bytes`](#slide_bytes) | the bytes a slide moves its first operand down by, the immediate of palignr and of psrldq |
| [`slide_32_low`](#slide_32_low) | a slide of vectors of 32 bytes by fewer than 16 bytes: vperm2i128 joins the first operand's high half and the second's low half, and vpalignr of that over the first operand slides each half |
| [`slide_32_half`](#slide_32_half) | a slide of vectors of 32 bytes by 16 bytes, the first operand's high half and the second's low half that vperm2i128 joins |
| [`slide_32_high`](#slide_32_high) | a slide of vectors of 32 bytes by more than 16 bytes: vperm2i128 joins the first operand's high half and the second's low half, and vpalignr of the second operand over that slides each half |
| [`slide_32_dwords`](#slide_32_dwords) | a slide of vectors of 32 bytes by whole doublewords, which avx-512vl's valignd takes |
| [`slide_64_dwords`](#slide_64_dwords) | a slide of vectors of 64 bytes by whole doublewords, which valignd takes |
| [`slide_64_first`](#slide_64_first) | a slide of vectors of 64 bytes by fewer than 16 bytes, not whole doublewords: valignq moves the second quarter of the two joined to the bottom of a register, and vpalignr slides each quarter of the first operand and that by the count |
| [`slide_64_near`](#slide_64_near) | a slide of vectors of 64 bytes by bytes past a doubleword that starts in the second or third 16-byte quarter of the two joined: valignq moves the quarter it starts in and the next to the bottom of two registers, and vpalignr slides each quarter by the rest |
| [`slide_64_top`](#slide_64_top) | a slide of vectors of 64 bytes by bytes past a doubleword that starts in the first operand's top quarter, whose next quarter is the second operand's bottom one |
| [`slide_past_half`](#slide_past_half) | the bytes past 16 a slide moves its first operand down by, vpalignr's immediate over the joined halves |
| [`slide_dwords`](#slide_dwords) | the doublewords a slide moves its first operand down by, valignd's immediate |
| [`slide_quarter`](#slide_quarter) | the quadwords to the 16-byte quarter a slide starts in, valignq's immediate for the low register of `slide_64_near` |
| [`slide_next_quarter`](#slide_next_quarter) | the quadwords to the quarter after the one a slide starts in, valignq's immediate for the high register |
| [`slide_within`](#slide_within) | the bytes a slide moves past the start of its 16-byte quarter, vpalignr's immediate within each quarter |
| [`dwords_a`](#dwords_a) | the pshufd immediate that moves the lanes taken from the first operand into place |
| [`dwords_b`](#dwords_b) | the pshufd immediate that moves the lanes taken from the second operand into place |
| [`blend_low`](#blend_low) | the low quadword of the blend mask, ones where a lane comes from the first operand |
| [`blend_high`](#blend_high) | the high quadword of the blend mask, ones where a lane comes from the first operand |
| [`bytes_a_low`](#bytes_a_low) | the low quadword of the pshufb selector over the first operand's bytes |
| [`bytes_a_high`](#bytes_a_high) | the high quadword of the pshufb selector over the first operand's bytes |
| [`bytes_b_low`](#bytes_b_low) | the low quadword of the pshufb selector over the second operand's bytes |
| [`bytes_b_high`](#bytes_b_high) | the high quadword of the pshufb selector over the second operand's bytes |
| [`slide_rest`](#slide_rest) | the bytes left of a slide's first operand once moved, the immediate of the pslldq that puts the second operand above |
| [`any_16`](#any_16) | a branch on whether any lane of a vector is not zero (`cbr(ne(reduce.or(v), 0))`), with the vector at node 2 of 16 or 32 bytes: the vectoriser's test of whether a lane of a vector takes an exit, or a source's test of a lane mask |
| [`any_32`](#any_32) | the same branch on a vector of 32 bytes (`any_16`) |
| [`any_mask_16`](#any_mask_16) | a branch on whether any lane of a lane mask of 16 bytes is set: every byte of a lane of it is all ones or all zeros, so `pmovmskb` reads its top bits alone, with no compare against zero first |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `N_REDUCE_ADD` | `[1]Node` | `[1]Node{...}` | the patterns of one node: the reductions, the lane operations and a splat |
| `N_REDUCE_AND` | `[1]Node` | `[1]Node{...}` |  |
| `N_REDUCE_FADD_ANY` | `[1]Node` | `[1]Node{...}` |  |
| `N_REDUCE_FADD_SEQ` | `[1]Node` | `[1]Node{...}` |  |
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
| `N_SPLAT` | `[1]Node` | `[1]Node{...}` |  |
| `N_SLIDE` | `[1]Node` | `[1]Node{...}` | a shuffle that slides its first operand under its second |
| `T_O00_LFD` | `[1]Test` | `[1]Test{...}` | the tests of the lane type a root reads |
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
| `E_REDUCE_ADD_W8_4` | `[7]Emit` | `[7]Emit{...}` | the reductions, by operation, lane width and lanes |
| `E_REDUCE_AND_W8_4` | `[7]Emit` | `[7]Emit{...}` |  |
| `E_REDUCE_OR_W8_4` | `[7]Emit` | `[7]Emit{...}` |  |
| `E_REDUCE_XOR_W8_4` | `[7]Emit` | `[7]Emit{...}` |  |
| `E_REDUCE_ADD_W8_8` | `[9]Emit` | `[9]Emit{...}` |  |
| `E_REDUCE_AND_W8_8` | `[9]Emit` | `[9]Emit{...}` |  |
| `E_REDUCE_OR_W8_8` | `[9]Emit` | `[9]Emit{...}` |  |
| `E_REDUCE_XOR_W8_8` | `[9]Emit` | `[9]Emit{...}` |  |
| `E_REDUCE_ADD_W8_16` | `[11]Emit` | `[11]Emit{...}` |  |
| `E_REDUCE_AND_W8_16` | `[11]Emit` | `[11]Emit{...}` |  |
| `E_REDUCE_OR_W8_16` | `[11]Emit` | `[11]Emit{...}` |  |
| `E_REDUCE_XOR_W8_16` | `[11]Emit` | `[11]Emit{...}` |  |
| `E_REDUCE_ADD_W16_4` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_REDUCE_AND_W16_4` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_REDUCE_OR_W16_4` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_REDUCE_XOR_W16_4` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_REDUCE_ADD_W16_8` | `[6]Emit` | `[6]Emit{...}` |  |
| `E_REDUCE_AND_W16_8` | `[6]Emit` | `[6]Emit{...}` |  |
| `E_REDUCE_OR_W16_8` | `[6]Emit` | `[6]Emit{...}` |  |
| `E_REDUCE_XOR_W16_8` | `[6]Emit` | `[6]Emit{...}` |  |
| `E_REDUCE_ADD_W16_16` | `[8]Emit` | `[8]Emit{...}` |  |
| `E_REDUCE_AND_W16_16` | `[8]Emit` | `[8]Emit{...}` |  |
| `E_REDUCE_OR_W16_16` | `[8]Emit` | `[8]Emit{...}` |  |
| `E_REDUCE_XOR_W16_16` | `[8]Emit` | `[8]Emit{...}` |  |
| `E_REDUCE_ADD_W32_4` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_REDUCE_AND_W32_4` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_REDUCE_OR_W32_4` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_REDUCE_XOR_W32_4` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_REDUCE_ADD_W32_8` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_REDUCE_AND_W32_8` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_REDUCE_OR_W32_8` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_REDUCE_XOR_W32_8` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_REDUCE_ADD_W32_16` | `[6]Emit` | `[6]Emit{...}` |  |
| `E_REDUCE_AND_W32_16` | `[6]Emit` | `[6]Emit{...}` |  |
| `E_REDUCE_OR_W32_16` | `[6]Emit` | `[6]Emit{...}` |  |
| `E_REDUCE_XOR_W32_16` | `[6]Emit` | `[6]Emit{...}` |  |
| `E_REDUCE_MUL_W8_4` | `[7]Emit` | `[7]Emit{...}` |  |
| `E_REDUCE_UMIN_W8_4` | `[7]Emit` | `[7]Emit{...}` |  |
| `E_REDUCE_UMAX_W8_4` | `[7]Emit` | `[7]Emit{...}` |  |
| `E_REDUCE_SMIN_W8_SSE41_4` | `[7]Emit` | `[7]Emit{...}` |  |
| `E_REDUCE_SMAX_W8_SSE41_4` | `[7]Emit` | `[7]Emit{...}` |  |
| `E_REDUCE_SMIN_W8_4` | `[12]Emit` | `[12]Emit{...}` |  |
| `E_REDUCE_SMAX_W8_4` | `[12]Emit` | `[12]Emit{...}` |  |
| `E_REDUCE_MUL_W8_8` | `[9]Emit` | `[9]Emit{...}` |  |
| `E_REDUCE_UMIN_W8_8` | `[9]Emit` | `[9]Emit{...}` |  |
| `E_REDUCE_UMAX_W8_8` | `[9]Emit` | `[9]Emit{...}` |  |
| `E_REDUCE_SMIN_W8_SSE41_8` | `[9]Emit` | `[9]Emit{...}` |  |
| `E_REDUCE_SMAX_W8_SSE41_8` | `[9]Emit` | `[9]Emit{...}` |  |
| `E_REDUCE_SMIN_W8_8` | `[14]Emit` | `[14]Emit{...}` |  |
| `E_REDUCE_SMAX_W8_8` | `[14]Emit` | `[14]Emit{...}` |  |
| `E_REDUCE_MUL_W8_16` | `[11]Emit` | `[11]Emit{...}` |  |
| `E_REDUCE_UMIN_W8_16` | `[11]Emit` | `[11]Emit{...}` |  |
| `E_REDUCE_UMAX_W8_16` | `[11]Emit` | `[11]Emit{...}` |  |
| `E_REDUCE_SMIN_W8_SSE41_16` | `[11]Emit` | `[11]Emit{...}` |  |
| `E_REDUCE_SMAX_W8_SSE41_16` | `[11]Emit` | `[11]Emit{...}` |  |
| `E_REDUCE_SMIN_W8_16` | `[16]Emit` | `[16]Emit{...}` |  |
| `E_REDUCE_SMAX_W8_16` | `[16]Emit` | `[16]Emit{...}` |  |
| `E_REDUCE_MUL_W16_4` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_REDUCE_SMIN_W16_4` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_REDUCE_SMAX_W16_4` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_REDUCE_UMIN_W16_SSE41_4` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_REDUCE_UMAX_W16_SSE41_4` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_REDUCE_UMIN_W16_4` | `[9]Emit` | `[9]Emit{...}` |  |
| `E_REDUCE_UMAX_W16_4` | `[9]Emit` | `[9]Emit{...}` |  |
| `E_REDUCE_MUL_W16_8` | `[6]Emit` | `[6]Emit{...}` |  |
| `E_REDUCE_SMIN_W16_8` | `[6]Emit` | `[6]Emit{...}` |  |
| `E_REDUCE_SMAX_W16_8` | `[6]Emit` | `[6]Emit{...}` |  |
| `E_REDUCE_UMIN_W16_SSE41_8` | `[6]Emit` | `[6]Emit{...}` |  |
| `E_REDUCE_UMAX_W16_SSE41_8` | `[6]Emit` | `[6]Emit{...}` |  |
| `E_REDUCE_UMIN_W16_8` | `[11]Emit` | `[11]Emit{...}` |  |
| `E_REDUCE_UMAX_W16_8` | `[11]Emit` | `[11]Emit{...}` |  |
| `E_REDUCE_MUL_W16_16` | `[8]Emit` | `[8]Emit{...}` |  |
| `E_REDUCE_SMIN_W16_16` | `[8]Emit` | `[8]Emit{...}` |  |
| `E_REDUCE_SMAX_W16_16` | `[8]Emit` | `[8]Emit{...}` |  |
| `E_REDUCE_UMIN_W16_SSE41_16` | `[8]Emit` | `[8]Emit{...}` |  |
| `E_REDUCE_UMAX_W16_SSE41_16` | `[8]Emit` | `[8]Emit{...}` |  |
| `E_REDUCE_UMIN_W16_16` | `[13]Emit` | `[13]Emit{...}` |  |
| `E_REDUCE_UMAX_W16_16` | `[13]Emit` | `[13]Emit{...}` |  |
| `E_REDUCE_MUL_W32_SSE41_4` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_REDUCE_SMIN_W32_SSE41_4` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_REDUCE_SMAX_W32_SSE41_4` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_REDUCE_UMIN_W32_SSE41_4` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_REDUCE_UMAX_W32_SSE41_4` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_REDUCE_MUL_G32_4` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_SMIN_G32_4` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_SMAX_G32_4` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_UMIN_G32_4` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_UMAX_G32_4` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_MUL_W32_SSE41_8` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_REDUCE_SMIN_W32_SSE41_8` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_REDUCE_SMAX_W32_SSE41_8` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_REDUCE_UMIN_W32_SSE41_8` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_REDUCE_UMAX_W32_SSE41_8` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_REDUCE_MUL_G32_8` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_REDUCE_SMIN_G32_8` | `[5]Emit` | `[5]Emit{...}` |  |
| `E_REDUCE_SMAX_G32_8` | `[5]Emit` | `[5]Emit{...}` |  |
| `E_REDUCE_UMIN_G32_8` | `[5]Emit` | `[5]Emit{...}` |  |
| `E_REDUCE_UMAX_G32_8` | `[5]Emit` | `[5]Emit{...}` |  |
| `E_REDUCE_MUL_W32_SSE41_16` | `[6]Emit` | `[6]Emit{...}` |  |
| `E_REDUCE_SMIN_W32_SSE41_16` | `[6]Emit` | `[6]Emit{...}` |  |
| `E_REDUCE_SMAX_W32_SSE41_16` | `[6]Emit` | `[6]Emit{...}` |  |
| `E_REDUCE_UMIN_W32_SSE41_16` | `[6]Emit` | `[6]Emit{...}` |  |
| `E_REDUCE_UMAX_W32_SSE41_16` | `[6]Emit` | `[6]Emit{...}` |  |
| `E_REDUCE_MUL_G32_16` | `[10]Emit` | `[10]Emit{...}` |  |
| `E_REDUCE_SMIN_G32_16` | `[13]Emit` | `[13]Emit{...}` |  |
| `E_REDUCE_SMAX_G32_16` | `[13]Emit` | `[13]Emit{...}` |  |
| `E_REDUCE_UMIN_G32_16` | `[13]Emit` | `[13]Emit{...}` |  |
| `E_REDUCE_UMAX_G32_16` | `[13]Emit` | `[13]Emit{...}` |  |
| `E_REDUCE_ADD_G64_8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_MUL_G64_8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_AND_G64_8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_OR_G64_8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_XOR_G64_8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_SMIN_G64_8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_SMAX_G64_8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_UMIN_G64_8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_UMAX_G64_8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_ADD_G64_16` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_REDUCE_MUL_G64_16` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_REDUCE_AND_G64_16` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_REDUCE_OR_G64_16` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_REDUCE_XOR_G64_16` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_REDUCE_SMIN_G64_16` | `[5]Emit` | `[5]Emit{...}` |  |
| `E_REDUCE_SMAX_G64_16` | `[5]Emit` | `[5]Emit{...}` |  |
| `E_REDUCE_UMIN_G64_16` | `[5]Emit` | `[5]Emit{...}` |  |
| `E_REDUCE_UMAX_G64_16` | `[5]Emit` | `[5]Emit{...}` |  |
| `E_REDUCE_ADD_W8_32` | `[12]Emit` | `[12]Emit{...}` |  |
| `E_REDUCE_AND_W8_32` | `[12]Emit` | `[12]Emit{...}` |  |
| `E_REDUCE_OR_W8_32` | `[12]Emit` | `[12]Emit{...}` |  |
| `E_REDUCE_XOR_W8_32` | `[12]Emit` | `[12]Emit{...}` |  |
| `E_REDUCE_ADD_W16_32` | `[9]Emit` | `[9]Emit{...}` |  |
| `E_REDUCE_AND_W16_32` | `[9]Emit` | `[9]Emit{...}` |  |
| `E_REDUCE_OR_W16_32` | `[9]Emit` | `[9]Emit{...}` |  |
| `E_REDUCE_XOR_W16_32` | `[9]Emit` | `[9]Emit{...}` |  |
| `E_REDUCE_ADD_W32_32` | `[7]Emit` | `[7]Emit{...}` |  |
| `E_REDUCE_AND_W32_32` | `[7]Emit` | `[7]Emit{...}` |  |
| `E_REDUCE_OR_W32_32` | `[7]Emit` | `[7]Emit{...}` |  |
| `E_REDUCE_XOR_W32_32` | `[7]Emit` | `[7]Emit{...}` |  |
| `E_REDUCE_MUL_W16_32` | `[9]Emit` | `[9]Emit{...}` |  |
| `E_REDUCE_MUL_W32_SSE41_32` | `[7]Emit` | `[7]Emit{...}` |  |
| `E_REDUCE_ADD_W64_32` | `[5]Emit` | `[5]Emit{...}` |  |
| `E_REDUCE_AND_W64_32` | `[5]Emit` | `[5]Emit{...}` |  |
| `E_REDUCE_OR_W64_32` | `[5]Emit` | `[5]Emit{...}` |  |
| `E_REDUCE_XOR_W64_32` | `[5]Emit` | `[5]Emit{...}` |  |
| `E_REDUCE_FADD_SEQ_FS_4` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_FADD_ANY_FS_4` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_FADD_SEQ_FS_8` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_REDUCE_FADD_ANY_FS_8` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_REDUCE_FADD_SEQ_FS_16` | `[7]Emit` | `[7]Emit{...}` |  |
| `E_REDUCE_FADD_ANY_FS_16` | `[5]Emit` | `[5]Emit{...}` |  |
| `E_REDUCE_FMUL_SEQ_FS_4` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_FMUL_ANY_FS_4` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_FMUL_SEQ_FS_8` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_REDUCE_FMUL_ANY_FS_8` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_REDUCE_FMUL_SEQ_FS_16` | `[7]Emit` | `[7]Emit{...}` |  |
| `E_REDUCE_FMUL_ANY_FS_16` | `[5]Emit` | `[5]Emit{...}` |  |
| `E_REDUCE_FADD_SEQ_FD_8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_FADD_ANY_FD_8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_FADD_SEQ_FD_16` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_REDUCE_FADD_ANY_FD_16` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_REDUCE_FMUL_SEQ_FD_8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_FMUL_ANY_FD_8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_REDUCE_FMUL_SEQ_FD_16` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_REDUCE_FMUL_ANY_FD_16` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_REDUCE_FADD_ANY_FS_32` | `[7]Emit` | `[7]Emit{...}` |  |
| `E_REDUCE_FMUL_ANY_FS_32` | `[7]Emit` | `[7]Emit{...}` |  |
| `E_REDUCE_FADD_ANY_FD_32` | `[5]Emit` | `[5]Emit{...}` |  |
| `E_REDUCE_FMUL_ANY_FD_32` | `[5]Emit` | `[5]Emit{...}` |  |
| `E_REDUCE_SMIN_W8_32` | `[12]Emit` | `[12]Emit{...}` |  |
| `E_REDUCE_SMIN_W16_32` | `[9]Emit` | `[9]Emit{...}` |  |
| `E_REDUCE_SMIN_W32_32` | `[7]Emit` | `[7]Emit{...}` |  |
| `E_REDUCE_SMAX_W8_32` | `[12]Emit` | `[12]Emit{...}` |  |
| `E_REDUCE_SMAX_W16_32` | `[9]Emit` | `[9]Emit{...}` |  |
| `E_REDUCE_SMAX_W32_32` | `[7]Emit` | `[7]Emit{...}` |  |
| `E_REDUCE_UMIN_W8_32` | `[12]Emit` | `[12]Emit{...}` |  |
| `E_REDUCE_UMIN_W16_32` | `[9]Emit` | `[9]Emit{...}` |  |
| `E_REDUCE_UMIN_W32_32` | `[7]Emit` | `[7]Emit{...}` |  |
| `E_REDUCE_UMAX_W8_32` | `[12]Emit` | `[12]Emit{...}` |  |
| `E_REDUCE_UMAX_W16_32` | `[9]Emit` | `[9]Emit{...}` |  |
| `E_REDUCE_UMAX_W32_32` | `[7]Emit` | `[7]Emit{...}` |  |
| `E_REDUCE_SMIN_G64_32` | `[13]Emit` | `[13]Emit{...}` |  |
| `E_REDUCE_SMAX_G64_32` | `[13]Emit` | `[13]Emit{...}` |  |
| `E_REDUCE_UMIN_G64_32` | `[13]Emit` | `[13]Emit{...}` |  |
| `E_REDUCE_UMAX_G64_32` | `[13]Emit` | `[13]Emit{...}` |  |
| `E_VEXTRACT_W8_SSE41` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VEXTRACT_W8` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_VEXTRACT_W16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VEXTRACT_W32_0` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VEXTRACT_W32_SSE41` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VEXTRACT_W32` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_VEXTRACT_W64_0` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VEXTRACT_W64_SSE41` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VEXTRACT_W64` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_VEXTRACT_LOW` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VEXTRACT_FS` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VEXTRACT_FD` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VINSERT_W8_SSE41` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VINSERT_W8` | `[7]Emit` | `[7]Emit{...}` |  |
| `E_VINSERT_W16` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VINSERT_W32_SSE41` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VINSERT_W32` | `[5]Emit` | `[5]Emit{...}` |  |
| `E_VINSERT_W64_SSE41` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VINSERT_W64_0` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_VINSERT_W64_1` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_VINSERT_FS_SSE41` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VINSERT_FS_0` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_VINSERT_FS` | `[5]Emit` | `[5]Emit{...}` |  |
| `E_VINSERT_FD_0` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_VINSERT_FD_1` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_SPLAT_W8_AVX2` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_SPLAT_W8_SSSE3` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_SPLAT_W8` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_SPLAT_W16_AVX2` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_SPLAT_W16` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_SPLAT_W32` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_SPLAT_W64` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_SPLAT_FS` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SPLAT_FD` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VBUILD_W8_SSE41_4` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_VBUILD_W8_4` | `[10]Emit` | `[10]Emit{...}` |  |
| `E_VBUILD_W8_SSE41_8` | `[8]Emit` | `[8]Emit{...}` |  |
| `E_VBUILD_W8_8` | `[20]Emit` | `[20]Emit{...}` |  |
| `E_VBUILD_W8_SSE41_16` | `[16]Emit` | `[16]Emit{...}` |  |
| `E_VBUILD_W8_16` | `[40]Emit` | `[40]Emit{...}` |  |
| `E_VBUILD_W16_4` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_VBUILD_W16_8` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_VBUILD_W16_16` | `[8]Emit` | `[8]Emit{...}` |  |
| `E_VBUILD_W32_4` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VBUILD_W32_8` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_VBUILD_W32_16` | `[7]Emit` | `[7]Emit{...}` |  |
| `E_VBUILD_W64_8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VBUILD_W64_16` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_VBUILD_FS_4` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VBUILD_FS_8` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_VBUILD_FS_16` | `[5]Emit` | `[5]Emit{...}` |  |
| `E_VBUILD_FD_8` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VBUILD_FD_16` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_SLIDE_PALIGNR` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SLIDE_SHUFPD` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SLIDE_SHUFPS_2` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SLIDE_SHUFPS_3` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_SLIDE_SHUFPS_1` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_SLIDE_SHIFTED` | `[5]Emit` | `[5]Emit{...}` |  |
| `E_SLIDE_8` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_LOW_HALF` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_HIGH_HALF` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_SLIDE_4` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_VSHUFFLE_PSHUFD_A` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_PSHUFD_B` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_VSHUFFLE_BLEND` | `[10]Emit` | `[10]Emit{...}` |  |
| `E_VSHUFFLE_BLEND_NARROW` | `[7]Emit` | `[7]Emit{...}` |  |
| `E_VSHUFFLE_PSHUFB_A` | `[6]Emit` | `[6]Emit{...}` |  |
| `E_VSHUFFLE_PSHUFB_B` | `[6]Emit` | `[6]Emit{...}` |  |
| `E_VSHUFFLE_PSHUFB` | `[15]Emit` | `[15]Emit{...}` |  |
| `E_VSHUFFLE_PSHUFB_A_NARROW` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_VSHUFFLE_PSHUFB_B_NARROW` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_VSHUFFLE_PSHUFB_NARROW` | `[9]Emit` | `[9]Emit{...}` |  |
| `N_CBR_NE_REDUCE_OR` | `[3]Node` | `[3]Node{...}` | a branch on whether any bit of a vector is set, and the tests of its lanes |
| `N_CBR_EQ_REDUCE_OR` | `[3]Node` | `[3]Node{...}` |  |
| `T_O20_LW8` | `[1]Test` | `[1]Test{...}` |  |
| `T_O20_LW16` | `[1]Test` | `[1]Test{...}` |  |
| `T_O20_LW32` | `[1]Test` | `[1]Test{...}` |  |
| `T_O20_LW64` | `[1]Test` | `[1]Test{...}` |  |
| `E_ANY_PTEST` | `[3]Emit` | `[3]Emit{...}` | the branch by ptest |
| `E_ANY_PTEST_EQ` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_ANY_PMOVMSKB` | `[6]Emit` | `[6]Emit{...}` | the branch by pmovmskb, for a set without ptest |
| `E_ANY_PMOVMSKB_EQ` | `[6]Emit` | `[6]Emit{...}` |  |
| `E_ANY_MASK` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_ANY_MASK_EQ` | `[4]Emit` | `[4]Emit{...}` |  |
| `E_ANY_VPTEST_Y` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_ANY_VPTEST_Y_EQ` | `[3]Emit` | `[3]Emit{...}` |  |

## Functions

### operand_4

```mach
pub fun operand_4(mt: *Match) bool
```

the root reads a vector of 4, 8, 16 or 32 bytes

### operand_8

```mach
pub fun operand_8(mt: *Match) bool
```

the root reads a vector of 8 bytes

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard or source reads |
| **returns** | whether operand 0 of the root is a vector of 8 bytes |

### operand_16

```mach
pub fun operand_16(mt: *Match) bool
```

the root reads a vector of 16 bytes

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard or source reads |
| **returns** | whether operand 0 of the root is a vector of 16 bytes |

### operand_4_at_1

```mach
pub fun operand_4_at_1(mt: *Match) bool
```

the second node reads a vector of 4 bytes

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard or source reads |
| **returns** | whether operand 0 of the second node is a vector of 4 bytes |

### operand_8_at_1

```mach
pub fun operand_8_at_1(mt: *Match) bool
```

the second node reads a vector of 8 bytes

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard or source reads |
| **returns** | whether operand 0 of the second node is a vector of 8 bytes |

### operand_16_at_1

```mach
pub fun operand_16_at_1(mt: *Match) bool
```

the second node reads a vector of 16 bytes

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard or source reads |
| **returns** | whether operand 0 of the second node is a vector of 16 bytes |

### operand_32

```mach
pub fun operand_32(mt: *Match) bool
```

the root reads a vector of 32 bytes

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard or source reads |
| **returns** | whether operand 0 of the root is a vector of 32 bytes |

### operand_64

```mach
pub fun operand_64(mt: *Match) bool
```

the root reads a vector of 64 bytes

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard or source reads |
| **returns** | whether operand 0 of the root is a vector of 64 bytes |

### half_taken

```mach
pub fun half_taken(mt: *Match) opt[u32]
```

the half of a vector a shuffle of it with itself takes in order into a vector of half its lanes, 0 for the low half and
1 for the high, none for any other shuffle

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard or source reads |
| **returns** | the half the root takes, 0 or 1 |

### low_half_at_1

```mach
pub fun low_half_at_1(mt: *Match) bool
```

the second node takes the low half of a vector an xmm register holds in order (`low_half`)

### half_32

```mach
pub fun half_32(mt: *Match) bool
```

the root is a shuffle of a vector of 32 bytes with itself taking its low or its high half in order, which vextracti128
and vextractf128 take out

### taken_half

```mach
pub fun taken_half(mt: *Match) opt[i64]
```

the immediate of vextracti128 and vextractf128 naming the half a shuffle takes (`half_32`)

### half_64

```mach
pub fun half_64(mt: *Match) bool
```

the root is a shuffle of a vector of 64 bytes with itself taking its low or its high half in order, which
vextracti64x4 and vextractf64x4 take out

### taken_half_64

```mach
pub fun taken_half_64(mt: *Match) opt[i64]
```

the immediate of vextracti64x4 and vextractf64x4 naming the half a shuffle takes (`half_64`)

### low_half

```mach
pub fun low_half(mt: *Match) bool
```

the root is a shuffle of a vector with itself taking its low half in order, which stands in the register's low bytes
as it is, whatever register holds the vector

### high_half

```mach
pub fun high_half(mt: *Match) bool
```

the root is a shuffle of a vector an xmm register holds with itself taking its high half in order, which psrldq moves
to the register's low bytes

### half_bytes

```mach
pub fun half_bytes(mt: *Match) opt[i64]
```

the immediate of psrldq that moves the high half of operand 0 of the root to the bottom (`high_half`)

### uniform_count

```mach
pub fun uniform_count(mt: *Match) bool
```

the root is a shift whose count is one value in every lane, which sse2's
shifts by a register take from the count's low quadword

### truth

```mach
pub fun truth(mt: *Match) opt[i64]
```

the truth table the root, a `logic`, names: vpternlog's immediate, whose bit `4a + 2b + c` is the function at
destination bit a, second source bit b and third source bit c, the root's first, second and third operand

### lane_zero

```mach
pub fun lane_zero(mt: *Match) bool
```

the root names lane 0 or lane 1

### lane_first

```mach
pub fun lane_first(mt: *Match) bool
```

the root names lane 0 of a vector an xmm register holds, which stands where a scalar of it does

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard or source reads |
| **returns** | whether it does |

### lane_near

```mach
pub fun lane_near(mt: *Match) bool
```

the root names a lane in the low 16 bytes of its vector, which an xmm position reads of any register holding it

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard or source reads |
| **returns** | whether it does |

### lane_one

```mach
pub fun lane_one(mt: *Match) bool
```

the root names lane 1

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard or source reads |
| **returns** | whether the root's lane immediate is 1 |

### lane

```mach
pub fun lane(mt: *Match) opt[i64]
```

the lane, the immediate of pextr and pinsr, and the doubleword pshufd
moves to the bottom

### half

```mach
pub fun half(mt: *Match) opt[i64]
```

the word holding a byte lane

### byte_shift

```mach
pub fun byte_shift(mt: *Match) opt[i64]
```

how far a byte lane sits above the bottom of its word

### byte_keep

```mach
pub fun byte_keep(mt: *Match) opt[i64]
```

the byte of its word a byte lane leaves as it was

### word_low

```mach
pub fun word_low(mt: *Match) opt[i64]
```

the low and the high word of a doubleword lane

### word_high

```mach
pub fun word_high(mt: *Match) opt[i64]
```

the high word of a doubleword lane

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard or source reads |
| **returns** | the word index, none when the root names no lane |

### quad

```mach
pub fun quad(mt: *Match) opt[i64]
```

the pshufd immediate that moves a quadword lane to the bottom

### upper

```mach
pub fun upper(mt: *Match) opt[i64]
```

the half of a vector of 32 bytes the root's lane lies in, 1 for the upper,
the immediate of vextract and vinsert

### within

```mach
pub fun within(mt: *Match) opt[i64]
```

that lane, the immediate of pextr and pinsr, and the doubleword pshufd
moves to the bottom

### within_quad

```mach
pub fun within_quad(mt: *Match) opt[i64]
```

the pshufd immediate that moves that quadword lane to the bottom

### within_insertps

```mach
pub fun within_insertps(mt: *Match) opt[i64]
```

the insertps immediate that writes that binary32 lane from the bottom of its source

### wide_low

```mach
pub fun wide_low(mt: *Match) bool
```

the root's lane is the low quadword of its half of a vector of 32 bytes

### wide_high

```mach
pub fun wide_high(mt: *Match) bool
```

the root's lane is the high quadword of its half of a vector of 32 bytes

### quarter

```mach
pub fun quarter(mt: *Match) opt[i64]
```

the quarter of a vector of 64 bytes the root's lane lies in, the immediate of vextracti32x4 and vinserti32x4

### within_quarter

```mach
pub fun within_quarter(mt: *Match) opt[i64]
```

that lane, the immediate of pextr and pinsr, and the doubleword pshufd moves to the bottom

### within_quarter_quad

```mach
pub fun within_quarter_quad(mt: *Match) opt[i64]
```

the pshufd immediate that moves that quadword lane to the bottom

### within_quarter_insertps

```mach
pub fun within_quarter_insertps(mt: *Match) opt[i64]
```

the insertps immediate that writes that binary32 lane from the bottom of its source

### quarter_low

```mach
pub fun quarter_low(mt: *Match) bool
```

the root's lane is the low quadword of its quarter of a vector of 64 bytes

### quarter_high

```mach
pub fun quarter_high(mt: *Match) bool
```

the root's lane is the high quadword of its quarter of a vector of 64 bytes

### insertps

```mach
pub fun insertps(mt: *Match) opt[i64]
```

the insertps immediate that writes a binary32 lane from the bottom of its source

### narrow

```mach
pub fun narrow(mt: *Match) bool
```

the result fits the low quadword, so a selector or a mask needs no upper half

### single_a

```mach
pub fun single_a(mt: *Match) bool
```

every lane of the shuffle's result comes from the first operand

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard or source reads |
| **returns** | whether it does, false when the root states no shuffle |

### single_b

```mach
pub fun single_b(mt: *Match) bool
```

every lane of the shuffle's result comes from the second operand

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard or source reads |
| **returns** | whether it does, false when the root states no shuffle |

### single_a_narrow

```mach
pub fun single_a_narrow(mt: *Match) bool
```

every lane of the result comes from the first operand and the result fits the low quadword

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard or source reads |
| **returns** | whether both hold |

### single_b_narrow

```mach
pub fun single_b_narrow(mt: *Match) bool
```

every lane of the result comes from the second operand and the result fits the low quadword

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard or source reads |
| **returns** | whether both hold |

### wide

```mach
pub fun wide(mt: *Match) bool
```

a shuffle avx2 permutes across its halves (`wide_shuffle`)

### wide_single_a

```mach
pub fun wide_single_a(mt: *Match) bool
```

a shuffle avx2 permutes whose every lane comes from the first operand

### wide_single_b

```mach
pub fun wide_single_b(mt: *Match) bool
```

a shuffle avx2 permutes whose every lane comes from the second operand

### wide_quads_a

```mach
pub fun wide_quads_a(mt: *Match) opt[i64]
```

the vpermq immediate over the first operand

### wide_quads_b

```mach
pub fun wide_quads_b(mt: *Match) opt[i64]
```

the vpermq immediate over the second operand

### wide_index

```mach
pub fun wide_index(mt: *Match) opt[i64]
```

the vpermd indices, one byte each, low byte first: the doubleword of its operand each lane of the result is, 0 for a
lane past the result. vpermd reads the low three bits of each, so one set of indices serves both operands

### wide_blend_a

```mach
pub fun wide_blend_a(mt: *Match) opt[i64]
```

the vpblendd immediate taking from its second source each doubleword of a lane of the result from the first operand

### full

```mach
pub fun full(mt: *Match) bool
```

a shuffle avx-512 permutes from two tables (`full_shuffle`)

### full_index_low

```mach
pub fun full_index_low(mt: *Match) opt[i64]
```

the indices of the result's low eight lanes

### full_index_high

```mach
pub fun full_index_high(mt: *Match) opt[i64]
```

the indices of the result's lanes from the eighth

### slide_16

```mach
pub fun slide_16(mt: *Match) bool
```

a slide of vectors of 16 bytes, which palignr of the second operand over the first takes

### slide_16_shifted

```mach
pub fun slide_16_shifted(mt: *Match) bool
```

a slide of vectors of 16 bytes where palignr is not, the first operand shifted down by psrldq and or'd with the second
shifted up by pslldq

### slide_8

```mach
pub fun slide_8(mt: *Match) bool
```

a slide of vectors of 8 bytes, which the two joined by punpcklqdq and shifted down by psrldq takes

### slide_4

```mach
pub fun slide_4(mt: *Match) bool
```

a slide of vectors of 4 bytes, which the two joined by punpckldq and shifted down by psrldq takes

### slide_quads

```mach
pub fun slide_quads(mt: *Match) bool
```

a slide of two quadword lanes by one, which shufpd takes

### slide_dwords_2

```mach
pub fun slide_dwords_2(mt: *Match) bool
```

a slide of four doubleword lanes by two, which one shufps takes

### slide_dwords_1

```mach
pub fun slide_dwords_1(mt: *Match) bool
```

a slide of four doubleword lanes by one, the first operand's top lane and the second's bottom one paired by a
shufps and the result taken from the first and that pair by another

### slide_dwords_3

```mach
pub fun slide_dwords_3(mt: *Match) bool
```

a slide of four doubleword lanes by three, the first operand's top lane and the second's bottom one paired by a
shufps and the result taken from that pair and the second by another

### slide_bytes

```mach
pub fun slide_bytes(mt: *Match) opt[i64]
```

the bytes a slide moves its first operand down by, the immediate of palignr and of psrldq

### slide_32_low

```mach
pub fun slide_32_low(mt: *Match) bool
```

a slide of vectors of 32 bytes by fewer than 16 bytes: vperm2i128 joins the first operand's high half and the
second's low half, and vpalignr of that over the first operand slides each half

### slide_32_half

```mach
pub fun slide_32_half(mt: *Match) bool
```

a slide of vectors of 32 bytes by 16 bytes, the first operand's high half and the second's low half that vperm2i128
joins

### slide_32_high

```mach
pub fun slide_32_high(mt: *Match) bool
```

a slide of vectors of 32 bytes by more than 16 bytes: vperm2i128 joins the first operand's high half and the
second's low half, and vpalignr of the second operand over that slides each half

### slide_32_dwords

```mach
pub fun slide_32_dwords(mt: *Match) bool
```

a slide of vectors of 32 bytes by whole doublewords, which avx-512vl's valignd takes

### slide_64_dwords

```mach
pub fun slide_64_dwords(mt: *Match) bool
```

a slide of vectors of 64 bytes by whole doublewords, which valignd takes

### slide_64_first

```mach
pub fun slide_64_first(mt: *Match) bool
```

a slide of vectors of 64 bytes by fewer than 16 bytes, not whole doublewords: valignq moves the second quarter of
the two joined to the bottom of a register, and vpalignr slides each quarter of the first operand and that by the
count

### slide_64_near

```mach
pub fun slide_64_near(mt: *Match) bool
```

a slide of vectors of 64 bytes by bytes past a doubleword that starts in the second or third 16-byte quarter of the
two joined: valignq moves the quarter it starts in and the next to the bottom of two registers, and vpalignr slides
each quarter by the rest

### slide_64_top

```mach
pub fun slide_64_top(mt: *Match) bool
```

a slide of vectors of 64 bytes by bytes past a doubleword that starts in the first operand's top quarter, whose
next quarter is the second operand's bottom one

### slide_past_half

```mach
pub fun slide_past_half(mt: *Match) opt[i64]
```

the bytes past 16 a slide moves its first operand down by, vpalignr's immediate over the joined halves

### slide_dwords

```mach
pub fun slide_dwords(mt: *Match) opt[i64]
```

the doublewords a slide moves its first operand down by, valignd's immediate

### slide_quarter

```mach
pub fun slide_quarter(mt: *Match) opt[i64]
```

the quadwords to the 16-byte quarter a slide starts in, valignq's immediate for the low register of `slide_64_near`

### slide_next_quarter

```mach
pub fun slide_next_quarter(mt: *Match) opt[i64]
```

the quadwords to the quarter after the one a slide starts in, valignq's immediate for the high register

### slide_within

```mach
pub fun slide_within(mt: *Match) opt[i64]
```

the bytes a slide moves past the start of its 16-byte quarter, vpalignr's immediate within each quarter

### dwords_a

```mach
pub fun dwords_a(mt: *Match) opt[i64]
```

the pshufd immediate that moves the lanes taken from the first operand into place

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard or source reads |
| **returns** | the immediate, none for a lane of other than 32 or 64 bits or no shuffle |

### dwords_b

```mach
pub fun dwords_b(mt: *Match) opt[i64]
```

the pshufd immediate that moves the lanes taken from the second operand into place

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard or source reads |
| **returns** | the immediate, none for a lane of other than 32 or 64 bits or no shuffle |

### blend_low

```mach
pub fun blend_low(mt: *Match) opt[i64]
```

the low quadword of the blend mask, ones where a lane comes from the first operand

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard or source reads |
| **returns** | the quadword, none when the root states no shuffle |

### blend_high

```mach
pub fun blend_high(mt: *Match) opt[i64]
```

the high quadword of the blend mask, ones where a lane comes from the first operand

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard or source reads |
| **returns** | the quadword, none when the root states no shuffle |

### bytes_a_low

```mach
pub fun bytes_a_low(mt: *Match) opt[i64]
```

the low quadword of the pshufb selector over the first operand's bytes

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard or source reads |
| **returns** | the quadword, none when the root states no shuffle |

### bytes_a_high

```mach
pub fun bytes_a_high(mt: *Match) opt[i64]
```

the high quadword of the pshufb selector over the first operand's bytes

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard or source reads |
| **returns** | the quadword, none when the root states no shuffle |

### bytes_b_low

```mach
pub fun bytes_b_low(mt: *Match) opt[i64]
```

the low quadword of the pshufb selector over the second operand's bytes

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard or source reads |
| **returns** | the quadword, none when the root states no shuffle |

### bytes_b_high

```mach
pub fun bytes_b_high(mt: *Match) opt[i64]
```

the high quadword of the pshufb selector over the second operand's bytes

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard or source reads |
| **returns** | the quadword, none when the root states no shuffle |

### slide_rest

```mach
pub fun slide_rest(mt: *Match) opt[i64]
```

the bytes left of a slide's first operand once moved, the immediate of the pslldq that puts the second operand above

### any_16

```mach
pub fun any_16(mt: *Match) bool
```

a branch on whether any lane of a vector is not zero (`cbr(ne(reduce.or(v), 0))`), with the vector at node 2 of 16
or 32 bytes: the vectoriser's test of whether a lane of a vector takes an exit, or a source's test of a lane mask.
`ptest` reads every bit, and without it the bytes equal to zero are found by `pcmpeqb` first, since `pmovmskb` reads
only the top bit of each byte, unless every byte is all ones or all zeros, as a lane mask's are. a branch on whether
every lane is zero (`eq`) is the same test with its targets swapped

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether the or is compared with zero and reads a vector of that many bytes |

### any_32

```mach
pub fun any_32(mt: *Match) bool
```

the same branch on a vector of 32 bytes (`any_16`)

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether the or is compared with zero and reads a vector of that many bytes |

### any_mask_16

```mach
pub fun any_mask_16(mt: *Match) bool
```

a branch on whether any lane of a lane mask of 16 bytes is set: every byte of a lane of it is all ones or all zeros,
so `pmovmskb` reads its top bits alone, with no compare against zero first

