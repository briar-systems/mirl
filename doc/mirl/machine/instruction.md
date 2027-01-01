[mirl](../README.md) / [machine](README.md) / **instruction**

# mirl.machine.instruction

machine instructions: an opcode, its operands and the metadata it came with

a row opcode is a row of masc's catalog for the target, and everything an
operand position admits, its register classes, its fixed register and its
role, is read from that row. a pseudo opcode is a row of the pseudo table. a
loop opcode is a target's loop, whose operands are registers its steps'
rows admit wherever they stand and immediates at its parameters.
an instruction is checked against its opcode's row when it is made, so a
tied operand stands only where the row reads and writes one register, and
its two halves are one location once both are assigned. a virtual register
stands at a row's register position of its own class or of a class the
storage model views within its own, as a position of a 32-bit class names a
value of the 64-bit class it lies in, and names the register of the view within its location once it has
one, so no move is made between the views of one value. a virtual register
of a tuple class stands alike at a position admitting the tuple's members,
as a risc-v vector group of two at vadd.vv under m2, and names the first
member of its location, and masc reads a tuple there as that member. a copy
or a parallel copy names any member of a virtual register of a tuple class,
a member operand, and reads or writes that member of its location, so a pair
is made from its words and taken apart into them by copies.

an instruction states the vector state it runs under when the groups or
element widths of a row it stands for turn on one, which decides how many
registers each of its operands' groups covers, and only then: masc's
grouping of the row with no state answers whether it needs one. the state
narrows an operand's role as well, where the row's role rules turn on it, as
a risc-v vector destination only written under a tail agnostic vtype, and
`stated_role` is the one read of it. a read masc holds only under a state
value (`operand.Held`) of an operand the row also writes is the write
merging the register's old bits above its result, as an aarch64 scalar float
destination under FPCR.NEP, so it reads no bit of the value written, under
any state: `stated_role` leaves it out, and a value wider than the write is
read by the view rule as any other partial write (`live.partly`).

Source: [`src/machine/instruction.mach`](../../../src/machine/instruction.mach)

Uses types from [`mirl.machine.loop.row`](loop/row.md), [`mirl.machine.operand`](operand.md), [`mirl.machine.storage`](storage.md), [`mirl.machine.vstate`](vstate.md).

| Type | | |
| :--- | :--- | :--- |
| [`Opcode`](#opcode) | `tag` | an opcode |
| [`Implicit`](#implicit) | `rec` | a location an instruction reads or writes beyond its operands and its row, as a call reads the registers its arguments travel in and writes the ones its results come back in |
| [`InstructionData`](#instructiondata) | `rec` | one instruction |
| [`Context`](#context) | `rec` | what an instruction is checked against |
| [`Error`](#error) | `rec` | why an instruction was refused |
| [`Places`](#places) | `rec` | the blocks a loop's steps name: its body, the block after the body, and where its jump goes |
| [`Half`](#half) | `def` | which half of a tied operand masc reads as its value |
| [`Room`](#room) | `rec` | the storage values_of fills, 3.4 KB, which whoever asks of instruction after instruction holds once rather than zero at each one |
| [`Undecided`](#undecided) | `rec` | an instruction whose control or footprint masc cannot answer, as a rule of its row testing an operand that names no register yet |
| [`Through`](#through) | `tag` | how a position names the location of a virtual register of a class it does not admit |
| [`Viewing`](#viewing) | `rec` | a view an operand position takes of a virtual register's class |

| Functions | |
| :--- | :--- |
| [`early`](#early) | whether an opcode writes before it has read all it reads, as a loop does, whose body runs again after it writes, and an inline block, whose instructions may write a register before a later one reads a name, so its writes take its use slot |
| [`rows_in`](#rows_in) | how many rows of masc's catalog an opcode stands for: a row one, a pseudo none and a loop each of its steps |
| [`row_in`](#row_in) | the k-th row an opcode stands for, below `rows_in` |
| [`step_operands`](#step_operands) | the operands of a step of a loop, one per position of its row, written to `out`, which holds mo.MAX_OPERANDS: the loop's operand where the step names one, through the view the position takes of it once it is a register of `file`, an immediate for a literal or a formula of the loop's parameters, a fixed register, and a block of `p` where the step names one |
| [`operands_in`](#operands_in) | the operands the k-th row an opcode stands for takes, below `rows_in`: an instruction's own for a row, and a loop's step's, its blocks unplaced |
| [`names`](#names) | whether position `p` of the k-th row an opcode stands for, below `rows_in`, takes its operand `at`: the same position of a row, and a loop's step's position that names the loop's operand |
| [`file_of`](#file_of) | the register file of a set, nil for a set with none |
| [`rows_of`](#rows_of) | the catalog rows of a set, none for a set with none |
| [`fixed`](#fixed) | the register a row opcode fixes operand `at` to, which masc states, or for a loop the register the first of its steps that fixes the operand fixes it to |
| [`located`](#located) | the value masc reads of a location at a register position, none for a cell |
| [`value_of`](#value_of) | the value masc reads of operand `o` at row operand `ro`: a register it names, a constant as the kind its position states, an immediate, an enumerant or a condition, an address all of whose registers are assigned, and none for a virtual register, a list or anything else, which masc takes as not chosen yet |
| [`address_value`](#address_value) | the value masc reads of an address, none while one of its registers is virtual or a cell or its base is a frame slot, which the lowering of copies places |
| [`list_value`](#list_value) | the value masc reads of a list at list position `l` of `file`, its members written to `room`: each from the first by masc's step, wrapping within the member range as masc's span states |
| [`value_in`](#value_in) | the value masc reads of operand `o` at row operand `ro`, as value_of, a tied operand being its half `half` |
| [`values_of`](#values_of) | the values masc reads of the operands of an instruction of row `r` of `file`, one per operand of the row, written to `out`, which holds VALUES, the members of its lists after them |
| [`halves_of`](#halves_of) | the values of values_of, each tied operand its half `half` |
| [`footprint_values`](#footprint_values) | the values for masc's footprint only, with each assigned address register even before frame placement or assignment of the others |
| [`leaves`](#leaves) | whether a jump of control `c`, instruction `d`, leaves its function by itself: its target is a symbol, or it is a tail call's (`mirl.ir.metadata.Flags.tail`), whose target a register may hold, as a jump table's jump through a register stays within the function and is no tail call's |
| [`leaves_through`](#leaves_through) | whether a jump leaves through the register a transfer relocation just set |
| [`calls_through`](#calls_through) | whether a call and its preceding relocation form one instruction sequence |
| [`transfer`](#transfer) | how an instruction transfers control, its row's control under the rules its operand values meet |
| [`role`](#role) | how an instruction of `count` operands uses operand `at` |
| [`stated_role`](#stated_role) | how instruction `d` of set `s` uses operand `at` under the configuration state it states: the role its row's role rules give it for that state and its operand values (`core_config.role`), else its row's, and as `role` reads it for any other opcode |
| [`fits`](#fits) | whether a constant stands at operand `at` of an opcode, read from its row: an immediate it represents, or a member of an enumerant or condition |
| [`vector_room`](#vector_room) | the most bits of a vector register position `at` of an opcode has room for: the widest class of `file` it admits, zero where it admits none |
| [`optional`](#optional) | whether operand position `at` of an opcode's row takes one operand or none, where an absent operand may stand |
| [`accesses_memory`](#accesses_memory) | whether row `r` may access memory in a role of `want`, through an operand that names the memory or by an access its effect states |
| [`fits_address`](#fits_address) | whether an address of a scale, a displacement and a mode stands at memory position `at` of an opcode's row, as far as those parts decide: its scale one the position admits, its mode one of its forms, and a symbol where its displacement takes a fixup or else a displacement it represents once extended to the `address` bits of the address it is added into |
| [`member_class`](#member_class) | the class of the members of tuple class `k` of `file`, its first member's class, none for a class of single registers or of fixed tuples, which no operand admits |
| [`viewed_in`](#viewed_in) | the register a viewing names within register `whole` of `file`, none when `whole` holds none |
| [`member_viewing`](#member_viewing) | the viewing member `index` of a virtual register of class `k` of `file` is, none where `k` is no tuple class an operand admits or has no such member |
| [`arity_of`](#arity_of) | how many members a tuple class `k` of `file` has, 0 for any other class |
| [`viewing`](#viewing-1) | the view position `at` of an opcode takes of a virtual register of class `k` it names, none where it admits the class itself, admits no view of it, or is no register position of a row or of an inline block: a pseudo's and a loop's positions take no view, as a loop holds each operand whole and its steps view it once it is a register (`step_operands`) |
| [`reached`](#reached) | the low bits of a virtual register of class `k` that position `at` of an opcode reaches through its view of the class, as the 32 of `cmp eax, ecx` in a 64-bit register, 0 for the class's whole register, where it names that or a member of it, where its view lies above the bottom of the register or scales, and at a position that takes no view, as a copy's |
| [`whole`](#whole) | whether register position `at` of an opcode names a register of class `index` whole: the position admits that class itself, not a view of it or a member, and a write there fills the class's `bits` |
| [`formula`](#formula) | the immediate a formula of a loop gives of the loop's parameters |
| [`block_calls`](#block_calls) | whether instruction `d` is an inline block that calls, whose callee writes the registers its convention clobbers |
| [`check`](#check) | check an instruction against its opcode's row |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NO_LABEL` | `u32` | `0xffffffff` | the label of an instruction no partner operand names |
| `NO_OPERAND` | `u32` | `0xffffffff` | the operand a refusal names when it names none |
| `FOREIGN_ROW` | `str` | `"row not in the target's catalog"` | the facts an instruction is refused for not holding, as `Error.what` words them |
| `UNKNOWN_PSEUDO` | `str` | `"pseudo not in the pseudo table"` |  |
| `COUNT` | `str` | `"operand count differs from the row's"` |  |
| `SHAPE` | `str` | `"operand of a kind its position does not admit"` |  |
| `CLASS` | `str` | `"register of a class its position does not admit"` |  |
| `RANGE` | `str` | `"value outside what its position admits"` |  |
| `FIXED` | `str` | `"register other than the one its row fixes"` |  |
| `TIED_ROLE` | `str` | `"tied operand where the row does not read and write one register"` |  |
| `UNTIED` | `str` | `"tied operand whose halves are different locations"` |  |
| `UNKNOWN_VIRTUAL` | `str` | `"virtual register the function does not have"` |  |
| `UNKNOWN_REGISTER` | `str` | `"register the register file does not have"` |  |
| `UNFILED_REGISTER` | `str` | `"register of a set with no register file"` |  |
| `UNKNOWN_SLOT` | `str` | `"frame slot the function does not have"` |  |
| `UNKNOWN_BLOCK` | `str` | `"block the function does not have"` |  |
| `UNKNOWN_INSTRUCTION` | `str` | `"instruction the function does not have"` |  |
| `NO_KIND` | `str` | `"symbol with no relocation kind"` |  |
| `UNREAD_STATE` | `str` | `"vector state on an instruction whose row's groups turn on none"` |  |
| `UNSTATED` | `str` | `"operand whose groups turn on a vector state the instruction does not state"` |  |
| `LOOP_REGISTER` | `str` | `"register a loop writes that it also names at another position"` |  |
| `LISTED` | `str` | `"lists holding more members than one instruction keeps room for"` |  |
| `UNPLACED` | `Places` | `Places{...}` | the places of a loop asked before it is expanded, which name no block of the function and so give masc no value |
| `DEST` | `Half` | `0` |  |
| `SOURCE` | `Half` | `1` |  |
| `MOST_MEMBERS` | `u32` | `32` | the most members the lists of one instruction hold together, which the values of its operands keep room for |
| `VALUES` | `u32` | `mo.MAX_OPERANDS + MOST_MEMBERS` | the values masc reads of one instruction's operands, one per operand of its row and the members of its lists after them |

## Types

### Opcode

```mach
pub tag Opcode: u8 {
    row:    *masc.core.row.Row;
    pseudo: Pseudo;
    loop:   *mirl.machine.loop.row.Loop;
    inline: *Inline;
}
```

an opcode

| Case | Payload | |
| :--- | :--- | :--- |
| `row` | `*masc.core.row.Row` | a row of masc's catalog for the target |
| `pseudo` | `Pseudo` | a target-neutral pseudo-instruction |
| `loop` | `*mirl.machine.loop.row.Loop` | a target's loop, expanded into its steps after allocation |
| `inline` | `*Inline` | an inline assembly block masc parsed, encoded by masc after allocation |

### Implicit

```mach
pub rec Implicit {
    location: Physical;
    write:    bool;
}
```

a location an instruction reads or writes beyond its operands and its row,
as a call reads the registers its arguments travel in and writes the ones
its results come back in

| Field | Type | |
| :--- | :--- | :--- |
| `location` | `Physical` | the location |
| `write` | `bool` | it is written, read otherwise |

### InstructionData

```mach
pub rec InstructionData {
    opcode:       Opcode;
    operands:     Slice[Operand];
    metadata:     Metadata;
    declassifies: bool;
    implicit:     Slice[Implicit];
    label:        u32;
    state:        opt[mirl.machine.vstate.State];
    places:       Slice[Placed];
}
```

one instruction

| Field | Type | |
| :--- | :--- | :--- |
| `opcode` | `Opcode` | its opcode |
| `operands` | `Slice[Operand]` | one per operand position of its opcode's row, in order |
| `metadata` | `Metadata` | the metadata record of the ir instruction it came from |
| `declassifies` | `bool` | it came from an ir instruction whose row declassifies, or from a pattern that covers one, so it is a barrier that secrecy ends at and is never merged, moved or removed as a plain copy. a conditional branch so marked reads what it tests as public, a declassify point of the walk (`mirl.machine.emit.timed`) |
| `implicit` | `Slice[Implicit]` | the locations it reads and writes beyond its operands and row, reads first |
| `label` | `u32` | the label a partner operand names it by, NO_LABEL for none |
| `state` | `opt[mirl.machine.vstate.State]` | the vector state it runs under, none when it states none |
| `places` | `Slice[Placed]` | where the pieces of the call it makes travel, its arguments' and then its results', as the abi legalisation placed them, empty for an instruction that makes no call |

### Context

```mach
pub rec Context {
    set:      *masc.core.set.Set;
    virtuals: Slice[Class];
    slots:    u32;
    blocks:   u32;
}
```

what an instruction is checked against

| Field | Type | |
| :--- | :--- | :--- |
| `set` | `*masc.core.set.Set` | the target's instruction set, whose register file and catalog rows an instruction stands against |
| `virtuals` | `Slice[Class]` | the class of each virtual register |
| `slots` | `u32` | how many frame slots there are |
| `blocks` | `u32` | how many blocks there are |

### Error

```mach
pub rec Error {
    operand: u32;
    what:    str;
}
```

why an instruction was refused

| Field | Type | |
| :--- | :--- | :--- |
| `operand` | `u32` | the operand position, NO_OPERAND for the instruction as a whole |
| `what` | `str` | the fact that does not hold |

### Places

```mach
pub rec Places {
    head:   Block;
    exit:   Block;
    target: Block;
}
```

the blocks a loop's steps name: its body, the block after the body, and
where its jump goes

### Half

```mach
pub def Half: u8
```

which half of a tied operand masc reads as its value

| Field | Type | |
| :--- | :--- | :--- |
| `DEST` |  | the register it writes, which its constraints and its encoding read |
| `SOURCE` |  | the register it reads, which holds the value it reads |

### Room

```mach
pub rec Room {
    values: [VALUES]masc.core.operand.Value;
}
```

the storage values_of fills, 3.4 KB, which whoever asks of instruction after instruction holds once rather than
zero at each one

| Field | Type | |
| :--- | :--- | :--- |
| `values` | `[VALUES]masc.core.operand.Value` | the values of one instruction's operands and the members of their lists |

### Undecided

```mach
pub rec Undecided {
    instruction: Instruction;
    why:         masc.core.query.Undecided;
}
```

an instruction whose control or footprint masc cannot answer, as a rule
of its row testing an operand that names no register yet

| Field | Type | |
| :--- | :--- | :--- |
| `instruction` | `Instruction` | the instruction |
| `why` | `masc.core.query.Undecided` | why masc leaves it undecided |

### Through

```mach
pub tag Through: u8 {
    view:   mirl.machine.storage.View;
    member: u8;
}
```

how a position names the location of a virtual register of a class it does
not admit

| Case | Payload | |
| :--- | :--- | :--- |
| `view` | `mirl.machine.storage.View` | the register of a view of the class within it, as storage.view states the view |
| `member` | `u8` | this member of the tuple it is, in the order its class states: the first where a position admits the tuple's members alone, as risc-v's vadd.vv under m2 names a group of two by its first register, which masc's constraint.group_class names the tuple class of, and the one a member operand names at a copy |

### Viewing

```mach
pub rec Viewing {
    class:   u16;
    through: Through;
}
```

a view an operand position takes of a virtual register's class

| Field | Type | |
| :--- | :--- | :--- |
| `class` | `u16` | the class of the position the view is, listed by the position |
| `through` | `Through` | how the register of that class lies within a register of the virtual's class |

## Functions

### early

```mach
pub fun early(op: Opcode) bool
```

whether an opcode writes before it has read all it reads, as a loop does,
whose body runs again after it writes, and an inline block, whose
instructions may write a register before a later one reads a name, so its
writes take its use slot

### rows_in

```mach
pub fun rows_in(op: Opcode) u32
```

how many rows of masc's catalog an opcode stands for: a row one, a pseudo
none and a loop each of its steps

### row_in

```mach
pub fun row_in(op: Opcode, k: u32) *masc.core.row.Row
```

the k-th row an opcode stands for, below `rows_in`

### step_operands

```mach
pub fun step_operands(file: *masc.core.register.File, s: *mirl.machine.loop.row.Step, operands: Slice[Operand], p: Places, out: *Operand) Slice[Operand]
```

the operands of a step of a loop, one per position of its row, written to
`out`, which holds mo.MAX_OPERANDS: the loop's operand where the step
names one, through the view the position takes of it once it is a register
of `file`, an immediate for a literal or a formula of the loop's
parameters, a fixed register, and a block of `p` where the step names one

### operands_in

```mach
pub fun operands_in(file: *masc.core.register.File, op: Opcode, k: u32, operands: Slice[Operand], out: *Operand) Slice[Operand]
```

the operands the k-th row an opcode stands for takes, below `rows_in`: an
instruction's own for a row, and a loop's step's, its blocks unplaced

### names

```mach
pub fun names(op: Opcode, k: u32, p: u32, at: u32) bool
```

whether position `p` of the k-th row an opcode stands for, below `rows_in`,
takes its operand `at`: the same position of a row, and a loop's step's
position that names the loop's operand

### file_of

```mach
pub fun file_of(s: *masc.core.set.Set) *masc.core.register.File
```

the register file of a set, nil for a set with none

### rows_of

```mach
pub fun rows_of(s: *masc.core.set.Set) masc.core.row.Rows
```

the catalog rows of a set, none for a set with none

### fixed

```mach
pub fun fixed(s: *masc.core.set.Set, op: Opcode, at: u32) opt[masc.core.register.Id]
```

the register a row opcode fixes operand `at` to, which masc states, or for
a loop the register the first of its steps that fixes the operand fixes it to

| Parameter | |
| :--- | :--- |
| `s` | the set whose row it is |
| `op` | the opcode |
| `at` | the operand position |
| **returns** | the register, none when the position is not fixed or the opcode is a pseudo or an inline block |

### located

```mach
pub fun located(p: Physical) masc.core.operand.Value
```

the value masc reads of a location at a register position, none for a cell

### value_of

```mach
pub fun value_of(ro: *masc.core.operand.Operand, o: Operand) masc.core.operand.Value
```

the value masc reads of operand `o` at row operand `ro`: a register it
names, a constant as the kind its position states, an immediate, an
enumerant or a condition, an address all of whose registers are assigned,
and none for a virtual register, a list or anything else, which masc takes
as not chosen yet. a tied operand is its dest half

### address_value

```mach
pub fun address_value(a: mirl.machine.operand.Address) masc.core.operand.Value
```

the value masc reads of an address, none while one of its registers is
virtual or a cell or its base is a frame slot, which the lowering of copies
places. its symbol is the handover's, which binds the label, so a symbolic
address reads as one with no symbol

### list_value

```mach
pub fun list_value(file: *masc.core.register.File, l: *masc.core.operand.List, given: mirl.machine.operand.List, room: *masc.core.operand.Value) masc.core.operand.Value
```

the value masc reads of a list at list position `l` of `file`, its members
written to `room`: each from the first by masc's step, wrapping within the
member range as masc's span states. none while its first is virtual or a
cell, or it holds more members than MOST_MEMBERS

### value_in

```mach
pub fun value_in(ro: *masc.core.operand.Operand, o: Operand, half: Half) masc.core.operand.Value
```

the value masc reads of operand `o` at row operand `ro`, as value_of, a tied
operand being its half `half`

### values_of

```mach
pub fun values_of(file: *masc.core.register.File, r: *masc.core.row.Row, operands: Slice[Operand], out: *masc.core.operand.Value) masc.core.operand.Values
```

the values masc reads of the operands of an instruction of row `r` of
`file`, one per operand of the row, written to `out`, which holds VALUES,
the members of its lists after them

### halves_of

```mach
pub fun halves_of(file: *masc.core.register.File, r: *masc.core.row.Row, operands: Slice[Operand], half: Half, out: *masc.core.operand.Value) masc.core.operand.Values
```

the values of values_of, each tied operand its half `half`

### footprint_values

```mach
pub fun footprint_values(file: *masc.core.register.File, r: *masc.core.row.Row, operands: Slice[Operand], half: Half, out: *masc.core.operand.Value) masc.core.operand.Values
```

the values for masc's footprint only, with each assigned address register even before frame placement or
assignment of the others. a memory value here does not mean the address is complete

| Parameter | |
| :--- | :--- |
| `file` | the register file |
| `r` | the row |
| `operands` | its operands |
| `half` | the half of each tie to read |
| `out` | storage for VALUES values |
| **returns** | the values in `out`, as halves_of except for incomplete addresses |

### leaves

```mach
pub fun leaves(d: *InstructionData, c: masc.core.effect.Control) bool
```

whether a jump of control `c`, instruction `d`, leaves its function by itself: its target is a symbol, or it is a
tail call's (`mirl.ir.metadata.Flags.tail`), whose target a register may hold, as a jump table's jump through a
register stays within the function and is no tail call's

### leaves_through

```mach
pub fun leaves_through(file: *masc.core.register.File, head: *InstructionData, jump: *InstructionData) bool
```

whether a jump leaves through the register a transfer relocation just set

### calls_through

```mach
pub fun calls_through(file: *masc.core.register.File, head: *InstructionData, call: *InstructionData) bool
```

whether a call and its preceding relocation form one instruction sequence

### transfer

```mach
pub fun transfer(file: *masc.core.register.File, d: *InstructionData) masc.core.query.Answer[masc.core.effect.Control]
```

how an instruction transfers control, its row's control under the rules its
operand values meet. a pseudo falls through, and so does a loop, which
leaves by the block after its body, and an inline block comes back as it
states, since control that leaves it by a jump or a fault never comes back

| Parameter | |
| :--- | :--- |
| `file` | the register file the row's register rows index |
| `d` | the instruction |
| **returns** | its control, or the rule an operand with no register leaves open |

### role

```mach
pub fun role(op: Opcode, count: u32, at: u32) masc.core.operand.Role
```

how an instruction of `count` operands uses operand `at`

### stated_role

```mach
pub fun stated_role(s: *masc.core.set.Set, d: *InstructionData, at: u32) masc.core.operand.Role
```

how instruction `d` of set `s` uses operand `at` under the configuration
state it states: the role its row's role rules give it for that state and
its operand values (`core_config.role`), else its row's, and as `role` reads
it for any other opcode. a rule only narrows its row's role, so one that
turns on a state `d` does not state or a value not yet known (`placed_role`)
reads the row's, which holds under every state and value

### fits

```mach
pub fun fits(op: Opcode, at: u32, v: i64) bool
```

whether a constant stands at operand `at` of an opcode, read from its row:
an immediate it represents, or a member of an enumerant or condition. a
loop takes one at a parameter, whose formulas the check of the loop holds
to its steps' rows, and a pseudo any number at a position of a number

### vector_room

```mach
pub fun vector_room(file: *masc.core.register.File, op: Opcode, at: u32) opt[u64]
```

the most bits of a vector register position `at` of an opcode has room for:
the widest class of `file` it admits, zero where it admits none. none where
a class it admits scales with a slot, which the legalisation fits, as rvv's
groups, or where the position is no register of a row. selection takes a
vector at a position only where its bits fit, so a rule over the narrower
register of a file whose vector registers widen, as x86's xmm within ymm or
aarch64's d within v, never takes a wider vector through a view of it

### optional

```mach
pub fun optional(op: Opcode, at: u32) bool
```

whether operand position `at` of an opcode's row takes one operand or none, where an absent operand may stand

### accesses_memory

```mach
pub fun accesses_memory(r: *masc.core.row.Row, want: masc.core.operand.Role) bool
```

whether row `r` may access memory in a role of `want`, through an operand that names the memory or by an access its
effect states

### fits_address

```mach
pub fun fits_address(op: Opcode, at: u32, scale: u8, disp: i64, mode: masc.core.operand.Mode, symbolic: bool, address: u64) bool
```

whether an address of a scale, a displacement and a mode stands at memory
position `at` of an opcode's row, as far as those parts decide: its scale
one the position admits, its mode one of its forms, and a symbol where its
displacement takes a fixup or else a displacement it represents once
extended to the `address` bits of the address it is added into. its
registers are asked when the instruction is made

### member_class

```mach
pub fun member_class(file: *masc.core.register.File, k: u16) opt[u16]
```

the class of the members of tuple class `k` of `file`, its first member's
class, none for a class of single registers or of fixed tuples, which no
operand admits

### viewed_in

```mach
pub fun viewed_in(file: *masc.core.register.File, whole: masc.core.register.Id, w: Viewing) opt[masc.core.register.Id]
```

the register a viewing names within register `whole` of `file`, none when
`whole` holds none

### member_viewing

```mach
pub fun member_viewing(file: *masc.core.register.File, k: Class, index: u8) opt[Viewing]
```

the viewing member `index` of a virtual register of class `k` of `file` is,
none where `k` is no tuple class an operand admits or has no such member

### arity_of

```mach
pub fun arity_of(file: *masc.core.register.File, k: Class) u32
```

how many members a tuple class `k` of `file` has, 0 for any other class

### viewing

```mach
pub fun viewing(file: *masc.core.register.File, op: Opcode, at: u32, k: Class) opt[Viewing]
```

the view position `at` of an opcode takes of a virtual register of class
`k` it names, none where it admits the class itself, admits no view of it,
or is no register position of a row or of an inline block: a pseudo's and a
loop's positions take no view, as a loop holds each operand whole and its
steps view it once it is a register (`step_operands`). an inline block's
operand masc settled at a class viewed in the low bits of `k`'s takes that
view

### reached

```mach
pub fun reached(file: *masc.core.register.File, op: Opcode, at: u32, k: Class) u64
```

the low bits of a virtual register of class `k` that position `at` of an opcode reaches through its view of the class,
as the 32 of `cmp eax, ecx` in a 64-bit register, 0 for the class's whole register, where it names that or a member of
it, where its view lies above the bottom of the register or scales, and at a position that takes no view, as a copy's.
the width a row states for an operand says how many bits it names and not which, as `punpckhbw` reads the high 64 of
its source, so it is not asked

| Parameter | |
| :--- | :--- |
| `file` | the target's register file |
| `op` | the opcode |
| `at` | the position |
| `k` | the class of the register it names |
| **returns** | the bits, or 0 for the whole register |

### whole

```mach
pub fun whole(op: Opcode, at: u32, index: u16, bits: u64) bool
```

whether register position `at` of an opcode names a register of class
`index` whole: the position admits that class itself, not a view of it or a
member, and a write there fills the class's `bits`. this is the row's own
statement, so it holds on a target whose rows state no operand width

### formula

```mach
pub fun formula(f: mirl.machine.loop.row.Formula, operands: Slice[Operand]) i64
```

the immediate a formula of a loop gives of the loop's parameters

### block_calls

```mach
pub fun block_calls(d: *InstructionData) bool
```

whether instruction `d` is an inline block that calls, whose callee writes the registers its convention clobbers

### check

```mach
pub fun check(c: *Context, op: Opcode, operands: Slice[Operand], state: opt[mirl.machine.vstate.State]) err[Error]
```

check an instruction against its opcode's row

| Parameter | |
| :--- | :--- |
| `c` | what it is checked against |
| `op` | the opcode |
| `operands` | the operands |
| `state` | the vector state it runs under, none when it states none |
| **returns** | ok, or the first operand that does not stand where it is |

