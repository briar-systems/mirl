[mirl](../../README.md) / [machine](../README.md) / [alloc](README.md) / **remade**

# mirl.machine.alloc.remade

the values a function forms from a frame slot's address and constants alone, or from constants alone

a value is a pure function of the frame pointer and constants when every
write of it is a slot address (`pseudo.ADDRESS`: a slot and a displacement)
or an instruction that writes it as another such value plus a number and
does nothing else, as masc's offset relation states x86 lea, aarch64's add of
an immediate and risc-v addi, writing the whole of a register of the class
it reads, since a relation holds only in the low bits of the narrower
register it names. such a value is never stored: the allocator
leaves its writes out and makes it again, a slot address of its slot and
displacement, at each run of its reads (`spill`), and the value map proves
what it made against this same reading of the input (`value`). so a frame
address never passes through memory, and every access through it stays off
a register the frame sets from the stack or frame pointer, as a constant-time
walk places it. the reading runs over the function's writes to a fixed
point: each value starts with no address, takes the one its first write
gives, and loses it to a write that gives another, to a write by any other
instruction, and to a write from a value that has none. each instruction is
read once and each value changes at most twice, so the reading is linear in
the function.

a value is a constant when every write of it gives one constant: an instruction that forms it from constants alone
(`mirl.machine.formed`), as x86-64's movabs or a load of a symbol's address from the global offset table, or a whole
copy of a value that holds it, as a loop header's parameter constant hoisting carries the constant in
(`mirl.opt.hoist`). it too is never stored where the allocator carries it in pieces: the forming write is left out
and a copy of that instruction, its write given the piece, makes it again at each run of its reads, and the value map
and the contents proof take such a copy as the value only where it is that instruction but for the register it
writes (`again`). the instruction may also read one register whose value is made again so itself, as aarch64's add of
a symbol's low bits reads the page adrp formed and its fmov the word movz did. the values it is made through are then
a chain, and it is made again by all of it, each link into a register of its own that the next one reads. a link whose
instruction carries a label, as risc-v's auipc, holds a number told from its own place, so it is no constant and is
never made again for its other reads (`Made.part`): only the one that names its label makes a constant of it, and a
copy of the two stands side by side, the first under a label of its own that the second names. a value is
made again from its frame address before its constant, which a slot address is not.

Source: [`src/machine/alloc/remade.mach`](../../../../src/machine/alloc/remade.mach)

Uses types from [`mirl.machine.operand`](../operand.md).

| Type | | |
| :--- | :--- | :--- |
| [`At`](#at) | `rec` | the frame address a value holds: its slot's address plus `disp`, NONE as the slot for a value that holds none |
| [`Copied`](#copied) | `rec` | the instruction of the input a value made again is a copy of |
| [`Made`](#made) | `tag` | what a value carried in pieces is made again from at each run of its reads, in place of a reload |
| [`Moved`](#moved) | `rec` | an instruction that writes a register as another plus a number and does nothing else |

| Functions | |
| :--- | :--- |
| [`through`](#through) | the constant a value is made again from, a virtual register of the input, NONE for one made from nothing else |
| [`made`](#made-1) | whether a value is made again |
| [`recipe`](#recipe) | the instruction a copy of which gives value `m` to what is made again through it, none for one no other is made from |
| [`names`](#names) | the label an operand of `d` names as its partner, NO_LABEL where none does |
| [`naming`](#naming) | operand `o` naming label `to` where it names a partner |
| [`own`](#own) | whether operand `n` of `t`, the instruction a value is made again by as `held` states, names the register it writes: the written operand, and each other that names that register, as a self-constant operation reads it (`formed.names_own`) |
| [`again`](#again) | whether instruction `d` of a form, which the allocator inserted, gives value `v` again where what it reads holds the value it is made from: it is a copy of the instruction `v` is made again by (`copies`), and where that one names a label, the instruction right before it is such a copy of the one that holds the label, under the label `d` names and into the register it reads |
| [`source`](#source) | the one virtual register instruction `d` names that its operand `at` does not write, NONE where it names none and MANY where it names more than one |
| [`given`](#given) | the operand of `d`, a copy made to give a constant again, that writes the register it is given, NONE for none |
| [`reading`](#reading) | operand `o` of an instruction that reads one virtual register, reading `v` in its place |
| [`addressed`](#addressed) | the frame address a slot address of operands `d` writes, the slot NONE for an instruction that is none |
| [`moved`](#moved-1) | the move of an instruction that writes a register as another plus a number by an offset relation its row states, and does nothing else, its registers virtual or physical |
| [`frames`](#frames) | the frame address each virtual register of `f` holds at every write, into `out` by register, the slot NONE for one that holds none |
| [`of`](#of) | what each virtual register of `f` is made again from, into `out` by register: its frame address where every write of it forms one, else the constant every write of it gives, an instruction that forms it from constants or a copy of a value that holds it (`constants`), else nothing |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NONE` | `u32` | `0xffffffff` | no slot |

## Types

### At

```mach
pub rec At {
    slot: u32;
    disp: i64;
}
```

the frame address a value holds: its slot's address plus `disp`, NONE as the slot for a value that holds none

| Field | Type | |
| :--- | :--- | :--- |
| `slot` | `u32` | the slot, NONE for none |
| `disp` | `i64` | the bytes past the slot's start |

### Copied

```mach
pub rec Copied {
    instruction: mirl.machine.operand.Instruction;
    at:          u32;
    from:        u32;
}
```

the instruction of the input a value made again is a copy of

| Field | Type | |
| :--- | :--- | :--- |
| `instruction` | `mirl.machine.operand.Instruction` | the instruction that forms the value |
| `at` | `u32` | the operand that writes the value |
| `from` | `u32` | the virtual register of the input the instruction reads, a constant made again itself, NONE for an instruction that reads none |

### Made

```mach
pub tag Made: u8 {
    none;
    frame:    At;
    constant: Copied;
    part:     Copied;
}
```

what a value carried in pieces is made again from at each run of its reads, in place of a reload

| Case | Payload | |
| :--- | :--- | :--- |
| `none` |  | nothing, so it is stored after each write and reloaded |
| `frame` | `At` | a slot address of this slot and displacement |
| `constant` | `Copied` | a copy of the one instruction that writes it, after what it reads is made again |
| `part` | `Copied` | nothing of its own, as what it holds is told from the place of the labelled instruction that writes it, but a copy of that one right ahead of the instruction that names it, where that one is made again |

### Moved

```mach
pub rec Moved {
    to:   u32;
    from: u32;
    by:   i64;
}
```

an instruction that writes a register as another plus a number and does nothing else

| Field | Type | |
| :--- | :--- | :--- |
| `to` | `u32` | the operand it writes, a virtual register |
| `from` | `u32` | the operand whose register it starts from, a virtual register or an address whose base is one |
| `by` | `i64` | the number it adds |

## Functions

### through

```mach
pub fun through(m: Made) u32
```

the constant a value is made again from, a virtual register of the input, NONE for one made from nothing else

### made

```mach
pub fun made(m: Made) bool
```

whether a value is made again

### recipe

```mach
pub fun recipe(m: Made) opt[Copied]
```

the instruction a copy of which gives value `m` to what is made again through it, none for one no other is made from

### names

```mach
pub fun names(d: *InstructionData) u32
```

the label an operand of `d` names as its partner, NO_LABEL where none does

### naming

```mach
pub fun naming(o: Operand, to: u32) Operand
```

operand `o` naming label `to` where it names a partner

### own

```mach
pub fun own(t: *InstructionData, held: Copied, n: usize) bool
```

whether operand `n` of `t`, the instruction a value is made again by as `held` states, names the register it
writes: the written operand, and each other that names that register, as a self-constant operation reads it
(`formed.names_own`). a copy of it names its new register at each

| Parameter | |
| :--- | :--- |
| `t` | the instruction |
| `held` | how the value is made again by it |
| `n` | the operand |
| **returns** | true if it names the register written |

### again

```mach
pub fun again(input: *Function, made: Slice[Made], origin: Slice[u32], d: *InstructionData, ahead: *InstructionData, v: u32) bool
```

whether instruction `d` of a form, which the allocator inserted, gives value `v` again where what it reads holds the
value it is made from: it is a copy of the instruction `v` is made again by (`copies`), and where that one names a
label, the instruction right before it is such a copy of the one that holds the label, under the label `d` names and
into the register it reads

| Parameter | |
| :--- | :--- |
| `input` | the function the form is of |
| `made` | what each value of the input is made again from |
| `origin` | the virtual register of the input each of the form carries the value of |
| `d` | the instruction of the form |
| `ahead` | the one right before it in its block, nil for none |
| `v` | the value |

### source

```mach
pub fun source(d: *InstructionData, at: u32) u32
```

the one virtual register instruction `d` names that its operand `at` does not write, NONE where it names none and
MANY where it names more than one

### given

```mach
pub fun given(d: *InstructionData) u32
```

the operand of `d`, a copy made to give a constant again, that writes the register it is given, NONE for none

### reading

```mach
pub fun reading(o: Operand, v: u32) Operand
```

operand `o` of an instruction that reads one virtual register, reading `v` in its place

### addressed

```mach
pub fun addressed(d: *InstructionData) At
```

the frame address a slot address of operands `d` writes, the slot NONE for an instruction that is none

### moved

```mach
pub fun moved(d: *InstructionData) opt[Moved]
```

the move of an instruction that writes a register as another plus a number by an offset relation its row states,
and does nothing else, its registers virtual or physical. none for any other

### frames

```mach
pub fun frames(a: *std.allocator.Allocator, f: *Function, storage: bool, out: *std.collections.vector.Vector[At]) err[std.allocator.Error]
```

the frame address each virtual register of `f` holds at every write, into `out` by register, the slot NONE for one
that holds none. every write is read once: one that gives a fixed address or none is taken at once, and a step is
carried from its source by a worklist, each value changing at most twice. a value no write reaches once that settles
holds no address, so a step from it then gives none. `storage` reads the slot alone, as the storage rule follows an
address (`mirl.machine.lifetime`): a copy of a virtual register into another of its class is a step too, so is an
address that adds an index to a value's or a slot's, and every displacement reads as 0, so a value written as its
slot's address at two displacements, as a pointer stepped through a loop, holds that slot. the allocator's reading
takes a copy as a write of another kind, since a copy is no instruction it makes again, and keeps the displacement it
makes the value again at

| Parameter | |
| :--- | :--- |
| `a` | the allocator the reading takes |
| `f` | the function |
| `storage` | whether to read the slot alone, as the storage rule does |
| `out` | the address each virtual register holds, by register |
| **returns** | ok, or the allocator's refusal |

### of

```mach
pub fun of(a: *std.allocator.Allocator, m: *Module, f: *Function, out: *std.collections.vector.Vector[Made]) err[std.allocator.Error]
```

what each virtual register of `f` is made again from, into `out` by register: its frame address where every write
of it forms one, else the constant every write of it gives, an instruction that forms it from constants or a
copy of a value that holds it (`constants`), else nothing. `m` is the module `f` is selected from

| Parameter | |
| :--- | :--- |
| `a` | the allocator the reading takes |
| `m` | the module `f` is selected from |
| `f` | the function |
| `out` | what each virtual register is made from, by register |
| **returns** | ok, or the allocator's refusal |

