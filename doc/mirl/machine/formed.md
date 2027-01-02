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
(`mirl.legal.pool`), where the read is not volatile. x86-64's mov of an immediate and movabs, aarch64's movz and risc-v's lui are such rows too. two instructions of one row whose operands but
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
| [`Held`](#held) | `rec` | what is known of the virtual registers an instruction reads |

| Functions | |
| :--- | :--- |
| [`nothing`](#nothing) | whether no member of `s` is set |
| [`reads_named_cells`](#reads_named_cells) | whether row `r` of `d` reads memory and every read of it is of a cell a symbol among its operands names, so no write of memory changes what it reads |
| [`formed`](#formed-1) | the value `d` of function `f` forms from constants alone, none where it is no such instruction |
| [`built`](#built) | the value `d` of function `f` builds from constants: one it forms (`formed`), or one it forms as `formed` does but from registers too, each of which `held` says holds a value built so, as aarch64's fmov of a word movz formed into a float register |
| [`derived`](#derived) | the value `d` of an expansion derives from constants alone, whatever marks it carries: as `built` does, and also through a register that holds a cell's address, and by the low part of an address naming the instruction of its high part, as risc-v's `addi` after `auipc` |
| [`addresses`](#addresses) | whether the value `x` that `d` derives (`derived`) is a cell's address, or the high part of one: `d` accesses no memory and reads nothing but symbols naming cells, the partner of one and registers `held` says hold such an address |
| [`names_own`](#names_own) | whether operand `n` of `d` names the register `x` writes, which a self-constant operation reads as well |
| [`same`](#same) | whether two constant forming instructions form the same value: one row, one configuration state or none, and the same operands but the written ones, which write registers of one class and width |
| [`alike`](#alike) | whether two constant forming instructions form the same value (`same`), where a partner of `a` that names label `mark_a` and one of `b` that names `mark_b` name the same, as the low parts of two addresses name the high part each of them is added to |
| [`written`](#written) | the virtual register operand `n` of `d` writes, none where it writes none |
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

### Held

```mach
pub rec Held {
    constant: *std.collections.vector.Vector[bool];
    cells:    *std.collections.vector.Vector[bool];
    labels:   bool;
}
```

what is known of the virtual registers an instruction reads

| Field | Type | |
| :--- | :--- | :--- |
| `constant` | `*std.collections.vector.Vector[bool]` | per virtual register, whether it holds a value built from constants, nil where none is asked |
| `cells` | `*std.collections.vector.Vector[bool]` | per virtual register, whether it holds the address of a cell, nil where the reader does not ask (`derived`) |
| `labels` | `bool` | whether the reader follows labels, so an instruction that carries one, or names another's by a partner, may form a value, as risc-v's auipc and addi |

## Functions

### nothing

```mach
pub fun nothing(s: masc.core.effect.Set) bool
```

whether no member of `s` is set

### reads_named_cells

```mach
pub fun reads_named_cells(m: *Module, d: *InstructionData, r: *masc.core.row.Row) bool
```

whether row `r` of `d` reads memory and every read of it is of a cell a symbol among its operands names, so no write
of memory changes what it reads. the symbol alone says so, whatever register holds the rest of the address, as
aarch64's load adds the low bits of a symbol to the page of it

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
pub fun built(m: *Module, f: *Function, d: *InstructionData, held: Held, room: *mirl.machine.instruction.Room) opt[Formed]
```

the value `d` of function `f` builds from constants: one it forms (`formed`), or one it forms as `formed` does but
from registers too, each of which `held` says holds a value built so, as aarch64's fmov of a word movz formed into a
float register

| Parameter | |
| :--- | :--- |
| `m` | the module `f` is selected from |
| `f` | the function |
| `d` | the instruction |
| `held` | what the registers it reads hold |
| **returns** | the value, or none |

### derived

```mach
pub fun derived(m: *Module, f: *Function, d: *InstructionData, held: Held, room: *mirl.machine.instruction.Room) opt[Formed]
```

the value `d` of an expansion derives from constants alone, whatever marks it carries: as `built` does, and also
through a register that holds a cell's address, and by the low part of an address naming the instruction of its high
part, as risc-v's `addi` after `auipc`. a reader follows the expansion in order and states in `held` what each
register holds where `d` stands, so a mark is what this gives and never what it reads

| Parameter | |
| :--- | :--- |
| `m` | the module `f` is selected from |
| `f` | the function |
| `d` | the instruction |
| `held` | what the registers it reads hold there |
| **returns** | the value, or none |

### addresses

```mach
pub fun addresses(m: *Module, f: *Function, d: *InstructionData, x: Formed, held: Held) bool
```

whether the value `x` that `d` derives (`derived`) is a cell's address, or the high part of one: `d` accesses no
memory and reads nothing but symbols naming cells, the partner of one and registers `held` says hold such an address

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

### alike

```mach
pub fun alike(f: *Function, a: *InstructionData, at_a: Formed, mark_a: u32, b: *InstructionData, at_b: Formed, mark_b: u32) bool
```

whether two constant forming instructions form the same value (`same`), where a partner of `a` that names label
`mark_a` and one of `b` that names `mark_b` name the same, as the low parts of two addresses name the high part each
of them is added to

### written

```mach
pub fun written(f: *Function, d: *InstructionData, n: u32) opt[mirl.machine.operand.Virtual]
```

the virtual register operand `n` of `d` writes, none where it writes none

### count

```mach
pub fun count(f: *Function, d: *InstructionData, counts: *std.collections.vector.Vector[u32])
```

add one to `counts`, by virtual register, for each operand of `d` that writes one

