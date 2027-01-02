[mirl](../../README.md) / [ir](../README.md) / [opcode](README.md) / **table**

# mirl.ir.opcode.table

the opcode table: one row per opcode, and the ids that name them

integer arithmetic wraps, and signedness belongs to the opcode, never the
type. division and remainder by zero is a defined trap on every target, as
is a signed division or remainder of the least value by minus one, and so is
a division of a two-word dividend whose quotient does not fit the word. a shift
by the width or more is defined: logical and left shifts give zero and the
arithmetic right shift fills with the sign.

float arithmetic is in the operands' number format with its default rounding
and never traps. a float to integer conversion rounds toward zero, saturates
and gives zero for a nan. a copy of memory may overlap. an atomic access and
a fence state their ordering as an immediate.

Source: [`src/ir/opcode/table.mach`](../../../../src/ir/opcode/table.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Rows`](#rows) | `def` | the row of every opcode, at its number |

| Functions | |
| :--- | :--- |
| [`target_op`](#target_op) | whether an opcode is a target op's, of either form |
| [`updates`](#updates) | whether an opcode reads, modifies and writes one atomic access: a compare and exchange or an operation of the atomic family on a value it reads |
| [`words_of`](#words_of) | the words form of a lane move or a reduction of integers, which reads or gives a lane wider than a word as its words, none for an opcode that has none |
| [`plain_of`](#plain_of) | the plain opcode a words form stands for, none for an opcode that is no words form |
| [`marks`](#marks) | whether an opcode marks where a slot's storage begins or ends, `slot.begin` or `slot.end` |
| [`rows`](#rows-1) | the number of rows in the table |
| [`at`](#at) | the row an opcode names, as itself, whose address is its identity |
| [`named`](#named) | the opcode whose row an operation's name is, as the table spells it |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `ADD` | `Opcode` | `0` | integer addition |
| `SUB` | `Opcode` | `1` | integer subtraction |
| `MUL` | `Opcode` | `2` | integer multiplication, the low half of the product |
| `DIV_S` | `Opcode` | `3` | signed integer division, rounding toward zero |
| `DIV_U` | `Opcode` | `4` | unsigned integer division |
| `REM_S` | `Opcode` | `5` | signed integer remainder, with the sign of the dividend |
| `REM_U` | `Opcode` | `6` | unsigned integer remainder |
| `AND` | `Opcode` | `7` | bitwise and |
| `OR` | `Opcode` | `8` | bitwise or |
| `XOR` | `Opcode` | `9` | bitwise exclusive or |
| `SHL` | `Opcode` | `10` | left shift by an unsigned amount |
| `SHR_U` | `Opcode` | `11` | logical right shift by an unsigned amount |
| `SHR_S` | `Opcode` | `12` | arithmetic right shift by an unsigned amount |
| `NEG` | `Opcode` | `13` | two's complement negation |
| `NOT` | `Opcode` | `14` | bitwise complement |
| `EQ` | `Opcode` | `15` | integer equality |
| `NE` | `Opcode` | `16` | integer inequality |
| `LT_S` | `Opcode` | `17` | signed less than |
| `LE_S` | `Opcode` | `18` | signed less than or equal |
| `LT_U` | `Opcode` | `19` | unsigned less than |
| `LE_U` | `Opcode` | `20` | unsigned less than or equal |
| `LOAD` | `Opcode` | `21` | a load of the stated type from an address |
| `STORE` | `Opcode` | `22` | a store of a value to an address |
| `ALLOCA` | `Opcode` | `23` | a stack slot of the stated type, giving its address |
| `PTR_ADD` | `Opcode` | `24` | an address plus a byte offset |
| `BR` | `Opcode` | `25` | an unconditional branch |
| `CBR` | `Opcode` | `26` | a branch to the first target when the condition is 1 and the second when 0 |
| `CALL` | `Opcode` | `27` | a call through an address, with the callee's signature stated |
| `RET` | `Opcode` | `28` | a return of the function's results |
| `FADD` | `Opcode` | `29` | float addition in the operands' number format |
| `FLT_O` | `Opcode` | `30` | float less than, false when either operand is not a number |
| `EXT_U` | `Opcode` | `31` | integer extension filling the new high bits with zeros, to the stated wider type |
| `TRUNC` | `Opcode` | `32` | integer truncation to the stated narrower type, keeping the low bits |
| `ITOF_S` | `Opcode` | `33` | signed integer to float, rounded to nearest even |
| `FTOI_S` | `Opcode` | `34` | float to signed integer, rounding toward zero, saturating, and zero for a nan |
| `FPROMOTE` | `Opcode` | `35` | float to a float of a wider number format, exactly |
| `BITCAST` | `Opcode` | `36` | the same bits as the stated type of the same bit width |
| `PTRTOINT` | `Opcode` | `37` | a pointer's address as an integer of the stated width |
| `VBUILD` | `Opcode` | `38` | a vector of the stated type from one scalar per lane |
| `VSHUFFLE` | `Opcode` | `39` | a vector of the stated type whose lanes are picked from the two operands' lanes joined |
| `VEXTRACT` | `Opcode` | `40` | one lane of a vector |
| `VINSERT` | `Opcode` | `41` | a vector with one lane replaced |
| `REDUCE_ADD` | `Opcode` | `42` | the wrapping sum of the lanes of an integer vector |
| `REDUCE_FADD_SEQ` | `Opcode` | `43` | the sum of the lanes of a float vector, added in lane order |
| `ATOMIC_LOAD` | `Opcode` | `44` | an atomic load of the stated integer type with the stated ordering |
| `ATOMIC_STORE` | `Opcode` | `45` | an atomic store of an integer with the stated ordering |
| `ATOMIC_ADD` | `Opcode` | `46` | an atomic add giving the value held before |
| `ATOMIC_CMPXCHG` | `Opcode` | `47` | an atomic compare and exchange giving the value held before and whether it was exchanged |
| `FENCE` | `Opcode` | `48` | a fence of the stated ordering |
| `MEM_COPY` | `Opcode` | `49` | a copy of a byte count between addresses, whose ranges may overlap |
| `MEM_FILL` | `Opcode` | `50` | a fill of a byte count at an address with one byte |
| `SELECT` | `Opcode` | `51` | the then value when the condition is 1 and the else value when 0 |
| `DECLASSIFY` | `Opcode` | `52` | the operand's value as a public value, the only operation that removes secrecy |
| `ADD_OV_S` | `Opcode` | `53` | signed addition giving the wrapped sum and whether it overflowed |
| `POPCNT` | `Opcode` | `54` | the number of one bits |
| `BSWAP` | `Opcode` | `55` | the bytes in reverse order |
| `UNREACHABLE` | `Opcode` | `56` | a terminator that is a defined trap |
| `FSUB` | `Opcode` | `57` | float subtraction |
| `FMUL` | `Opcode` | `58` | float multiplication |
| `FDIV` | `Opcode` | `59` | float division, giving infinity or a nan where the format does |
| `FREM` | `Opcode` | `60` | float remainder with the sign of the dividend |
| `FMIN` | `Opcode` | `61` | the lesser float, a nan when either is a nan, and negative zero below positive zero |
| `FMAX` | `Opcode` | `62` | the greater float, a nan when either is a nan, and positive zero above negative zero |
| `FMINNUM` | `Opcode` | `63` | the lesser float, the other operand when one is a nan |
| `FMAXNUM` | `Opcode` | `64` | the greater float, the other operand when one is a nan |
| `FCOPYSIGN` | `Opcode` | `65` | the first operand with the sign of the second |
| `FNEG` | `Opcode` | `66` | float negation, flipping the sign bit |
| `FABS` | `Opcode` | `67` | float absolute value, clearing the sign bit |
| `FSQRT` | `Opcode` | `68` | float square root |
| `FFLOOR` | `Opcode` | `69` | the float rounded toward negative infinity |
| `FCEIL` | `Opcode` | `70` | the float rounded toward positive infinity |
| `FINT` | `Opcode` | `71` | the float rounded toward zero |
| `FNEAREST` | `Opcode` | `72` | the float rounded to the nearest integer, ties to even |
| `FMA` | `Opcode` | `73` | first times second plus third, rounded once |
| `FEQ_O` | `Opcode` | `74` | float equality, false when either is a nan |
| `FLE_O` | `Opcode` | `75` | float less than or equal, false when either is a nan |
| `FORD` | `Opcode` | `76` | true when neither float is a nan |
| `FNE_U` | `Opcode` | `77` | float inequality, true when either is a nan |
| `EXT_S` | `Opcode` | `78` | integer extension filling the new high bits with the sign, to the stated wider type |
| `ITOF_U` | `Opcode` | `79` | unsigned integer to float, rounded to nearest even |
| `FTOI_U` | `Opcode` | `80` | float to unsigned integer, rounding toward zero, saturating, and zero for a nan |
| `FDEMOTE` | `Opcode` | `81` | float to a float of a narrower number format, rounded to nearest even |
| `INTTOPTR` | `Opcode` | `82` | an integer as a pointer with that address |
| `REDUCE_MUL` | `Opcode` | `83` | the wrapping product of the lanes of an integer vector |
| `REDUCE_AND` | `Opcode` | `84` | the bitwise and of the lanes of an integer vector |
| `REDUCE_OR` | `Opcode` | `85` | the bitwise or of the lanes of an integer vector |
| `REDUCE_XOR` | `Opcode` | `86` | the bitwise exclusive or of the lanes of an integer vector |
| `REDUCE_SMIN` | `Opcode` | `87` | the least lane of an integer vector, signed |
| `REDUCE_SMAX` | `Opcode` | `88` | the greatest lane of an integer vector, signed |
| `REDUCE_UMIN` | `Opcode` | `89` | the least lane of an integer vector, unsigned |
| `REDUCE_UMAX` | `Opcode` | `90` | the greatest lane of an integer vector, unsigned |
| `REDUCE_FADD_ANY` | `Opcode` | `91` | the sum of the lanes of a float vector, added in any order |
| `REDUCE_FMUL_ANY` | `Opcode` | `92` | the product of the lanes of a float vector, multiplied in any order |
| `REDUCE_FMIN` | `Opcode` | `93` | the least lane of a float vector, as fmin |
| `REDUCE_FMAX` | `Opcode` | `94` | the greatest lane of a float vector, as fmax |
| `REDUCE_FMINNUM` | `Opcode` | `95` | the least lane of a float vector, as fminnum |
| `REDUCE_FMAXNUM` | `Opcode` | `96` | the greatest lane of a float vector, as fmaxnum |
| `REDUCE_FMUL_SEQ` | `Opcode` | `97` | the product of the lanes of a float vector, multiplied in lane order |
| `ATOMIC_AND` | `Opcode` | `98` | an atomic bitwise and giving the value held before |
| `ATOMIC_OR` | `Opcode` | `99` | an atomic bitwise or giving the value held before |
| `ATOMIC_XOR` | `Opcode` | `100` | an atomic bitwise exclusive or giving the value held before |
| `ATOMIC_NAND` | `Opcode` | `101` | an atomic bitwise not of the and, giving the value held before |
| `ATOMIC_XCHG` | `Opcode` | `102` | an atomic exchange giving the value held before |
| `ATOMIC_SMAX` | `Opcode` | `103` | an atomic signed maximum giving the value held before |
| `ATOMIC_SMIN` | `Opcode` | `104` | an atomic signed minimum giving the value held before |
| `ATOMIC_UMAX` | `Opcode` | `105` | an atomic unsigned maximum giving the value held before |
| `ATOMIC_UMIN` | `Opcode` | `106` | an atomic unsigned minimum giving the value held before |
| `ADD_OV_U` | `Opcode` | `107` | unsigned addition giving the wrapped sum and whether it overflowed |
| `SUB_OV_S` | `Opcode` | `108` | signed subtraction giving the wrapped difference and whether it overflowed |
| `SUB_OV_U` | `Opcode` | `109` | unsigned subtraction giving the wrapped difference and whether it overflowed |
| `MUL_OV_S` | `Opcode` | `110` | signed multiplication giving the wrapped product and whether it overflowed |
| `MUL_OV_U` | `Opcode` | `111` | unsigned multiplication giving the wrapped product and whether it overflowed |
| `CLZ` | `Opcode` | `112` | the number of leading zero bits, the width for zero |
| `CTZ` | `Opcode` | `113` | the number of trailing zero bits, the width for zero |
| `CALL_PLACED` | `Opcode` | `114` | a call in pieces, each operand and result at the place its convention gave |
| `RET_PLACED` | `Opcode` | `115` | a return in pieces, each operand at the place its convention gave |
| `DIV_WIDE_U` | `Opcode` | `116` | the unsigned quotient and remainder of a two-word dividend, its high word and its low word, by a word divisor |
| `MUL_HIGH_U` | `Opcode` | `117` | the high half of the product of two operands read as unsigned: the bits of the exact product from the width up |
| `MUL_HIGH_S` | `Opcode` | `118` | the high half of the product of two operands read as signed |
| `MUL_HIGH_SU` | `Opcode` | `119` | the high half of the product of the first operand read as signed and the second read as unsigned |
| `PTR_MEMBER` | `Opcode` | `120` | the address of a member of the structure or union at an address, its type and the member's index stated |
| `PTR_INDEX` | `Opcode` | `121` | the address of an element of the array at an address, the array's type stated and the element's index an operand read as signed |
| `SWITCH` | `Opcode` | `122` | a branch to the target after the first whose case is the selector's value, or to the first when no case is |
| `EXTRACT` | `Opcode` | `123` | one member of an aggregate value |
| `INSERT` | `Opcode` | `124` | an aggregate value with one member replaced |
| `FUNC_ADDR` | `Opcode` | `125` | the address of a function of the module, the only way code names one |
| `ASM` | `Opcode` | `126` | an inline assembly block, opaque to every pass, which binds its operands and results as the block states and touches memory as it declares |
| `TARGET_OP` | `Opcode` | `127` | a target op of no memory: one op of an instruction set its target's catalog names, whose row its set states a value, a function of its operands alone |
| `TARGET_OP_MEMORY` | `Opcode` | `128` | a target op that reads or writes memory, as the op declares and at least as its op's row asks, never removed, merged or moved |
| `ATOMIC_CMPXCHG_WORDS` | `Opcode` | `129` | a compare and exchange of a value held as words, one atomic access: the address, then the expected words and the desired words, low word first, giving the words found and whether they were the expected ones |
| `TIMING_READ` | `Opcode` | `130` | the timing switch's read of a state value the code's timing runs under, into a word of the type it states (the saved word), as the instruction set's switch of the value reads it |
| `TIMING_SET` | `Opcode` | `131` | the timing switch's set of the state value it names, from the saved word a read gave, as the instruction set's switch sets it |
| `TIMING_RESTORE` | `Opcode` | `132` | the timing switch's restore of the state it names from the saved word a read gave, as the instruction set's switch restores it |
| `ARG_INCOMING` | `Opcode` | `133` | the address of a value laid whole in the function's own incoming argument area, at the one stack place it states, typed as an alloca's result is |
| `ARG_OUTGOING` | `Opcode` | `134` | the address of a value laid whole in the outgoing argument area of the next call, at the one stack place it states |
| `SLOT_BEGIN` | `Opcode` | `135` | where the storage of the slot its operand, an alloca's result, lasts from: its contents are unspecified there, and on every path its begins and ends alternate |
| `SLOT_END` | `Opcode` | `136` | where the storage of the slot its operand, an alloca's result, ends: its contents are unspecified from there, and until the next begin of the slot its bytes may hold another slot's |
| `ROTL` | `Opcode` | `137` | the first operand rotated left by the second, an unsigned count taken modulo the width: the bits shifted out at the top come back in at the bottom |
| `ROTR` | `Opcode` | `138` | the first operand rotated right by the second, an unsigned count taken modulo the width |
| `EXT_SUM_U` | `Opcode` | `139` | the sums of runs of a vector of integers' lanes, each lane zero extended: lane k of the result, fewer lanes and wider than the operand's with as many bits in all, the sum of the operand's lanes of the k-th run of as many adjacent lanes as the result's lane count divides the operand's by, taken modulo the result's lane |
| `EXT_SUM_S` | `Opcode` | `140` | the sums of runs of a vector of integers' lanes, each lane sign extended, as `ext.sum.u` takes them |
| `MUL_EXT_U` | `Opcode` | `141` | the product of two vectors of integers' lanes, each lane zero extended: lane k of the result, as many lanes as the operands' and wider, the product of the operands' lanes of index k, each zero extended to the result's lane, taken modulo the result's lane |
| `MUL_EXT_S` | `Opcode` | `142` | the product of two vectors of integers' lanes, each lane sign extended, as `mul.ext.u` takes it |
| `MUL_EXT_LOW_U` | `Opcode` | `143` | the product of the low halves of two vectors of integers' lanes, each lane zero extended: lane k of the result, half as many lanes and twice as wide as the operands', the product of the operands' lanes of index k, each zero extended to the result's lane, taken modulo the result's lane |
| `MUL_EXT_HIGH_U` | `Opcode` | `144` | the product of the high halves of two vectors of integers' lanes, each lane zero extended, as `mul.ext.low.u` takes it of the operands' lanes of index k plus the result's lane count |
| `MUL_EXT_LOW_S` | `Opcode` | `145` | the product of the low halves of two vectors of integers' lanes, each lane sign extended, as `mul.ext.low.u` takes it |
| `MUL_EXT_HIGH_S` | `Opcode` | `146` | the product of the high halves of two vectors of integers' lanes, each lane sign extended, as `mul.ext.high.u` takes it |
| `MUL_SUM_U` | `Opcode` | `147` | the sums of runs of the products of two vectors of integers' lanes, each lane zero extended: lane k of the result, fewer lanes and wider than the operands' with as many bits in all, the sum of the products of the operands' lanes of the k-th run of as many adjacent lanes as the result's lane count divides the operands' by, each lane zero extended to the result's lane, taken modulo the result's lane |
| `MUL_SUM_S` | `Opcode` | `148` | the sums of runs of the products of two vectors of integers' lanes, each lane sign extended, as `mul.sum.u` takes them |
| `VEXTRACT_WORDS` | `Opcode` | `149` | a lane of a vector of integers wider than a word, as its words, low word first: the vector, the lane it names and the word type, giving one word per word of the lane |
| `VINSERT_WORDS` | `Opcode` | `150` | the vector with the lane it names replaced by the lane its words make, low word first, each of one integer type whose widths sum to the lane's |
| `VSPLAT_WORDS` | `Opcode` | `151` | the vector of the type it names whose every lane is the lane its words make, low word first, as vinsert.words reads them |
| `REDUCE_ADD_WORDS` | `Opcode` | `152` | the reduction reduce.add of a vector of integers wider than a word, as the words of its result, low word first, of the word type it names |
| `REDUCE_MUL_WORDS` | `Opcode` | `153` | reduce.mul as reduce.add.words gives it |
| `REDUCE_AND_WORDS` | `Opcode` | `154` | reduce.and as reduce.add.words gives it |
| `REDUCE_OR_WORDS` | `Opcode` | `155` | reduce.or as reduce.add.words gives it |
| `REDUCE_XOR_WORDS` | `Opcode` | `156` | reduce.xor as reduce.add.words gives it |
| `REDUCE_SMIN_WORDS` | `Opcode` | `157` | reduce.smin as reduce.add.words gives it |
| `REDUCE_SMAX_WORDS` | `Opcode` | `158` | reduce.smax as reduce.add.words gives it |
| `REDUCE_UMIN_WORDS` | `Opcode` | `159` | reduce.umin as reduce.add.words gives it |
| `REDUCE_UMAX_WORDS` | `Opcode` | `160` | reduce.umax as reduce.add.words gives it |
| `LOGIC` | `Opcode` | `161` | a function of three bits applied to each bit position of three integers of one type: bit i of the result is bit `4a + 2b + c` of the truth immediate, where a, b and c are bit i of the first, second and third operand |
| `LOAD_MASKED` | `Opcode` | `162` | a load of the lanes of a vector a mask holds active, each inactive lane the passthrough's and never accessed |
| `STORE_MASKED` | `Opcode` | `163` | a store of the lanes of a vector a mask holds active, each inactive lane's memory never accessed |
| `ADD_WORDS` | `Opcode` | `164` | the sum of two integers held as two words each, low word first, as the words of the sum, low word first: the carry out of the low words goes into the high ones and the carry out of those is lost |
| `SUB_WORDS` | `Opcode` | `165` | the difference of two integers held as two words each, as `add.words` holds them, the borrow of the low words taken from the high ones |
| `SMIN` | `Opcode` | `166` | the lesser of two integers read as signed |
| `SMAX` | `Opcode` | `167` | the greater of two integers read as signed, made as `smin` is |
| `UMIN` | `Opcode` | `168` | the lesser of two integers read as unsigned, made as `smin` is |
| `UMAX` | `Opcode` | `169` | the greater of two integers read as unsigned, made as `smin` is |
| `MUL_WORDS_U` | `Opcode` | `170` | the exact product of two operands read as unsigned as two words of their width, low word first |
| `MUL_WORDS_S` | `Opcode` | `171` | the exact product of two operands read as signed, made and held as `mul.words.u` is |
| `LANE_SIGNS` | `Opcode` | `172` | the top bit of each lane of a vector of integers as an integer of the type it names, lane k's at bit k and zeros above the last, which that type has a bit for each lane to hold |
| `REGISTER_ROWS` | `[4]*Row` | `[4]*Row{...}` | the rows a family of register machines lists, an inline assembly block, which it reads in its set's dialect, and the timing switch, which its selection places from its set's switch, so a target whose family lists neither refuses them by declaration |
| `WASM_ROWS` | `[1]*Row` | `[1]*Row{...}` | the rows the wasm family owns, an inline assembly block, which mirl.target.wasm.assembly reads in wasm's text |

## Types

### Rows

```mach
pub def Rows: [173]Row
```

the row of every opcode, at its number

## Functions

### target_op

```mach
pub fun target_op(op: Opcode) bool
```

whether an opcode is a target op's, of either form

### updates

```mach
pub fun updates(op: Opcode) bool
```

whether an opcode reads, modifies and writes one atomic access: a compare and exchange or an operation of the
atomic family on a value it reads

### words_of

```mach
pub fun words_of(op: Opcode) opt[Opcode]
```

the words form of a lane move or a reduction of integers, which reads or gives a lane wider than a word as its
words, none for an opcode that has none. a vbuild's is its splat's

### plain_of

```mach
pub fun plain_of(op: Opcode) opt[Opcode]
```

the plain opcode a words form stands for, none for an opcode that is no words form

### marks

```mach
pub fun marks(op: Opcode) bool
```

whether an opcode marks where a slot's storage begins or ends, `slot.begin` or `slot.end`

### rows

```mach
pub fun rows() u32
```

the number of rows in the table

### at

```mach
pub fun at(op: Opcode) opt[*Row]
```

the row an opcode names, as itself, whose address is its identity

| Parameter | |
| :--- | :--- |
| `op` | the opcode |
| **returns** | its row, or none when op names no row |

### named

```mach
pub fun named(name: View) opt[Opcode]
```

the opcode whose row an operation's name is, as the table spells it

| Parameter | |
| :--- | :--- |
| `name` | the operation's name |
| **returns** | its opcode, whose row at answers, or none when no row has the name |

