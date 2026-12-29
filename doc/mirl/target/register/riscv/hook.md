[mirl](../../../README.md) / [target](../../README.md) / [register](../README.md) / [riscv](README.md) / **hook**

# mirl.target.register.riscv.hook

the guards and derived immediates the RISC-V table's rules need beyond a type test

a hook reads the values of instructions the verifier accepted, so a read the
module or its type table refuses means a corrupted module, and the hook then
says its guard does not hold. the engine names the instruction unmatched.
the register width is read from the target's declarations and never from its
name, and every fact about an operand is read through the match. a rule's
register width is its type tests', so a hook states only what a test cannot.

Source: [`src/target/register/riscv/hook.mach`](../../../../../src/target/register/riscv/hook.mach)

| Functions | |
| :--- | :--- |
| [`high`](#high) | the shift of a high multiply takes the product down by the register width |
| [`bounded`](#bounded) | the shift's count is below its operand's width, which the bounding marks |
| [`narrow0`](#narrow0) | the register holds an integer operand 0 of 1 to 64 bits at most as wide as itself |
| [`narrow1`](#narrow1) | operand 0 of node 1 is an integer of 1 bit up to the register's width |
| [`cleared`](#cleared) | the result and operand 0 of node 1 are integers the register holds, so the bits an extension keeps of a truncation are read from what is truncated |
| [`narrow1_zero`](#narrow1_zero) | operand 0 of node 1 is an integer the register holds and operand 1 of node 1 the constant zero, which a branch reads as the zero register |
| [`narrow_word0`](#narrow_word0) | operand 0 is an integer of 2 bits or more that the register holds, which excludes a condition |
| [`narrow_word1`](#narrow_word1) | operand 0 of node 1 is an integer of 2 bits or more that the register holds |
| [`word0`](#word0) | operand 0 is an integer of 2 to 32 bits |
| [`result_narrow`](#result_narrow) | the result is an integer the register holds |
| [`field`](#field) | the result is a field of the word the reserved pair holds: an integer of a width the target states, narrower than that word |
| [`ext_s_copy`](#ext_s_copy) | a sign extension of a value that is not a condition |
| [`offset`](#offset) | the offset of an address is a register or a 32 bit integer sign extended in one |
| [`mul_pow2`](#mul_pow2) | a multiply by a constant operand 1 that is a positive power of two whose exponent is below the width of operand 0 |
| [`mul_pow2_plus`](#mul_pow2_plus) | a constant of a power of two and one, above three |
| [`mul_pow2_minus`](#mul_pow2_minus) | a constant of a power of two less one, and not one a power of two and one |
| [`shadd1`](#shadd1) | an add of a value shifted left by 1, 2 or 3, or a multiply by 3, 5 or 9, which one shift-add of zba computes |
| [`shadd2`](#shadd2) | an add of a value shifted left by 2 |
| [`shadd3`](#shadd3) | an add of a value shifted left by 3 |
| [`mul_3`](#mul_3) | a multiply by 3 |
| [`mul_5`](#mul_5) | a multiply by 5 |
| [`mul_9`](#mul_9) | a multiply by 9 |
| [`single_bit`](#single_bit) | a constant operand 1 with one bit set, past a twelve bit immediate, whose bit lies within the register |
| [`single_clear`](#single_clear) | a constant operand 1 with one bit clear, past a twelve bit immediate, whose clear bit lies within the register |
| [`bit_test`](#bit_test) | a constant operand 1 of 1 |
| [`shifted_32`](#shifted_32) | the cut word is a doubleword shifted right by exactly 32 |
| [`shifted_past_32`](#shifted_past_32) | the cut word is a doubleword shifted right by more than 32 and less than 64 |
| [`opposed_64`](#opposed_64) | the immediate of a right rotate standing for a left rotate of a doubleword by the constant |
| [`opposed_32`](#opposed_32) | the immediate of a right rotate standing for a left rotate of a word by the constant |
| [`offset_word_64`](#offset_word_64) | the offset past the symbol fits a word, on a 64 bit register |
| [`offset_word_32`](#offset_word_32) | the offset past the symbol fits a word, on a 32 bit register |
| [`offset_wide_64`](#offset_wide_64) | the offset is built a word at a time, on a 64 bit register |
| [`const_not_bit`](#const_not_bit) | the constant is an integer wider than a condition |
| [`const_lui`](#const_lui) | a nonzero constant a single upper immediate builds |
| [`const_i32_64`](#const_i32_64) | an integer constant wider than a condition whose bits fit a signed word, on a 64 bit register |
| [`const_i32_32`](#const_i32_32) | an integer constant wider than a condition whose bits fit a signed word, on a 32 bit register |
| [`const_wide_64`](#const_wide_64) | a constant of any bits that is not a condition, on a 64 bit register |
| [`const_shift12`](#const_shift12) | a twelve bit number shifted left |
| [`const_shift12_low`](#const_shift12_low) | a twelve bit number shifted left, the low twelve bits added after |
| [`const_shift32`](#const_shift32) | a word shifted left |
| [`const_shift32_low`](#const_shift32_low) | a word shifted left, the low twelve bits added after |
| [`shift_count`](#shift_count) | how far a constant's upper part is shifted: the trailing zeros of the constant less its low twelve bits |
| [`shift_base`](#shift_base) | the number a constant's upper part is shifted from |
| [`shift_hi20`](#shift_hi20) | the upper immediate of the number a constant is shifted from |
| [`shift_lo12`](#shift_lo12) | the low immediate of the number a constant is shifted from |
| [`const_zero`](#const_zero) | a constant whose bits are all zero |
| [`const_float_lui`](#const_float_lui) | a nonzero constant whose bits fit an unsigned word with the low twelve clear, which a single upper immediate builds |
| [`const_float_u32_64`](#const_float_u32_64) | a constant whose bits fit an unsigned word, on a 64 bit register |
| [`const_float_u32_32`](#const_float_u32_32) | a constant whose bits fit an unsigned word, on a 32 bit register |
| [`negate`](#negate) | the constant negated |
| [`low_bit`](#low_bit) | the lowest bit of the constant |
| [`log2_of`](#log2_of) | the count of trailing zero bits of the constant, its log2 for a power of two |
| [`log2_below`](#log2_below) | the count of trailing zero bits of the constant less one |
| [`log2_above`](#log2_above) | the count of trailing zero bits of the constant plus one |
| [`log2_of_not`](#log2_of_not) | the count of trailing zero bits of the constant's complement |
| [`same`](#same) | the constant as it is |
| [`lo12`](#lo12) | the low twelve bits of a number as a signed immediate |
| [`hi20`](#hi20) | the upper twenty bits that, with the signed low twelve, rebuild the low thirty two bits of a number |
| [`lo_lo12`](#lo_lo12) | the low twelve bits of a number's sign extended low word, as a signed immediate |
| [`lo_hi20`](#lo_hi20) | the upper immediate of a number's sign extended low word |
| [`hi_lo12`](#hi_lo12) | the low twelve bits of the word above a number's low word, as a signed immediate |
| [`hi_hi20`](#hi_hi20) | the upper immediate of the word above a number's low word |
| [`absolute`](#absolute) | the address is reached absolutely |
| [`relative`](#relative) | the address is reached by its distance from the code |
| [`table_64`](#table_64) | the address is loaded from the global offset table, on a 64 or 32 bit register |
| [`table_32`](#table_32) | the address is loaded from the global offset table, on a 32 bit register |
| [`table_absolute_64`](#table_absolute_64) | a jump table of 64 or 32 bit entries reached absolutely |
| [`table_absolute_32`](#table_absolute_32) | a jump table of 32 bit entries reached absolutely |
| [`table_relative_64`](#table_relative_64) | a jump table of 64 or 32 bit entries reached by its distance from the code |
| [`table_relative_32`](#table_relative_32) | a jump table of 32 bit entries reached by its distance from the code |
| [`local_exec`](#local_exec) | a thread-local variable at a link-time offset from the thread pointer |
| [`initial_exec_64`](#initial_exec_64) | a thread-local variable at an offset the global offset table holds |
| [`initial_exec_32`](#initial_exec_32) | a thread-local variable at an offset the global offset table holds, on a 32 bit register |
| [`general_dynamic`](#general_dynamic) | a thread-local variable reached through the runtime's lookup |
| [`direct`](#direct) | a call of a symbol, by its address |
| [`indirect`](#indirect) | a call whose callee is in a register: any callee no direct call takes, a symbol's address loaded from its cell among them where the call's convention needs that (`match.through_cell`) |

---

## Functions

### high

```mach
pub fun high(mt: *Match) bool
```

the shift of a high multiply takes the product down by the register width

### bounded

```mach
pub fun bounded(mt: *Match) bool
```

the shift's count is below its operand's width, which the bounding marks

### narrow0

```mach
pub fun narrow0(mt: *Match) bool
```

the register holds an integer operand 0 of 1 to 64 bits at most as wide as itself

### narrow1

```mach
pub fun narrow1(mt: *Match) bool
```

operand 0 of node 1 is an integer of 1 bit up to the register's width

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether the guard holds |

### cleared

```mach
pub fun cleared(mt: *Match) bool
```

the result and operand 0 of node 1 are integers the register holds, so the bits an extension keeps of a truncation
are read from what is truncated

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether the guard holds |

### narrow1_zero

```mach
pub fun narrow1_zero(mt: *Match) bool
```

operand 0 of node 1 is an integer the register holds and operand 1 of node 1 the constant zero, which a branch
reads as the zero register

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether the guard holds |

### narrow_word0

```mach
pub fun narrow_word0(mt: *Match) bool
```

operand 0 is an integer of 2 bits or more that the register holds, which excludes a condition

### narrow_word1

```mach
pub fun narrow_word1(mt: *Match) bool
```

operand 0 of node 1 is an integer of 2 bits or more that the register holds

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether the guard holds |

### word0

```mach
pub fun word0(mt: *Match) bool
```

operand 0 is an integer of 2 to 32 bits

### result_narrow

```mach
pub fun result_narrow(mt: *Match) bool
```

the result is an integer the register holds

### field

```mach
pub fun field(mt: *Match) bool
```

the result is a field of the word the reserved pair holds: an integer of
a width the target states, narrower than that word

### ext_s_copy

```mach
pub fun ext_s_copy(mt: *Match) bool
```

a sign extension of a value that is not a condition

### offset

```mach
pub fun offset(mt: *Match) bool
```

the offset of an address is a register or a 32 bit integer sign extended in one

### mul_pow2

```mach
pub fun mul_pow2(mt: *Match) bool
```

a multiply by a constant operand 1 that is a positive power of two whose
exponent is below the width of operand 0

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether the guard holds |

### mul_pow2_plus

```mach
pub fun mul_pow2_plus(mt: *Match) bool
```

a constant of a power of two and one, above three

### mul_pow2_minus

```mach
pub fun mul_pow2_minus(mt: *Match) bool
```

a constant of a power of two less one, and not one a power of two and one

### shadd1

```mach
pub fun shadd1(mt: *Match) bool
```

an add of a value shifted left by 1, 2 or 3, or a multiply by 3, 5 or 9,
which one shift-add of zba computes

### shadd2

```mach
pub fun shadd2(mt: *Match) bool
```

an add of a value shifted left by 2

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether the shift of node 1 is by the constant 2 |

### shadd3

```mach
pub fun shadd3(mt: *Match) bool
```

an add of a value shifted left by 3

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether the shift of node 1 is by the constant 3 |

### mul_3

```mach
pub fun mul_3(mt: *Match) bool
```

a multiply by 3

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether operand 1 of the root is the constant 3 |

### mul_5

```mach
pub fun mul_5(mt: *Match) bool
```

a multiply by 5

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether operand 1 of the root is the constant 5 |

### mul_9

```mach
pub fun mul_9(mt: *Match) bool
```

a multiply by 9

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether operand 1 of the root is the constant 9 |

### single_bit

```mach
pub fun single_bit(mt: *Match) bool
```

a constant operand 1 with one bit set, past a twelve bit immediate, whose
bit lies within the register

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether the guard holds |

### single_clear

```mach
pub fun single_clear(mt: *Match) bool
```

a constant operand 1 with one bit clear, past a twelve bit immediate, whose
clear bit lies within the register

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether the guard holds |

### bit_test

```mach
pub fun bit_test(mt: *Match) bool
```

a constant operand 1 of 1

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether the guard holds |

### shifted_32

```mach
pub fun shifted_32(mt: *Match) bool
```

the cut word is a doubleword shifted right by exactly 32

### shifted_past_32

```mach
pub fun shifted_past_32(mt: *Match) bool
```

the cut word is a doubleword shifted right by more than 32 and less than 64

### opposed_64

```mach
pub fun opposed_64(c: i64) i64
```

the immediate of a right rotate standing for a left rotate of a doubleword by the constant

### opposed_32

```mach
pub fun opposed_32(c: i64) i64
```

the immediate of a right rotate standing for a left rotate of a word by the constant

### offset_word_64

```mach
pub fun offset_word_64(mt: *Match) bool
```

the offset past the symbol fits a word, on a 64 bit register

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether the guard holds |

### offset_word_32

```mach
pub fun offset_word_32(mt: *Match) bool
```

the offset past the symbol fits a word, on a 32 bit register

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether the guard holds |

### offset_wide_64

```mach
pub fun offset_wide_64(mt: *Match) bool
```

the offset is built a word at a time, on a 64 bit register

### const_not_bit

```mach
pub fun const_not_bit(mt: *Match) bool
```

the constant is an integer wider than a condition

### const_lui

```mach
pub fun const_lui(mt: *Match) bool
```

a nonzero constant a single upper immediate builds

### const_i32_64

```mach
pub fun const_i32_64(mt: *Match) bool
```

an integer constant wider than a condition whose bits fit a signed word, on
a 64 bit register

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether the guard holds |

### const_i32_32

```mach
pub fun const_i32_32(mt: *Match) bool
```

an integer constant wider than a condition whose bits fit a signed word, on
a 32 bit register

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether the guard holds |

### const_wide_64

```mach
pub fun const_wide_64(mt: *Match) bool
```

a constant of any bits that is not a condition, on a 64 bit register

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether the guard holds |

### const_shift12

```mach
pub fun const_shift12(mt: *Match) bool
```

a twelve bit number shifted left

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether the guard holds |

### const_shift12_low

```mach
pub fun const_shift12_low(mt: *Match) bool
```

a twelve bit number shifted left, the low twelve bits added after

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether the guard holds |

### const_shift32

```mach
pub fun const_shift32(mt: *Match) bool
```

a word shifted left

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether the guard holds |

### const_shift32_low

```mach
pub fun const_shift32_low(mt: *Match) bool
```

a word shifted left, the low twelve bits added after

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether the guard holds |

### shift_count

```mach
pub fun shift_count(c: i64) i64
```

how far a constant's upper part is shifted: the trailing zeros of the constant less its low twelve bits

| Parameter | |
| :--- | :--- |
| `c` | the constant, past a signed word |
| **returns** | the shift, at least 12 |

### shift_base

```mach
pub fun shift_base(c: i64) i64
```

the number a constant's upper part is shifted from

| Parameter | |
| :--- | :--- |
| `c` | the constant, past a signed word |
| **returns** | the constant less its low twelve bits, shifted down past its trailing zeros |

### shift_hi20

```mach
pub fun shift_hi20(c: i64) i64
```

the upper immediate of the number a constant is shifted from

| Parameter | |
| :--- | :--- |
| `c` | the constant, past a signed word |
| **returns** | the twenty bit upper immediate |

### shift_lo12

```mach
pub fun shift_lo12(c: i64) i64
```

the low immediate of the number a constant is shifted from

| Parameter | |
| :--- | :--- |
| `c` | the constant, past a signed word |
| **returns** | the signed low twelve bits |

### const_zero

```mach
pub fun const_zero(mt: *Match) bool
```

a constant whose bits are all zero

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether the guard holds |

### const_float_lui

```mach
pub fun const_float_lui(mt: *Match) bool
```

a nonzero constant whose bits fit an unsigned word with the low twelve
clear, which a single upper immediate builds

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether the guard holds |

### const_float_u32_64

```mach
pub fun const_float_u32_64(mt: *Match) bool
```

a constant whose bits fit an unsigned word, on a 64 bit register

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether the guard holds |

### const_float_u32_32

```mach
pub fun const_float_u32_32(mt: *Match) bool
```

a constant whose bits fit an unsigned word, on a 32 bit register

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether the guard holds |

### negate

```mach
pub fun negate(c: i64) i64
```

the constant negated

| Parameter | |
| :--- | :--- |
| `c` | the constant |
| **returns** | 0 less c |

### low_bit

```mach
pub fun low_bit(c: i64) i64
```

the lowest bit of the constant

| Parameter | |
| :--- | :--- |
| `c` | the constant |
| **returns** | c and 1 |

### log2_of

```mach
pub fun log2_of(c: i64) i64
```

the count of trailing zero bits of the constant, its log2 for a power of two

| Parameter | |
| :--- | :--- |
| `c` | the constant |
| **returns** | the trailing zeros of c, 64 for 0 |

### log2_below

```mach
pub fun log2_below(c: i64) i64
```

the count of trailing zero bits of the constant less one

| Parameter | |
| :--- | :--- |
| `c` | the constant, a power of two and one |
| **returns** | the log2 of c less one |

### log2_above

```mach
pub fun log2_above(c: i64) i64
```

the count of trailing zero bits of the constant plus one

| Parameter | |
| :--- | :--- |
| `c` | the constant, a power of two less one |
| **returns** | the log2 of c plus one |

### log2_of_not

```mach
pub fun log2_of_not(c: i64) i64
```

the count of trailing zero bits of the constant's complement

| Parameter | |
| :--- | :--- |
| `c` | the constant, one bit clear |
| **returns** | the index of the clear bit |

### same

```mach
pub fun same(c: i64) i64
```

the constant as it is

| Parameter | |
| :--- | :--- |
| `c` | the constant |
| **returns** | c |

### lo12

```mach
pub fun lo12(c: i64) i64
```

the low twelve bits of a number as a signed immediate

| Parameter | |
| :--- | :--- |
| `c` | the number |
| **returns** | the low twelve bits, sign extended |

### hi20

```mach
pub fun hi20(c: i64) i64
```

the upper twenty bits that, with the signed low twelve, rebuild the low
thirty two bits of a number

| Parameter | |
| :--- | :--- |
| `c` | the number |
| **returns** | the twenty bit upper immediate |

### lo_lo12

```mach
pub fun lo_lo12(c: i64) i64
```

the low twelve bits of a number's sign extended low word, as a signed immediate

| Parameter | |
| :--- | :--- |
| `c` | the number |
| **returns** | the signed low twelve bits of the low word |

### lo_hi20

```mach
pub fun lo_hi20(c: i64) i64
```

the upper immediate of a number's sign extended low word

| Parameter | |
| :--- | :--- |
| `c` | the number |
| **returns** | the twenty bit upper immediate of the low word |

### hi_lo12

```mach
pub fun hi_lo12(c: i64) i64
```

the low twelve bits of the word above a number's low word, as a signed immediate

| Parameter | |
| :--- | :--- |
| `c` | the number |
| **returns** | the signed low twelve bits of the high word |

### hi_hi20

```mach
pub fun hi_hi20(c: i64) i64
```

the upper immediate of the word above a number's low word

| Parameter | |
| :--- | :--- |
| `c` | the number |
| **returns** | the twenty bit upper immediate of the high word |

### absolute

```mach
pub fun absolute(mt: *Match) bool
```

the address is reached absolutely

### relative

```mach
pub fun relative(mt: *Match) bool
```

the address is reached by its distance from the code

### table_64

```mach
pub fun table_64(mt: *Match) bool
```

the address is loaded from the global offset table, on a 64 or 32 bit register

### table_32

```mach
pub fun table_32(mt: *Match) bool
```

the address is loaded from the global offset table, on a 32 bit register

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether the guard holds |

### table_absolute_64

```mach
pub fun table_absolute_64(mt: *Match) bool
```

a jump table of 64 or 32 bit entries reached absolutely

### table_absolute_32

```mach
pub fun table_absolute_32(mt: *Match) bool
```

a jump table of 32 bit entries reached absolutely

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether the guard holds |

### table_relative_64

```mach
pub fun table_relative_64(mt: *Match) bool
```

a jump table of 64 or 32 bit entries reached by its distance from the code

### table_relative_32

```mach
pub fun table_relative_32(mt: *Match) bool
```

a jump table of 32 bit entries reached by its distance from the code

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether the guard holds |

### local_exec

```mach
pub fun local_exec(mt: *Match) bool
```

a thread-local variable at a link-time offset from the thread pointer

### initial_exec_64

```mach
pub fun initial_exec_64(mt: *Match) bool
```

a thread-local variable at an offset the global offset table holds

### initial_exec_32

```mach
pub fun initial_exec_32(mt: *Match) bool
```

a thread-local variable at an offset the global offset table holds, on a 32
bit register

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether the guard holds |

### general_dynamic

```mach
pub fun general_dynamic(mt: *Match) bool
```

a thread-local variable reached through the runtime's lookup

### direct

```mach
pub fun direct(mt: *Match) bool
```

a call of a symbol, by its address

### indirect

```mach
pub fun indirect(mt: *Match) bool
```

a call whose callee is in a register: any callee no direct call takes, a symbol's address loaded from its cell among
them where the call's convention needs that (`match.through_cell`)

