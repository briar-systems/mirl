[mirl](../../README.md) / [machine](../README.md) / [frame](README.md) / **lay**

# mirl.machine.frame.lay

the layout of a frame, read from the convention row and masc's rows

a downward stack, from the canonical frame address down:
- the return address a call pushed, where the row says a call pushes it
- the saved registers: the frame record at the offsets the row states when
  the frame keeps its pointer, then every other callee-saved register the
  function writes, each at its own slot of the width the row keeps it at,
  then the fixed emergency slots of a frame that keeps its pointer and
  reaches them there. under an unwind encoding that reads an epilogue by
  its shape the saves the prologue pushes come first, just below the return
  address in the order they are pushed
- the scaled area: the slots whose size scales, each at an offset per unit
  of the scale's multiplier, the area's size per unit a multiple of the
  stack's alignment so every multiplier keeps it: the saves, then the
  emergency slots of a kind that scales, then the local slots
- the local slots, largest alignment first, below them the fixed emergency
  slots of any other frame that reserves them, those of the stack pointer's
  kind lowest
- the outgoing area at the stack pointer: the largest stack argument of any
  call, and at least the row's shadow space when there is a call, in fixed
  bytes and, where a call passes a stack piece of scaled size or at an
  offset that scales, bytes per unit too. its scaled part is its own move of
  the stack pointer, after the fixed parts' in the prologue and before them
  in each epilogue

a call's stack pieces are addressed from the stack pointer at the call: a
fixed piece at its fixed offset, and a scaled one at its offset's fixed
bytes plus its bytes per unit, the convention placing every scaled piece
past the fixed ones. the outgoing area's fixed bytes are the most any
piece's fixed part reaches and its bytes per unit the most any scaled part
reaches, rounded to the stack's alignment, so every piece of every call
lies within it and every slot above it sits that many bytes per unit
further from the stack pointer
the whole is rounded once, at the bottom, so the stack pointer keeps the row's
alignment at each call, and where no call needs it the alignment the slots
there do (`bottom_of`). the saves are rounded apart from the slots below them
only where the stack pointer stops between the two, to what it keeps wherever
it stands. a leaf that keeps no frame pointer and fits the row's red zone
takes it and never moves the stack pointer. incoming stack arguments are at
the canonical frame address plus their offsets.

every emergency slot of the stack pointer's kind lies where the frame code
reaches it with no scratch, as the frame code itself answers: off the frame
pointer, or off the stack pointer where that alone reaches, and a frame
that keeps no pointer keeps one where neither reaches

Source: [`src/machine/frame/lay.mach`](../../../../src/machine/frame/lay.mach)

Uses types from [`mirl.ir.id`](../../ir/id.md), [`mirl.machine.alloc.location`](../alloc/location.md), [`mirl.machine.instruction`](../instruction.md).

| Type | | |
| :--- | :--- | :--- |
| [`Withheld`](#withheld) | `rec` | the registers an allocation left to its frame |
| [`Request`](#request) | `rec` | what the frame reads beside the function |
| [`Error`](#error) | `tag` | why a frame was not laid out |
| [`Bank`](#bank) | `rec` | the emergency slots of one kind a frame reserves |
| [`Spot`](#spot) | `rec` | a register to save and where |
| [`Plan`](#plan) | `rec` | a laid out frame and what writing it needs |

| Functions | |
| :--- | :--- |
| [`refused_at`](#refused_at) | the instruction a refusal names, of the function read, none for one that names none |
| [`dnit`](#dnit) | give back a plan's storage |
| [`scratches_of`](#scratches_of) | the registers the prologue and epilogues may overwrite: those calls clobber of a class that holds values as the stack pointer does (`class.addresses`) that carry no argument, result, indirect address, variadic count or return address, in the order the convention lists its clobbers, which depend on the row alone |
| [`keeps_pointer`](#keeps_pointer) | whether a frame is one the frame keeps a pointer for, which the allocator's allowed set must then leave the pointer out of: the row keeps it always, or the function allocates dynamically, moves its stack pointer, has a local slot aligned past the stack's alignment, under a row whose call stack is unwound has a slot that scales, or could hold an emergency slot of the stack pointer's kind the frame code reaches off the stack pointer only through a scratch, which `lay` then reaches off the frame pointer where the frame reserves one |
| [`keeps_base`](#keeps_base) | whether a frame keeps the row's base register (`Keeper.base`), which the allocator's allowed set must then leave out as it does the frame pointer: a frame that realigns its stack pointer and moves it otherwise, by a dynamic allocation or an instruction that is not a call or return, holds the realigned stack pointer there for the life of the function and addresses its locals off it |
| [`pairs`](#pairs) | whether a frame saves and restores its registers two by two where its code moves two at once |
| [`standing`](#standing) | the registers a frame saves whatever allocation gives, which a register of their class it gives may then be saved beside: the frame pointer and the base register where the frame keeps them, and the link register where the function calls or the record holds it |
| [`facts`](#facts) | the facts of a function before allocation, which `keeps_pointer` reads and `lay` reads of its allocation, its stack pointer's moves read where its row keeps a stack in memory off a stack pointer |
| [`saved_size`](#saved_size) | the bytes the frame code moves to save the preserved register `reg` of the row `row`, at the width the row keeps it, none for a register it has no slot for |
| [`lay`](#lay) | lay out the frame of an allocated function |
| [`block_writes`](#block_writes) | whether an inline block writes a register sharing storage with `reg`, as its implicit locations state |

---

## Types

### Withheld

```mach
pub rec Withheld {
    pointer: bool;
    base:    bool;
}
```

the registers an allocation left to its frame

| Field | Type | |
| :--- | :--- | :--- |
| `pointer` | `bool` | the frame pointer |
| `base` | `bool` | the base register |

### Request

```mach
pub rec Request {
    convention: *Resolved;
    at:         *Locations;
    helper:     opt[mirl.ir.id.Symbol];
    exit:       opt[mirl.ir.id.Symbol];
    naked:      bool;
    returns:    opt[u16];
    noreturn:   bool;
    clobbers:   Clobbers;
    called:     u64;
    owned:      Slice[u64];
    code:       *Admitted;
    scratches:  Slice[masc.core.register.Id];
    red:        u64;
    coded:      bool;
    landing:    Emits;
    withheld:   Withheld;
}
```

what the frame reads beside the function

| Field | Type | |
| :--- | :--- | :--- |
| `convention` | `*Resolved` | the target's convention row resolved against its selection |
| `at` | `*Locations` | the locations of the target |
| `helper` | `opt[mirl.ir.id.Symbol]` | the module's symbol for the routine the row's prologue calls to probe, none where it calls none or the module declares none |
| `exit` | `opt[mirl.ir.id.Symbol]` | the module's symbol for the global holding the routine the row's returns leave through, none where they return or the module declares none |
| `naked` | `bool` | the function states `naked`, so its body is laid as written |
| `returns` | `opt[u16]` | the column of the return address in the architecture's call frame information, none for one that has none |
| `noreturn` | `bool` | the function, a naked one, states `noreturn`, so it holds no return address |
| `clobbers` | `Clobbers` | what the function's calls leave undefined, as the selection stated it under each callee's row |
| `called` | `u64` | the widest alignment the row of any call the function makes keeps at the call under the build, 0 for none |
| `owned` | `Slice[u64]` | the mask, of the clobbers' words, of the register rows a call under the function's own row clobbers |
| `code` | `*Admitted` | the target's frame code bound to the function's selection, whose reach places the emergency slots |
| `scratches` | `Slice[masc.core.register.Id]` | the registers the prologue and epilogues may overwrite under the row, as `scratches_of` lists them |
| `red` | `u64` | the bytes below the stack pointer a leaf may keep its frame in, the row's red zone where the target's system grants one |
| `coded` | `bool` | whether the object's format writes a frame to its unwind table as windows' unwind codes, which take what the row's encoding states of one. any other table takes every rule of a frame |
| `landing` | `Emits` | what the function begins with ahead of its prologue, the target's entry landing where an indirect branch may enter it and the function's selection admits the landing, none otherwise (`mirl.machine.select.landing`) |
| `withheld` | `Withheld` | what the allocation the frame is laid out for was not given, nothing where there is none yet |

### Error

```mach
pub tag Error: u8 {
    alloc: std.allocator.Error;
    foreign;
    stackless;
    stack;
    unlocated: mirl.machine.alloc.location.Unlocated;
    pointer;
    taken: masc.core.register.Id;
    record;
    outgoing: Slot;
    slot:     Slot;
    scales;
    storage: masc.core.register.Id;
    reach;
    unkept:    masc.core.register.Id;
    unreached: Slot;
    undecided: mirl.machine.instruction.Undecided;
    naked;
    probe;
    unwind;
    exit;
}
```

why a frame was not laid out

| Case | Payload | |
| :--- | :--- | :--- |
| `alloc` | `std.allocator.Error` | the allocator refused storage |
| `foreign` |  | the convention's register file is not the function's |
| `stackless` |  | the row has no stack in memory and the function needs one |
| `stack` |  | the row homes its stack pointer in no register |
| `unlocated` | `mirl.machine.alloc.location.Unlocated` | a register the frame reads that the locations refused, and why |
| `pointer` |  | the frame needs a frame pointer, or a base register beside it, and the row has none |
| `taken` | `masc.core.register.Id` | the function writes the frame pointer or base register the frame keeps though its allocation was not given it, as an inline block's footprint may |
| `record` |  | the row's record saves the return address away from where a call pushes it |
| `outgoing` | `Slot` | an outgoing slot in a function that makes no call |
| `slot` | `Slot` | a slot of both fixed and scaled size, or a scaled one aligned past the stack's alignment |
| `scales` |  | slots scaled by more than one scale |
| `storage` | `masc.core.register.Id` | a register to save whose storage is no slot's size |
| `reach` |  | a frame larger than an offset holds |
| `unkept` | `masc.core.register.Id` | the frame needs its frame pointer or base register, which the allocation took, for a slot the allocation added or an emergency slot, so the function is allocated again with it withheld |
| `unreached` | `Slot` | an emergency slot of the stack pointer's kind the frame code reaches with no scratch from no base, the frame pointer kept, by the slot: its offset is past the code's range from either |
| `undecided` | `mirl.machine.instruction.Undecided` | an instruction whose transfer or footprint turns on an operand that names no register |
| `naked` |  | a naked function that needs a slot, which it has no frame for |
| `probe` |  | a frame the row's prologue probes that moves its stack pointer past a page with no helper routine the module declares, or by a scaled or dynamic amount, which the frame writes no probe for yet, or whose saves alone move past a page where the prologue moves them apart from the locals |
| `unwind` |  | a frame that moves or saves under a row whose unwind encoding states only a shape the frame does not keep: under either windows encoding a frame with a scaled area, a realigned frame with no frame pointer, or a record the row links where the codes cannot state the frame pointer set (`settable`), under compact unwind a frame whose record is not its first pair saved, and a frame that pushes its saves with a scaled area or a push not just below the one before |
| `exit` |  | a function whose row's returns leave through a routine whose global the module declares none of |

### Bank

```mach
pub rec Bank {
    like:  masc.core.register.Id;
    count: u32;
}
```

the emergency slots of one kind a frame reserves

| Field | Type | |
| :--- | :--- | :--- |
| `like` | `masc.core.register.Id` | a register of the kind, whose storage sizes each slot |
| `count` | `u32` | how many |

### Spot

```mach
pub rec Spot {
    register: masc.core.register.Id;
    slot:     u32;
    depth:    u64;
    scaled:   bool;
    width:    u16;
    pushed:   bool;
}
```

a register to save and where

| Field | Type | |
| :--- | :--- | :--- |
| `register` | `masc.core.register.Id` | the register |
| `slot` | `u32` | its slot among the slots the frame adds, from 0 |
| `depth` | `u64` | for a fixed slot, the bytes from the canonical frame address down to it, and for a scaled one its bytes per unit below the saves |
| `scaled` | `bool` | whether it is in the scaled area |
| `width` | `u16` | the bytes of it an unwinder restores from a fixed slot, as mink's frame records state a save's width |
| `pushed` | `bool` | whether the prologue pushes it and the epilogues pop it, rather than store and load it |

### Plan

```mach
pub rec Plan {
    layout:    Layout;
    added:     std.collections.vector.Vector[SlotData];
    spots:     std.collections.vector.Vector[Spot];
    facts:     Facts;
    empty:     bool;
    top:       u64;
    pushed:    u64;
    per:       u64;
    out:       u64;
    scale:     u8;
    locals:    u64;
    scratches: Slice[masc.core.register.Id];
    align:     u64;
    unwound:   bool;
    bounded:   bool;
    scoped:    bool;
    early:     bool;
    paired:    bool;
    apart:     bool;
    shaped:    bool;
    exit:      opt[mirl.ir.id.Symbol];
    outermost: opt[u16];
}
```

a laid out frame and what writing it needs

| Field | Type | |
| :--- | :--- | :--- |
| `layout` | `Layout` | the layout, over the function's slots and then the added ones |
| `added` | `std.collections.vector.Vector[SlotData]` | the slots the frame adds, one per saved register, then its emergency slots |
| `spots` | `std.collections.vector.Vector[Spot]` | where each saved register goes, in the order the prologue saves, those it pushes first |
| `facts` | `Facts` | what the function's instructions show |
| `empty` | `bool` | the frame moves nothing and saves nothing |
| `top` | `u64` | the bytes from the canonical frame address to the bottom of the saved registers, a multiple of the stack's alignment |
| `pushed` | `u64` | the bytes of the saves the prologue pushes, just below the return address |
| `per` | `u64` | the scaled area's bytes per unit, a multiple of the alignment |
| `out` | `u64` | the scaled outgoing area's bytes per unit, a multiple of the alignment, at the bottom of the frame |
| `scale` | `u8` | its scale |
| `locals` | `u64` | the bytes of the local slots and the outgoing area |
| `scratches` | `Slice[masc.core.register.Id]` | the registers the prologue and epilogues may overwrite, in the order the frame code is offered them |
| `align` | `u64` | the stack's alignment at a call |
| `unwound` | `bool` | whether the frame states call frame rules, which a row whose code no unwinder walks leaves out |
| `bounded` | `bool` | whether those rules mark the prologue's end and state no rule past it outside an epilogue scope, as windows' unwind codes, in an object whose format writes them |
| `scoped` | `bool` | whether a bounded frame states each epilogue as a scope, marked begun and ended with its undo rules between, as windows' arm64 unwind codes do and x64's, which state no epilogue, do not |
| `early` | `bool` | whether the prologue sets the frame pointer before the saves it stores, as windows' x64 codes state every stored save from where it was set |
| `paired` | `bool` | whether the prologue and epilogues move two adjacent saves of one size in one instruction where the frame code has one |
| `apart` | `bool` | whether the prologue moves the stack pointer for the saves and then for the locals, the row's prologue's |
| `shaped` | `bool` | whether the encoding's unwinder knows an epilogue by its shape alone, so every epilogue takes that shape, saves pushed or none |
| `exit` | `opt[mirl.ir.id.Symbol]` | the global holding the routine every return leaves through past its epilogue, none where the function returns |
| `outermost` | `opt[u16]` | the column of the return address the frame states as lost all through it, since no caller lies past it, none for every other |

## Functions

### refused_at

```mach
pub fun refused_at(e: Error) opt[Instruction]
```

the instruction a refusal names, of the function read, none for one that names none

### dnit

```mach
pub fun dnit(p: *Plan) err[std.allocator.Error]
```

give back a plan's storage

### scratches_of

```mach
pub fun scratches_of(r: *Registers, stack: masc.core.register.Id, out: *std.collections.vector.Vector[masc.core.register.Id]) err[std.allocator.Error]
```

the registers the prologue and epilogues may overwrite: those calls clobber
of a class that holds values as the stack pointer does (`class.addresses`)
that carry no argument, result, indirect address, variadic count or return
address, in the order the convention lists its clobbers, which depend on
the row alone

### keeps_pointer

```mach
pub fun keeps_pointer(f: *Function, x: *Facts, r: Request) res[bool, Error]
```

whether a frame is one the frame keeps a pointer for, which the
allocator's allowed set must then leave the pointer out of: the row keeps
it always, or the function allocates dynamically, moves its stack pointer,
has a local slot aligned past the stack's alignment, under a row whose call
stack is unwound has a slot that scales, or could hold an emergency slot of
the stack pointer's kind the frame code reaches off the stack pointer only
through a scratch, which `lay` then reaches off the frame pointer where the
frame reserves one. a slot the allocation adds may need the pointer too, as
one an avx-512 zmm register is spilled to does. that is known once the slot
is there, and `lay` refuses `unkept` where the allocation took the pointer

| Parameter | |
| :--- | :--- |
| `f` | the function |
| `x` | its facts, as `facts` reads them |
| `r` | the convention and locations |
| **returns** | whether it keeps one, or why not |

### keeps_base

```mach
pub fun keeps_base(f: *Function, x: *Facts, r: Request) bool
```

whether a frame keeps the row's base register (`Keeper.base`), which the
allocator's allowed set must then leave out as it does the frame pointer: a
frame that realigns its stack pointer and moves it otherwise, by a dynamic
allocation or an instruction that is not a call or return, holds the
realigned stack pointer there for the life of the function and addresses
its locals off it. a frame only a slot of the allocation realigns is
refused `unkept` as `keeps_pointer` says

| Parameter | |
| :--- | :--- |
| `f` | the function |
| `x` | its facts, as `facts` reads them |
| `r` | the convention and locations |
| **returns** | whether it keeps one |

### pairs

```mach
pub fun pairs(r: Request) bool
```

whether a frame saves and restores its registers two by two where its code moves two at once

| Parameter | |
| :--- | :--- |
| `r` | the convention and locations |
| **returns** | whether it does |

### standing

```mach
pub fun standing(f: *Function, x: *Facts, r: Request, withheld: Withheld, out: *std.collections.vector.Vector[u32]) err[Error]
```

the registers a frame saves whatever allocation gives, which a register of their class it gives may then be saved
beside: the frame pointer and the base register where the frame keeps them, and the link register where the function
calls or the record holds it

| Parameter | |
| :--- | :--- |
| `f` | the function |
| `x` | its facts, as `facts` reads them |
| `r` | the convention and locations |
| `withheld` | what `keeps_pointer` and `keeps_base` said |
| `out` | their locations, in place of what it held |
| **returns** | ok, or why one has no location |

### facts

```mach
pub fun facts(a: *std.allocator.Allocator, f: *Function, fx: *Effects, r: Request) res[Facts, Error]
```

the facts of a function before allocation, which `keeps_pointer` reads and
`lay` reads of its allocation, its stack pointer's moves read where its row
keeps a stack in memory off a stack pointer

| Parameter | |
| :--- | :--- |
| `a` | the allocator the facts take |
| `f` | the function |
| `fx` | the effects of its instructions |
| `r` | the convention and locations |
| **returns** | the facts, or why the scan was refused |

### saved_size

```mach
pub fun saved_size(regs: *masc.core.register.Available, row: *Convention, reg: masc.core.register.Id) opt[Offset]
```

the bytes the frame code moves to save the preserved register `reg` of the row `row`, at the width the row keeps
it, none for a register it has no slot for

### lay

```mach
pub fun lay(a: *std.allocator.Allocator, f: *Function, from: *Facts, origins: Slice[u32], spills: Slice[Slot], shared: Slice[Slot], used: Slice[u32], r: Request, reserve: Slice[Bank]) res[Plan, Error]
```

lay out the frame of an allocated function

| Parameter | |
| :--- | :--- |
| `a` | the allocator the plan takes |
| `f` | the function, every operand a location |
| `from` | the facts of the function it was allocated from, as `facts` reads them |
| `origins` | each instruction's instruction of that function |
| `spills` | the slots its allocation made for values in pieces |
| `shared` | the slots that share another's storage, which take no space |
| `used` | the locations its allocation assigned, every register a list's value covers among them |
| `r` | the convention and locations |
| `reserve` | the emergency slots the frame reserves, by kind, each holding one register of its kind |
| **returns** | the plan, or why the frame was refused |

### block_writes

```mach
pub fun block_writes(file: *masc.core.register.File, d: *InstructionData, reg: masc.core.register.Id) bool
```

whether an inline block writes a register sharing storage with `reg`, as
its implicit locations state

