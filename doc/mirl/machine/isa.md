[mirl](../README.md) / [machine](README.md) / **isa**

# mirl.machine.isa

the record of one instruction set mirl carries, and a registry of them

a record joins masc's set to everything mirl writes for it: the selection
table, the frame code, the moves between locations, the loops, the
memory-backed classes, how it establishes its configuration state and the
short forms, zeroing, joined, tested, clearing and encoding rows it writes
once registers are allocated, and the register state its convention wants
clean at a call and a return. the registry is data
the caller hands in, so the selection engine, the compilation, the hand-over
and the machine text read the record of a set and never name a set, a table
or a registry of their own. a second set is a second record of the registry
the target family states.

Source: [`src/machine/isa.mach`](../../../src/machine/isa.mach)

Uses types from [`mirl.machine.copy.move`](copy/move.md).

| Type | | |
| :--- | :--- | :--- |
| [`Isa`](#isa) | `rec` | one carried instruction set |
| [`Short`](#short) | `rec` | a row an instruction is handed to masc in, in place of the row selection chose, when the registers allocation gave it are the ones the short row fixes, as x86's `cmp al, imm8`, which masc reads back from its text as 3C ib where 80 /7 ib was written |
| [`Shorts`](#shorts) | `rec` | shorts as a pointer to static shorts and a count |
| [`Zeroing`](#zeroing) | `rec` | a row an instruction of a register and zero is written in once the register is allocated, its register operands all that register: x86's `xor eax, eax` for `mov eax, 0`, two bytes where the move takes five, `test rax, rax` for `cmp rax, 0`, `xorps xmm0, xmm0` for a load of a float zero from read-only data and `vpxor ymm0, ymm0, ymm0` for a load of a ymm zero |
| [`Zeroings`](#zeroings) | `rec` | zeroings as a pointer to static zeroings and a count |
| [`Joining`](#joining) | `rec` | a copy and the row after it that reads and writes the copy's destination, written once registers are allocated as one row of three operands whose address sums the copy's source and the second row's other operand, as x86's `mov rcx, rax` and `add rcx, 8` as `lea rcx, [rax + 8]` |
| [`Joinings`](#joinings) | `rec` | joinings as a pointer to static joinings and a count |
| [`Pairing`](#pairing) | `rec` | two loads, or two stores, of one row at one base whose offsets are one access apart, written before allocation as one row that moves both registers, as aarch64's `ldr q0, [x1, #16]` and `ldr q1, [x1, #32]` as `ldp q0, q1, [x1, #16]` |
| [`Pairings`](#pairings) | `rec` | pairings as a pointer to static pairings and a count |
| [`Offsetting`](#offsetting) | `rec` | a row of one access that takes the low half of a symbol's address as its offset |
| [`LowPart`](#lowpart) | `rec` | a symbol's address as a set forms it in two halves, one row writing the high half and one adding the low half to it |
| [`LowParts`](#lowparts) | `rec` | low parts as a pointer to static low parts and a count |
| [`Testing`](#testing) | `rec` | an operation whose rows leave flags as a test of their result would, so the test after one of them of the register it writes against itself is dropped once registers are allocated, as x86's `and rax, 15` or `and rax, qword ptr [rdi]` before `test rax, rax` |
| [`Testings`](#testings) | `rec` | testings as a pointer to static testings and a count |
| [`Clearing`](#clearing) | `rec` | a whole write of a register right before a row that merges into it, its write of some bits of the register reading the rest, written once registers are allocated as a row of that register at both operands that writes it whole: x86's `movd xmm0, eax` before `cvtsi2ss xmm0, eax` as `xorps xmm0, xmm0`, which reads no general register |
| [`Clearings`](#clearings) | `rec` | clearings as a pointer to static clearings and a count |
| [`Part`](#part) | `tag` | what an operand of an encoding's row takes from the instruction it replaces |
| [`Parts`](#parts) | `rec` | parts as a pointer to static parts and a count |
| [`Encoding`](#encoding) | `rec` | a row an instruction is written in once registers are allocated, in place of the row the selection, the frame or the moves chose, where the build admits it: x86's vex form of each sse instruction, so a build with avx runs no instruction of legacy encoding beside vex ones |
| [`Encodings`](#encodings) | `rec` | encodings as a pointer to static encodings and a count |
| [`Cleaning`](#cleaning) | `rec` | a state of the register file that the calling convention wants clean at every call and return and that some instructions run slowly beside while it is dirty, made dirty by an instruction naming a register of its classes and made clean by one row: x86's upper halves of the ymm and zmm registers, which vzeroupper clears, both sysv and win64 expecting them clean across a call |
| [`Relaxing`](#relaxing) | `rec` | the settings of a set's assembler mode under which the linker may relax its code or may not, which a build's relax option chooses between |
| [`Isas`](#isas) | `rec` | a registry of records as a pointer to static records and a count |

| Functions | |
| :--- | :--- |
| [`of`](#of) | the record of masc's set in a registry, none when the registry carries none |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NO_SHORTS` | `Shorts` | `Shorts{...}` | no shorts |
| `NO_ZEROINGS` | `Zeroings` | `Zeroings{...}` | no zeroings |
| `NO_JOININGS` | `Joinings` | `Joinings{...}` | no joinings |
| `NO_PAIRINGS` | `Pairings` | `Pairings{...}` | no pairings |
| `NO_LOW_PARTS` | `LowParts` | `LowParts{...}` | no low parts |
| `NO_TESTINGS` | `Testings` | `Testings{...}` | no testings |
| `NO_CLEARINGS` | `Clearings` | `Clearings{...}` | no clearings |
| `NO_ENCODINGS` | `Encodings` | `Encodings{...}` | no encodings |

## Types

### Isa

```mach
pub rec Isa {
    set:       *masc.core.set.Set;
    table:     *Table;
    frame:     *Code;
    moves:     *mirl.machine.copy.move.Table;
    loops:     Loops;
    memories:  Slice[Memory];
    state:     *StateRules;
    relax:     *Relaxing;
    shorts:    Shorts;
    zeroings:  Zeroings;
    joinings:  Joinings;
    pairings:  Pairings;
    testings:  Testings;
    lowparts:  LowParts;
    clearings: Clearings;
    encodings: Encodings;
    cleaning:  *Cleaning;
    longest:   u8;
    dispatch:  u32;
    line:      u32;
    tail:      u32;
    preferred: Slice[masc.core.register.Id];
    fan:       u32;
}
```

one carried instruction set

| Field | Type | |
| :--- | :--- | :--- |
| `set` | `*masc.core.set.Set` | masc's instruction set, as its registry holds it |
| `table` | `*Table` | the selection table for it |
| `frame` | `*Code` | the code of its frame moves |
| `moves` | `*mirl.machine.copy.move.Table` | its moves between locations |
| `loops` | `Loops` | its loops, each spelled by its name and kept to its constraint |
| `memories` | `Slice[Memory]` | the memory-backed register classes it supplies, each named, none for a set whose registers are all in its register file |
| `state` | `*StateRules` | how it establishes its configuration state, nil for a set with none |
| `relax` | `*Relaxing` | the assembler mode that lets the linker relax its code, nil for a set whose linker relaxes nothing |
| `shorts` | `Shorts` | the rows its instructions are written in once their registers are allocated, none for a set whose rows read back whatever registers they hold |
| `zeroings` | `Zeroings` | the rows an instruction of a register and zero is written in once its register is allocated, none for a set that has none |
| `joinings` | `Joinings` | the rows a copy and the row after it that reads and writes its destination are written in as one, none for a set that has none |
| `pairings` | `Pairings` | the rows two loads or two stores of adjacent memory at one base are written in as one, none for a set that has none |
| `testings` | `Testings` | the operations whose rows leave flags as the test after them would, none for a set that has none |
| `lowparts` | `LowParts` | the addresses of a symbol formed in two halves whose accesses take the low half as their offset, none for a set whose accesses name a symbol themselves |
| `clearings` | `Clearings` | the rows a whole write of a register before a row that merges into it is written in, none for a set that has none |
| `encodings` | `Encodings` | the rows an instruction is written in where the build admits them, none for a set that has none |
| `cleaning` | `*Cleaning` | the register state its convention wants clean at a call and a return, nil for a set with none |
| `longest` | `u8` | upper bound in bytes on one catalog instruction, including its prefixes, 0 if unknown. a compressed local branch must be able to widen back to its single uncompressed transfer |
| `dispatch` | `u32` | alignment of hot multiway dispatch loops, 0 for none |
| `line` | `u32` | the code line a hot innermost loop is kept within as few of as its length allows (`mirl.machine.layout.order`), 0 for a set that states none |
| `tail` | `u32` | the most instructions a block holds that layout copies into each block that jumps to it (`mirl.machine.layout.tail`), 0 for none |
| `preferred` | `Slice[masc.core.register.Id]` | the registers allocation tries before the others of their class, in the order it tries them, as the ones a set's short forms can name. the rest follow by location number |
| `fan` | `u32` | the most instructions the dispatch of a loop holds that layout copies into each block that returns to it (`mirl.machine.layout.dispatch`), 0 for none |

### Short

```mach
pub rec Short {
    long:  *masc.core.row.Row;
    short: *masc.core.row.Row;
}
```

a row an instruction is handed to masc in, in place of the row selection
chose, when the registers allocation gave it are the ones the short row
fixes, as x86's `cmp al, imm8`, which masc reads back from its text as 3C ib
where 80 /7 ib was written. selection runs before allocation and cannot
know the register, so the choice is the hand-over's. several shorts of one
long row are tried in the order masc's reader prefers them, and the first
whose fixed registers hold and whose requirement the view admits is taken

| Field | Type | |
| :--- | :--- | :--- |
| `long` | `*masc.core.row.Row` | the row selection writes, for any register |
| `short` | `*masc.core.row.Row` | the row of the same operands that fixes one or more of them to a register |

### Shorts

```mach
pub rec Shorts {
    at:  *Short;
    len: u32;
}
```

shorts as a pointer to static shorts and a count

### Zeroing

```mach
pub rec Zeroing {
    long:  *masc.core.row.Row;
    short: *masc.core.row.Row;
}
```

a row an instruction of a register and zero is written in once the register is
allocated, its register operands all that register: x86's `xor eax, eax`
for `mov eax, 0`, two bytes where the move takes five, `test rax, rax` for
`cmp rax, 0`, `xorps xmm0, xmm0` for a load of a float zero from read-only
data and `vpxor ymm0, ymm0, ymm0` for a load of a ymm zero. the zeroing states that the two leave every location both
leave defined the same. the rows may differ in what else they write or
leave unspecified, as xor writes the flags and the move does not, so the
zeroing stage (`mirl.machine.zero`) writes the row only where every location
the two leave unlike each other is dead, and only where the build admits it,
as vpxor of ymm registers needs avx2 where their load needs avx. selection runs before allocation,
when a register read at both operands would be a read of a value nothing
wrote, so the choice is that stage's

| Field | Type | |
| :--- | :--- | :--- |
| `long` | `*masc.core.row.Row` | the row selection writes, its register at operand 0 and zero at operand 1, an immediate or a memory operand |
| `short` | `*masc.core.row.Row` | the row of at most four registers that leaves what `long` does of zero when all are one register |

### Zeroings

```mach
pub rec Zeroings {
    at:  *Zeroing;
    len: u32;
}
```

zeroings as a pointer to static zeroings and a count

### Joining

```mach
pub rec Joining {
    copy:    *masc.core.row.Row;
    tied:    *masc.core.row.Row;
    joined:  *masc.core.row.Row;
    negated: bool;
    address: u16;
}
```

a copy and the row after it that reads and writes the copy's destination,
written once registers are allocated as one row of three operands whose
address sums the copy's source and the second row's other operand, as
x86's `mov rcx, rax` and `add rcx, 8` as `lea rcx, [rax + 8]`. the joining
states that the joined row leaves the destination as the two leave it
where the copy is at least as wide as the second row, the address
computing at the copy's width. the joined row writes less, as lea writes no
flags, so the fusing stage (`mirl.machine.fuse`) writes it only where every
location the two and the joined row leave unlike each other is dead. the
same joining joins the two the other way round, the second row and then a
copy of what it wrote, as `add edi, 1` and `mov rax, rdi` as
`lea eax, [rdi + 1]`

| Field | Type | |
| :--- | :--- | :--- |
| `copy` | `*masc.core.row.Row` | the copy, its destination at operand 0 and its source at operand 1 |
| `tied` | `*masc.core.row.Row` | the row after it, the destination at operand 0, read and written, and a register or an immediate at operand 1 |
| `joined` | `*masc.core.row.Row` | the row of the destination at operand 0 and an address at operand 1 |
| `negated` | `bool` | the immediate enters the address negated, as a subtraction's |
| `address` | `u16` | the register class whose register of the same number the address names |

### Joinings

```mach
pub rec Joinings {
    at:  *Joining;
    len: u32;
}
```

joinings as a pointer to static joinings and a count

### Pairing

```mach
pub rec Pairing {
    single: *masc.core.row.Row;
    pair:   *masc.core.row.Row;
    bytes:  i64;
    store:  bool;
}
```

two loads, or two stores, of one row at one base whose offsets are one access
apart, written before allocation as one row that moves both registers, as
aarch64's `ldr q0, [x1, #16]` and `ldr q1, [x1, #32]` as
`ldp q0, q1, [x1, #16]`. the pairing stage (`mirl.machine.pair`) writes
the pair only where its offset fits the pair row, which masc states, and
where nothing between the two touches the memory the later one is moved
ahead of or writes a register either reads

| Field | Type | |
| :--- | :--- | :--- |
| `single` | `*masc.core.row.Row` | the row of one access, its register at operand 0, its base at operand 1 and its offset in bytes at operand 2 |
| `pair` | `*masc.core.row.Row` | the row of two, the registers at operands 0 and 1, the one at the lower address first, the base at operand 2 and the lower offset in bytes at operand 3 |
| `bytes` | `i64` | the bytes one access moves |
| `store` | `bool` | the accesses store, and load otherwise |

### Pairings

```mach
pub rec Pairings {
    at:  *Pairing;
    len: u32;
}
```

pairings as a pointer to static pairings and a count

### Offsetting

```mach
pub rec Offsetting {
    access: *masc.core.row.Row;
    kind:   *mink.model.reloc.Kind;
}
```

a row of one access that takes the low half of a symbol's address as its offset

| Field | Type | |
| :--- | :--- | :--- |
| `access` | `*masc.core.row.Row` | the row, whose effect states one access, the operand its address is in and the immediate forming it |
| `kind` | `*mink.model.reloc.Kind` | the kind that immediate names the symbol, or the high half's label, by |

### LowPart

```mach
pub rec LowPart {
    high:     *masc.core.row.Row;
    names:    *mink.model.reloc.Kind;
    add:      *masc.core.row.Row;
    by:       *mink.model.reloc.Kind;
    accesses: *Offsetting;
    len:      u32;
}
```

a symbol's address as a set forms it in two halves, one row writing the high half and one adding the low half to
it. an access at the sum takes the low half as its offset instead, which leaves the sum unformed
(`mirl.machine.lowpart`)

| Field | Type | |
| :--- | :--- | :--- |
| `high` | `*masc.core.row.Row` | the row of the high half, its register at operand 0 and the symbol at operand 1 |
| `names` | `*mink.model.reloc.Kind` | the kind the high half names the symbol by |
| `add` | `*masc.core.row.Row` | the row that adds the low half, the sum at operand 0, the high half at operand 1 and the low half at operand 2 |
| `by` | `*mink.model.reloc.Kind` | the kind the add names the low half by, as a symbol or as the label of the high half |
| `accesses` | `*Offsetting` | the rows that take the low half as their offset |
| `len` | `u32` | how many there are |

### LowParts

```mach
pub rec LowParts {
    at:  *LowPart;
    len: u32;
}
```

low parts as a pointer to static low parts and a count

### Testing

```mach
pub rec Testing {
    operation: str;
    test:      *masc.core.row.Row;
    same:      Slice[masc.core.register.Id];
}
```

an operation whose rows leave flags as a test of their result would, so the
test after one of them of the register it writes against itself is dropped
once registers are allocated, as x86's `and rax, 15` or
`and rax, qword ptr [rdi]` before `test rax, rax`. the testing names the
operation by its rows' mnemonic, so it holds of every form of the operation,
whatever its sources, and states the flags it leaves as `test` leaves them
of the same register. a row of the operation stands only where masc's
footprint of it leaves each of those flags defined, so a form that writes
no flags is never taken for one that does, and the fusing stage
(`mirl.machine.fuse`) drops the test only where every other flag the test
leaves defined is dead after it

| Field | Type | |
| :--- | :--- | :--- |
| `operation` | `str` | the mnemonic of the operation's rows, each with its result at operand 0 |
| `test` | `*masc.core.row.Row` | the test, the register at both operands, the register file naming the width it reads |
| `same` | `Slice[masc.core.register.Id]` | the flags the operation leaves as `test` does |

### Testings

```mach
pub rec Testings {
    at:  *Testing;
    len: u32;
}
```

testings as a pointer to static testings and a count

### Clearing

```mach
pub rec Clearing {
    write: *masc.core.row.Row;
    merge: *masc.core.row.Row;
    clear: *masc.core.row.Row;
}
```

a whole write of a register right before a row that merges into it, its
write of some bits of the register reading the rest, written once registers
are allocated as a row of that register at both operands that writes it
whole: x86's `movd xmm0, eax` before `cvtsi2ss xmm0, eax` as `xorps xmm0,
xmm0`, which reads no general register. the write stands there only to
define the bits the merge keeps, as mirl writes no result in part. the
clearing states that the write and the clear row leave the register unlike
only in bits the merge writes, so the merge leaves it the same after
either. the fusing stage (`mirl.machine.fuse`) writes the clear row only
where the merge reads the register at operand 0 alone and every other
location the write and the clear row leave unlike is dead. selection runs
before allocation, when a register read at both operands would be a read
of a value nothing wrote, so the choice is that stage's

| Field | Type | |
| :--- | :--- | :--- |
| `write` | `*masc.core.row.Row` | the whole write, its register at operand 0 |
| `merge` | `*masc.core.row.Row` | the row after it, the same register at operand 0, read and written |
| `clear` | `*masc.core.row.Row` | the row of two registers that writes the register whole when both are one register |

### Clearings

```mach
pub rec Clearings {
    at:  *Clearing;
    len: u32;
}
```

clearings as a pointer to static clearings and a count

### Part

```mach
pub tag Part: u8 {
    written: u8;
    read:    u8;
    literal: i64;
}
```

what an operand of an encoding's row takes from the instruction it replaces

| Case | Payload | |
| :--- | :--- | :--- |
| `written` | `u8` | the operand at this position as written: the destination of a tie, the operand itself otherwise |
| `read` | `u8` | the operand at this position as read: the source of a tie, the operand itself otherwise |
| `literal` | `i64` | this immediate |

### Parts

```mach
pub rec Parts {
    at:  *Part;
    len: u32;
}
```

parts as a pointer to static parts and a count

### Encoding

```mach
pub rec Encoding {
    from:  *masc.core.row.Row;
    to:    *masc.core.row.Row;
    parts: Parts;
}
```

a row an instruction is written in once registers are allocated, in place of
the row the selection, the frame or the moves chose, where the build admits
it: x86's vex form of each sse instruction, so a build with avx runs no
instruction of legacy encoding beside vex ones. the encoding states that the
two leave every bit of every location the instruction's value takes the same,
as vex writes the bits of a ymm register above its xmm register zero where
sse keeps them, which no value held there reads (`mirl.machine.function.virtual`).
a vex form reads its first source apart from its destination, so a tie of
the first is split into the operand written and the operand read, which
selection does as it makes the instruction, before allocation places the
tie (`mirl.machine.select.engine`), but for a merge a clearing names. several
encodings of one row are tried in order, and the first whose row the build
admits is taken, but in a function that requires constant time one whose
row's timing depends on an input the first row's does not
(`mirl.machine.encode`). the encoding stage writes every instruction
selection, the frame, the moves and the stages after them made, so a choice
of encoding is made once, there

| Field | Type | |
| :--- | :--- | :--- |
| `from` | `*masc.core.row.Row` | the row an instruction is made in |
| `to` | `*masc.core.row.Row` | the row it is written in |
| `parts` | `Parts` | what each operand of `to` takes, in order |

### Encodings

```mach
pub rec Encodings {
    at:  *Encoding;
    len: u32;
}
```

encodings as a pointer to static encodings and a count

### Cleaning

```mach
pub rec Cleaning {
    dirty: Slice[*masc.core.register.Class];
    clean: *masc.core.row.Row;
    slow:  fun(*masc.core.row.Row) bool;
}
```

a state of the register file that the calling convention wants clean at
every call and return and that some instructions run slowly beside while
it is dirty, made dirty by an instruction naming a register of its classes
and made clean by one row: x86's upper halves of the ymm and zmm registers,
which vzeroupper clears, both sysv and win64 expecting them clean across a
call. the cleaning stage (`mirl.machine.clean`) writes the row before a
call, a return and a slow instruction wherever the state may be dirty and no
register of the classes holds a value the row would clear

| Field | Type | |
| :--- | :--- | :--- |
| `dirty` | `Slice[*masc.core.register.Class]` | the classes whose registers leave the state dirty, by the handle masc publishes for each |
| `clean` | `*masc.core.row.Row` | the row that makes it clean, of no operands |
| `slow` | `fun(*masc.core.row.Row) bool` | whether an instruction of a row runs slowly while the state is dirty, as one of legacy sse encoding does |

### Relaxing

```mach
pub rec Relaxing {
    on:  masc.core.mode.Setting;
    off: masc.core.mode.Setting;
}
```

the settings of a set's assembler mode under which the linker may relax its
code or may not, which a build's relax option chooses between

| Field | Type | |
| :--- | :--- | :--- |
| `on` | `masc.core.mode.Setting` | the linker may relax it, so masc marks each relocation it may resize |
| `off` | `masc.core.mode.Setting` | the linker may not, so masc writes no relaxation marker |

### Isas

```mach
pub rec Isas {
    at:  *Isa;
    len: u32;
}
```

a registry of records as a pointer to static records and a count

## Functions

### of

```mach
pub fun of(r: *Isas, s: *masc.core.set.Set) opt[*Isa]
```

the record of masc's set in a registry, none when the registry carries none

| Parameter | |
| :--- | :--- |
| `r` | the registry |
| `s` | the set, as masc's registry finds it for the target's architecture |
| **returns** | the record whose set it is |

