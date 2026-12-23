[mirl](../README.md) / [machine](README.md) / **formed**

# mirl.machine.formed

the instructions that form a value from constants alone

an instruction forms a constant when it is one row of the set that writes one virtual register and does nothing
else, as masc's row and effect state it: every bit of the value written, through a view that keeps none of it, no
other operand written, no flag, register or memory written, no
control transfer, and nothing read but immediates and symbols: no register an operand names but one that reads as zero,
as risc-v's `addi rd, x0, k` and aarch64's `orr rd, xzr, #k` read, no flag, no register no operand names, and no
memory the program writes. the one exception is the configuration state the instruction
states (`mirl.machine.vstate`): a row that touches no register beside its operands but those masc's hooks say the
state is held in, and keeps the state, reads there the state itself, as risc-v's vmv.v.i reads vl and vtype. memory read so is a cell the linker reserves for a symbol's address
and the loader fills, as x86-64's load of a symbol's address through the global offset table, or a constant global
the module defines and nothing outside it may replace, as a float or vector constant read from read-only data
(`mirl.legal.pool`). x86-64's mov of an immediate and movabs, aarch64's movz and risc-v's lui are such rows too. two instructions of one row whose operands but
the written one are the same form the same value, so one register formed once holds what both would (`same`), and an
instruction like the one that formed a value forms it again where the allocator carries it in pieces
(`mirl.machine.alloc.remade`). two that state configuration states form one value only under one state, and one
formed again states its state too, which `mirl.machine.configure` sets where it is not in force. a public value is the only one formed so, so neither sharing nor forming again moves
a secret. a value is built from constants (`built`) when it is formed so, or by one such row that reads, beside
immediates and symbols, registers that hold values built from constants, as aarch64 makes a float by fmov from a
word movz forms, or reads a cell through such a register, as the base of an address or offset by a symbol naming the
cell, as aarch64's load of a symbol's address through the global offset table reads the page adrp formed: one register built once holds what both would, but only a formed value is formed again by the
allocator, which a built one, reading registers, is not.

Source: [`src/machine/formed.mach`](../../../src/machine/formed.mach)

Uses types from [`mirl.machine.instruction`](instruction.md), [`mirl.machine.operand`](operand.md).

| Type | | |
| :--- | :--- | :--- |
| [`Formed`](#formed) | `rec` | the value a constant forming instruction writes: the operand that writes it and its virtual register |

| Functions | |
| :--- | :--- |
| [`nothing`](#nothing) | whether no member of `s` is set |
| [`formed`](#formed-1) | the value `d` of function `f` forms from constants alone, none where it is no such instruction |
| [`built`](#built) | the value `d` of function `f` builds from constants: one it forms (`formed`), or one it forms as `formed` does but from registers too, each of which `constant` marks as holding a value built so, as aarch64's fmov of a word movz formed into a float register |
| [`names_own`](#names_own) | whether operand `n` of `d` names the register `x` writes, which a self-constant operation reads as well |
| [`same`](#same) | whether two constant forming instructions form the same value: one row, one configuration state or none, and the same operands but the written ones, which write registers of one class and width |
| [`count`](#count) | add one to `counts`, by virtual register, for each operand of `d` that writes one |

---

## Types

### Formed

```mach
pub rec Formed {
    at:      u32;
    virtual: mirl.machine.operand.Virtual;
}
```

the value a constant forming instruction writes: the operand that writes it and its virtual register

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `u32` | the operand |
| `virtual` | `mirl.machine.operand.Virtual` | the register |

## Functions

### nothing

```mach
pub fun nothing(s: masc.core.effect.Set) bool
```

whether no member of `s` is set

### formed

```mach
pub fun formed(m: *Module, f: *Function, d: *InstructionData, room: *mirl.machine.instruction.Room) opt[Formed]
```

the value `d` of function `f` forms from constants alone, none where it is no such instruction

| Parameter | |
| :--- | :--- |
| `m` | the module `f` is selected from, which states what its globals are |
| `f` | the function |
| `d` | the instruction |
| **returns** | the value, or none |

### built

```mach
pub fun built(m: *Module, f: *Function, d: *InstructionData, constant: *std.collections.vector.Vector[bool], room: *mirl.machine.instruction.Room) opt[Formed]
```

the value `d` of function `f` builds from constants: one it forms (`formed`), or one it forms as `formed` does but
from registers too, each of which `constant` marks as holding a value built so, as aarch64's fmov of a word movz
formed into a float register

| Parameter | |
| :--- | :--- |
| `m` | the module `f` is selected from |
| `f` | the function |
| `d` | the instruction |
| `constant` | per virtual register, whether it holds a value built from constants |
| **returns** | the value, or none |

### names_own

```mach
pub fun names_own(d: *InstructionData, x: Formed, n: usize) bool
```

whether operand `n` of `d` names the register `x` writes, which a self-constant operation reads as well

### same

```mach
pub fun same(f: *Function, a: *InstructionData, at_a: Formed, b: *InstructionData, at_b: Formed) bool
```

whether two constant forming instructions form the same value: one row, one configuration state or none, and the
same operands but the written ones, which write registers of one class and width

### count

```mach
pub fun count(f: *Function, d: *InstructionData, counts: *std.collections.vector.Vector[u32])
```

add one to `counts`, by virtual register, for each operand of `d` that writes one

