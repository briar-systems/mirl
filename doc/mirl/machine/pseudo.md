[mirl](../README.md) / [machine](README.md) / **pseudo**

# mirl.machine.pseudo

the target-neutral pseudo-instructions, which emit no bytes

each pseudo is one row of the table below: the kind and role of each of its
operand positions. a variadic row repeats every position the same number of
times, each position's repeats together and in order, so a parallel copy is
its destinations and then its sources. a copy moves a value between any two
locations, registers, cells or frame slots, which the lowering of copies
turns into the target's moves once the frame has placed every slot. a
table names blocks, the targets of the indirect jump before it, which every
walk of block operands reads as its block's successors, and so do targets,
for a jump that reads a table another block holds.

Source: [`src/machine/pseudo.mach`](../../../src/machine/pseudo.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Pseudo`](#pseudo) | `def` | a pseudo-instruction, as its row in the table |
| [`Kind`](#kind) | `def` | what a pseudo's operand position admits |
| [`Position`](#position) | `rec` | one operand position of a pseudo |
| [`Row`](#row) | `rec` | one pseudo |

| Functions | |
| :--- | :--- |
| [`copies`](#copies) | whether a pseudo is a copy: a copy, a parallel copy, a spill or a reload, each its destinations then its sources |
| [`marks`](#marks) | whether a pseudo marks where a slot's storage begins or ends |
| [`jumps`](#jumps) | whether a pseudo names the blocks the indirect jump before it goes to, a jump table or the targets of one elsewhere |
| [`row`](#row-1) | the row of a pseudo, none when it names none |
| [`position`](#position-1) | the position an operand stands at among `operands` of a pseudo's row, none when the count does not fit the row |
| [`named`](#named) | the pseudo a row's name spells, none when the table has no such row |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `COPY` | `Pseudo` | `0` |  |
| `PARALLEL_COPY` | `Pseudo` | `1` |  |
| `SPILL` | `Pseudo` | `2` |  |
| `RELOAD` | `Pseudo` | `3` |  |
| `FRAME_SETUP` | `Pseudo` | `4` |  |
| `FRAME_DESTROY` | `Pseudo` | `5` |  |
| `DYNAMIC` | `Pseudo` | `6` | a dynamic allocation: its destination gets the address of a new block of as many bytes as its source holds, below every slot of the frame, which the frame expands into its stack pointer moves |
| `ADDRESS` | `Pseudo` | `7` | the address of a frame slot plus a displacement, which the frame expands once offsets are known |
| `TABLE` | `Pseudo` | `8` | a jump table: one entry per operand, the address of its block, in order |
| `SLOT_BEGIN` | `Pseudo` | `9` | where the storage of a frame slot begins and ends, as the ir's `slot.begin` and `slot.end` state it: neither reads nor writes the slot, the sharing of frame slots reads them, and the lowering of copies drops them |
| `SLOT_END` | `Pseudo` | `10` |  |
| `TARGETS` | `Pseudo` | `11` | the blocks the indirect jump before it goes to, read from a jump table that ends another block: one entry per operand, as the table states them |
| `REGISTER` | `Kind` | `0` |  |
| `SLOT` | `Kind` | `1` |  |
| `LOCATION` | `Kind` | `2` |  |
| `BLOCK` | `Kind` | `3` |  |
| `IMMEDIATE` | `Kind` | `4` |  |

## Types

### Pseudo

```mach
pub def Pseudo: u8
```

a pseudo-instruction, as its row in the table

### Kind

```mach
pub def Kind: u8
```

what a pseudo's operand position admits

| Field | Type | |
| :--- | :--- | :--- |
| `REGISTER` |  | a register of any class |
| `SLOT` |  | a frame slot |
| `LOCATION` |  | a register of any class or a frame slot |
| `BLOCK` |  | a block of the function |
| `IMMEDIATE` |  | a number |

### Position

```mach
pub rec Position {
    kind: Kind;
    role: masc.core.operand.Role;
}
```

one operand position of a pseudo

| Field | Type | |
| :--- | :--- | :--- |
| `kind` | `Kind` | what it admits |
| `role` | `masc.core.operand.Role` | how the pseudo uses it |

### Row

```mach
pub rec Row {
    name:      str;
    positions: *Position;
    count:     u32;
    variadic:  bool;
}
```

one pseudo

| Field | Type | |
| :--- | :--- | :--- |
| `name` | `str` | the spelling the text form prints |
| `positions` | `*Position` | its operand positions |
| `count` | `u32` | how many positions there are |
| `variadic` | `bool` | whether the positions repeat, at least once |

## Functions

### copies

```mach
pub fun copies(p: Pseudo) bool
```

whether a pseudo is a copy: a copy, a parallel copy, a spill or a reload, each its destinations then its sources. it
moves a value whole between its locations, and a frame slot among them holds as many bytes as the move does, so a
slot a copy names is sized by the value it holds

### marks

```mach
pub fun marks(p: Pseudo) bool
```

whether a pseudo marks where a slot's storage begins or ends

### jumps

```mach
pub fun jumps(p: Pseudo) bool
```

whether a pseudo names the blocks the indirect jump before it goes to, a jump table or the targets of one elsewhere

### row

```mach
pub fun row(p: Pseudo) opt[*Row]
```

the row of a pseudo, none when it names none

### position

```mach
pub fun position(r: *Row, operands: u32, at: u32) opt[*Position]
```

the position an operand stands at among `operands` of a pseudo's row, none
when the count does not fit the row

### named

```mach
pub fun named(name: View) opt[Pseudo]
```

the pseudo a row's name spells, none when the table has no such row

