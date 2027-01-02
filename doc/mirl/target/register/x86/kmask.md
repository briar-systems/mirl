[mirl](../../../README.md) / [target](../../README.md) / [register](../README.md) / [x86](README.md) / **kmask**

# mirl.target.register.x86.kmask

the opmask rules of the x86-64 table: a vector of conditions held in a k register (`rules.HOLDS`)

a comparison writes its mask into k by the zmm row the 512 bit rules widen it from (`mirl.target.register.x86.evex`),
whatever the bytes of its operands: a vector narrower than its register is its low lanes, and the mask's bits past
its lanes are its own low bits' garbage, which no rule here reads. and, or, exclusive or and not are kandq, korq,
kxorq and knotq. a select is vpblendm or vblendmp, the mask its opmask. an extension of a mask broadcasts -1 or 1
from a general register into the lanes it keeps, zeroing the rest. a reinterpretation between a mask and the
integer of its bits is kmov of exactly that width, so no bit past its lanes reaches the integer, and a mask of
eight lanes without avx-512dq, which has no kmovb, is kmovw cut to its byte by movzx.

a lane of a mask is read through a general register by kmovq, shr and and, written by btr, shl and or before kmovq
takes it back, and splat from a condition's 0 or 1 negated to every bit. the low half of a mask is the mask itself
and the high half is kshiftrq. two masks of 8, 16 or 32 lanes are put together by the kunpck of that width, which
reads no bit past them, and two of fewer by kunpckbw once the low one stands at the top of its byte, brought down after
by kshiftrq. a constant mask is kxorq for zero and otherwise its bits, lane k at bit k, moved in
through a general register, never a load of its bytes. a masked load or store is the vmovdqu or vmovup of its lanes
under the mask, a load merging into its passthrough. a vector narrower than its zmm register gets its mask cut to
its lanes first, kshiftlq and kshiftrq clearing every bit past them, since a mask a comparison of a narrow vector
wrote holds garbage there and the access must touch no lane past the vector's.

Source: [`src/target/register/x86/kmask.mach`](../../../../../src/target/register/x86/kmask.mach)

| Functions | |
| :--- | :--- |
| [`high_half`](#high_half) | a shuffle of a mask with itself that takes its high half in order, which kshiftrq brings down |
| [`half_lanes`](#half_lanes) | the shift that brings the high half of the mask the root reads down (`high_half`) |
| [`joins_8`](#joins_8) | a shuffle that puts two masks of 8 lanes together in order, which kunpckbw does |
| [`joins_16`](#joins_16) | a shuffle that puts two masks of 16 lanes together in order, which kunpckwd does |
| [`joins_32`](#joins_32) | a shuffle that puts two masks of 32 lanes together in order, which kunpckdq does |
| [`joins_few`](#joins_few) | a shuffle that puts two masks of fewer than 8 lanes together in order |
| [`below_byte`](#below_byte) | the shift that moves a mask of fewer than 8 lanes, the root's operand 0, to the top of its byte |
| [`cut`](#cut) | the shift kshiftlq and kshiftrq cut a 64-bit mask to the lanes of a masked access's mask by, its operand 1 |
| [`whole_load`](#whole_load) | a masked load of a vector that fills its zmm register, whose mask has no bit past its lanes to cut |
| [`whole_store`](#whole_store) | a masked store of a vector that fills its zmm register |
| [`mask_bits`](#mask_bits) | the bits of a constant vector of conditions, lane k at bit k, none for a constant of other lanes |
| [`mask_constant`](#mask_constant) | a constant mask whose bits are known |
| [`zero_mask`](#zero_mask) | a constant mask zero in every lane |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `EM_EQ_W8` | `[1]Emit` | `[1]Emit{...}` | the comparisons into a mask, by predicate and lane width |
| `EM_NE_W8` | `[1]Emit` | `[1]Emit{...}` |  |
| `EM_LT_S_W8` | `[1]Emit` | `[1]Emit{...}` |  |
| `EM_GT_S_W8` | `[1]Emit` | `[1]Emit{...}` |  |
| `EM_LE_S_W8` | `[1]Emit` | `[1]Emit{...}` |  |
| `EM_GE_S_W8` | `[1]Emit` | `[1]Emit{...}` |  |
| `EM_LT_U_W8` | `[1]Emit` | `[1]Emit{...}` |  |
| `EM_GT_U_W8` | `[1]Emit` | `[1]Emit{...}` |  |
| `EM_LE_U_W8` | `[1]Emit` | `[1]Emit{...}` |  |
| `EM_GE_U_W8` | `[1]Emit` | `[1]Emit{...}` |  |
| `EM_EQ_W16` | `[1]Emit` | `[1]Emit{...}` |  |
| `EM_NE_W16` | `[1]Emit` | `[1]Emit{...}` |  |
| `EM_LT_S_W16` | `[1]Emit` | `[1]Emit{...}` |  |
| `EM_GT_S_W16` | `[1]Emit` | `[1]Emit{...}` |  |
| `EM_LE_S_W16` | `[1]Emit` | `[1]Emit{...}` |  |
| `EM_GE_S_W16` | `[1]Emit` | `[1]Emit{...}` |  |
| `EM_LT_U_W16` | `[1]Emit` | `[1]Emit{...}` |  |
| `EM_GT_U_W16` | `[1]Emit` | `[1]Emit{...}` |  |
| `EM_LE_U_W16` | `[1]Emit` | `[1]Emit{...}` |  |
| `EM_GE_U_W16` | `[1]Emit` | `[1]Emit{...}` |  |
| `EM_EQ_W32` | `[1]Emit` | `[1]Emit{...}` |  |
| `EM_NE_W32` | `[1]Emit` | `[1]Emit{...}` |  |
| `EM_LT_S_W32` | `[1]Emit` | `[1]Emit{...}` |  |
| `EM_GT_S_W32` | `[1]Emit` | `[1]Emit{...}` |  |
| `EM_LE_S_W32` | `[1]Emit` | `[1]Emit{...}` |  |
| `EM_GE_S_W32` | `[1]Emit` | `[1]Emit{...}` |  |
| `EM_LT_U_W32` | `[1]Emit` | `[1]Emit{...}` |  |
| `EM_GT_U_W32` | `[1]Emit` | `[1]Emit{...}` |  |
| `EM_LE_U_W32` | `[1]Emit` | `[1]Emit{...}` |  |
| `EM_GE_U_W32` | `[1]Emit` | `[1]Emit{...}` |  |
| `EM_EQ_W64` | `[1]Emit` | `[1]Emit{...}` |  |
| `EM_NE_W64` | `[1]Emit` | `[1]Emit{...}` |  |
| `EM_LT_S_W64` | `[1]Emit` | `[1]Emit{...}` |  |
| `EM_GT_S_W64` | `[1]Emit` | `[1]Emit{...}` |  |
| `EM_LE_S_W64` | `[1]Emit` | `[1]Emit{...}` |  |
| `EM_GE_S_W64` | `[1]Emit` | `[1]Emit{...}` |  |
| `EM_LT_U_W64` | `[1]Emit` | `[1]Emit{...}` |  |
| `EM_GT_U_W64` | `[1]Emit` | `[1]Emit{...}` |  |
| `EM_LE_U_W64` | `[1]Emit` | `[1]Emit{...}` |  |
| `EM_GE_U_W64` | `[1]Emit` | `[1]Emit{...}` |  |
| `EM_FEQ_O_FS` | `[1]Emit` | `[1]Emit{...}` |  |
| `EM_FLT_O_FS` | `[1]Emit` | `[1]Emit{...}` |  |
| `EM_FLE_O_FS` | `[1]Emit` | `[1]Emit{...}` |  |
| `EM_FNE_U_FS` | `[1]Emit` | `[1]Emit{...}` |  |
| `EM_FEQ_O_FD` | `[1]Emit` | `[1]Emit{...}` |  |
| `EM_FLT_O_FD` | `[1]Emit` | `[1]Emit{...}` |  |
| `EM_FLE_O_FD` | `[1]Emit` | `[1]Emit{...}` |  |
| `EM_FNE_U_FD` | `[1]Emit` | `[1]Emit{...}` |  |
| `EM_AND` | `[1]Emit` | `[1]Emit{...}` | the logic of masks |
| `EM_OR` | `[1]Emit` | `[1]Emit{...}` |  |
| `EM_XOR` | `[1]Emit` | `[1]Emit{...}` |  |
| `EM_NOT` | `[1]Emit` | `[1]Emit{...}` |  |
| `EM_SELECT_W8` | `[1]Emit` | `[1]Emit{...}` |  |
| `EM_SELECT_W16` | `[1]Emit` | `[1]Emit{...}` |  |
| `EM_SELECT_W32` | `[1]Emit` | `[1]Emit{...}` |  |
| `EM_SELECT_W64` | `[1]Emit` | `[1]Emit{...}` |  |
| `EM_SELECT_FS` | `[1]Emit` | `[1]Emit{...}` |  |
| `EM_SELECT_FD` | `[1]Emit` | `[1]Emit{...}` |  |
| `EM_EXT_S_W8` | `[2]Emit` | `[2]Emit{...}` |  |
| `EM_EXT_U_W8` | `[2]Emit` | `[2]Emit{...}` |  |
| `EM_EXT_S_W16` | `[2]Emit` | `[2]Emit{...}` |  |
| `EM_EXT_U_W16` | `[2]Emit` | `[2]Emit{...}` |  |
| `EM_EXT_S_W32` | `[2]Emit` | `[2]Emit{...}` |  |
| `EM_EXT_U_W32` | `[2]Emit` | `[2]Emit{...}` |  |
| `EM_EXT_S_W64` | `[2]Emit` | `[2]Emit{...}` |  |
| `EM_EXT_U_W64` | `[2]Emit` | `[2]Emit{...}` |  |
| `EM_BITS_W8` | `[1]Emit` | `[1]Emit{...}` |  |
| `EM_BITS_W16` | `[1]Emit` | `[1]Emit{...}` |  |
| `EM_BITS_W32` | `[1]Emit` | `[1]Emit{...}` |  |
| `EM_BITS_W64` | `[1]Emit` | `[1]Emit{...}` |  |
| `EM_MASK_W8` | `[1]Emit` | `[1]Emit{...}` |  |
| `EM_MASK_W16` | `[1]Emit` | `[1]Emit{...}` |  |
| `EM_MASK_W32` | `[1]Emit` | `[1]Emit{...}` |  |
| `EM_MASK_W64` | `[1]Emit` | `[1]Emit{...}` |  |
| `NM_EQ` | `[1]Node` | `[1]Node{...}` |  |
| `NM_NE` | `[1]Node` | `[1]Node{...}` |  |
| `NM_LT_S` | `[1]Node` | `[1]Node{...}` |  |
| `NM_LE_S` | `[1]Node` | `[1]Node{...}` |  |
| `NM_LT_U` | `[1]Node` | `[1]Node{...}` |  |
| `NM_LE_U` | `[1]Node` | `[1]Node{...}` |  |
| `NM_GT_S` | `[1]Node` | `[1]Node{...}` |  |
| `NM_GE_S` | `[1]Node` | `[1]Node{...}` |  |
| `NM_GT_U` | `[1]Node` | `[1]Node{...}` |  |
| `NM_GE_U` | `[1]Node` | `[1]Node{...}` |  |
| `NM_FEQ_O` | `[1]Node` | `[1]Node{...}` |  |
| `NM_FLT_O` | `[1]Node` | `[1]Node{...}` |  |
| `NM_FLE_O` | `[1]Node` | `[1]Node{...}` |  |
| `NM_FNE_U` | `[1]Node` | `[1]Node{...}` |  |
| `NM_AND` | `[1]Node` | `[1]Node{...}` |  |
| `NM_OR` | `[1]Node` | `[1]Node{...}` |  |
| `NM_XOR` | `[1]Node` | `[1]Node{...}` |  |
| `NM_NOT` | `[1]Node` | `[1]Node{...}` |  |
| `NM_SELECT` | `[1]Node` | `[1]Node{...}` |  |
| `NM_EXT_S` | `[1]Node` | `[1]Node{...}` |  |
| `NM_EXT_U` | `[1]Node` | `[1]Node{...}` |  |
| `NM_BITCAST` | `[1]Node` | `[1]Node{...}` |  |
| `TM_O00_LW8_X00_MASK` | `[2]Test` | `[2]Test{...}` |  |
| `TM_O00_MASK_X00_LW8` | `[2]Test` | `[2]Test{...}` |  |
| `TM_O00_LW16_X00_MASK` | `[2]Test` | `[2]Test{...}` |  |
| `TM_O00_MASK_X00_LW16` | `[2]Test` | `[2]Test{...}` |  |
| `TM_O00_LW32_X00_MASK` | `[2]Test` | `[2]Test{...}` |  |
| `TM_O00_MASK_X00_LW32` | `[2]Test` | `[2]Test{...}` |  |
| `TM_O00_LW64_X00_MASK` | `[2]Test` | `[2]Test{...}` |  |
| `TM_O00_MASK_X00_LW64` | `[2]Test` | `[2]Test{...}` |  |
| `TM_O00_LFS_X00_MASK` | `[2]Test` | `[2]Test{...}` |  |
| `TM_O00_MASK_X00_LFS` | `[2]Test` | `[2]Test{...}` |  |
| `TM_O00_LFD_X00_MASK` | `[2]Test` | `[2]Test{...}` |  |
| `TM_O00_MASK_X00_LFD` | `[2]Test` | `[2]Test{...}` |  |
| `TM_X00_MASK` | `[1]Test` | `[1]Test{...}` |  |
| `TM_O00_MASK_X00_W8` | `[2]Test` | `[2]Test{...}` |  |
| `TM_O00_W8_X00_MASK` | `[2]Test` | `[2]Test{...}` |  |
| `TM_O00_MASK_X00_W16` | `[2]Test` | `[2]Test{...}` |  |
| `TM_O00_W16_X00_MASK` | `[2]Test` | `[2]Test{...}` |  |
| `TM_O00_MASK_X00_W32` | `[2]Test` | `[2]Test{...}` |  |
| `TM_O00_W32_X00_MASK` | `[2]Test` | `[2]Test{...}` |  |
| `TM_O00_MASK_X00_W64` | `[2]Test` | `[2]Test{...}` |  |
| `TM_O00_W64_X00_MASK` | `[2]Test` | `[2]Test{...}` |  |
| `EM_VEXTRACT` | `[3]Emit` | `[3]Emit{...}` | a lane read and written, a mask made whole, its integer and its upper half, two put together, and accesses under a mask |
| `EM_VINSERT` | `[7]Emit` | `[7]Emit{...}` |  |
| `EM_SPLAT` | `[4]Emit` | `[4]Emit{...}` |  |
| `EM_ZERO` | `[1]Emit` | `[1]Emit{...}` |  |
| `EM_CONSTANT` | `[2]Emit` | `[2]Emit{...}` |  |
| `EM_BITS_W8_W` | `[2]Emit` | `[2]Emit{...}` |  |
| `EM_HIGH_HALF` | `[1]Emit` | `[1]Emit{...}` |  |
| `EM_JOIN_8` | `[1]Emit` | `[1]Emit{...}` |  |
| `EM_JOIN_16` | `[1]Emit` | `[1]Emit{...}` |  |
| `EM_JOIN_32` | `[1]Emit` | `[1]Emit{...}` |  |
| `EM_JOIN_FEW` | `[3]Emit` | `[3]Emit{...}` |  |
| `EM_LOAD_W8` | `[3]Emit` | `[3]Emit{...}` |  |
| `EM_LOAD_W8_WHOLE` | `[1]Emit` | `[1]Emit{...}` |  |
| `EM_STORE_W8` | `[3]Emit` | `[3]Emit{...}` |  |
| `EM_STORE_W8_WHOLE` | `[1]Emit` | `[1]Emit{...}` |  |
| `EM_LOAD_W16` | `[3]Emit` | `[3]Emit{...}` |  |
| `EM_LOAD_W16_WHOLE` | `[1]Emit` | `[1]Emit{...}` |  |
| `EM_STORE_W16` | `[3]Emit` | `[3]Emit{...}` |  |
| `EM_STORE_W16_WHOLE` | `[1]Emit` | `[1]Emit{...}` |  |
| `EM_LOAD_W32` | `[3]Emit` | `[3]Emit{...}` |  |
| `EM_LOAD_W32_WHOLE` | `[1]Emit` | `[1]Emit{...}` |  |
| `EM_STORE_W32` | `[3]Emit` | `[3]Emit{...}` |  |
| `EM_STORE_W32_WHOLE` | `[1]Emit` | `[1]Emit{...}` |  |
| `EM_LOAD_W64` | `[3]Emit` | `[3]Emit{...}` |  |
| `EM_LOAD_W64_WHOLE` | `[1]Emit` | `[1]Emit{...}` |  |
| `EM_STORE_W64` | `[3]Emit` | `[3]Emit{...}` |  |
| `EM_STORE_W64_WHOLE` | `[1]Emit` | `[1]Emit{...}` |  |
| `EM_LOAD_FS` | `[3]Emit` | `[3]Emit{...}` |  |
| `EM_LOAD_FS_WHOLE` | `[1]Emit` | `[1]Emit{...}` |  |
| `EM_STORE_FS` | `[3]Emit` | `[3]Emit{...}` |  |
| `EM_STORE_FS_WHOLE` | `[1]Emit` | `[1]Emit{...}` |  |
| `EM_LOAD_FD` | `[3]Emit` | `[3]Emit{...}` |  |
| `EM_LOAD_FD_WHOLE` | `[1]Emit` | `[1]Emit{...}` |  |
| `EM_STORE_FD` | `[3]Emit` | `[3]Emit{...}` |  |
| `EM_STORE_FD_WHOLE` | `[1]Emit` | `[1]Emit{...}` |  |
| `NM_LOAD_MASKED` | `[1]Node` | `[1]Node{...}` |  |
| `NM_STORE_MASKED` | `[1]Node` | `[1]Node{...}` |  |
| `TM_O00_MASK` | `[1]Test` | `[1]Test{...}` |  |
| `TM_K_MASK` | `[1]Test` | `[1]Test{...}` |  |
| `TM_O01_MASK_X00_LW8` | `[2]Test` | `[2]Test{...}` |  |
| `TM_O01_MASK_O02_LW8` | `[2]Test` | `[2]Test{...}` |  |
| `TM_O01_MASK_X00_LW16` | `[2]Test` | `[2]Test{...}` |  |
| `TM_O01_MASK_O02_LW16` | `[2]Test` | `[2]Test{...}` |  |
| `TM_O01_MASK_X00_LW32` | `[2]Test` | `[2]Test{...}` |  |
| `TM_O01_MASK_O02_LW32` | `[2]Test` | `[2]Test{...}` |  |
| `TM_O01_MASK_X00_LW64` | `[2]Test` | `[2]Test{...}` |  |
| `TM_O01_MASK_O02_LW64` | `[2]Test` | `[2]Test{...}` |  |
| `TM_O01_MASK_X00_LFS` | `[2]Test` | `[2]Test{...}` |  |
| `TM_O01_MASK_O02_LFS` | `[2]Test` | `[2]Test{...}` |  |
| `TM_O01_MASK_X00_LFD` | `[2]Test` | `[2]Test{...}` |  |
| `TM_O01_MASK_O02_LFD` | `[2]Test` | `[2]Test{...}` |  |

## Functions

### high_half

```mach
pub fun high_half(s: *Shuffle) bool
```

a shuffle of a mask with itself that takes its high half in order, which kshiftrq brings down

### half_lanes

```mach
pub fun half_lanes(mt: *Match) opt[i64]
```

the shift that brings the high half of the mask the root reads down (`high_half`)

### joins_8

```mach
pub fun joins_8(s: *Shuffle) bool
```

a shuffle that puts two masks of 8 lanes together in order, which kunpckbw does

### joins_16

```mach
pub fun joins_16(s: *Shuffle) bool
```

a shuffle that puts two masks of 16 lanes together in order, which kunpckwd does

### joins_32

```mach
pub fun joins_32(s: *Shuffle) bool
```

a shuffle that puts two masks of 32 lanes together in order, which kunpckdq does

### joins_few

```mach
pub fun joins_few(s: *Shuffle) bool
```

a shuffle that puts two masks of fewer than 8 lanes together in order

### below_byte

```mach
pub fun below_byte(mt: *Match) opt[i64]
```

the shift that moves a mask of fewer than 8 lanes, the root's operand 0, to the top of its byte

### cut

```mach
pub fun cut(mt: *Match) opt[i64]
```

the shift kshiftlq and kshiftrq cut a 64-bit mask to the lanes of a masked access's mask by, its operand 1

### whole_load

```mach
pub fun whole_load(mt: *Match) bool
```

a masked load of a vector that fills its zmm register, whose mask has no bit past its lanes to cut

### whole_store

```mach
pub fun whole_store(mt: *Match) bool
```

a masked store of a vector that fills its zmm register

### mask_bits

```mach
pub fun mask_bits(mt: *Match) opt[i64]
```

the bits of a constant vector of conditions, lane k at bit k, none for a constant of other lanes

### mask_constant

```mach
pub fun mask_constant(mt: *Match) bool
```

a constant mask whose bits are known

### zero_mask

```mach
pub fun zero_mask(mt: *Match) bool
```

a constant mask zero in every lane

