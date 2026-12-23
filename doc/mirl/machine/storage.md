[mirl](../README.md) / [machine](README.md) / **storage**

# mirl.machine.storage

the storage model of the machine form: where a value lies, read from masc

masc states every register's storage as pieces of a bank: the bank it is in,
the bit range its pieces take at each multiplier of its scale, and what a
write through it leaves in the rest of the bank. footprint.of answers what an
instruction reads, writes and kills over those facts, and register.within
where one register lies in another. this module is the one place the machine
form asks them: the locations' sharing, liveness and its kills, the
allocation checker, copy lowering, the spiller and the frame read a location's
storage, its views and its groups here, and no other module restates one.

a memory-backed class states only the bits of each cell, which share storage
with nothing but themselves.

a view is a class whose every register lies in exactly one register of
another class at one placement, and every register of that class holds
exactly one of it, as a 32-bit class lies in the low half of a 64-bit one
or a 64-bit float class in the low part of a vector class. an operand at a position of the view's class may name
a virtual register of the other class, and names the register of the view
within its location once it has one, so no move is made between them.

a group of registers, as a vector group under a multiplier of two, is a
register of its tuple class, whose storage is its members' together, scaled
where theirs scales, which is the size of the slot it spills to. a span of
registers of one class takes its class's storage once per register. a
list's members and their wrap are masc's, which its operand shape states.

Source: [`src/machine/storage.mach`](../../../src/machine/storage.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Storage`](#storage) | `rec` | the storage a value takes in memory, as bits fixed plus bits per unit of the multiplier of one scale that the selection leaves to the implementation, the shape of masc's scaled widths |
| [`View`](#view) | `def` | a class viewed within another, as masc's register file states it |

| Functions | |
| :--- | :--- |
| [`fold`](#fold) | a storage through a selection, its fixed part with every fixed scale folded in |
| [`through`](#through) | a scaled quantity through a selection, its fixed part with every fixed scale folded in |
| [`order`](#order) | the order of two storages folded through one selection, by fixed bits, then bits per unit, then scale, 0 when they are the same storage |
| [`covers`](#covers) | whether storage `outer` takes at least the bits of `inner` under every multiplier, both folded through one selection: a part that scales is only taken by a part of the same scale |
| [`of_register`](#of_register) | the storage of a register row through a selection: its class's width times its pieces, none when both scale with the implementation, which no fixed part plus a part per unit states |
| [`of_class`](#of_class) | the storage any location of a class may need through a selection: the widest of its rows, whose storages are the class's width times their pieces, none when a row's storage is none |
| [`of_group`](#of_group) | the storage a group of `span` registers of a class takes through a selection, the class's once per register and scaled where it scales, the size of the slot the group spills to, none where the class's is none or the span is 0 |
| [`sharing`](#sharing) | the rows of the file `o` indexes that share storage with row `row` at some legal multiplier and some place of each, which is what an allocator assumes when either is unknown, the row itself first |
| [`kills`](#kills) | whether an instruction leaves no bit of register `other` holding its old value, from the parts of its footprint: the words of its clobbers, its row's flags and its writes, the one rule liveness ends a value by |
| [`pseudo_kills`](#pseudo_kills) | whether a pseudo's write of the whole of row `written` leaves no bit of row `other`, which lies within it: the pseudo names no extension, so it ends only what the register it names holds |
| [`view`](#view-1) | class `part` of `file` as a view within class `whole`, none when they are one class, a register of either lies within no register of the other or two, the placements differ between registers or follow no one line across the multipliers, or some register of `whole` holds none |
| [`viewed`](#viewed) | the register of class `part` a view places within register `whole`, none when `whole` holds none |
| [`lies`](#lies) | where register `part` lies within register `whole` at every legal multiplier, one placement whose amounts each vary linearly with the multiplier of the slot masc's lies names, so a group or a pair answers as a single register does |
| [`holds_low`](#holds_low) | whether register `part` holds the low `bits` of register `whole` through a selection: it is `whole`, or lies within it at its lowest bits and takes at least `bits` of storage, as xmm3 holds the low 128 bits of ymm3 |
| [`counterpart`](#counterpart) | the register of `part`'s class that lies within `to` where `part` lies within `from`, as a swap of ax and cx moves what ah held to ch, or of two risc-v groups v0:v3 and v4:v7 moves what v2:v3 held to v6:v7, none where `part` lies within `from` at no one placement or `to` holds none there |
| [`view_kills`](#view_kills) | whether a write through a view leaves no bit of the value of the class it is a view of, as a zeroing write of a low part ends the whole's value and a keeping one does not, by masc's overwrites of its rows and the extension the write states |

---

## Types

### Storage

```mach
pub rec Storage {
    fixed: u64;
    per:   u64;
    scale: u8;
}
```

the storage a value takes in memory, as bits fixed plus bits per unit of
the multiplier of one scale that the selection leaves to the implementation,
the shape of masc's scaled widths

| Field | Type | |
| :--- | :--- | :--- |
| `fixed` | `u64` | the bits no scale changes |
| `per` | `u64` | the bits for each unit of the multiplier, 0 when none scales |
| `scale` | `u8` | the scale of the register file, read only when per is nonzero |

### View

```mach
pub def View: masc.core.register.View
```

a class viewed within another, as masc's register file states it

| Field | Type | |
| :--- | :--- | :--- |
| `placement` |  | where each register of the view lies within the register of the other class holding it, the same for every register, each amount a fixed part plus a part per unit of one slot's multiplier |
| `part` |  | the row of one register of the view |
| `whole` |  | the row of the register of the other class it lies within |

## Functions

### fold

```mach
pub fun fold(regs: *masc.core.register.Available, s: Storage) Storage
```

a storage through a selection, its fixed part with every fixed scale folded in

### through

```mach
pub fun through(regs: *masc.core.register.Available, q: masc.core.quantity.Scaled) Storage
```

a scaled quantity through a selection, its fixed part with every fixed
scale folded in

### order

```mach
pub fun order(a: Storage, b: Storage) i64
```

the order of two storages folded through one selection, by fixed bits, then
bits per unit, then scale, 0 when they are the same storage

### covers

```mach
pub fun covers(outer: Storage, inner: Storage) bool
```

whether storage `outer` takes at least the bits of `inner` under every
multiplier, both folded through one selection: a part that scales is only
taken by a part of the same scale

### of_register

```mach
pub fun of_register(regs: *masc.core.register.Available, row: *masc.core.register.Register) opt[Storage]
```

the storage of a register row through a selection: its class's width times
its pieces, none when both scale with the implementation, which no fixed
part plus a part per unit states

### of_class

```mach
pub fun of_class(regs: *masc.core.register.Available, c: Class) opt[Storage]
```

the storage any location of a class may need through a selection: the
widest of its rows, whose storages are the class's width times their
pieces, none when a row's storage is none

### of_group

```mach
pub fun of_group(regs: *masc.core.register.Available, c: Class, span: u32) opt[Storage]
```

the storage a group of `span` registers of a class takes through a
selection, the class's once per register and scaled where it scales, the
size of the slot the group spills to, none where the class's is none or the
span is 0

### sharing

```mach
pub fun sharing(o: *masc.core.register.Overlaps, row: u32) res[masc.core.register.Span, std.allocator.Error]
```

the rows of the file `o` indexes that share storage with row `row` at some
legal multiplier and some place of each, which is what an allocator assumes
when either is unknown, the row itself first. a tuple shares with every row
its members share with, as a pair with each of its halves, by masc's overlap
index

### kills

```mach
pub fun kills(file: *masc.core.register.File, clobbers: *u64, flags: masc.core.effect.Flags, writes: Slice[masc.core.effect.Written], other: masc.core.register.Id) bool
```

whether an instruction leaves no bit of register `other` holding its old
value, from the parts of its footprint: the words of its clobbers, its
row's flags and its writes, the one rule liveness ends a value by

### pseudo_kills

```mach
pub fun pseudo_kills(file: *masc.core.register.File, written: u32, other: u32) bool
```

whether a pseudo's write of the whole of row `written` leaves no bit of row
`other`, which lies within it: the pseudo names no extension, so it ends
only what the register it names holds

### view

```mach
pub fun view(file: *masc.core.register.File, part: u16, whole: u16) opt[View]
```

class `part` of `file` as a view within class `whole`, none when they are one
class, a register of either lies within no register of the other or two,
the placements differ between registers or follow no one line across the
multipliers, or some register of `whole` holds none

### viewed

```mach
pub fun viewed(file: *masc.core.register.File, whole: masc.core.register.Id, part: u16, v: View) opt[masc.core.register.Id]
```

the register of class `part` a view places within register `whole`, none
when `whole` holds none

### lies

```mach
pub fun lies(file: *masc.core.register.File, part: masc.core.register.Id, whole: masc.core.register.Id) opt[masc.core.register.Placement]
```

where register `part` lies within register `whole` at every legal
multiplier, one placement whose amounts each vary linearly with the
multiplier of the slot masc's lies names, so a group or a pair answers as a
single register does. none where it lies within at none or its placements
follow no one line. arithmetic on its bits resolves it at one multiplier
first (rf.resolve)

### holds_low

```mach
pub fun holds_low(regs: *masc.core.register.Available, part: masc.core.register.Id, whole: masc.core.register.Id, bits: u64) bool
```

whether register `part` holds the low `bits` of register `whole` through a selection: it is `whole`, or lies within it
at its lowest bits and takes at least `bits` of storage, as xmm3 holds the low 128 bits of ymm3. a value of `bits`
held in `whole` is held whole in `part`, which is what a copy of it moves (`mirl.machine.function.virtual`)

### counterpart

```mach
pub fun counterpart(file: *masc.core.register.File, part: masc.core.register.Id, from: masc.core.register.Id, to: masc.core.register.Id) opt[masc.core.register.Id]
```

the register of `part`'s class that lies within `to` where `part` lies
within `from`, as a swap of ax and cx moves what ah held to ch, or of two
risc-v groups v0:v3 and v4:v7 moves what v2:v3 held to v6:v7, none where
`part` lies within `from` at no one placement or `to` holds none there.
the placements compare at every multiplier, as masc's same_placement does.
`to` itself answers when it is of `part`'s class and lies within itself there

### view_kills

```mach
pub fun view_kills(file: *masc.core.register.File, v: View, stated: opt[masc.core.register.Extend]) bool
```

whether a write through a view leaves no bit of the value of the class it is
a view of, as a zeroing write of a low part ends the whole's value and a
keeping one does not, by masc's overwrites of its rows and the extension the write states

