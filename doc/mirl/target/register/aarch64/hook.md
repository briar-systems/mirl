[mirl](../../../README.md) / [target](../../README.md) / [register](../README.md) / [aarch64](README.md) / **hook**

# mirl.target.register.aarch64.hook

the guards and derived immediates the aarch64 table's rules need beyond a type test

a hook reads the values of instructions the verifier accepted, so a read the
module or its type table refuses means a corrupted module, and the hook then
says its guard does not hold. every fact about an operand is read through
the match, the register width through the rule's type tests, and the object
format through the target's record, so no hook names a system.

Source: [`src/target/register/aarch64/hook.mach`](../../../../../src/target/register/aarch64/hook.mach)

| Functions | |
| :--- | :--- |
| [`vector16`](#vector16) | the result is a vector of 16 bits |
| [`vector32`](#vector32) | the result is a vector of 32 bits |
| [`vector64`](#vector64) | the result is a vector a d view holds |
| [`vector128`](#vector128) | the result is a vector of 128 bits |
| [`bit_select64`](#bit_select64) | the root is a bit select of vectors of 64 bits |
| [`bit_select128`](#bit_select128) | the root is a bit select of vectors of 128 bits |
| [`element64`](#element64) | the result is a vector a d view holds, a product by the element the match's last node splats |
| [`element128`](#element128) | the result is a vector of 128 bits, a product by the element the match's last node splats |
| [`broadcast64`](#broadcast64) | the result is a vector a d view holds, broadcast from an address in a register |
| [`broadcast128`](#broadcast128) | the result is a vector of 128 bits, broadcast from an address in a register |
| [`operand_vector64`](#operand_vector64) | operand 0 is a vector a d view holds |
| [`operand_vector128`](#operand_vector128) | operand 0 is a vector of 128 bits |
| [`operand1_vector16`](#operand1_vector16) | operand 1 is a vector of 16 bits |
| [`operand1_vector32`](#operand1_vector32) | operand 1 is a vector of 32 bits |
| [`operand1_vector64`](#operand1_vector64) | operand 1 is a vector of 64 bits |
| [`operand1_vector128`](#operand1_vector128) | operand 1 is a vector of 128 bits |
| [`widened_vector64`](#widened_vector64) | a sum across the lanes of a vector extended to twice their width, the vector of 64 or 128 bits |
| [`widened_vector128`](#widened_vector128) | a sum across the lanes of a 128-bit vector extended to twice their width |
| [`widen_low`](#widen_low) | an extension of each lane of a vector of at most 64 bits to twice its width |
| [`widening_low`](#widening_low) | a product of two extensions to twice the width of 64-bit vectors |
| [`widening_high`](#widening_high) | a product of two extensions of the high halves of 128-bit vectors |
| [`accumulated_low`](#accumulated_low) | a sum of a value and a widening product of 64-bit vectors |
| [`accumulated_high`](#accumulated_high) | a sum of a value and a widening product of high halves |
| [`bounded`](#bounded) | the shift's count is below its operand's width, which the bounding marks |
| [`result_held`](#result_held) | the result is an integer an x register holds |
| [`operand_held`](#operand_held) | operand 0 is an integer an x register holds |
| [`zero_right`](#zero_right) | operand 1 of node 1 is the constant zero |
| [`zero_other_high`](#zero_other_high) | operand 3 of node 0 is the constant zero, as the high word of what a sum of two words adds |
| [`zero_21`](#zero_21) | operand 1 of node 2 is the constant zero, as a guard's test of a zero divisor |
| [`bit_tested`](#bit_tested) | a branch on one bit: node 1 compares the and of node 2 with zero, and the and's constant is one bit below its width |
| [`index_log2`](#index_log2) | the scale a multiplier makes of a register offset's index, its log2, -1 for one that is no power of two, which no scale takes |
| [`index_shift`](#index_shift) | the scale a shift left by a constant makes of a register offset's index |
| [`opposed_32`](#opposed_32) | the immediate of a right rotate standing for a left rotate of a word by the constant |
| [`opposed_64`](#opposed_64) | the immediate of a right rotate standing for a left rotate of a doubleword by the constant |
| [`one_chunk_32`](#one_chunk_32) | a constant whose low word has at most one nonzero sixteen-bit chunk, which movz builds |
| [`one_inverted_32`](#one_inverted_32) | a constant whose inverted low word has at most one nonzero sixteen-bit chunk, which movn builds |
| [`one_chunk_64`](#one_chunk_64) | a constant with at most one nonzero sixteen-bit chunk, which movz builds |
| [`one_inverted_64`](#one_inverted_64) | a constant whose inverse has at most one nonzero sixteen-bit chunk, which movn builds |
| [`bitmask_32`](#bitmask_32) | a constant a 32-bit orr from the zero register builds |
| [`bitmask_64`](#bitmask_64) | a constant a 64-bit orr from the zero register builds |
| [`operand_bitmask_32`](#operand_bitmask_32) | a 32-bit logic operation whose second operand is a bitmask immediate |
| [`operand_bitmask_64`](#operand_bitmask_64) | a 64-bit logic operation whose second operand is a bitmask immediate |
| [`moved_2_64`](#moved_2_64) | a constant built from zero with two chunks to set, by movz and one movk |
| [`moved_3_64`](#moved_3_64) | a constant built from zero with three chunks to set, by movz and two movk |
| [`moved_ones_1_64`](#moved_ones_1_64) | a constant built from all ones with one chunk to set, by movn alone |
| [`moved_ones_2_64`](#moved_ones_2_64) | a constant built from all ones with two chunks to set, by movn and one movk |
| [`moved_ones_3_64`](#moved_ones_3_64) | a constant built from all ones with three chunks to set, by movn and two movk |
| [`integral`](#integral) | a constant that is a number, not the address of a symbol |
| [`const_zero`](#const_zero) | a constant that is the number zero |
| [`chunk_32`](#chunk_32) | the one nonzero sixteen-bit chunk of a constant's low word |
| [`chunk_shift_32`](#chunk_shift_32) | the shift of the one nonzero sixteen-bit chunk of a constant's low word |
| [`inverted_32`](#inverted_32) | the one nonzero sixteen-bit chunk of a constant's inverted low word |
| [`inverted_shift_32`](#inverted_shift_32) | the shift of the one nonzero sixteen-bit chunk of a constant's inverted low word |
| [`chunk_64`](#chunk_64) | the one nonzero sixteen-bit chunk of a constant |
| [`chunk_shift_64`](#chunk_shift_64) | the shift of the one nonzero sixteen-bit chunk of a constant |
| [`inverted_64`](#inverted_64) | the one nonzero sixteen-bit chunk of a constant's inverse |
| [`inverted_shift_64`](#inverted_shift_64) | the shift of the one nonzero sixteen-bit chunk of a constant's inverse |
| [`moved_chunk0`](#moved_chunk0) | the lowest chunk of a constant that differs from its base, which movz sets |
| [`moved_chunk1`](#moved_chunk1) | the second chunk of a constant that differs from its base, which a movk sets |
| [`moved_chunk2`](#moved_chunk2) | the third chunk of a constant that differs from its base, which a movk sets |
| [`moved_inverted0`](#moved_inverted0) | the inverse of the lowest chunk of a constant that differs from its base of all ones, which movn sets |
| [`moved_shift0`](#moved_shift0) | the shift of the lowest chunk of a constant that differs from its base |
| [`moved_shift1`](#moved_shift1) | the shift of the second chunk of a constant that differs from its base |
| [`moved_shift2`](#moved_shift2) | the shift of the third chunk of a constant that differs from its base |
| [`same`](#same) | a constant as it is |
| [`chunk0`](#chunk0) | the lowest sixteen-bit chunk of a constant |
| [`chunk1`](#chunk1) | the second sixteen-bit chunk of a constant |
| [`chunk2`](#chunk2) | the third sixteen-bit chunk of a constant |
| [`chunk3`](#chunk3) | the highest sixteen-bit chunk of a constant |
| [`low16`](#low16) | the low 16 bits of a constant |
| [`low32`](#low32) | the low 32 bits of a constant |
| [`low_bit`](#low_bit) | the lowest bit of a constant |
| [`negate`](#negate) | the negation of a constant |
| [`masked_field`](#masked_field) | an and with a low mask of a shift right: a field of the shifted value, which a ubfm extracts |
| [`masked_imms`](#masked_imms) | the top bit of the field a mask keeps of a value shifted right |
| [`shifted_field`](#shifted_field) | a shift left and then right by no less: a field of the value, which a bitfield move extracts |
| [`shifted_immr`](#shifted_immr) | the lowest bit of the field a shift left and right keeps |
| [`shifted_imms`](#shifted_imms) | the top bit of the field a shift left and right keeps |
| [`short_shift`](#short_shift) | node 1 shifts by a count an extended operand's shift holds |
| [`paired_immediate`](#paired_immediate) | operand 1 is a constant two add immediates make |
| [`paired_negated_immediate`](#paired_negated_immediate) | operand 1 is a constant whose negation two add immediates make |
| [`low12`](#low12) | the low twelve bits of a constant |
| [`high12`](#high12) | the twelve bits above the low twelve of a constant |
| [`negated_low12`](#negated_low12) | the low twelve bits of the constant negated |
| [`negated_high12`](#negated_high12) | the twelve bits above the low twelve of the constant negated |
| [`imm12`](#imm12) | the twelve bits of an add, subtract or compare's immediate for a constant: the constant where it is below 4096, and the constant shifted right by twelve where only its bits from 12 up are set, which the immediate's shift by twelve puts back |
| [`imm12_shift`](#imm12_shift) | the shift of an add, subtract or compare's immediate for a constant (`imm12`): 0 where the constant is below 4096, 1, a shift by twelve, otherwise |
| [`imm12_negated`](#imm12_negated) | the immediate for the negated constant, as a subtract takes an add's (`imm12`) |
| [`imm12_negated_shift`](#imm12_negated_shift) | the shift for the negated constant (`imm12_shift`) |
| [`log2_of`](#log2_of) | the base 2 logarithm of a constant that is a power of two |
| [`lsl_immr_32`](#lsl_immr_32) | a shift left by c as ubfm: the rotation right and the top bit kept |
| [`lsl_imms_32`](#lsl_imms_32) | the top bit ubfm keeps for a 32-bit shift left by `c` |
| [`lsl_immr_64`](#lsl_immr_64) | the rotation right ubfm takes for a 64-bit shift left by `c` |
| [`lsl_imms_64`](#lsl_imms_64) | the top bit ubfm keeps for a 64-bit shift left by `c` |
| [`elf_relative`](#elf_relative) | an address the code reaches by its page and offset on elf |
| [`elf_table`](#elf_table) | an address loaded from the global offset table on elf |
| [`macho_relative`](#macho_relative) | an address the code reaches by its page and offset on mach-o |
| [`macho_table`](#macho_table) | an address loaded from the global offset table on mach-o |
| [`coff_relative`](#coff_relative) | an address the code reaches by its page and offset on coff |
| [`local_exec`](#local_exec) | a thread-local variable at a link-time offset from the thread pointer |
| [`initial_exec`](#initial_exec) | a thread-local variable at an offset the global offset table holds |
| [`descriptor`](#descriptor) | a thread-local variable reached through its tls descriptor |
| [`variable`](#variable) | a thread-local variable reached through the thunk of its variable descriptor |
| [`thread_indexed`](#thread_indexed) | a thread-local variable reached through the module's block in the thread's table, at the index the loader writes in the cell the model names |
| [`indirect`](#indirect) | a call whose callee is in a register: any callee no direct call takes, a symbol's address loaded from its cell among them where the call's convention needs that (`match.through_cell`) |
| [`direct`](#direct) | a call of a symbol, by its address, under any object format |
| [`elf_direct`](#elf_direct) | a call of a symbol, under each object format's branch relocation |
| [`macho_direct`](#macho_direct) | a call of a symbol under mach-o's branch relocation |
| [`coff_direct`](#coff_direct) | a call of a symbol under coff's branch relocation |
| [`indexed`](#indexed) | a switch whose cases index a table of its targets, on a target whose address model places the table |
| [`indexed_word`](#indexed_word) | a jump table whose count of entries movz and movk build in two chunks |
| [`holds1`](#holds1) | the condition node 1's comparison holds under |
| [`fails1`](#fails1) | the condition node 1's comparison fails under |
| [`fails0`](#fails0) | the condition node 0's comparison fails under, which csinc takes to give its flag |
| [`holds2`](#holds2) | the condition node 2's comparison holds under |
| [`fails2`](#fails2) | the condition node 2's comparison fails under |
| [`holds3`](#holds3) | the condition node 3's comparison holds under |
| [`fails3`](#fails3) | the condition node 3's comparison fails under |
| [`under1`](#under1) | the condition of the ccmp of a branch's or a select's conjunction, at nodes 1 to 3 |
| [`flags1`](#flags1) | the flags of the ccmp of a branch's or a select's conjunction |
| [`under0`](#under0) | the condition of the ccmp of a conjunction at the root, its comparisons at nodes 1 and 2 |
| [`flags0`](#flags0) | the flags of the ccmp of a conjunction at the root |
| [`extension1`](#extension1) | the extend option of the extension at node 1 |
| [`extension2`](#extension2) | the extend option of the extension at node 2 |
| [`negated_above_zero`](#negated_above_zero) | an immediate ccmn takes for a constant, the constant negated, and -1, which it does not hold, for zero: comparing with zero and adding zero leave the carry apart |
| [`field_inserted`](#field_inserted) | the or inserts a field bfm places (`inserted`) |
| [`inserted_immr`](#inserted_immr) | the rotation of the bfm that inserts the field |
| [`inserted_imms`](#inserted_imms) | the top bit of the source field of the bfm that inserts the field |
| [`unit_added1`](#unit_added1) | the add at node 1 adds one |
| [`unit_added2`](#unit_added2) | the add at node 2 adds one |
| [`tested_bitmask_32`](#tested_bitmask_32) | the comparison at node 1 is with zero and the and at node 2 masks by a 32-bit logical immediate |
| [`tested_bitmask_64`](#tested_bitmask_64) | the same for a 64-bit and |
| [`tested_bitmask_32_held`](#tested_bitmask_32_held) | `tested_bitmask_32` for a select of an integer a register holds |
| [`tested_bitmask_64_held`](#tested_bitmask_64_held) | `tested_bitmask_64` for a select of an integer a register holds |
| [`tested_held`](#tested_held) | the comparison at node 1 is with zero, for a select of an integer a register holds |
| [`turned_truth`](#turned_truth) | operand 1 of the root is the truth that holds, so the exclusive or with it turns a truth round |

---

## Functions

### vector16

```mach
pub fun vector16(mt: *Match) bool
```

the result is a vector of 16 bits

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether the root's result is a vector of exactly 16 bits |

### vector32

```mach
pub fun vector32(mt: *Match) bool
```

the result is a vector of 32 bits

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether the root's result is a vector of exactly 32 bits |

### vector64

```mach
pub fun vector64(mt: *Match) bool
```

the result is a vector a d view holds

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether the root's result is a vector of at most 64 bits |

### vector128

```mach
pub fun vector128(mt: *Match) bool
```

the result is a vector of 128 bits

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether the root's result is a vector of exactly 128 bits |

### bit_select64

```mach
pub fun bit_select64(mt: *Match) bool
```

the root is a bit select of vectors of 64 bits

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether it is |

### bit_select128

```mach
pub fun bit_select128(mt: *Match) bool
```

the root is a bit select of vectors of 128 bits

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether it is |

### element64

```mach
pub fun element64(mt: *Match) bool
```

the result is a vector a d view holds, a product by the element the match's last node splats

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether `vector64` holds and nothing reads the splat in a register |

### element128

```mach
pub fun element128(mt: *Match) bool
```

the result is a vector of 128 bits, a product by the element the match's last node splats

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether `vector128` holds and nothing reads the splat in a register |

### broadcast64

```mach
pub fun broadcast64(mt: *Match) bool
```

the result is a vector a d view holds, broadcast from an address in a register

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether `vector64` holds and the address node 1 loads from stands in a register |

### broadcast128

```mach
pub fun broadcast128(mt: *Match) bool
```

the result is a vector of 128 bits, broadcast from an address in a register

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether `vector128` holds and the address node 1 loads from stands in a register |

### operand_vector64

```mach
pub fun operand_vector64(mt: *Match) bool
```

operand 0 is a vector a d view holds

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether operand 0 of the root is a vector of at most 64 bits |

### operand_vector128

```mach
pub fun operand_vector128(mt: *Match) bool
```

operand 0 is a vector of 128 bits

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether operand 0 of the root is a vector of exactly 128 bits |

### operand1_vector16

```mach
pub fun operand1_vector16(mt: *Match) bool
```

operand 1 is a vector of 16 bits

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether operand 1 of the root is a vector of exactly 16 bits |

### operand1_vector32

```mach
pub fun operand1_vector32(mt: *Match) bool
```

operand 1 is a vector of 32 bits

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether operand 1 of the root is a vector of exactly 32 bits |

### operand1_vector64

```mach
pub fun operand1_vector64(mt: *Match) bool
```

operand 1 is a vector of 64 bits

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether operand 1 of the root is a vector of exactly 64 bits |

### operand1_vector128

```mach
pub fun operand1_vector128(mt: *Match) bool
```

operand 1 is a vector of 128 bits

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether operand 1 of the root is a vector of exactly 128 bits |

### widened_vector64

```mach
pub fun widened_vector64(mt: *Match) bool
```

a sum across the lanes of a vector extended to twice their width, the vector of 64 or 128 bits

### widened_vector128

```mach
pub fun widened_vector128(mt: *Match) bool
```

a sum across the lanes of a 128-bit vector extended to twice their width

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether node 1 doubles its lanes' width and its operand is a vector of 128 bits |

### widen_low

```mach
pub fun widen_low(mt: *Match) bool
```

an extension of each lane of a vector of at most 64 bits to twice its width

### widening_low

```mach
pub fun widening_low(mt: *Match) bool
```

a product of two extensions to twice the width of 64-bit vectors

### widening_high

```mach
pub fun widening_high(mt: *Match) bool
```

a product of two extensions of the high halves of 128-bit vectors

### accumulated_low

```mach
pub fun accumulated_low(mt: *Match) bool
```

a sum of a value and a widening product of 64-bit vectors

### accumulated_high

```mach
pub fun accumulated_high(mt: *Match) bool
```

a sum of a value and a widening product of high halves

### bounded

```mach
pub fun bounded(mt: *Match) bool
```

the shift's count is below its operand's width, which the bounding marks

### result_held

```mach
pub fun result_held(mt: *Match) bool
```

the result is an integer an x register holds

### operand_held

```mach
pub fun operand_held(mt: *Match) bool
```

operand 0 is an integer an x register holds

### zero_right

```mach
pub fun zero_right(mt: *Match) bool
```

operand 1 of node 1 is the constant zero

### zero_other_high

```mach
pub fun zero_other_high(mt: *Match) bool
```

operand 3 of node 0 is the constant zero, as the high word of what a sum of two words adds

### zero_21

```mach
pub fun zero_21(mt: *Match) bool
```

operand 1 of node 2 is the constant zero, as a guard's test of a zero divisor

### bit_tested

```mach
pub fun bit_tested(mt: *Match) bool
```

a branch on one bit: node 1 compares the and of node 2 with zero, and the and's constant is one bit below its width

### index_log2

```mach
pub fun index_log2(c: i64) i64
```

the scale a multiplier makes of a register offset's index, its log2, -1 for
one that is no power of two, which no scale takes

### index_shift

```mach
pub fun index_shift(c: i64) i64
```

the scale a shift left by a constant makes of a register offset's index

### opposed_32

```mach
pub fun opposed_32(c: i64) i64
```

the immediate of a right rotate standing for a left rotate of a word by the constant

### opposed_64

```mach
pub fun opposed_64(c: i64) i64
```

the immediate of a right rotate standing for a left rotate of a doubleword by the constant

### one_chunk_32

```mach
pub fun one_chunk_32(mt: *Match) bool
```

a constant whose low word has at most one nonzero sixteen-bit chunk, which movz builds

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether no more than one chunk of the constant's low 32 bits is nonzero |

### one_inverted_32

```mach
pub fun one_inverted_32(mt: *Match) bool
```

a constant whose inverted low word has at most one nonzero sixteen-bit chunk, which movn builds

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether no more than one chunk of the inverse's low 32 bits is nonzero |

### one_chunk_64

```mach
pub fun one_chunk_64(mt: *Match) bool
```

a constant with at most one nonzero sixteen-bit chunk, which movz builds

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether no more than one chunk of the constant's 64 bits is nonzero |

### one_inverted_64

```mach
pub fun one_inverted_64(mt: *Match) bool
```

a constant whose inverse has at most one nonzero sixteen-bit chunk, which movn builds

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether no more than one chunk of the inverse's 64 bits is nonzero |

### bitmask_32

```mach
pub fun bitmask_32(mt: *Match) bool
```

a constant a 32-bit orr from the zero register builds

### bitmask_64

```mach
pub fun bitmask_64(mt: *Match) bool
```

a constant a 64-bit orr from the zero register builds

### operand_bitmask_32

```mach
pub fun operand_bitmask_32(mt: *Match) bool
```

a 32-bit logic operation whose second operand is a bitmask immediate

### operand_bitmask_64

```mach
pub fun operand_bitmask_64(mt: *Match) bool
```

a 64-bit logic operation whose second operand is a bitmask immediate

### moved_2_64

```mach
pub fun moved_2_64(mt: *Match) bool
```

a constant built from zero with two chunks to set, by movz and one movk

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether it is |

### moved_3_64

```mach
pub fun moved_3_64(mt: *Match) bool
```

a constant built from zero with three chunks to set, by movz and two movk

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether it is |

### moved_ones_1_64

```mach
pub fun moved_ones_1_64(mt: *Match) bool
```

a constant built from all ones with one chunk to set, by movn alone

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether it is |

### moved_ones_2_64

```mach
pub fun moved_ones_2_64(mt: *Match) bool
```

a constant built from all ones with two chunks to set, by movn and one movk

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether it is |

### moved_ones_3_64

```mach
pub fun moved_ones_3_64(mt: *Match) bool
```

a constant built from all ones with three chunks to set, by movn and two movk

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether it is |

### integral

```mach
pub fun integral(mt: *Match) bool
```

a constant that is a number, not the address of a symbol

### const_zero

```mach
pub fun const_zero(mt: *Match) bool
```

a constant that is the number zero

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether the constant the rule builds is a number and zero |

### chunk_32

```mach
pub fun chunk_32(c: i64) i64
```

the one nonzero sixteen-bit chunk of a constant's low word

| Parameter | |
| :--- | :--- |
| `c` | the constant's bits |
| **returns** | the chunk, or the lowest chunk when none or several are nonzero |

### chunk_shift_32

```mach
pub fun chunk_shift_32(c: i64) i64
```

the shift of the one nonzero sixteen-bit chunk of a constant's low word

| Parameter | |
| :--- | :--- |
| `c` | the constant's bits |
| **returns** | 0 or 16, and 0 when none or several chunks are nonzero |

### inverted_32

```mach
pub fun inverted_32(c: i64) i64
```

the one nonzero sixteen-bit chunk of a constant's inverted low word

| Parameter | |
| :--- | :--- |
| `c` | the constant's bits |
| **returns** | the chunk, or the lowest chunk when none or several are nonzero |

### inverted_shift_32

```mach
pub fun inverted_shift_32(c: i64) i64
```

the shift of the one nonzero sixteen-bit chunk of a constant's inverted low word

| Parameter | |
| :--- | :--- |
| `c` | the constant's bits |
| **returns** | 0 or 16, and 0 when none or several chunks are nonzero |

### chunk_64

```mach
pub fun chunk_64(c: i64) i64
```

the one nonzero sixteen-bit chunk of a constant

| Parameter | |
| :--- | :--- |
| `c` | the constant's bits |
| **returns** | the chunk, or the lowest chunk when none or several are nonzero |

### chunk_shift_64

```mach
pub fun chunk_shift_64(c: i64) i64
```

the shift of the one nonzero sixteen-bit chunk of a constant

| Parameter | |
| :--- | :--- |
| `c` | the constant's bits |
| **returns** | 0, 16, 32 or 48, and 0 when none or several chunks are nonzero |

### inverted_64

```mach
pub fun inverted_64(c: i64) i64
```

the one nonzero sixteen-bit chunk of a constant's inverse

| Parameter | |
| :--- | :--- |
| `c` | the constant's bits |
| **returns** | the chunk, or the lowest chunk when none or several are nonzero |

### inverted_shift_64

```mach
pub fun inverted_shift_64(c: i64) i64
```

the shift of the one nonzero sixteen-bit chunk of a constant's inverse

| Parameter | |
| :--- | :--- |
| `c` | the constant's bits |
| **returns** | 0, 16, 32 or 48, and 0 when none or several chunks are nonzero |

### moved_chunk0

```mach
pub fun moved_chunk0(c: i64) i64
```

the lowest chunk of a constant that differs from its base, which movz sets

| Parameter | |
| :--- | :--- |
| `c` | the constant's bits |
| **returns** | the chunk |

### moved_chunk1

```mach
pub fun moved_chunk1(c: i64) i64
```

the second chunk of a constant that differs from its base, which a movk sets

| Parameter | |
| :--- | :--- |
| `c` | the constant's bits |
| **returns** | the chunk |

### moved_chunk2

```mach
pub fun moved_chunk2(c: i64) i64
```

the third chunk of a constant that differs from its base, which a movk sets

| Parameter | |
| :--- | :--- |
| `c` | the constant's bits |
| **returns** | the chunk |

### moved_inverted0

```mach
pub fun moved_inverted0(c: i64) i64
```

the inverse of the lowest chunk of a constant that differs from its base of all ones, which movn sets

| Parameter | |
| :--- | :--- |
| `c` | the constant's bits |
| **returns** | the inverted chunk |

### moved_shift0

```mach
pub fun moved_shift0(c: i64) i64
```

the shift of the lowest chunk of a constant that differs from its base

| Parameter | |
| :--- | :--- |
| `c` | the constant's bits |
| **returns** | 0, 16, 32 or 48 |

### moved_shift1

```mach
pub fun moved_shift1(c: i64) i64
```

the shift of the second chunk of a constant that differs from its base

| Parameter | |
| :--- | :--- |
| `c` | the constant's bits |
| **returns** | 0, 16, 32 or 48 |

### moved_shift2

```mach
pub fun moved_shift2(c: i64) i64
```

the shift of the third chunk of a constant that differs from its base

| Parameter | |
| :--- | :--- |
| `c` | the constant's bits |
| **returns** | 0, 16, 32 or 48 |

### same

```mach
pub fun same(c: i64) i64
```

a constant as it is

| Parameter | |
| :--- | :--- |
| `c` | the constant's bits |
| **returns** | `c` unchanged |

### chunk0

```mach
pub fun chunk0(c: i64) i64
```

the lowest sixteen-bit chunk of a constant

| Parameter | |
| :--- | :--- |
| `c` | the constant's bits |
| **returns** | bits 0 to 15 of `c` |

### chunk1

```mach
pub fun chunk1(c: i64) i64
```

the second sixteen-bit chunk of a constant

| Parameter | |
| :--- | :--- |
| `c` | the constant's bits |
| **returns** | bits 16 to 31 of `c` |

### chunk2

```mach
pub fun chunk2(c: i64) i64
```

the third sixteen-bit chunk of a constant

| Parameter | |
| :--- | :--- |
| `c` | the constant's bits |
| **returns** | bits 32 to 47 of `c` |

### chunk3

```mach
pub fun chunk3(c: i64) i64
```

the highest sixteen-bit chunk of a constant

| Parameter | |
| :--- | :--- |
| `c` | the constant's bits |
| **returns** | bits 48 to 63 of `c` |

### low16

```mach
pub fun low16(c: i64) i64
```

the low 16 bits of a constant

| Parameter | |
| :--- | :--- |
| `c` | the constant's bits |
| **returns** | `c` masked to its low 16 bits |

### low32

```mach
pub fun low32(c: i64) i64
```

the low 32 bits of a constant

| Parameter | |
| :--- | :--- |
| `c` | the constant's bits |
| **returns** | `c` masked to its low 32 bits |

### low_bit

```mach
pub fun low_bit(c: i64) i64
```

the lowest bit of a constant

| Parameter | |
| :--- | :--- |
| `c` | the constant's bits |
| **returns** | 0 or 1 |

### negate

```mach
pub fun negate(c: i64) i64
```

the negation of a constant

| Parameter | |
| :--- | :--- |
| `c` | the constant's bits |
| **returns** | `0 - c` |

### masked_field

```mach
pub fun masked_field(mt: *Match) bool
```

an and with a low mask of a shift right: a field of the shifted value, which a ubfm extracts

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether the guard holds |

### masked_imms

```mach
pub fun masked_imms(mt: *Match) opt[i64]
```

the top bit of the field a mask keeps of a value shifted right

| Parameter | |
| :--- | :--- |
| `mt` | the match the hook reads |
| **returns** | the immediate, none where an operand is no constant |

### shifted_field

```mach
pub fun shifted_field(mt: *Match) bool
```

a shift left and then right by no less: a field of the value, which a bitfield move extracts

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether the guard holds |

### shifted_immr

```mach
pub fun shifted_immr(mt: *Match) opt[i64]
```

the lowest bit of the field a shift left and right keeps

| Parameter | |
| :--- | :--- |
| `mt` | the match the hook reads |
| **returns** | the immediate, none where an operand is no constant |

### shifted_imms

```mach
pub fun shifted_imms(mt: *Match) opt[i64]
```

the top bit of the field a shift left and right keeps

| Parameter | |
| :--- | :--- |
| `mt` | the match the hook reads |
| **returns** | the immediate, none where an operand is no constant |

### short_shift

```mach
pub fun short_shift(mt: *Match) bool
```

node 1 shifts by a count an extended operand's shift holds

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether the guard holds |

### paired_immediate

```mach
pub fun paired_immediate(mt: *Match) bool
```

operand 1 is a constant two add immediates make

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether the guard holds |

### paired_negated_immediate

```mach
pub fun paired_negated_immediate(mt: *Match) bool
```

operand 1 is a constant whose negation two add immediates make

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether the guard holds |

### low12

```mach
pub fun low12(c: i64) i64
```

the low twelve bits of a constant

| Parameter | |
| :--- | :--- |
| `c` | the constant's bits |
| **returns** | the immediate |

### high12

```mach
pub fun high12(c: i64) i64
```

the twelve bits above the low twelve of a constant

| Parameter | |
| :--- | :--- |
| `c` | the constant's bits |
| **returns** | the immediate |

### negated_low12

```mach
pub fun negated_low12(c: i64) i64
```

the low twelve bits of the constant negated

| Parameter | |
| :--- | :--- |
| `c` | the constant's bits |
| **returns** | the immediate |

### negated_high12

```mach
pub fun negated_high12(c: i64) i64
```

the twelve bits above the low twelve of the constant negated

| Parameter | |
| :--- | :--- |
| `c` | the constant's bits |
| **returns** | the immediate |

### imm12

```mach
pub fun imm12(c: i64) i64
```

the twelve bits of an add, subtract or compare's immediate for a constant: the constant where it is below 4096,
and the constant shifted right by twelve where only its bits from 12 up are set, which the immediate's shift by
twelve puts back. -1, which no immediate holds, for any other

| Parameter | |
| :--- | :--- |
| `c` | the constant's bits |
| **returns** | the immediate |

### imm12_shift

```mach
pub fun imm12_shift(c: i64) i64
```

the shift of an add, subtract or compare's immediate for a constant (`imm12`): 0 where the constant is below 4096,
1, a shift by twelve, otherwise

| Parameter | |
| :--- | :--- |
| `c` | the constant's bits |
| **returns** | the shift |

### imm12_negated

```mach
pub fun imm12_negated(c: i64) i64
```

the immediate for the negated constant, as a subtract takes an add's (`imm12`)

### imm12_negated_shift

```mach
pub fun imm12_negated_shift(c: i64) i64
```

the shift for the negated constant (`imm12_shift`)

### log2_of

```mach
pub fun log2_of(c: i64) i64
```

the base 2 logarithm of a constant that is a power of two

| Parameter | |
| :--- | :--- |
| `c` | the constant's bits |
| **returns** | the count of trailing zero bits, 64 for zero |

### lsl_immr_32

```mach
pub fun lsl_immr_32(c: i64) i64
```

a shift left by c as ubfm: the rotation right and the top bit kept

### lsl_imms_32

```mach
pub fun lsl_imms_32(c: i64) i64
```

the top bit ubfm keeps for a 32-bit shift left by `c`

| Parameter | |
| :--- | :--- |
| `c` | the constant's bits |
| **returns** | `31 - c` |

### lsl_immr_64

```mach
pub fun lsl_immr_64(c: i64) i64
```

the rotation right ubfm takes for a 64-bit shift left by `c`

| Parameter | |
| :--- | :--- |
| `c` | the constant's bits |
| **returns** | `(64 - c) & 63` |

### lsl_imms_64

```mach
pub fun lsl_imms_64(c: i64) i64
```

the top bit ubfm keeps for a 64-bit shift left by `c`

| Parameter | |
| :--- | :--- |
| `c` | the constant's bits |
| **returns** | `63 - c` |

### elf_relative

```mach
pub fun elf_relative(mt: *Match) bool
```

an address the code reaches by its page and offset on elf

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether the format is elf and the model reaches the address relative or absolute |

### elf_table

```mach
pub fun elf_table(mt: *Match) bool
```

an address loaded from the global offset table on elf

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether the format is elf and the model reaches the address through the table |

### macho_relative

```mach
pub fun macho_relative(mt: *Match) bool
```

an address the code reaches by its page and offset on mach-o

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether the format is mach-o and the model reaches the address relative or absolute |

### macho_table

```mach
pub fun macho_table(mt: *Match) bool
```

an address loaded from the global offset table on mach-o

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether the format is mach-o and the model reaches the address through the table |

### coff_relative

```mach
pub fun coff_relative(mt: *Match) bool
```

an address the code reaches by its page and offset on coff

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether the format is coff and the model reaches the address relative or absolute |

### local_exec

```mach
pub fun local_exec(mt: *Match) bool
```

a thread-local variable at a link-time offset from the thread pointer

### initial_exec

```mach
pub fun initial_exec(mt: *Match) bool
```

a thread-local variable at an offset the global offset table holds

### descriptor

```mach
pub fun descriptor(mt: *Match) bool
```

a thread-local variable reached through its tls descriptor

### variable

```mach
pub fun variable(mt: *Match) bool
```

a thread-local variable reached through the thunk of its variable descriptor

### thread_indexed

```mach
pub fun thread_indexed(mt: *Match) bool
```

a thread-local variable reached through the module's block in the thread's
table, at the index the loader writes in the cell the model names

### indirect

```mach
pub fun indirect(mt: *Match) bool
```

a call whose callee is in a register: any callee no direct call takes, a symbol's address loaded from its cell among
them where the call's convention needs that (`match.through_cell`)

### direct

```mach
pub fun direct(mt: *Match) bool
```

a call of a symbol, by its address, under any object format

### elf_direct

```mach
pub fun elf_direct(mt: *Match) bool
```

a call of a symbol, under each object format's branch relocation

### macho_direct

```mach
pub fun macho_direct(mt: *Match) bool
```

a call of a symbol under mach-o's branch relocation

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether the target's object format is mach-o |

### coff_direct

```mach
pub fun coff_direct(mt: *Match) bool
```

a call of a symbol under coff's branch relocation

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether the target's object format is coff |

### indexed

```mach
pub fun indexed(mt: *Match) bool
```

a switch whose cases index a table of its targets, on a target whose
address model places the table. adrp and add reach the function's own
table under every relocation model, so no model chooses the sequence

### indexed_word

```mach
pub fun indexed_word(mt: *Match) bool
```

a jump table whose count of entries movz and movk build in two chunks

### holds1

```mach
pub fun holds1(mt: *Match) opt[i64]
```

the condition node 1's comparison holds under

### fails1

```mach
pub fun fails1(mt: *Match) opt[i64]
```

the condition node 1's comparison fails under

### fails0

```mach
pub fun fails0(mt: *Match) opt[i64]
```

the condition node 0's comparison fails under, which csinc takes to give its flag

### holds2

```mach
pub fun holds2(mt: *Match) opt[i64]
```

the condition node 2's comparison holds under

### fails2

```mach
pub fun fails2(mt: *Match) opt[i64]
```

the condition node 2's comparison fails under

### holds3

```mach
pub fun holds3(mt: *Match) opt[i64]
```

the condition node 3's comparison holds under

### fails3

```mach
pub fun fails3(mt: *Match) opt[i64]
```

the condition node 3's comparison fails under

### under1

```mach
pub fun under1(mt: *Match) opt[i64]
```

the condition of the ccmp of a branch's or a select's conjunction, at nodes 1 to 3

### flags1

```mach
pub fun flags1(mt: *Match) opt[i64]
```

the flags of the ccmp of a branch's or a select's conjunction

### under0

```mach
pub fun under0(mt: *Match) opt[i64]
```

the condition of the ccmp of a conjunction at the root, its comparisons at nodes 1 and 2

### flags0

```mach
pub fun flags0(mt: *Match) opt[i64]
```

the flags of the ccmp of a conjunction at the root

### extension1

```mach
pub fun extension1(mt: *Match) opt[i64]
```

the extend option of the extension at node 1

### extension2

```mach
pub fun extension2(mt: *Match) opt[i64]
```

the extend option of the extension at node 2

### negated_above_zero

```mach
pub fun negated_above_zero(c: i64) i64
```

an immediate ccmn takes for a constant, the constant negated, and -1, which it does not hold, for zero: comparing
with zero and adding zero leave the carry apart

### field_inserted

```mach
pub fun field_inserted(mt: *Match) bool
```

the or inserts a field bfm places (`inserted`)

### inserted_immr

```mach
pub fun inserted_immr(mt: *Match) opt[i64]
```

the rotation of the bfm that inserts the field

### inserted_imms

```mach
pub fun inserted_imms(mt: *Match) opt[i64]
```

the top bit of the source field of the bfm that inserts the field

### unit_added1

```mach
pub fun unit_added1(mt: *Match) bool
```

the add at node 1 adds one

### unit_added2

```mach
pub fun unit_added2(mt: *Match) bool
```

the add at node 2 adds one

### tested_bitmask_32

```mach
pub fun tested_bitmask_32(mt: *Match) bool
```

the comparison at node 1 is with zero and the and at node 2 masks by a 32-bit logical immediate

### tested_bitmask_64

```mach
pub fun tested_bitmask_64(mt: *Match) bool
```

the same for a 64-bit and

### tested_bitmask_32_held

```mach
pub fun tested_bitmask_32_held(mt: *Match) bool
```

`tested_bitmask_32` for a select of an integer a register holds

### tested_bitmask_64_held

```mach
pub fun tested_bitmask_64_held(mt: *Match) bool
```

`tested_bitmask_64` for a select of an integer a register holds

### tested_held

```mach
pub fun tested_held(mt: *Match) bool
```

the comparison at node 1 is with zero, for a select of an integer a register holds

### turned_truth

```mach
pub fun turned_truth(mt: *Match) bool
```

operand 1 of the root is the truth that holds, so the exclusive or with it turns a truth round

