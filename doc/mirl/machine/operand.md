[mirl](../README.md) / [machine](README.md) / **operand**

# mirl.machine.operand

the operands of a machine instruction

an operand of a row opcode stands at one of the row's operand positions, so
what a position admits is masc's row and never restated here.

Source: [`src/machine/operand.mach`](../../../src/machine/operand.mach)

Uses types from [`mirl.ir.id`](../ir/id.md).

| Type | | |
| :--- | :--- | :--- |
| [`Virtual`](#virtual) | `def` | a virtual register, as an id into its function |
| [`Slot`](#slot) | `def` | a frame slot, as an id into its function |
| [`Block`](#block) | `def` | a machine block, as an id into its function |
| [`Instruction`](#instruction) | `def` | a machine instruction, as an id into its function |
| [`Symbol`](#symbol) | `rec` | a reference to a symbol's address |
| [`Partner`](#partner) | `rec` | the address of an instruction a label marks, which a low part's relocation names as the partner of the high part there |
| [`Register`](#register) | `tag` | a register an operand names, before or after allocation |
| [`Tied`](#tied) | `rec` | a register a two-address form reads and writes, written to dest and read from source, which allocation gives one location |
| [`Address`](#address) | `rec` | a memory address an operand names at a position of masc's memory shape, as a base plus a scaled index plus a displacement, or a pre-indexed base, its registers virtual before allocation and assigned after it, the rest masc's address |
| [`List`](#list) | `rec` | a list of registers an operand names at a position of masc's list shape, as a structure load's registers, which may wrap from the last to the first: `count` members from `first`, each following the one before as masc's list states, wrapping where it wraps |
| [`Member`](#member) | `rec` | one member of a virtual register of a tuple class, as the low or the high half of a pair, which a copy reads or writes through the view the member is of the tuple, so a pair is made from its words and taken apart into them |
| [`Operand`](#operand) | `tag` | one operand |

| Functions | |
| :--- | :--- |
| [`writes_back`](#writes_back) | whether an address writes its base back, as a pre- or post-indexed one does |
| [`named`](#named) | the registers operand `o` names, written to `out`, which holds MOST_NAMED: its own register, a tie's dest then its source, a list's first member, the tuple a member is of, or an address's base, index and segment that it has, in that order |
| [`renamed`](#renamed) | operand `o` with the registers `named` lists replaced, in its order, by `rs`: a register operand takes the shape of its replacement, and a member stays a member of a virtual replacement |
| [`same_register`](#same_register) | whether two registers are the same register |
| [`same`](#same) | whether two operands naming the symbols of one module are the same operand |
| [`symbolic`](#symbolic) | whether an address names a symbol or a partner, which its displacement is the address of |
| [`physical_of`](#physical_of) | the register a register operand is, none for anything allocation leaves |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `MOST_NAMED` | `u32` | `3` | the most registers one operand names, an address's base, index and segment |

## Types

### Virtual

```mach
pub def Virtual: u32
```

a virtual register, as an id into its function

### Slot

```mach
pub def Slot: u32
```

a frame slot, as an id into its function

### Block

```mach
pub def Block: u32
```

a machine block, as an id into its function

### Instruction

```mach
pub def Instruction: u32
```

a machine instruction, as an id into its function

### Symbol

```mach
pub rec Symbol {
    symbol: mirl.ir.id.Symbol;
    addend: i64;
    kind:   *mink.model.reloc.Kind;
}
```

a reference to a symbol's address

| Field | Type | |
| :--- | :--- | :--- |
| `symbol` | `mirl.ir.id.Symbol` | the function or global of the module |
| `addend` | `i64` | added to the symbol's address |
| `kind` | `*mink.model.reloc.Kind` | the relocation kind, a row of mink's relocation vocabulary |

### Partner

```mach
pub rec Partner {
    label: u32;
    kind:  *mink.model.reloc.Kind;
}
```

the address of an instruction a label marks, which a low part's relocation
names as the partner of the high part there

| Field | Type | |
| :--- | :--- | :--- |
| `label` | `u32` | the label of the instruction |
| `kind` | `*mink.model.reloc.Kind` | the relocation kind, a row of mink's relocation vocabulary |

### Register

```mach
pub tag Register: u8 {
    virtual:  Virtual;
    physical: Physical;
}
```

a register an operand names, before or after allocation

| Case | Payload | |
| :--- | :--- | :--- |
| `virtual` | `Virtual` | a virtual register |
| `physical` | `Physical` | an assigned location |

### Tied

```mach
pub rec Tied {
    dest:   Register;
    source: Register;
}
```

a register a two-address form reads and writes, written to dest and read
from source, which allocation gives one location

| Field | Type | |
| :--- | :--- | :--- |
| `dest` | `Register` | the register written |
| `source` | `Register` | the register read |

### Address

```mach
pub rec Address {
    base:      opt[Register];
    index:     opt[Register];
    segment:   opt[Register];
    scale:     u8;
    disp:      i64;
    symbol:    opt[Symbol];
    partner:   opt[Partner];
    mode:      masc.core.operand.Mode;
    extend:    u32;
    broadcast: u8;
    frame:     opt[Slot];
}
```

a memory address an operand names at a position of masc's memory shape, as
a base plus a scaled index plus a displacement, or a pre-indexed base, its registers
virtual before allocation and assigned after it, the rest masc's address. its base
may be a frame slot in place of a register, which names no register: the lowering
of copies, once the frame is laid out, makes it the register the slot's place is
taken from and adds the place's offset into the displacement
(`mirl.machine.frame.based`), as it places a spill or a reload

| Field | Type | |
| :--- | :--- | :--- |
| `base` | `opt[Register]` | the base register, none for an address with no base or a frame base |
| `index` | `opt[Register]` | the index register, none for none |
| `segment` | `opt[Register]` | the segment override, none for none |
| `scale` | `u8` | the index is scaled by 1 \<\< scale |
| `disp` | `i64` | the displacement, 0 under a symbol or a partner, which carries its addend |
| `symbol` | `opt[Symbol]` | a symbol the displacement is the address of, none for a constant one |
| `partner` | `opt[Partner]` | the labelled instruction the displacement is the address of, as a jump table's, none for none. an address names a symbol or a partner, never both |
| `mode` | `masc.core.operand.Mode` | how the address is formed, a mode of masc's, which states the ones that write the base back |
| `extend` | `u32` | how the index is extended before it is scaled, a member of the position's extends, 0 for an index taken as it is |
| `broadcast` | `u8` | one element repeated 1 \<\< broadcast times, 0 for none |
| `frame` | `opt[Slot]` | the frame slot whose address is the base, in place of a base register, none for none |

### List

```mach
pub rec List {
    first: Register;
    count: u8;
}
```

a list of registers an operand names at a position of masc's list shape, as
a structure load's registers, which may wrap from the last to the first: `count`
members from `first`, each following the one before as masc's list states,
wrapping where it wraps. a virtual register as the first names a value
covering the whole list, which allocation holds as one group

| Field | Type | |
| :--- | :--- | :--- |
| `first` | `Register` | the first member |
| `count` | `u8` | how many members |

### Member

```mach
pub rec Member {
    virtual: Virtual;
    index:   u8;
}
```

one member of a virtual register of a tuple class, as the low or the high
half of a pair, which a copy reads or writes through the view the member is
of the tuple, so a pair is made from its words and taken apart into them

| Field | Type | |
| :--- | :--- | :--- |
| `virtual` | `Virtual` | the virtual register, of a tuple class |
| `index` | `u8` | the member, in the order the class states its members |

### Operand

```mach
pub tag Operand: u8 {
    virtual:   Virtual;
    physical:  Physical;
    immediate: i64;
    slot:      Slot;
    symbol:    Symbol;
    block:     Block;
    tied:      Tied;
    partner:   Partner;
    address:   Address;
    list:      List;
    literal:   masc.core.operand.Bytes;
    member:    Member;
    absent;
}
```

one operand

| Case | Payload | |
| :--- | :--- | :--- |
| `virtual` | `Virtual` | a virtual register |
| `physical` | `Physical` | an assigned location |
| `immediate` | `i64` | a constant |
| `slot` | `Slot` | a frame slot |
| `symbol` | `Symbol` | a symbol's address |
| `block` | `Block` | a machine block |
| `tied` | `Tied` | a destination and the source held to it |
| `partner` | `Partner` | the address of a labelled instruction |
| `address` | `Address` | a memory address of registers, a displacement and a symbol |
| `list` | `List` | a list of registers |
| `literal` | `masc.core.operand.Bytes` | bytes the instruction holds whole, borrowed from storage that outlives the function, as a 128-bit constant or a string |
| `member` | `Member` | one member of a virtual register of a tuple class, which only a copy or a parallel copy names |
| `absent` |  | nothing, at a position the row takes one or none of, as an evex row's opmask and zeroing left out |

## Functions

### writes_back

```mach
pub fun writes_back(a: Address) bool
```

whether an address writes its base back, as a pre- or post-indexed one does

### named

```mach
pub fun named(o: Operand, out: *Register) u32
```

the registers operand `o` names, written to `out`, which holds MOST_NAMED:
its own register, a tie's dest then its source, a list's first member, the
tuple a member is of, or an address's base, index and segment that it has,
in that order. a frame base names no register, so no allocation reads one for it

### renamed

```mach
pub fun renamed(o: Operand, rs: *Register) Operand
```

operand `o` with the registers `named` lists replaced, in its order, by
`rs`: a register operand takes the shape of its replacement, and a member
stays a member of a virtual replacement. a member's location names the
register of the member, which `rs` cannot state, so a member renamed to a
location is that location whole and its member is the caller's to take

### same_register

```mach
pub fun same_register(a: Register, b: Register) bool
```

whether two registers are the same register

### same

```mach
pub fun same(a: Operand, b: Operand) bool
```

whether two operands naming the symbols of one module are the same operand

### symbolic

```mach
pub fun symbolic(a: Address) bool
```

whether an address names a symbol or a partner, which its displacement is the address of

### physical_of

```mach
pub fun physical_of(o: Operand) opt[Physical]
```

the register a register operand is, none for anything allocation leaves

