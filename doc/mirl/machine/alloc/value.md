[mirl](../../README.md) / [machine](../README.md) / [alloc](README.md) / **value**

# mirl.machine.alloc.value

the value map: the copies, spills and reloads of an allocated virtual form
whose destination already holds what they move, which an optimised
compilation leaves out. the allocation checker proves what is left out by a
rule of its own (`mirl.machine.alloc.contents`)

the map follows the form under its assignment and holds, at each point,
the values of the input each location and each frame slot holds: a value
of the input is one of its virtual registers, and a place holds it, and the
part of it a group's register covers, when the last write of that place's
storage put it there and nothing wrote the value since. an instruction the
input has writes its values: each place of a virtual register it writes
then holds that register's value of the input and nothing else, every
other place holding the value before holds it no longer, and every place
sharing storage with one it writes, by an operand, its footprint or a
clobber, holds nothing. a copy, a spill or a reload the allocator inserted
moves what its source holds to its destination, and so does a copy of the
input between two virtual registers of one class, which besides gives its
destination its own value, or between a virtual register and a register of
its class: one from a register gives its destination its own value and
leaves the register holding that value too, where both hold all its bits,
since the copy made them equal, and a copy, spill or reload of the input
between a virtual register and a frame slot moves as one between it and a
register of its class does. a frame slot is the bytes of its root it
covers, and a write of any of them leaves every slot sharing one holding
nothing: an instruction of the input writes the bytes of a kept root it
states (`stored.written`), a plain store then moving its register to the
bytes it writes as a spill would (`stored.plain`), and a slot of the input
whose root lets its address out holds nothing (`stored.escaped`). a slot address the allocator inserted to make a
value again holds that value only when the input forms that very frame
address, slot and displacement, at every write of it (`remade.of`), and a
copy of the instruction a constant is formed by holds it only where it is
that instruction but for the register it writes (`remade.again`), and
since that address or constant is one value through the function the other places
holding it keep it, unless some path reaches the write with the value
unwritten: those places held it only as storage nothing wrote holds any
value, and hold it no longer. a read of a virtual register is proved when
its place holds its value of the input, or when no write of that value
reaches it, a read of storage nothing wrote, as a copy into one member of a
tuple reads the others.

a copy may be dropped from the form when its destination already holds a
value its source holds and every path to it writes that value, so the two
places hold the same bits, or when it moves a place to itself. a dropped
copy writes nothing, so its destination goes on holding what it held, and
beside it only what of its source's the bits the two agree on cover: a
truncated integer both hold leaves the bits above it apart, where the copy
would have made them the source's. a copy that
declassifies is never dropped, and neither is a parallel copy. a copy
naming a register moves a value only where the register and the other place
each hold all of its bits, and is dropped only where the value covers one of
them, as for any other place, so a parameter kept in a preserved register
across a call is not copied back into the register it still holds.

the map at a block's start is the meet of its predecessors' maps at their
ends: a place holds a value there when it holds it at the end of every
predecessor that writes the value. the blocks are walked in linear order,
a block again only when its map at its start changed, the earliest such
block first (`mirl.ir.cfg.rounds.earliest`), until no block's map changes.
the linear order keeps each loop's blocks together, so a loop settles
before the blocks past its exits are walked, and a block past every loop is
walked once its predecessors are settled, not again for each loop before it
that a later round would settle. since the maps only lose what they hold once every predecessor is
seen, the copies each block's last walk found are those whose places hold
one value. the pairs held are chained by place and
by value, so a write touches only the pairs of the places and values it
names, and a copy marks the values one of its places holds before it asks
for each of the other's, so it costs the pairs of both and not their product.

once the copies to drop are found, a slot the allocator made whose every
reload is dropped is read by nothing, so its spills are left out too
(`unread`). only reloads read such a slot, so leaving its spills out takes
from the map only what the slot holds, which no kept copy moves. a dropped
reload that gave its register a value it did not hold keeps the spills, since
the slot alone shows that the register holds it.

one working map runs through every block. a map at a block's start or end
is a tree of its pairs by place, and of its defined and sure sets by word,
shared with the maps it was made from and never changed once made. a
block's map at its end is the one at its start with the places and words
it touched made anew, the working map is moved to the next block's start
by the places and words where the two trees differ, and meeting two maps
descends only where their trees differ, giving back the old tree where the
meet leaves it as it was, so a change is a new root. a block costs its
writes and what changes, not the pairs it carries, and a block is walked
once per change of its map at its start.

the map also states where each value binding record of the input finds its
value: the record binds the value its virtual register holds where it stands,
and a virtual register's location holds other values once its own is dead, so
only a place the map says holds the value there gives it. a record stands
before the first instruction the result keeps from its own on, so its place
must hold the value there as well. a slot whose spills are left out holds
nothing for a record.

a slot of the input that stands for a value's spill (`mirl.machine.alloc.stored`) is the input's to write once the
value is dead, so each instruction of the input that writes one a record reads is stated too, and the record holds
only up to it.

Source: [`src/machine/alloc/value.mach`](../../../../src/machine/alloc/value.mach)

Uses types from [`mirl.machine.alloc.live`](live.md), [`mirl.machine.alloc.remade`](remade.md), [`mirl.machine.alloc.stored`](stored.md).

| Type | | |
| :--- | :--- | :--- |
| [`Given`](#given) | `rec` | what the map is built from |
| [`Error`](#error) | `tag` | why the map refused a form |
| [`Overwrite`](#overwrite) | `rec` | an instruction of the form that writes a slot of the input some record reads its value in |

| Functions | |
| :--- | :--- |
| [`bound`](#bound) | whether some of the records `points` reads a virtual register, so `located` has a place to find |
| [`located`](#located) | the copies of a form that may be dropped, each one whose places hold one value where it stands with the others dropped, so all of them may be dropped at once, with them the spills to a slot no reload kept reads, and where the input's records find their values once those are |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NONE` | `u32` | `0xffffffff` | no instruction, place or value |

## Types

### Given

```mach
pub rec Given {
    f:         *Function;
    input:     *Function;
    remade:    Slice[mirl.machine.alloc.remade.Made];
    origin:    Slice[u32];
    sources:   Slice[u32];
    at:        *Locations;
    locations: Slice[u32];
    l:         *Live;
    events:    mirl.machine.alloc.live.Events;
    graph:     *Graph;
    regs:      *masc.core.register.Available;
    sizes:     *Sizes;
    frames:    *mirl.machine.alloc.stored.Frames;
    homes:     Slice[u32];
    spills:    Slice[Slot];
    drops:     bool;
}
```

what the map is built from

| Field | Type | |
| :--- | :--- | :--- |
| `f` | `*Function` | the virtual form |
| `input` | `*Function` | the function the form is of |
| `remade` | `Slice[mirl.machine.alloc.remade.Made]` | per value of the input, what it is made again from, as the allocation's plan read it (`remade.of`) |
| `origin` | `Slice[u32]` | each virtual register of the form's register of the input, whose value it carries |
| `sources` | `Slice[u32]` | each instruction of the form's instruction of the input, NONE for one the allocator inserted |
| `at` | `*Locations` | the locations of the target |
| `locations` | `Slice[u32]` | each virtual register's location, NONE for one with none |
| `l` | `*Live` | the form's liveness |
| `events` | `mirl.machine.alloc.live.Events` | the form's reads and writes, by linear number |
| `graph` | `*Graph` | the form's blocks' edges |
| `regs` | `*masc.core.register.Available` | the registers of the selection, which fix each place's storage |
| `sizes` | `*Sizes` | the storage each class needs through that selection, by class key |
| `frames` | `*mirl.machine.alloc.stored.Frames` | the input's frame reading (`stored.frames`) |
| `homes` | `Slice[u32]` | by virtual register of the input, the slot of the form it is spilled to, NONE for none |
| `spills` | `Slice[Slot]` | the slots the allocator made, which only its spills write and only its reloads read |
| `drops` | `bool` | whether copies whose places hold one value are looked for |

### Error

```mach
pub tag Error: u8 {
    alloc:   std.allocator.Error;
    missing: Site;
}
```

why the map refused a form

| Case | Payload | |
| :--- | :--- | :--- |
| `alloc` | `std.allocator.Error` | the allocator refused storage |
| `missing` | `Site` | a read of a virtual register whose place does not hold its value |

### Overwrite

```mach
pub rec Overwrite {
    at:   Instruction;
    slot: Slot;
}
```

an instruction of the form that writes a slot of the input some record reads its value in

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `Instruction` | the instruction |
| `slot` | `Slot` | the slot, which holds the value no longer once it has run |

## Functions

### bound

```mach
pub fun bound(points: Slice[Point]) bool
```

whether some of the records `points` reads a virtual register, so `located` has a place to find

| Parameter | |
| :--- | :--- |
| `points` | the records |
| **returns** | whether one does |

### located

```mach
pub fun located(a: *std.allocator.Allocator, g: *Given, found: Slice[bool], readings: *std.collections.vector.Vector[Reading], over: *std.collections.vector.Vector[Overwrite]) err[Error]
```

the copies of a form that may be dropped, each one whose places hold one
value where it stands with the others dropped, so all of them may be dropped
at once, with them the spills to a slot no reload kept reads, and where the
input's records find their values once those are

| Parameter | |
| :--- | :--- |
| `a` | the allocator the search takes |
| `g` | the form, its input, its assignment and its liveness |
| `found` | by instruction of the form, its owner's, one false per instruction, set where a copy or a spill nothing reads may be dropped, which none is unless `g.drops` |
| `readings` | by record of the input, what it reads in the allocated function: a place that holds its value there, or nothing where none does |
| `over` | each instruction of the form after which a slot one of `readings` names holds its value no longer |
| **returns** | ok, or why the map refused the form |

