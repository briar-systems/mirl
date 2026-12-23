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
writes (`again`). a value is made again from its frame address before its constant, which a slot address is not.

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
| [`made`](#made-1) | whether a value is made again |
| [`own`](#own) | whether operand `n` of `t`, the instruction a value is made again by as `held` states, names the register it writes: the written operand, and each other that names that register, as a self-constant operation reads it (`formed.names_own`) |
| [`again`](#again) | whether instruction `d` of a form is a copy of the instruction a value is made again by, its write at the same operand and every operand that names the register written (`own`) naming the one it writes, every other operand the same and under the same configuration state |
| [`addressed`](#addressed) | the frame address a slot address of operands `d` writes, the slot NONE for an instruction that is none |
| [`moved`](#moved-1) | the move of an instruction that writes a register as another plus a number by an offset relation its row states, and does nothing else, its registers virtual or physical |
| [`frames`](#frames) | the frame address each virtual register of `f` holds at every write, into `out` by register, the slot NONE for one that holds none |
| [`of`](#of) | what each virtual register of `f` is made again from, into `out` by register: its frame address where every write of it forms one, else the constant every write of it gives, an instruction that forms it from constants alone or a copy of a value that holds it (`constants`), else nothing |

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
}
```

the instruction of the input a value made again is a copy of

| Field | Type | |
| :--- | :--- | :--- |
| `instruction` | `mirl.machine.operand.Instruction` | the instruction that forms the value |
| `at` | `u32` | the operand that writes the value |

### Made

```mach
pub tag Made: u8 {
    none;
    frame:    At;
    constant: Copied;
}
```

what a value carried in pieces is made again from at each run of its reads, in place of a reload

| Case | Payload | |
| :--- | :--- | :--- |
| `none` |  | nothing, so it is stored after each write and reloaded |
| `frame` | `At` | a slot address of this slot and displacement |
| `constant` | `Copied` | a copy of the one instruction that writes it |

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

### made

```mach
pub fun made(m: Made) bool
```

whether a value is made again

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
pub fun again(input: *Function, d: *InstructionData, held: Copied) bool
```

whether instruction `d` of a form is a copy of the instruction a value is made again by, its write at the same
operand and every operand that names the register written (`own`) naming the one it writes, every other operand the
same and under the same configuration state

| Parameter | |
| :--- | :--- |
| `input` | the function the form is of |
| `d` | the instruction of the form |
| `held` | the copy the value is made again by |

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
of it forms one, else the constant every write of it gives, an instruction that forms it from constants alone or a
copy of a value that holds it (`constants`), else nothing. `m` is the module `f` is selected from

| Parameter | |
| :--- | :--- |
| `a` | the allocator the reading takes |
| `m` | the module `f` is selected from |
| `f` | the function |
| `out` | what each virtual register is made from, by register |
| **returns** | ok, or the allocator's refusal |

