[mirl](../../../README.md) / [target](../../README.md) / [register](../README.md) / [x86](README.md) / **hook**

# mirl.target.register.x86.hook

the x86-64 table's guards and the immediates it computes from constants

a guard reads what a type test cannot: how the target's address model
reaches the symbol an operand is the address of, the size of a vector a
load or a store moves, and a constant a row of its own states. a derived immediate is a scale or a part of a
constant.

Source: [`src/target/register/x86/hook.mach`](../../../../../src/target/register/x86/hook.mach)

Uses types from [`mirl.ir.id`](../../../ir/id.md).

| Functions | |
| :--- | :--- |
| [`near`](#near) | whether x86-64 reaches a symbol from the instruction's own address, rip-relative: one the model reaches by its distance from the code, or absolutely, which the small code model keeps within 2 GiB of it |
| [`plain_built`](#plain_built) | the address a rule builds, a constant's or a func.addr's, is reached rip-relative |
| [`callee_00`](#callee_00) | a call of a symbol through the branch relocation, under every model, which a format routes through the procedure linkage table where the symbol may be in another image, unless its convention needs the symbol's cell (`match.through_cell`) |
| [`elf_cell`](#elf_cell) | a call of a symbol through its cell of the global offset table, under each object format's relocation for it |
| [`macho_cell`](#macho_cell) | a call of a symbol through its cell of the global offset table on mach-o |
| [`elf_table`](#elf_table) | the address a rule builds is loaded from the global offset table, under each object format's relocation for it |
| [`macho_table`](#macho_table) | the address a rule builds is loaded from the global offset table on mach-o |
| [`local_exec`](#local_exec) | a thread-local variable at a link-time offset from the thread pointer |
| [`initial_exec`](#initial_exec) | a thread-local variable at an offset the global offset table holds |
| [`variable`](#variable) | a thread-local variable reached through the thunk of its variable descriptor |
| [`ascending`](#ascending) | the copy may run from its lowest byte up |
| [`indexed`](#indexed) | a thread-local variable reached through the module's block in the thread's table, at the index the loader writes in the cell the model names |
| [`jump_table`](#jump_table) | a switch whose cases index a table of its targets, on a target whose address model places the table |
| [`null`](#null) | the constant a rule builds is the null pointer, no symbol's address |
| [`zero_11`](#zero_11) | operand 1 of node 1 is the constant zero, a compare a branch makes with zero |
| [`bit_23`](#bit_23) | a test of one bit against zero: operand 1 of node 1, the compare, is zero, operand 1 of node 2, the and, is one, and node 3 is a shift whose count is below its width |
| [`zero_21`](#zero_21) | operand 1 of node 2 is the constant zero, as a guard's test of a zero divisor |
| [`lesser_chosen`](#lesser_chosen) | the root selects the first operand of node 1, a less than, where it holds and the second where it does not |
| [`greater_chosen`](#greater_chosen) | the root selects the second operand of node 1, a less than, where it holds and the first where it does not |
| [`one_01`](#one_01) | operand 1 of the root is the constant one, a shift count the row of count one states and the row of an immediate count does not, whose text masc reads back to the row of count one |
| [`last_01`](#last_01) | operand 1 of the root is a rotate count of the width less one, modulo the width, a rotate by one the other way, which the row of count one states in a byte less than the row of an immediate count |
| [`reversed_01`](#reversed_01) | the immediate of a rotate the other way by as much as the root's constant count, the width less the count modulo the width, which rorx takes for a left rotate |
| [`zero_16`](#zero_16) | the constant a materialisation rule builds is zero in every bit and fills an xmm register or less of it, a float or a vector of 16, 8 or 4 bytes, which xorps makes in its register |
| [`zero_32`](#zero_32) | the constant a materialisation rule builds is zero in every bit and fills a ymm register, a vector of 32 bytes |
| [`zero_64`](#zero_64) | the constant a materialisation rule builds is zero in every bit and fills a zmm register, a vector of 64 bytes |
| [`unsigned_32`](#unsigned_32) | the constant a rule builds is below 2^32, which a 32-bit move zero extends |
| [`unsigned_and_00`](#unsigned_and_00) | operand 0 of the root is a 32-bit and of a constant whose bit 31 is clear, so its sign extension to 64 bits is its zero extension, which every and rule of the table writes by a 32-bit or 64-bit instruction, the register as it stands |
| [`extended_00`](#extended_00) | operand 0 of the root, an integer of at most 64 bits, is held zero extended through its whole register, so its zero extension, or its unsigned conversion reading any wider view of the register, is the value as it stands, the root's result being at most 64 bits: the result of an integer load, which every load rule of the table and the frame code's reload of a slot write by movzx or a 32-bit or 64-bit move, a constant whose bits are not negative, which the constant rules build by a move of at least 32 bits, a 32-bit and, which every and rule of the table writes by a 32-bit or 64-bit instruction, a truncation to i1, which the table writes by an and with 1 at 32 bits, an i1 and, or or xor of such values, which the table writes at 32 bits, or the zero extension of any of them, which every extension rule writes whole |
| [`bytes_32`](#bytes_32) | a vector of 32 bytes the root gives, as a load, a lanewise operation or the widened mask of a comparison does |
| [`stored_32`](#stored_32) | a store of a vector of 32 bytes |
| [`bytes_64`](#bytes_64) | a vector of 64 bytes the root gives, as a load or a lanewise operation does |
| [`complement_folds`](#complement_folds) | whether every reader of the complement an and takes, node 1, is such an and of its block, so each folds it and nothing makes it |
| [`complement_folds_32`](#complement_folds_32) | an and of 32 bytes with a complement nothing makes (`complement_folds`) |
| [`complement_folds_64`](#complement_folds_64) | an and of 64 bytes with a complement nothing makes (`complement_folds`) |
| [`stored_64`](#stored_64) | a store of a vector of 64 bytes |
| [`bytes_16`](#bytes_16) | a load of a vector of 16, 8 or 4 bytes |
| [`aligned_16`](#aligned_16) | a vector of 16 bytes the root gives from a load, its second node, that states 16 bytes of alignment, as a legacy packed instruction's memory operand requires |
| [`bytes_8`](#bytes_8) | a load of a vector of 8 bytes |
| [`bytes_4`](#bytes_4) | a load of a vector of 4 bytes |
| [`stored_16`](#stored_16) | a store of a vector of 16, 8 or 4 bytes |
| [`stored_8`](#stored_8) | a store of a vector of 8 bytes |
| [`stored_4`](#stored_4) | a store of a vector of 4 bytes |
| [`indirect`](#indirect) | a call whose callee is in a register: any callee the direct call does not take |
| [`log2`](#log2) | the power of two a multiplier is, -1 for one that is none, which no scale takes |
| [`times_01`](#times_01) | operand 1 of the root is 3, 5 or 9, so the product is one lea of the operand plus itself scaled by 2, 4 or 8, in a function that does not require constant time |
| [`times_11`](#times_11) | operand 1 of the second node is 3, 5 or 9, so a constant added to that product is one lea of the operand plus itself scaled by 2, 4 or 8 and the constant as its displacement, in a function that does not require constant time |
| [`shifted_times_10`](#shifted_times_10) | operand 1 of the second node, a multiply the root adds to a value, is 3, 5 or 9 times 2, 4 or 8, so the sum is a lea of the multiplied operand plus itself scaled by 2, 4 or 8, then a lea of the other addend plus that scaled by the power of two: two instructions, as many as imul and the add, in a function that does not require constant time |
| [`scaled_21`](#scaled_21) | operand 1 of the third node, a shift left, is 1, 2 or 3, so a constant added to the sum of a register and the shifted one is one lea scaling the second by 2, 4 or 8 with the constant as its displacement, in a function that does not require constant time |
| [`lea_scale`](#lea_scale) | the scale of the lea a product by 3, 5 or 9 takes, log2 of the factor less one |
| [`odd_scale`](#odd_scale) | the scale of the first lea of a product by m times a power of two, m 3, 5 or 9: log2 of m less one |
| [`even_scale`](#even_scale) | the scale of the second lea of a product by m times a power of two: log2 of the power of two |
| [`scale_of`](#scale_of) | the scale a shift left by a constant makes |
| [`low_bit`](#low_bit) | a condition's bit |
| [`same`](#same) | a number as it is |
| [`low_word`](#low_word) | the low thirty two bits of a number, sign extended |
| [`untimed`](#untimed) | the function does not require constant time, so a row whose timing depends on its operands may be selected |
| [`less_one_10`](#less_one_10) | node 1 is `x - 1` of the root's operand 0, in a function that does not require constant time, as blsr and blsmsk take it |
| [`plus_minus_one_10`](#plus_minus_one_10) | node 1 is `x + -1` of the root's operand 0, in a function that does not require constant time |
| [`negated_10`](#negated_10) | node 1 is `-x` of the root's operand 0, in a function that does not require constant time, as blsi takes it |

---

## Functions

### near

```mach
pub fun near(mt: *Match, at: mirl.ir.id.Symbol) bool
```

whether x86-64 reaches a symbol from the instruction's own address,
rip-relative: one the model reaches by its distance from the code, or
absolutely, which the small code model keeps within 2 GiB of it

### plain_built

```mach
pub fun plain_built(mt: *Match) bool
```

the address a rule builds, a constant's or a func.addr's, is reached rip-relative

### callee_00

```mach
pub fun callee_00(mt: *Match) bool
```

a call of a symbol through the branch relocation, under every model, which a
format routes through the procedure linkage table where the symbol may be in
another image, unless its convention needs the symbol's cell
(`match.through_cell`)

### elf_cell

```mach
pub fun elf_cell(mt: *Match) bool
```

a call of a symbol through its cell of the global offset table, under each
object format's relocation for it. a link that finds the symbol in its own
image makes it a direct call again

### macho_cell

```mach
pub fun macho_cell(mt: *Match) bool
```

a call of a symbol through its cell of the global offset table on mach-o

### elf_table

```mach
pub fun elf_table(mt: *Match) bool
```

the address a rule builds is loaded from the global offset table, under
each object format's relocation for it

### macho_table

```mach
pub fun macho_table(mt: *Match) bool
```

the address a rule builds is loaded from the global offset table on mach-o

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether the format is mach-o and the model reaches the address through the table |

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

### variable

```mach
pub fun variable(mt: *Match) bool
```

a thread-local variable reached through the thunk of its variable descriptor

### ascending

```mach
pub fun ascending(mt: *Match) bool
```

the copy may run from its lowest byte up

### indexed

```mach
pub fun indexed(mt: *Match) bool
```

a thread-local variable reached through the module's block in the thread's
table, at the index the loader writes in the cell the model names

### jump_table

```mach
pub fun jump_table(mt: *Match) bool
```

a switch whose cases index a table of its targets, on a target whose
address model places the table. lea reaches the function's own table from
the instruction's address under every relocation model, so no model chooses
the sequence

### null

```mach
pub fun null(mt: *Match) bool
```

the constant a rule builds is the null pointer, no symbol's address

### zero_11

```mach
pub fun zero_11(mt: *Match) bool
```

operand 1 of node 1 is the constant zero, a compare a branch makes with zero

### bit_23

```mach
pub fun bit_23(mt: *Match) bool
```

a test of one bit against zero: operand 1 of node 1, the compare, is zero, operand 1 of node 2, the and, is one,
and node 3 is a shift whose count is below its width

### zero_21

```mach
pub fun zero_21(mt: *Match) bool
```

operand 1 of node 2 is the constant zero, as a guard's test of a zero divisor

### lesser_chosen

```mach
pub fun lesser_chosen(mt: *Match) bool
```

the root selects the first operand of node 1, a less than, where it holds and the second where it does not

### greater_chosen

```mach
pub fun greater_chosen(mt: *Match) bool
```

the root selects the second operand of node 1, a less than, where it holds and the first where it does not

### one_01

```mach
pub fun one_01(mt: *Match) bool
```

operand 1 of the root is the constant one, a shift count the row of count
one states and the row of an immediate count does not, whose text masc
reads back to the row of count one

### last_01

```mach
pub fun last_01(mt: *Match) bool
```

operand 1 of the root is a rotate count of the width less one, modulo the width, a rotate by one the other way,
which the row of count one states in a byte less than the row of an immediate count

### reversed_01

```mach
pub fun reversed_01(mt: *Match) opt[i64]
```

the immediate of a rotate the other way by as much as the root's constant count, the width less the count modulo
the width, which rorx takes for a left rotate

### zero_16

```mach
pub fun zero_16(mt: *Match) bool
```

the constant a materialisation rule builds is zero in every bit and fills an xmm register or less of it, a float or a
vector of 16, 8 or 4 bytes, which xorps makes in its register

### zero_32

```mach
pub fun zero_32(mt: *Match) bool
```

the constant a materialisation rule builds is zero in every bit and fills a ymm register, a vector of 32 bytes

### zero_64

```mach
pub fun zero_64(mt: *Match) bool
```

the constant a materialisation rule builds is zero in every bit and fills a zmm register, a vector of 64 bytes

### unsigned_32

```mach
pub fun unsigned_32(mt: *Match) bool
```

the constant a rule builds is below 2^32, which a 32-bit move zero extends

### unsigned_and_00

```mach
pub fun unsigned_and_00(mt: *Match) bool
```

operand 0 of the root is a 32-bit and of a constant whose bit 31 is clear, so its sign extension to 64 bits is its
zero extension, which every and rule of the table writes by a 32-bit or 64-bit instruction, the register as it stands

### extended_00

```mach
pub fun extended_00(mt: *Match) bool
```

operand 0 of the root, an integer of at most 64 bits, is held zero extended
through its whole register, so its zero extension, or its unsigned
conversion reading any wider view of the register, is the value as it
stands, the root's result being at most 64 bits: the result of an integer
load, which every load rule of the table and the frame code's reload of a
slot write by movzx or a 32-bit or 64-bit move, a constant whose bits are
not negative, which the constant rules build by a move of at least 32 bits,
a 32-bit and, which every and rule of the table writes by a 32-bit or 64-bit
instruction, a truncation to i1, which the table writes by an and with 1 at 32
bits, an i1 and, or or xor of such values, which the table writes at 32 bits,
or the zero extension of any of them, which every extension rule writes whole

### bytes_32

```mach
pub fun bytes_32(mt: *Match) bool
```

a vector of 32 bytes the root gives, as a load, a lanewise operation or the
widened mask of a comparison does

### stored_32

```mach
pub fun stored_32(mt: *Match) bool
```

a store of a vector of 32 bytes

### bytes_64

```mach
pub fun bytes_64(mt: *Match) bool
```

a vector of 64 bytes the root gives, as a load or a lanewise operation does

### complement_folds

```mach
pub fun complement_folds(mt: *Match) bool
```

whether every reader of the complement an and takes, node 1, is such an and of its block, so each folds it and nothing
makes it. one something else reads is made whatever the and does, so folding it would save nothing and keep the value
it complements beside it, which pandn writes over

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether nothing reads the complement in a register |

### complement_folds_32

```mach
pub fun complement_folds_32(mt: *Match) bool
```

an and of 32 bytes with a complement nothing makes (`complement_folds`)

### complement_folds_64

```mach
pub fun complement_folds_64(mt: *Match) bool
```

an and of 64 bytes with a complement nothing makes (`complement_folds`)

### stored_64

```mach
pub fun stored_64(mt: *Match) bool
```

a store of a vector of 64 bytes

### bytes_16

```mach
pub fun bytes_16(mt: *Match) bool
```

a load of a vector of 16, 8 or 4 bytes

### aligned_16

```mach
pub fun aligned_16(mt: *Match) bool
```

a vector of 16 bytes the root gives from a load, its second node, that states 16 bytes of alignment, as a legacy
packed instruction's memory operand requires

### bytes_8

```mach
pub fun bytes_8(mt: *Match) bool
```

a load of a vector of 8 bytes

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether the root's result is 64 bits wide |

### bytes_4

```mach
pub fun bytes_4(mt: *Match) bool
```

a load of a vector of 4 bytes

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether the root's result is 32 bits wide |

### stored_16

```mach
pub fun stored_16(mt: *Match) bool
```

a store of a vector of 16, 8 or 4 bytes

### stored_8

```mach
pub fun stored_8(mt: *Match) bool
```

a store of a vector of 8 bytes

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether operand 1 of the root is 64 bits wide |

### stored_4

```mach
pub fun stored_4(mt: *Match) bool
```

a store of a vector of 4 bytes

| Parameter | |
| :--- | :--- |
| `mt` | the match the guard reads |
| **returns** | whether operand 1 of the root is 32 bits wide |

### indirect

```mach
pub fun indirect(mt: *Match) bool
```

a call whose callee is in a register: any callee the direct call does not take

### log2

```mach
pub fun log2(c: i64) i64
```

the power of two a multiplier is, -1 for one that is none, which no scale takes

### times_01

```mach
pub fun times_01(mt: *Match) bool
```

operand 1 of the root is 3, 5 or 9, so the product is one lea of the operand plus itself scaled by 2, 4 or 8, in a
function that does not require constant time. the product's bits up to the multiply's width are those of the 64-bit
sum, and a narrower value's bits above it are undefined

### times_11

```mach
pub fun times_11(mt: *Match) bool
```

operand 1 of the second node is 3, 5 or 9, so a constant added to that product is one lea of the operand plus itself
scaled by 2, 4 or 8 and the constant as its displacement, in a function that does not require constant time

### shifted_times_10

```mach
pub fun shifted_times_10(mt: *Match) bool
```

operand 1 of the second node, a multiply the root adds to a value, is 3, 5 or 9 times 2, 4 or 8, so the sum is a
lea of the multiplied operand plus itself scaled by 2, 4 or 8, then a lea of the other addend plus that scaled by the
power of two: two instructions, as many as imul and the add, in a function that does not require constant time. the
other addend is no constant, and the root alone reads the product, which a use elsewhere would multiply again

| Parameter | |
| :--- | :--- |
| `mt` | the match |
| **returns** | whether the rule takes the sum |

### scaled_21

```mach
pub fun scaled_21(mt: *Match) bool
```

operand 1 of the third node, a shift left, is 1, 2 or 3, so a constant added to the sum of a register and the shifted
one is one lea scaling the second by 2, 4 or 8 with the constant as its displacement, in a function that does not
require constant time

### lea_scale

```mach
pub fun lea_scale(c: i64) i64
```

the scale of the lea a product by 3, 5 or 9 takes, log2 of the factor less one

### odd_scale

```mach
pub fun odd_scale(c: i64) i64
```

the scale of the first lea of a product by m times a power of two, m 3, 5 or 9: log2 of m less one

| Parameter | |
| :--- | :--- |
| `c` | the factor |
| **returns** | the scale, -1 for a factor not positive |

### even_scale

```mach
pub fun even_scale(c: i64) i64
```

the scale of the second lea of a product by m times a power of two: log2 of the power of two

| Parameter | |
| :--- | :--- |
| `c` | the factor |
| **returns** | the scale, -1 for a factor not positive |

### scale_of

```mach
pub fun scale_of(c: i64) i64
```

the scale a shift left by a constant makes

### low_bit

```mach
pub fun low_bit(c: i64) i64
```

a condition's bit

### same

```mach
pub fun same(c: i64) i64
```

a number as it is

### low_word

```mach
pub fun low_word(c: i64) i64
```

the low thirty two bits of a number, sign extended

### untimed

```mach
pub fun untimed(mt: *Match) bool
```

the function does not require constant time, so a row whose timing depends on its operands may be selected

### less_one_10

```mach
pub fun less_one_10(mt: *Match) bool
```

node 1 is `x - 1` of the root's operand 0, in a function that does not require constant time, as blsr and blsmsk
take it

### plus_minus_one_10

```mach
pub fun plus_minus_one_10(mt: *Match) bool
```

node 1 is `x + -1` of the root's operand 0, in a function that does not require constant time

### negated_10

```mach
pub fun negated_10(mt: *Match) bool
```

node 1 is `-x` of the root's operand 0, in a function that does not require constant time, as blsi takes it

