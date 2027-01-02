[mirl](../README.md) / [machine](README.md) / **function**

# mirl.machine.function

machine functions: blocks, instructions, virtual registers and frame slots

a function is made for one instruction set of masc, the target's, whose
register file and catalog rows every instruction is checked against when it
is appended to a checked function. an unchecked one, as an unchecked
compilation makes, appends as given, since its passes make only what
stands. its first block is its entry.

Source: [`src/machine/function.mach`](../../../src/machine/function.mach)

Uses types from [`mirl.machine.instruction`](instruction.md), [`mirl.machine.vstate`](vstate.md).

| Type | | |
| :--- | :--- | :--- |
| [`Argued`](#argued) | `rec` | an offset into an argument area, fixed bytes plus per bytes for each unit of the multiplier of its slot's scale, as a stack piece past arguments of scaled size is placed |
| [`Within`](#within) | `rec` | bytes of another slot |
| [`Area`](#area) | `tag` | the area of the stack a slot is in |
| [`SlotData`](#slotdata) | `rec` | a frame slot, of size bytes plus per bytes for each unit of the multiplier of a scale of the register file the selection leaves to the implementation, as a scalable vector's spill slot follows the vector length |
| [`Function`](#function) | `rec` | one machine function |
| [`Error`](#error) | `tag` | why a function refused a request |
| [`Width`](#width) | `rec` | the bits of a virtual register |
| [`Mark`](#mark) | `rec` | where a function's lists end, as `mark` takes it |

| Functions | |
| :--- | :--- |
| [`argued`](#argued-1) | an offset into an argument area of fixed bytes |
| [`init`](#init) | an empty function for an instruction set |
| [`dnit`](#dnit) | give back a function's storage |
| [`clear`](#clear) | empty a function to be made anew for an instruction set, as `init` makes one, its storage kept for what it is made of next: its last run of operand storage stays whole for the next instructions and the rest goes back |
| [`place_entry`](#place_entry) | state where a function's parameters arrive, in place of any it had |
| [`inherit`](#inherit) | give a function made anew from another the placement of the other's entry and where its homed parameters are declared, so every stage that rebuilds a function keeps them |
| [`firsts`](#firsts) | by instruction of a stage's input, the first instruction of its output made for it, UNMADE for one none was made for |
| [`firsts_of`](#firsts_of) | by instruction of a stage's input, the first instruction of its output, from the first and the count a stage that writes in input order states for each |
| [`carry_points`](#carry_points) | the value binding records of a stage's input carried to its output, each before the instruction its own now begins at, or the next one of its block that the stage kept, and dropped when the rest of its block was not kept, with what each reads kept as it was |
| [`carry_written`](#carry_written) | the value binding records of the input of a stage that writes in input order carried to its output, as `carry_points` carries them |
| [`place`](#place) | state where the pieces of the call an instruction makes travel, in place of any it stated |
| [`file`](#file) | the register file of a function's instruction set, nil when it has none |
| [`block`](#block) | add a block after the last |
| [`narrow`](#narrow) | the width of a value held in its register's low `bits` alone, which a copy moves and a spill keeps, 0 for the whole register |
| [`virtual`](#virtual) | add a virtual register of a class, of the function's register file or memory-backed, that may hold a secret when `secret` says, of width `w` |
| [`width_of`](#width_of) | the bits of a virtual register's value, 0 for its class's whole register |
| [`copied_of`](#copied_of) | the bits a copy of a virtual register moves, 0 for its class's whole register |
| [`kept_of`](#kept_of) | the bits a spill of a virtual register keeps, 0 for its class's whole register |
| [`width`](#width-1) | the width of a virtual register, as a register made for the same value takes it |
| [`widen`](#widen) | widen a virtual register to `bits`, 0 for its class's whole register, where an instruction made for it reads that many: a value held in its register's low bits alone is then held in that many, and any other in the whole register |
| [`class_of`](#class_of) | the class of a virtual register |
| [`secret_of`](#secret_of) | whether a virtual register may hold a secret |
| [`mark_secret`](#mark_secret) | state that a virtual register may hold a secret |
| [`mark_public`](#mark_public) | state that a virtual register holds no secret, which only the instructions writing it prove (`mirl.machine.select.engine.staging.publish`) |
| [`fixed_slot`](#fixed_slot) | a slot of fixed size |
| [`slot`](#slot) | add a frame slot |
| [`check`](#check) | whether an opcode and operands stand together in a function, as an appended instruction does |
| [`replace`](#replace) | put an opcode and operands in an instruction's place, the operands copied into the ones it has |
| [`replace_operand`](#replace_operand) | put an operand in the place of one an instruction has |
| [`lay`](#lay) | a new instruction placed at position `at` of block `b`, at most its length, its operands copied into the function's runs, with no origin of the function the frame took |
| [`reshape`](#reshape) | put an opcode and operands of any count in an instruction's place, the operands copied into the ones it has where the count is theirs and into new storage of the function's runs otherwise |
| [`mark`](#mark-1) | where a function's lists end now |
| [`rewind`](#rewind) | take back every block, instruction, virtual register, slot and record made since a mark, each block made before it keeping only the instructions made before it |
| [`detach_last`](#detach_last) | take the last instruction of a block out of it, its record staying so the ids of the others hold |
| [`detach`](#detach) | take the instruction at position `k` of block `b` out of it, its record staying so the ids of the others hold, and stand each value binding record before it before `onto` instead, an instruction of the block |
| [`lodge`](#lodge) | put instruction `i`, which no block holds, at position `at` of block `b` |
| [`append`](#append) | append an instruction to a block, checked against its opcode's row when the function is checked |
| [`prepend`](#prepend) | put an instruction first in a block, checked against its opcode's row, as append does |
| [`outline`](#outline) | give a function made anew from another what the other holds before any instruction: the placement of its entry and where its homed parameters are declared, its virtual registers, its slots and its blocks, each at its own number |
| [`room_of`](#room_of) | set out the room a function made anew from another takes: its instructions, the operands they hold and each block's list, once its blocks are made, so that writing it grows nothing |
| [`lists_of`](#lists_of) | set out the room a function made anew from another takes for its instructions and each block's list, as `room_of` does, and none for operands, as one that carries the other's in place takes |
| [`adopt`](#adopt) | give a function the operand storage of another, whose instructions it carried with `carry_held`, leaving the other none: its instructions' operands then live as long as this function |
| [`carry`](#carry) | append an instruction's record to a block, with these operands in place of its own, and state its implicit locations, its label, its vector state and its call's places there |
| [`carry_held`](#carry_held) | append an instruction's record to a block as `carry` does, holding the operands the record holds in place of a copy of them |
| [`imply`](#imply) | state the locations an instruction reads and writes beyond its operands and row, reads first, in place of any it had |
| [`label`](#label) | mark an instruction with the label partner operands name it by, unique in the function, or NO_LABEL for none |
| [`data`](#data) | an instruction's record, whose opcode and operands only `replace`, `reshape` and `replace_operand` write |
| [`location`](#location) | the source location instruction `i` was built for, none for none or for an id the function did not give out |
| [`instructions`](#instructions) | the instructions of a block, in order |
| [`placed`](#placed) | the instructions placed in a function's blocks |
| [`fixed`](#fixed) | the register an instruction's row fixes operand `at` to, none when it is not fixed |
| [`graph_of`](#graph_of) | the graph of a function's blocks, valid until its blocks next change |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `UNMADE` | `u32` | `0xffffffff` | no instruction of the output |

## Types

### Argued

```mach
pub rec Argued {
    fixed: u64;
    per:   u64;
}
```

an offset into an argument area, fixed bytes plus per bytes for each unit of
the multiplier of its slot's scale, as a stack piece past arguments of scaled
size is placed

| Field | Type | |
| :--- | :--- | :--- |
| `fixed` | `u64` | its fixed bytes |
| `per` | `u64` | its bytes per unit of the multiplier, 0 for a fixed offset |

### Within

```mach
pub rec Within {
    slot:   u32;
    offset: u64;
}
```

bytes of another slot

| Field | Type | |
| :--- | :--- | :--- |
| `slot` | `u32` | the slot they are bytes of, one made before this |
| `offset` | `u64` | where they start in it |

### Area

```mach
pub tag Area: u8 {
    local;
    incoming: Argued;
    outgoing: Argued;
    within:   Within;
}
```

the area of the stack a slot is in

| Case | Payload | |
| :--- | :--- | :--- |
| `local` |  | the function's own frame, where the frame places it |
| `incoming` | `Argued` | a stack argument of the function's own, at this offset above the canonical frame address, the stack pointer's value at the call |
| `outgoing` | `Argued` | a stack argument of a call the function makes, at this offset above the stack pointer at the call |
| `within` | `Within` | bytes of another slot, which a load or a store of part of a stack slot reads or writes in place. it has no storage of its own and is wherever the slot it is within is |

### SlotData

```mach
pub rec SlotData {
    size:      u64;
    per:       u64;
    scale:     u8;
    align:     u64;
    area:      Area;
    secret:    bool;
    addressed: bool;
    publics:   Publics;
}
```

a frame slot, of size bytes plus per bytes for each unit of the multiplier
of a scale of the register file the selection leaves to the implementation,
as a scalable vector's spill slot follows the vector length

| Field | Type | |
| :--- | :--- | :--- |
| `size` | `u64` | its fixed bytes |
| `per` | `u64` | its bytes per unit of the multiplier, 0 for a slot of fixed size |
| `scale` | `u8` | the scale, read only when per or its argument area offset's per is nonzero |
| `align` | `u64` | the alignment it needs, a power of two |
| `area` | `Area` | the area it is in |
| `secret` | `bool` | it may hold a secret, which the walk of a constant-time function's code seeds it with |
| `addressed` | `bool` | the code lets its address out, so a pointer a call is handed or an access a walk does not place may reach it: every frame local of an ir stack slot once selected, and for a function that requires constant time, once allocated, the slots whose address is read as anything but a plain base (`mirl.machine.addressed`) |
| `publics` | `Publics` | the bytes the front end's type of the local it holds lays out as public, the public ranges of its ir stack slot's alloca as an id into the module's lists (`mirl.ir.metadata.Publics`), which the walk of a constant-time function's code takes as typed frame extents |

### Function

```mach
pub rec Function {
    a:            *std.allocator.Allocator;
    set:          *masc.core.set.Set;
    blocks:       std.collections.vector.Vector[BlockData];
    instructions: std.collections.vector.Vector[InstructionData];
    virtuals:     std.collections.vector.Vector[Class];
    secret:       std.collections.vector.Vector[bool];
    widths:       std.collections.vector.Vector[Width];
    slots:        std.collections.vector.Vector[SlotData];
    entry:        opt[Slice[Placed]];
    homed:        opt[Location];
    points:       std.collections.vector.Vector[Point];
    runs:         std.collections.vector.Vector[Slice[Operand]];
    left:         usize;
    footprints:   Footprints;
    checked:      bool;
    timed:        bool;
}
```

one machine function

| Field | Type | |
| :--- | :--- | :--- |
| `a` | `*std.allocator.Allocator` | the allocator its storage takes |
| `set` | `*masc.core.set.Set` | the instruction set it is made for |
| `blocks` | `std.collections.vector.Vector[BlockData]` | its blocks, the entry first |
| `instructions` | `std.collections.vector.Vector[InstructionData]` | its instructions, indexed by their ids |
| `virtuals` | `std.collections.vector.Vector[Class]` | the class of each virtual register |
| `secret` | `std.collections.vector.Vector[bool]` | whether each virtual register may hold a secret, as the ir value it was made for is, which a constant-time check and a spill of it read |
| `widths` | `std.collections.vector.Vector[Width]` | the bits of each virtual register's value and the bits a copy of it moves (`Width`) |
| `slots` | `std.collections.vector.Vector[SlotData]` | its frame slots |
| `entry` | `opt[Slice[Placed]]` | where its parameters arrive, as the abi legalisation placed them, none for a function whose entry was never placed |
| `homed` | `opt[Location]` | where the last of the parameters it keeps in storage of its own is declared, none for a function that keeps none there. code located up to it is the entry's, which stores what arrived |
| `points` | `std.collections.vector.Vector[Point]` | its value binding records, those before one instruction in their order |
| `runs` | `std.collections.vector.Vector[Slice[Operand]]` | the storage of its instructions' operands, which every instruction shares and which goes back only with the function |
| `left` | `usize` | how many operands the last run has room for |
| `footprints` | `Footprints` | what masc says its instructions touch under the one context the function is compiled in, kept as a stage first asks and forgotten where an instruction's opcode or operands are written, as nothing writes its vector state once it is made |
| `checked` | `bool` | whether an instruction is checked against its opcode's row as it is appended, refused when it does not stand |
| `timed` | `bool` | whether it is a constant-time function, whose emitted code masc's walk follows from register to register. selection states it, and a form made of the function for allocation takes it over |

### Error

```mach
pub tag Error: u8 {
    alloc:   std.allocator.Error;
    refused: mirl.machine.instruction.Error;
    class:   Class;
}
```

why a function refused a request

| Case | Payload | |
| :--- | :--- | :--- |
| `alloc` | `std.allocator.Error` | the allocator refused storage |
| `refused` | `mirl.machine.instruction.Error` | an instruction does not stand against its opcode's row |
| `class` | `Class` | a class the target's register file has no row for |

### Width

```mach
pub rec Width {
    value:  u64;
    copied: u64;
    kept:   u64;
}
```

the bits of a virtual register

a value of nonzero `value` bits is held in its register's low `value` bits
alone: no instruction made for it reads a bit of the register above them, so
a write of at least those bits at the bottom of the register writes all of
the value, and a store and a load of exactly them carry it. 0 is the class's
whole register, which every value whose maker cannot say that is. a copy of
the register moves its low `copied` bits, 0 for the whole register: the
value's bits where it is held in them alone, and for a value held whole the
bits a write of which at the bottom of the register leaves every bit above as
each instruction reads it, as x86's 32-bit write zeroes the bits above and
its rules read the bits above an integer of no more only as zeros
(`mirl.machine.select.rule.Hold`). a spill of it keeps its low `kept` bits,
0 for the whole register: those a copy moves where it moves fewer, and else
the bits a load of which by the frame code extends into every bit above as
each instruction reads them, as risc-v's word load sign extends and its rules
read an i32 sign extended

| Field | Type | |
| :--- | :--- | :--- |
| `value` | `u64` | the bits of its value, 0 for its class's whole register |
| `copied` | `u64` | the bits a copy of it moves, 0 for its class's whole register |
| `kept` | `u64` | the bits a spill of it keeps, 0 for its class's whole register |

### Mark

```mach
pub rec Mark {
    blocks:       u32;
    instructions: u32;
    virtuals:     u32;
    slots:        u32;
    points:       u32;
}
```

where a function's lists end, as `mark` takes it

| Field | Type | |
| :--- | :--- | :--- |
| `blocks` | `u32` | how many blocks it has |
| `instructions` | `u32` | how many instruction records it has |
| `virtuals` | `u32` | how many virtual registers it has |
| `slots` | `u32` | how many frame slots it has |
| `points` | `u32` | how many value binding records it has |

## Functions

### argued

```mach
pub fun argued(fixed: u64) Argued
```

an offset into an argument area of fixed bytes

### init

```mach
pub fun init(a: *std.allocator.Allocator, set: *masc.core.set.Set, checked: bool) Function
```

an empty function for an instruction set

| Parameter | |
| :--- | :--- |
| `a` | the allocator its storage takes |
| `set` | the instruction set |
| `checked` | whether appending checks each instruction against its row, as a checked compilation and a trial of whether an instruction stands do |

### dnit

```mach
pub fun dnit(f: *Function) err[std.allocator.Error]
```

give back a function's storage

### clear

```mach
pub fun clear(f: *Function, set: *masc.core.set.Set, checked: bool) err[std.allocator.Error]
```

empty a function to be made anew for an instruction set, as `init` makes
one, its storage kept for what it is made of next: its last run of operand
storage stays whole for the next instructions and the rest goes back

| Parameter | |
| :--- | :--- |
| `f` | the function |
| `set` | the instruction set |
| `checked` | whether appending checks each instruction against its row |
| **returns** | ok, or the allocator's refusal of storage given back |

### place_entry

```mach
pub fun place_entry(f: *Function, list: Slice[Placed]) err[std.allocator.Error]
```

state where a function's parameters arrive, in place of any it had

| Parameter | |
| :--- | :--- |
| `f` | the function |
| `list` | the places, copied |
| **returns** | ok, or the allocator's refusal |

### inherit

```mach
pub fun inherit(to: *Function, from: *Function) err[std.allocator.Error]
```

give a function made anew from another the placement of the other's entry
and where its homed parameters are declared, so every stage that rebuilds a
function keeps them

### firsts

```mach
pub fun firsts(inputs: usize, origins: Slice[u32], out: *std.collections.vector.Vector[u32]) err[std.allocator.Error]
```

by instruction of a stage's input, the first instruction of its output made
for it, UNMADE for one none was made for

| Parameter | |
| :--- | :--- |
| `inputs` | how many instructions the input has |
| `origins` | by instruction of the output, the input instruction it was made for, UNMADE for one the stage made of its own |
| `out` | where the firsts go |
| **returns** | ok, or the allocator's refusal |

### firsts_of

```mach
pub fun firsts_of(first: Slice[u32], made: Slice[u32], out: *std.collections.vector.Vector[u32]) err[std.allocator.Error]
```

by instruction of a stage's input, the first instruction of its output, from
the first and the count a stage that writes in input order states for each

| Parameter | |
| :--- | :--- |
| `first` | by input instruction, the first instruction written for it |
| `made` | by input instruction, how many were written for it |
| `out` | where the firsts go, UNMADE for one none was written for |
| **returns** | ok, or the allocator's refusal |

### carry_points

```mach
pub fun carry_points(to: *Function, from: *Function, points: Slice[Point], first: Slice[u32]) err[std.allocator.Error]
```

the value binding records of a stage's input carried to its output, each
before the instruction its own now begins at, or the next one of its block
that the stage kept, and dropped when the rest of its block was not kept,
with what each reads kept as it was

| Parameter | |
| :--- | :--- |
| `to` | the output |
| `from` | the input |
| `points` | the records, each before an instruction of the input |
| `first` | by input instruction, the first output instruction made for it, as `firsts` gives it |
| **returns** | ok, or the allocator's refusal |

### carry_written

```mach
pub fun carry_written(to: *Function, from: *Function, first: Slice[u32], made: Slice[u32]) err[std.allocator.Error]
```

the value binding records of the input of a stage that writes in input
order carried to its output, as `carry_points` carries them

| Parameter | |
| :--- | :--- |
| `to` | the output |
| `from` | the input |
| `first` | by input instruction, the first instruction written for it |
| `made` | by input instruction, how many were written for it |
| **returns** | ok, or the allocator's refusal |

### place

```mach
pub fun place(f: *Function, i: Instruction, list: Slice[Placed]) err[std.allocator.Error]
```

state where the pieces of the call an instruction makes travel, in place of
any it stated

| Parameter | |
| :--- | :--- |
| `f` | the function |
| `i` | the instruction |
| `list` | the places, its arguments' and then its results', copied |
| **returns** | ok, or the allocator's refusal |

### file

```mach
pub fun file(f: *Function) *masc.core.register.File
```

the register file of a function's instruction set, nil when it has none

### block

```mach
pub fun block(f: *Function) res[Block, Error]
```

add a block after the last

### narrow

```mach
pub fun narrow(bits: u64) Width
```

the width of a value held in its register's low `bits` alone, which a copy moves and a spill keeps, 0 for the whole
register

### virtual

```mach
pub fun virtual(f: *Function, c: Class, secret: bool, w: Width) res[Virtual, Error]
```

add a virtual register of a class, of the function's register file or memory-backed, that may hold a secret when
`secret` says, of width `w`

### width_of

```mach
pub fun width_of(f: *Function, v: Virtual) u64
```

the bits of a virtual register's value, 0 for its class's whole register

### copied_of

```mach
pub fun copied_of(f: *Function, v: Virtual) u64
```

the bits a copy of a virtual register moves, 0 for its class's whole register

### kept_of

```mach
pub fun kept_of(f: *Function, v: Virtual) u64
```

the bits a spill of a virtual register keeps, 0 for its class's whole register

### width

```mach
pub fun width(f: *Function, v: Virtual) Width
```

the width of a virtual register, as a register made for the same value takes it

### widen

```mach
pub fun widen(f: *Function, v: Virtual, bits: u64)
```

widen a virtual register to `bits`, 0 for its class's whole register, where an instruction made for it reads that many:
a value held in its register's low bits alone is then held in that many, and any other in the whole register. a
register already as wide stays as it is

| Parameter | |
| :--- | :--- |
| `f` | the function |
| `v` | the register |
| `bits` | the low bits the instruction reads, 0 for its class's whole register |

### class_of

```mach
pub fun class_of(f: *Function, v: Virtual) Class
```

the class of a virtual register

### secret_of

```mach
pub fun secret_of(f: *Function, v: Virtual) bool
```

whether a virtual register may hold a secret

### mark_secret

```mach
pub fun mark_secret(f: *Function, v: Virtual)
```

state that a virtual register may hold a secret

### mark_public

```mach
pub fun mark_public(f: *Function, v: Virtual)
```

state that a virtual register holds no secret, which only the instructions writing it prove
(`mirl.machine.select.engine.staging.publish`)

### fixed_slot

```mach
pub fun fixed_slot(size: u64, align: u64) SlotData
```

a slot of fixed size

### slot

```mach
pub fun slot(f: *Function, s: SlotData) res[Slot, Error]
```

add a frame slot

### check

```mach
pub fun check(f: *Function, op: Opcode, operands: Slice[Operand], state: opt[mirl.machine.vstate.State]) err[mirl.machine.instruction.Error]
```

whether an opcode and operands stand together in a function, as an appended instruction does

| Parameter | |
| :--- | :--- |
| `f` | the function |
| `op` | the opcode |
| `operands` | the operands |
| `state` | the vector state it runs under, none when it states none |
| **returns** | ok, or the first operand that does not stand where it is |

### replace

```mach
pub fun replace(f: *Function, i: Instruction, op: Opcode, operands: Slice[Operand])
```

put an opcode and operands in an instruction's place, the operands copied into the ones it has

| Parameter | |
| :--- | :--- |
| `f` | the function |
| `i` | the instruction, which has as many operands as are given |
| `op` | the opcode |
| `operands` | the operands, which `check` admitted with the opcode |

### replace_operand

```mach
pub fun replace_operand(f: *Function, i: Instruction, k: usize, operand: Operand)
```

put an operand in the place of one an instruction has

| Parameter | |
| :--- | :--- |
| `f` | the function |
| `i` | the instruction |
| `k` | the operand's position |
| `operand` | the operand, which stands there with the instruction's opcode |

### lay

```mach
pub fun lay(f: *Function, b: Block, at: usize, op: Opcode, operands: Slice[Operand], metadata: Metadata, state: opt[mirl.machine.vstate.State]) res[Instruction, std.allocator.Error]
```

a new instruction placed at position `at` of block `b`, at most its length, its operands copied into the function's
runs, with no origin of the function the frame took

| Parameter | |
| :--- | :--- |
| `f` | the function |
| `b` | the block |
| `at` | the position |
| `op` | the opcode |
| `operands` | the operands, which `check` admitted with the opcode under `state` |
| `metadata` | the metadata of the instruction it stands for |
| `state` | the vector state it runs under, none when it states none |
| **returns** | the instruction, or the allocator's refusal, the block then unchanged |

### reshape

```mach
pub fun reshape(f: *Function, i: Instruction, op: Opcode, operands: Slice[Operand]) err[std.allocator.Error]
```

put an opcode and operands of any count in an instruction's place, the operands copied into the ones it has where
the count is theirs and into new storage of the function's runs otherwise

| Parameter | |
| :--- | :--- |
| `f` | the function |
| `i` | the instruction |
| `op` | the opcode |
| `operands` | the operands, which `check` admitted with the opcode |
| **returns** | ok, or the allocator's refusal, the instruction then unchanged |

### mark

```mach
pub fun mark(f: *Function) Mark
```

where a function's lists end now

### rewind

```mach
pub fun rewind(f: *Function, at: Mark) err[std.allocator.Error]
```

take back every block, instruction, virtual register, slot and record made
since a mark, each block made before it keeping only the instructions made
before it

what was made before the mark is left as it was, so it must not have been
changed since. the operand storage the instructions taken back held stays
with the function and goes back with it.

| Parameter | |
| :--- | :--- |
| `f` | the function |
| `at` | a mark of the function |
| **returns** | ok, or the first release the allocator refused once everything was taken back |

### detach_last

```mach
pub fun detach_last(f: *Function, b: Block)
```

take the last instruction of a block out of it, its record staying so the ids of the others hold

### detach

```mach
pub fun detach(f: *Function, b: Block, k: usize, onto: Instruction)
```

take the instruction at position `k` of block `b` out of it, its record staying so the ids of the others hold, and
stand each value binding record before it before `onto` instead, an instruction of the block

### lodge

```mach
pub fun lodge(f: *Function, b: Block, at: usize, i: Instruction) err[std.allocator.Error]
```

put instruction `i`, which no block holds, at position `at` of block `b`

### append

```mach
pub fun append(f: *Function, b: Block, op: Opcode, operands: Slice[Operand], metadata: Metadata, declassifies: bool, state: opt[mirl.machine.vstate.State]) res[Instruction, Error]
```

append an instruction to a block, checked against its opcode's row when
the function is checked

| Parameter | |
| :--- | :--- |
| `f` | the function |
| `b` | the block |
| `op` | the opcode |
| `operands` | the operands, copied |
| `metadata` | the metadata record of the ir instruction it came from |
| `declassifies` | that instruction's row declassifies |
| `state` | the vector state it runs under, none when it states none |
| **returns** | the instruction, or why it was refused |

### prepend

```mach
pub fun prepend(f: *Function, b: Block, op: Opcode, operands: Slice[Operand], metadata: Metadata, declassifies: bool, state: opt[mirl.machine.vstate.State]) res[Instruction, Error]
```

put an instruction first in a block, checked against its opcode's row, as
append does

### outline

```mach
pub fun outline(to: *Function, from: *Function) err[Error]
```

give a function made anew from another what the other holds before any instruction: the placement of its entry and
where its homed parameters are declared, its virtual registers, its slots and its blocks, each at its own number

| Parameter | |
| :--- | :--- |
| `to` | the function being made, holding nothing yet |
| `from` | the function it is made from |
| **returns** | ok, or why one was refused |

### room_of

```mach
pub fun room_of(to: *Function, from: *Function) err[std.allocator.Error]
```

set out the room a function made anew from another takes: its instructions,
the operands they hold and each block's list, once its blocks are made, so
that writing it grows nothing

| Parameter | |
| :--- | :--- |
| `to` | the function being made, whose blocks up to `from`'s are the same blocks |
| `from` | the function it is made from |
| **returns** | ok, or the allocator's refusal |

### lists_of

```mach
pub fun lists_of(to: *Function, from: *Function) err[std.allocator.Error]
```

set out the room a function made anew from another takes for its
instructions and each block's list, as `room_of` does, and none for
operands, as one that carries the other's in place takes

| Parameter | |
| :--- | :--- |
| `to` | the function being made, whose blocks up to `from`'s are the same blocks |
| `from` | the function it is made from |
| **returns** | ok, or the allocator's refusal |

### adopt

```mach
pub fun adopt(to: *Function, from: *Function) err[std.allocator.Error]
```

give a function the operand storage of another, whose instructions it
carried with `carry_held`, leaving the other none: its instructions'
operands then live as long as this function. the run this function fills
stays its last

| Parameter | |
| :--- | :--- |
| `to` | the function that carried them |
| `from` | the function they were carried from, whose operands it must not read again |
| **returns** | ok, or the allocator's refusal, with nothing moved |

### carry

```mach
pub fun carry(f: *Function, b: Block, d: *InstructionData, operands: Slice[Operand]) res[Instruction, Error]
```

append an instruction's record to a block, with these operands in place of
its own, and state its implicit locations, its label, its vector state and
its call's places there

| Parameter | |
| :--- | :--- |
| `f` | the function |
| `b` | the block |
| `d` | the record, of this function or another of the same set |
| `operands` | the operands, copied |
| **returns** | the instruction, or why it was refused |

### carry_held

```mach
pub fun carry_held(f: *Function, b: Block, d: *InstructionData) res[Instruction, Error]
```

append an instruction's record to a block as `carry` does, holding the
operands the record holds in place of a copy of them. they stay the storage
of the function the record is of until `adopt` gives it to this function,
which must come before that one goes back

| Parameter | |
| :--- | :--- |
| `f` | the function |
| `b` | the block |
| `d` | the record, of another function of the same set |
| **returns** | the instruction, or why it was refused |

### imply

```mach
pub fun imply(f: *Function, i: Instruction, list: Slice[Implicit]) err[Error]
```

state the locations an instruction reads and writes beyond its operands and
row, reads first, in place of any it had

| Parameter | |
| :--- | :--- |
| `f` | the function |
| `i` | the instruction |
| `list` | the locations, copied, each a register of the function's file or a cell of a memory class |
| **returns** | ok, or why it was refused |

### label

```mach
pub fun label(f: *Function, i: Instruction, n: u32)
```

mark an instruction with the label partner operands name it by, unique in
the function, or NO_LABEL for none

### data

```mach
pub fun data(f: *Function, i: Instruction) *InstructionData
```

an instruction's record, whose opcode and operands only `replace`, `reshape` and `replace_operand` write

### location

```mach
pub fun location(f: *Function, i: Instruction) opt[Location]
```

the source location instruction `i` was built for, none for none or for an
id the function did not give out

### instructions

```mach
pub fun instructions(f: *Function, b: Block) Slice[Instruction]
```

the instructions of a block, in order

### placed

```mach
pub fun placed(f: *Function) usize
```

the instructions placed in a function's blocks

### fixed

```mach
pub fun fixed(f: *Function, i: Instruction, at: u32) opt[masc.core.register.Id]
```

the register an instruction's row fixes operand `at` to, none when it is not fixed

### graph_of

```mach
pub fun graph_of(f: *Function) res[Graph, std.allocator.Error]
```

the graph of a function's blocks, valid until its blocks next change

