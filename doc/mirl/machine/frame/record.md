[mirl](../../README.md) / [machine](../README.md) / [frame](README.md) / **record**

# mirl.machine.frame.record

what a frame states: where each slot is, which registers it saves where,
and the call frame facts of its prologue and epilogues

an offset is bytes fixed plus bytes per unit of the multiplier of one scale
of the register file, the shape of masc's scaled widths, so a slot of
scaled size and every slot past it have an offset scaled at run time. the
call frame facts are mink's frame records, the rules masc's builder takes
at the instruction they follow, each register numbered by masc's dwarf
column. mink owns their bytes in every encoding.

Source: [`src/machine/frame/record.mach`](../../../../src/machine/frame/record.mach)

Uses types from [`mirl.ir.id`](../../ir/id.md).

| Type | | |
| :--- | :--- | :--- |
| [`Offset`](#offset) | `rec` | bytes fixed plus bytes per unit of the multiplier of a scale |
| [`Base`](#base) | `tag` | the register an address is taken from |
| [`Address`](#address) | `rec` | where a slot is |
| [`Place`](#place) | `tag` | where a slot of the function is |
| [`Save`](#save) | `rec` | a register the frame saves |
| [`Statement`](#statement) | `tag` | what a call frame fact states |
| [`Fact`](#fact) | `rec` | a call frame fact at a point of the function |
| [`Emergency`](#emergency) | `rec` | a slot the frame reserves to save a register around a move that takes it where none of its kind is free |
| [`Layout`](#layout) | `rec` | the layout of a frame |
| [`Framed`](#framed) | `rec` | a framed function |

| Functions | |
| :--- | :--- |
| [`past`](#past) | offset `o` moved by `n` fixed bytes |
| [`bytes`](#bytes) | an offset of fixed bytes |
| [`size_of`](#size_of) | the size of a slot as an offset |
| [`saved`](#saved) | the registers a layout saves, in the order the prologue saves them |
| [`base_of`](#base_of) | the register an address of a layout is taken from |
| [`unoriginated`](#unoriginated) | give every instruction a stage added to a framed function in place, past those its origins state, no origin |
| [`layout_dnit`](#layout_dnit) | give back a layout's storage |
| [`dnit`](#dnit) | give back a framed function's storage |
| [`follow`](#follow) | each call frame fact beside the instruction its own now begins or ends at, when a stage writes a function anew, one after an instruction that made none coming before the next |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NONE` | `u32` | `0xffffffff` | no instruction of the input |

## Types

### Offset

```mach
pub rec Offset {
    fixed: i64;
    per:   i64;
    scale: u8;
}
```

bytes fixed plus bytes per unit of the multiplier of a scale

| Field | Type | |
| :--- | :--- | :--- |
| `fixed` | `i64` | the bytes no scale changes |
| `per` | `i64` | the bytes for each unit of the multiplier, 0 when none scales |
| `scale` | `u8` | the scale of the register file, read only when per is nonzero |

### Base

```mach
pub tag Base: u8 {
    stack;
    frame;
    aligned;
}
```

the register an address is taken from

| Case | Payload | |
| :--- | :--- | :--- |
| `stack` |  | the stack pointer, after the prologue |
| `frame` |  | the frame pointer |
| `aligned` |  | the base register, which holds the stack pointer as the prologue realigned it for the life of the function |

### Address

```mach
pub rec Address {
    base:   Base;
    offset: Offset;
}
```

where a slot is

| Field | Type | |
| :--- | :--- | :--- |
| `base` | `Base` | the register its address is taken from |
| `offset` | `Offset` | added to that register |

### Place

```mach
pub tag Place: u8 {
    dropped;
    at: Address;
}
```

where a slot of the function is

| Case | Payload | |
| :--- | :--- | :--- |
| `dropped` |  | nothing names it, so it has no place in the frame |
| `at` | `Address` | its address |

### Save

```mach
pub rec Save {
    register: masc.core.register.Id;
    slot:     Slot;
    offset:   Offset;
    width:    u16;
}
```

a register the frame saves

| Field | Type | |
| :--- | :--- | :--- |
| `register` | `masc.core.register.Id` | the register |
| `slot` | `Slot` | the slot it is saved in |
| `offset` | `Offset` | where that slot is, from the canonical frame address |
| `width` | `u16` | the bytes of it an unwinder restores from a fixed slot, as mink's frame records state a save's width: frame.NATURAL for the part the architecture's own convention keeps, the slot's bytes where the row keeps more |

### Statement

```mach
pub tag Statement: u8 {
    rule: mink.model.frame.Rule;
    begin;
    end;
    closing;
}
```

what a call frame fact states

| Case | Payload | |
| :--- | :--- | :--- |
| `rule` | `mink.model.frame.Rule` | a rule of mink's frame records |
| `begin` |  | an epilogue begins, its undo rules following, as masc's `build.cfi_epilogue_begin` marks one |
| `end` |  | the epilogue ends before its return, as masc's `build.cfi_epilogue_end` marks it |
| `closing` |  | an epilogue begins, whatever the unwind encoding states of it, for the stages that write code beside one. nothing of it reaches masc |

### Fact

```mach
pub rec Fact {
    at:     Instruction;
    after:  bool;
    stated: Statement;
}
```

a call frame fact at a point of the function

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `Instruction` | the instruction it is placed beside |
| `after` | `bool` | whether it follows that instruction, else it comes before it |
| `stated` | `Statement` | what it states |

### Emergency

```mach
pub rec Emergency {
    slot: Slot;
    size: Offset;
    like: masc.core.register.Id;
}
```

a slot the frame reserves to save a register around a move that takes it
where none of its kind is free. a slot of the stack pointer's kind lies at
a fixed offset from its base the frame code reaches with no scratch, and a
slot of another kind may lie where the frame code reaches it only through
scratches of the stack pointer's kind, a slot of a kind that scales in the
scaled area

| Field | Type | |
| :--- | :--- | :--- |
| `slot` | `Slot` | the slot, among the slots the frame adds |
| `size` | `Offset` | its bytes, one register of its kind, per unit of the scale for a kind that scales |
| `like` | `masc.core.register.Id` | a register of its kind: it holds any register of a class alike to this one's in kind, width and arity (`class.alike`) |

### Layout

```mach
pub rec Layout {
    entry:    u64;
    size:     Offset;
    outgoing: u64;
    red:      u64;
    stack:    masc.core.register.Id;
    pointer:  masc.core.register.Id;
    at:       i64;
    realign:  u64;
    base:     masc.core.register.Id;
    slots:    std.collections.vector.Vector[Place];
    saves:    std.collections.vector.Vector[Save];
    reserved: std.collections.vector.Vector[Emergency];
    probe:    opt[mirl.ir.id.Symbol];
    start:    Block;
    enter:    std.collections.vector.Vector[mink.model.frame.Rule];
    leave:    std.collections.vector.Vector[mink.model.frame.Rule];
}
```

the layout of a frame

| Field | Type | |
| :--- | :--- | :--- |
| `entry` | `u64` | the bytes from the canonical frame address to the stack pointer at entry, the return address a call pushed |
| `size` | `Offset` | the bytes from the canonical frame address to the stack pointer after the prologue, 0 for a frame in the red zone |
| `outgoing` | `u64` | the bytes at the stack pointer reserved for the stack arguments and shadow space of the function's calls |
| `red` | `u64` | the bytes below the stack pointer the frame takes in the red zone, the stack pointer never moving |
| `stack` | `masc.core.register.Id` | the stack pointer |
| `pointer` | `masc.core.register.Id` | the frame pointer when the frame keeps one, pointing at the canonical frame address plus `at`, masc's no register when not |
| `at` | `i64` | where the frame pointer points, from the canonical frame address |
| `realign` | `u64` | the alignment the prologue realigns the stack pointer to, 0 for none |
| `base` | `masc.core.register.Id` | the base register holding the realigned stack pointer, where the stack pointer moves in the body, masc's no register when not |
| `slots` | `std.collections.vector.Vector[Place]` | where each slot of the framed function is |
| `saves` | `std.collections.vector.Vector[Save]` | the registers it saves, in the order the prologue saves them |
| `reserved` | `std.collections.vector.Vector[Emergency]` | its emergency slots, each kind's in the order they are taken, empty for a frame that never borrows a register |
| `probe` | `opt[mirl.ir.id.Symbol]` | the routine its prologue calls to probe the pages its stack pointer moves past, none where it probes through none |
| `start` | `Block` | the block the prologue opens, 0 for the entry |
| `enter` | `std.collections.vector.Vector[mink.model.frame.Rule]` | the rules that state the frame as the prologue leaves it, empty for a frame set up at the entry |
| `leave` | `std.collections.vector.Vector[mink.model.frame.Rule]` | the rules that state the frame as it was at the entry, empty for a frame set up at the entry |

### Framed

```mach
pub rec Framed {
    function: Function;
    layout:   Layout;
    facts:    std.collections.vector.Vector[Fact];
    origins:  std.collections.vector.Vector[u32];
}
```

a framed function

| Field | Type | |
| :--- | :--- | :--- |
| `function` | `Function` | the function, its prologue and epilogues written, its dynamic allocations expanded and a slot made for each register it saves |
| `layout` | `Layout` | its frame |
| `facts` | `std.collections.vector.Vector[Fact]` | the call frame rules of its prologue and epilogues, and where each epilogue begins |
| `origins` | `std.collections.vector.Vector[u32]` | each instruction's instruction of the input, NONE for one the frame wrote |

## Functions

### past

```mach
pub fun past(o: Offset, n: i64) Offset
```

offset `o` moved by `n` fixed bytes

### bytes

```mach
pub fun bytes(n: i64) Offset
```

an offset of fixed bytes

### size_of

```mach
pub fun size_of(s: SlotData) Offset
```

the size of a slot as an offset

### saved

```mach
pub fun saved(l: *Layout) Slice[Save]
```

the registers a layout saves, in the order the prologue saves them

### base_of

```mach
pub fun base_of(l: *Layout, a: Address) masc.core.register.Id
```

the register an address of a layout is taken from

### unoriginated

```mach
pub fun unoriginated(x: *Framed) err[std.allocator.Error]
```

give every instruction a stage added to a framed function in place, past those its origins state, no origin

| Parameter | |
| :--- | :--- |
| `x` | the framed function |
| **returns** | ok, or the allocator's refusal |

### layout_dnit

```mach
pub fun layout_dnit(l: *Layout) err[std.allocator.Error]
```

give back a layout's storage

### dnit

```mach
pub fun dnit(x: *Framed) err[std.allocator.Error]
```

give back a framed function's storage

### follow

```mach
pub fun follow(src: *std.collections.vector.Vector[Fact], first: Slice[u32], made: Slice[u32], out: *std.collections.vector.Vector[Fact]) err[std.allocator.Error]
```

each call frame fact beside the instruction its own now begins or ends at,
when a stage writes a function anew, one after an instruction that made
none coming before the next

| Parameter | |
| :--- | :--- |
| `src` | the facts, at the instructions of the input |
| `first` | by input instruction, the first instruction written for it |
| `made` | by input instruction, how many were written for it |
| `out` | where the facts at the written instructions go |
| **returns** | ok, or the allocator's refusal |

