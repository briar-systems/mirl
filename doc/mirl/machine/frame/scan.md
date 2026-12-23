[mirl](../../README.md) / [machine](../README.md) / [frame](README.md) / **scan**

# mirl.machine.frame.scan

what a frame reads off its function, in one walk over the instructions

every fact is read from the operands, from masc's rows and from the
function's effects: a call or a return is the transfer an instruction's row
states under the rules its operands meet, a register is written when the
effects state a row the instruction stands for writes it, a pseudo's operand
writes it by its role, or the allocation names it, and so is every register
sharing its storage, and the stack pointer moves when an instruction writes
it or its effects state a change other than a call's or a return's. the
effects read each tie at its dest half for its writes, so both registers of
a pair and every register of a group are written. a row written is marked
by one bit of a set over the register file, and a row is written when it or
a row sharing its storage is marked, as masc's overlap makes sharing
symmetric. an inline block
writes what its implicit locations write, as masc's footprint of the block
states them, and moves the stack pointer where that footprint states a
change to it.

the facts of an allocated function are those of the function it was
allocated from (`allocated`): its rows write what they wrote but the
registers its virtual operands were given, which are among the locations
the allocation assigned, each with every register a list's value covers,
and the instructions the allocator inserts are copies, spills and reloads,
which name only those locations and its spill slots and neither call, leave
nor move the stack pointer. so no instruction is walked and no footprint is
asked again.

Source: [`src/machine/frame/scan.mach`](../../../../src/machine/frame/scan.mach)

Uses types from [`mirl.machine.alloc.location`](../alloc/location.md), [`mirl.machine.instruction`](../instruction.md).

| Type | | |
| :--- | :--- | :--- |
| [`Error`](#error) | `tag` | why the facts were not read |
| [`Facts`](#facts) | `rec` | what a function's instructions show |

| Functions | |
| :--- | :--- |
| [`refused_at`](#refused_at) | the instruction a refusal names, of the function read, none for one that names none |
| [`none`](#none) | facts of no instruction, which `dnit` gives back |
| [`written`](#written) | whether anything writes storage register row `row` of `at` shares |
| [`dnit`](#dnit) | give back the facts' storage |
| [`writes`](#writes) | the register rows one instruction writes, as the scan reads them: what its effects state a row it stands for writes and what an operand of a pseudo writes by its role, each marked in `direct`, a bit per row, and not spread to the rows sharing storage with them |
| [`scan`](#scan) | read the facts of a function |
| [`allocated`](#allocated) | the facts of a function allocated from the function `from` holds the facts of, the locations in `used` written and each spill slot named |

---

## Types

### Error

```mach
pub tag Error: u8 {
    alloc:     std.allocator.Error;
    unlocated: mirl.machine.alloc.location.Unlocated;
    undecided: mirl.machine.instruction.Undecided;
}
```

why the facts were not read

| Case | Payload | |
| :--- | :--- | :--- |
| `alloc` | `std.allocator.Error` | the allocator refused storage |
| `unlocated` | `mirl.machine.alloc.location.Unlocated` | a register an operand writes that the locations refused, and why |
| `undecided` | `mirl.machine.instruction.Undecided` | an instruction whose transfer masc leaves undecided, and why |

### Facts

```mach
pub rec Facts {
    calls:   bool;
    dynamic: bool;
    moves:   bool;
    direct:  std.collections.vector.Vector[u64];
    named:   std.collections.vector.Vector[bool];
    exits:   std.collections.vector.Vector[bool];
    leads:   std.collections.vector.Vector[bool];
}
```

what a function's instructions show

| Field | Type | |
| :--- | :--- | :--- |
| `calls` | `bool` | it makes a call |
| `dynamic` | `bool` | it allocates dynamically |
| `moves` | `bool` | an instruction moves the stack pointer that is not a call or a return, whose moves balance |
| `direct` | `std.collections.vector.Vector[u64]` | a bit per register row, set for each row something writes, the rows sharing its storage left unmarked (`written`) |
| `named` | `std.collections.vector.Vector[bool]` | by slot, whether an operand names it |
| `exits` | `std.collections.vector.Vector[bool]` | by instruction, whether it leaves the function, as a return or a jump to a symbol or a tail call's through a register does (`instruction.leaves`), or a jump through the register the instruction before it sets to a symbol (`instruction.leaves_through`) |
| `leads` | `std.collections.vector.Vector[bool]` | by instruction, whether it heads the sequence an exit after it ends, the epilogue going before it, as risc-v's auipc of a tail call |

## Functions

### refused_at

```mach
pub fun refused_at(e: Error) opt[Instruction]
```

the instruction a refusal names, of the function read, none for one that names none

### none

```mach
pub fun none(a: *std.allocator.Allocator) Facts
```

facts of no instruction, which `dnit` gives back

### written

```mach
pub fun written(x: *Facts, at: *Locations, row: u32) bool
```

whether anything writes storage register row `row` of `at` shares

### dnit

```mach
pub fun dnit(x: *Facts) err[std.allocator.Error]
```

give back the facts' storage

### writes

```mach
pub fun writes(f: *Function, fx: *Effects, at: *Locations, id: Instruction, direct: *std.collections.vector.Vector[u64]) err[Error]
```

the register rows one instruction writes, as the scan reads them: what
its effects state a row it stands for writes and what an operand of a
pseudo writes by its role, each marked in `direct`, a bit per row, and not
spread to the rows sharing storage with them

| Parameter | |
| :--- | :--- |
| `f` | the function, every operand a location |
| `fx` | the effects of its instructions |
| `at` | the locations of its target |
| `id` | the instruction |
| `direct` | the bits, effect.words of the file's words, which only gain marks |
| **returns** | ok, or why the writes were not read |

### scan

```mach
pub fun scan(a: *std.allocator.Allocator, f: *Function, fx: *Effects, at: *Locations, stack: u32) res[Facts, Error]
```

read the facts of a function

| Parameter | |
| :--- | :--- |
| `a` | the allocator the facts take |
| `f` | the function |
| `fx` | the effects of its instructions |
| `at` | the locations of its target, whose sharing spreads a write |
| `stack` | the stack pointer's row |
| **returns** | the facts, or why they were not read |

### allocated

```mach
pub fun allocated(a: *std.allocator.Allocator, from: *Facts, f: *Function, origins: Slice[u32], spills: Slice[Slot], shared: Slice[Slot], used: Slice[u32]) res[Facts, Error]
```

the facts of a function allocated from the function `from` holds the facts
of, the locations in `used` written and each spill slot named

| Parameter | |
| :--- | :--- |
| `a` | the allocator the facts take |
| `from` | the facts of the function it was allocated from |
| `f` | the allocated function, the input's slots first |
| `origins` | each instruction's instruction of the input, spill.NONE for one the allocator inserted |
| `spills` | the slots made for values in pieces |
| `shared` | the slots that share another's storage, never named |
| `used` | the locations the allocation assigned, every register a list's value covers among them, and any it overwrites beside |
| **returns** | the facts, or the allocator's refusal |

