[mirl](../../README.md) / [machine](../README.md) / [alloc](README.md) / **spill**

# mirl.machine.alloc.spill

the virtual form one round allocates, built from the input function and the
plan: the reload pieces, the spills and the copies that give an operand half
a value of its own

the form holds every block and placed instruction of the input in order,
but the writes of values made again, with the input's virtual registers at
their own numbers, its slots, and
after them a slot for each virtual register carried in pieces, in the order
of their numbers. the slot is its class's, or its value's bits where the
value is its register's low bits alone (`function.virtual`) and the frame
code states a load and a store of exactly them for the class: the store
then carries all of the value and the load restores it, whatever it leaves
above, which no reader of the value reads. a value in pieces is stored by a spill after every
instruction that writes it, from a value of that write's own, which in an
optimised compilation also serves the first instruction after it in the
block that reads the value, where no write of the value and no clobber
beyond a row stands between them (`WRITTEN`), and is reloaded
once for each run of the other reads: the reads of one block from a reload to the
next write of the value, the next tied read or the block's end, whichever
comes first, share one piece. a read given its own value reloads into it
just before its instruction. a whole value's half given its own value is a
copy of it just before the instruction, for a read, or a copy back just
after, for a write. a write through a view of its value that keeps some of
it, as x86's setcc of a byte, reads it as well, as liveness reads it, so the
piece it writes is reloaded before it. every instruction is made through the
function's own maker, so it is checked against its row as any other. an
instruction the plan leaves as it is keeps its operands, which are not walked.

a value in pieces that is a pure function of the frame pointer and
constants, every write of it a slot address or that value plus a number, or
a constant every write of it gives (`remade`), is made
again, never stored: its writes are left out of the form, each run of reads
starts with a slot address of its slot and displacement, or a copy of the
instruction that formed it, into its piece where a reload would stand, and
no slot is made for it. a constant made from another is made again after that one, which gets a register of its own
up to there, and a constant nothing reads then but the writes left out is not formed either (`idle`). so a frame address never passes through memory, and every access
through it stays off a register the frame sets from the stack or frame
pointer, as a constant-time walk places it. a run of such a value also ends
at an instruction that leaves registers undefined beyond its row, as a call
does, so no piece of it is carried across one in a preserved register
(`unclobbered`).

a value in pieces is one value of a loop's own across each loop range the
plan has it hold (`SPLIT`), which every plain read in the loop's blocks
reads: a reload of it, or a slot address for a value made again, stands
before the last instruction of the loop's preheader. the ranges a value
holds are of loops no one of which holds another, so a read is in at most
one, found by a walk out from the read's innermost loop. the plan gives no
range to a value an instruction of the loop names tied, so no read there
consumes it.

a cut keeps its virtual register and spills only around the call. a cut
range's value of its own is reloaded just after each call it is cut at,
with no store before, since the loop never writes the value

an inserted instruction keeps the source location and debug scope of the one it
serves, and is secret when the value it carries may hold a secret, as the
input function states of its virtual register, so a spill never launders
a secret into a public slot.

Source: [`src/machine/alloc/spill.mach`](../../../../src/machine/alloc/spill.mach)

Uses types from [`mirl.machine.frame.code`](../frame/code.md), [`mirl.machine.function`](../function.md).

| Type | | |
| :--- | :--- | :--- |
| [`Error`](#error) | `tag` | why a form was not built |
| [`Sizes`](#sizes) | `rec` | the storage and slot a member of each class needs, by class key |
| [`Run`](#run) | `rec` | one read a piece serves, or the write that opens one |
| [`Form`](#form) | `rec` | the virtual form of one round |
| [`Insert`](#insert) | `rec` | an instruction to insert, a pseudo of two operands or a copy of an instruction of the input |
| [`Scratch`](#scratch) | `rec` | the storage the forms of an allocation's rounds are built in, which the caller keeps across rounds and functions |

| Functions | |
| :--- | :--- |
| [`slot_of`](#slot_of) | the slot a storage needs: its bits rounded up to bytes, fixed and per unit, aligned to the power of two at or above its bytes, per unit when it scales |
| [`group_slot`](#group_slot) | the slot a class spills to, a register group being a class of its own whose storage is its members' together, scaled where they scale, so a group of a scalable vector class spills at the vector length the target runs at |
| [`sizes`](#sizes-1) | the storage and slot each class of a target's locations needs, read from masc's class widths and the pieces of their rows through the selection's view, so a scale the selection fixes is a fixed size, and the sizes the frame code bound to the selection carries each class at, in O(c r) once per target |
| [`class_storage`](#class_storage) | the storage any location of class `c` may need through the selection the sizes were made for, none for a class the locations do not key or whose storage no fixed and scaled part states |
| [`sizes_dnit`](#sizes_dnit) | give back the sizes' storage |
| [`kept_bits`](#kept_bits) | the bits of a value a spill keeps: its value's where it is its register's low bits alone, else those its width states a load of which writes at the bottom of its register leaving every bit above as the rules read it, as x86's 32-bit load of an integer zeroes the bits above and risc-v's sign extends them (`function.Width`), else none, its class's whole register |
| [`slot_of_value`](#slot_of_value) | the slot a value in pieces of class `c` and key `key` spills to: the `bits` it keeps (`kept_bits`) where the frame code carries the class at exactly them, its load of them a write of the register's low bits, else its class's |
| [`spilled_bytes`](#spilled_bytes) | each value's spill slot size in bytes, as `slot_of_value` takes it, into `out` by virtual register of `f`, 0 for a value whose class the locations or the frame code state no fixed slot for |
| [`scratch`](#scratch-1) | the storage of the forms of an allocation's rounds, holding none yet |
| [`scratch_dnit`](#scratch_dnit) | give back the storage of the forms |
| [`function_of`](#function_of) | the function of a form |
| [`build`](#build) | the virtual form of a round, built as the scratch's form in place of the last one, which a refusal leaves of no use |
| [`kind`](#kind) | the kind of a virtual register of the form |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `ORIGINAL` | `u8` | `0` | a virtual register of the input, at its own number |
| `PIECE` | `u8` | `1` | a piece one run of reads of a value in pieces shares, which a reload opens |
| `OWN` | `u8` | `2` | a value of one operand half's own, which lives from the instruction before its half to its half, or from its half to the instruction after, and is never shortened or carried any other way |
| `SPLIT` | `u8` | `3` | the value of a loop's own a value in pieces is held in across a loop range the plan has it hold, from the loop's preheader on |
| `WRITTEN` | `u8` | `4` | a piece a write of a value in pieces opens, stored just after the write, so the value is at home too: it serves the first instruction that reads the value, and spilled it costs only that instruction's reload |
| `OPENING` | `u8` | `5` | a piece the write of a value with a home opens, which reaches its home only at the input's store after it |
| `NONE` | `u32` | `0xffffffff` | no instruction of the input |

## Types

### Error

```mach
pub tag Error: u8 {
    alloc:   std.allocator.Error;
    refused: mirl.machine.function.Error;
    class:   Virtual;
    storage: Virtual;
}
```

why a form was not built

| Case | Payload | |
| :--- | :--- | :--- |
| `alloc` | `std.allocator.Error` | the allocator refused storage |
| `refused` | `mirl.machine.function.Error` | the function's maker refused an instruction, a slot or a virtual register |
| `class` | `Virtual` | a value in pieces of a class the target's locations do not have |
| `storage` | `Virtual` | a value in pieces whose class's storage is no fixed size plus a size per unit of one scale, so no slot states it |

### Sizes

```mach
pub rec Sizes {
    storages: std.collections.vector.Vector[opt[Storage]];
    slots:    std.collections.vector.Vector[opt[SlotData]];
    carried:  std.collections.vector.Vector[u64];
    stores:   std.collections.vector.Vector[*masc.core.row.Row];
    paired:   std.collections.vector.Vector[bool];
}
```

the storage and slot a member of each class needs, by class key

| Field | Type | |
| :--- | :--- | :--- |
| `storages` | `std.collections.vector.Vector[opt[Storage]]` | by class key, the storage any location of the class may need (`storage.of_class`), none where it scales in a way no fixed and scaled part states |
| `slots` | `std.collections.vector.Vector[opt[SlotData]]` | by class key, none when the class's storage is no slot's size |
| `carried` | `std.collections.vector.Vector[u64]` | by class key, the sizes of 1 to 64 bytes the frame code both loads and stores a register of the class at, bit n - 1 for n bytes |
| `stores` | `std.collections.vector.Vector[*masc.core.row.Row]` | by class key times 64 plus n - 1, the row the frame code stores a register of the class at n bytes by, nil where it carries none, so a store of the input by that row is a spill of the register (`stored.plain`) |
| `paired` | `std.collections.vector.Vector[bool]` | by class key, whether the frame code stores two registers of the class in one instruction and loads them in one |

### Run

```mach
pub rec Run {
    piece:       u32;
    instruction: Instruction;
    operand:     u32;
}
```

one read a piece serves, or the write that opens one

| Field | Type | |
| :--- | :--- | :--- |
| `piece` | `u32` | the piece |
| `instruction` | `Instruction` | the input instruction |
| `operand` | `u32` | the operand position |

### Form

```mach
pub rec Form {
    f:        Function;
    input:    *Function;
    kinds:    std.collections.vector.Vector[u8];
    origin:   std.collections.vector.Vector[u32];
    range:    std.collections.vector.Vector[u32];
    carriers: std.collections.vector.Vector[u32];
    runs:     std.collections.vector.Vector[Run];
    sources:  std.collections.vector.Vector[u32];
    remakes:  std.collections.vector.Vector[u32];
    renamed:  std.collections.vector.Vector[bool];
    clobbers: std.collections.vector.Vector[Clobber];
    spills:   std.collections.vector.Vector[Slot];
    slots:    std.collections.vector.Vector[u32];
    opening:  std.collections.vector.Vector[u32];
    written:  std.collections.vector.Vector[Run];
}
```

the virtual form of one round

| Field | Type | |
| :--- | :--- | :--- |
| `f` | `Function` | the form, when it is one of its own |
| `input` | `*Function` | the input, when no value is in pieces and the form is the input, nil otherwise |
| `kinds` | `std.collections.vector.Vector[u8]` | each virtual register's kind |
| `origin` | `std.collections.vector.Vector[u32]` | each virtual register's input virtual register, whose value it carries |
| `range` | `std.collections.vector.Vector[u32]` | each virtual register's plan range, for a `SPLIT` value, NONE for any other |
| `carriers` | `std.collections.vector.Vector[u32]` | each plan range's `SPLIT` value, NONE for a range no value in pieces holds |
| `runs` | `std.collections.vector.Vector[Run]` | the reads each piece serves, in the order of the form |
| `sources` | `std.collections.vector.Vector[u32]` | each instruction's input instruction, NONE for one the form inserted |
| `remakes` | `std.collections.vector.Vector[u32]` | the input instruction each inserted instruction is a copy of, giving a constant again, NONE for any other |
| `renamed` | `std.collections.vector.Vector[bool]` | whether each instruction names other values than its input instruction |
| `clobbers` | `std.collections.vector.Vector[Clobber]` | the input's clobbers, at the form's instructions, each naming its set of the input's |
| `spills` | `std.collections.vector.Vector[Slot]` | the slots made for values in pieces, ascending |
| `slots` | `std.collections.vector.Vector[u32]` | each input virtual register's slot, NONE for one of none |
| `opening` | `std.collections.vector.Vector[u32]` | the `OPENING` pieces, which the input's store to the home ends |
| `written` | `std.collections.vector.Vector[Run]` | the values a write of a value in pieces gives, each a `WRITTEN` piece where a read is served from it |

### Insert

```mach
pub rec Insert {
    op:    Pseudo;
    dest:  Operand;
    src:   Operand;
    value: u32;
    disp:  i64;
    again: opt[Copied];
    from:  u32;
    label: u32;
    named: u32;
}
```

an instruction to insert, a pseudo of two operands or a copy of an instruction of the input

| Field | Type | |
| :--- | :--- | :--- |
| `op` | `Pseudo` | the pseudo |
| `dest` | `Operand` | its destination |
| `src` | `Operand` | its source |
| `value` | `u32` | the input virtual register it carries |
| `disp` | `i64` | the displacement of a slot address past its slot, 0 for any other |
| `again` | `opt[Copied]` | the instruction of the input it is a copy of, its write given `dest`, for a constant made again, which then reads neither `op` nor `src`, and none for a pseudo |
| `from` | `u32` | the virtual register of the form that copy reads, NONE for one that reads none |
| `label` | `u32` | the label that copy is given, NO_LABEL for one that carries none |
| `named` | `u32` | the label a partner of that copy names, NO_LABEL for one that names none |

### Scratch

```mach
pub rec Scratch {
    form:     Form;
    current:  std.collections.vector.Vector[u32];
    open:     std.collections.vector.Vector[u32];
    ends:     std.collections.vector.Vector[u32];
    pre:      std.collections.vector.Vector[Insert];
    post:     std.collections.vector.Vector[Insert];
    ops:      std.collections.vector.Vector[Operand];
    copied:   std.collections.vector.Vector[Operand];
    opened:   std.collections.vector.Vector[Opened];
    unstored: std.collections.vector.Vector[bool];
    brief:    std.collections.vector.Vector[bool];
    left:     std.collections.vector.Vector[u32];
}
```

the storage the forms of an allocation's rounds are built in, which the
caller keeps across rounds and functions. the form is the last one built,
good until the next build, and the rest holds nothing between builds

| Field | Type | |
| :--- | :--- | :--- |
| `form` | `Form` | the form |
| `current` | `std.collections.vector.Vector[u32]` | each input virtual register's open piece, NONE for one of none |
| `open` | `std.collections.vector.Vector[u32]` | the values with an open piece in the block |
| `ends` | `std.collections.vector.Vector[u32]` | the values whose piece the instruction ends |
| `pre` | `std.collections.vector.Vector[Insert]` | the instructions to insert before the instruction |
| `post` | `std.collections.vector.Vector[Insert]` | the instructions to insert after it |
| `ops` | `std.collections.vector.Vector[Operand]` | the instruction's operands in the form |
| `copied` | `std.collections.vector.Vector[Operand]` | the operands of a copy of an instruction of the input inserted for it |
| `opened` | `std.collections.vector.Vector[Opened]` | the pieces the instruction's writes open |
| `unstored` | `std.collections.vector.Vector[bool]` | each input virtual register with a home, whether its write has opened its piece and its store is still to come, so the piece is all that holds it |
| `brief` | `std.collections.vector.Vector[bool]` | each input virtual register with an open piece, whether its write opened it and stored it, so the first instruction that reads it ends it |
| `left` | `std.collections.vector.Vector[u32]` | each input virtual register a constant is made again through, the reads of it the form keeps |

## Functions

### slot_of

```mach
pub fun slot_of(s: Storage) SlotData
```

the slot a storage needs: its bits rounded up to bytes, fixed and per unit,
aligned to the power of two at or above its bytes, per unit when it scales

### group_slot

```mach
pub fun group_slot(regs: *masc.core.register.Available, c: Class) opt[SlotData]
```

the slot a class spills to, a register group being a class of its own whose
storage is its members' together, scaled where they scale, so a group of a
scalable vector class spills at the vector length the target runs at

### sizes

```mach
pub fun sizes(a: *std.allocator.Allocator, at: *Locations, regs: *masc.core.register.Available, x: *mirl.machine.frame.code.Admitted) res[Sizes, std.allocator.Error]
```

the storage and slot each class of a target's locations needs, read from
masc's class widths and the pieces of their rows through the selection's
view, so a scale the selection fixes is a fixed size, and the sizes the
frame code bound to the selection carries each class at, in O(c r) once per
target

### class_storage

```mach
pub fun class_storage(s: *Sizes, at: *Locations, c: Class) opt[Storage]
```

the storage any location of class `c` may need through the selection the
sizes were made for, none for a class the locations do not key or whose
storage no fixed and scaled part states

### sizes_dnit

```mach
pub fun sizes_dnit(s: *Sizes) err[std.allocator.Error]
```

give back the sizes' storage

### kept_bits

```mach
pub fun kept_bits(w: mirl.machine.function.Width) u64
```

the bits of a value a spill keeps: its value's where it is its register's low bits alone, else those its width
states a load of which writes at the bottom of its register leaving every bit above as the rules read it, as x86's
32-bit load of an integer zeroes the bits above and risc-v's sign extends them (`function.Width`), else none, its
class's whole register

### slot_of_value

```mach
pub fun slot_of_value(sizes: *Sizes, c: Class, key: u32, bits: u64, whole: SlotData) SlotData
```

the slot a value in pieces of class `c` and key `key` spills to: the `bits` it keeps (`kept_bits`) where the frame
code carries the class at exactly them, its load of them a write of the register's low bits, else its class's

### spilled_bytes

```mach
pub fun spilled_bytes(sizes: *Sizes, at: *Locations, f: *Function, out: *std.collections.vector.Vector[u64]) err[std.allocator.Error]
```

each value's spill slot size in bytes, as `slot_of_value` takes it, into `out` by virtual register of `f`, 0 for a
value whose class the locations or the frame code state no fixed slot for

### scratch

```mach
pub fun scratch(a: *std.allocator.Allocator) Scratch
```

the storage of the forms of an allocation's rounds, holding none yet

### scratch_dnit

```mach
pub fun scratch_dnit(s: *Scratch) err[std.allocator.Error]
```

give back the storage of the forms

### function_of

```mach
pub fun function_of(x: *Form) *Function
```

the function of a form

### build

```mach
pub fun build(s: *Scratch, src: *Function, p: *Plan, nest: *Loops, at: *Locations, sizes: *Sizes, clobbers: *Lists[u32]) err[Error]
```

the virtual form of a round, built as the scratch's form in place of the
last one, which a refusal leaves of no use

| Parameter | |
| :--- | :--- |
| `s` | the storage the form is built in |
| `src` | the input function |
| `p` | the plan |
| `nest` | the input's loops (`Shape`) |
| `at` | the locations of its target |
| `sizes` | the slot a spilled value of each class needs, by class key |
| `clobbers` | the clobber set of each of the input's clobbers, grouped by input instruction |
| **returns** | ok, or why the form was not built |

### kind

```mach
pub fun kind(x: *Form, v: u32) u8
```

the kind of a virtual register of the form

