[mirl](../../README.md) / [machine](../README.md) / [copy](README.md) / **lower**

# mirl.machine.copy.lower

the lowering of copies into the target's moves

this runs after the frame, where every operand is a location or a placed
slot. a spill and a reload are each a copy of one pair, the slot written or
read, and a slot's address is the frame code's add of the slot's place to
its base, so each of their moves gets its scratch here, where liveness shows
which registers are free. an address whose base is a frame slot is placed
here too (`mirl.machine.frame.based`), off the place's register, or formed
apart in a free register, or one borrowed through an emergency slot around
the instruction, where its position does not take the place's offset. a copy to the location it reads disappears. the pairs of a parallel
copy are ordered by the storage each pair touches, so that nothing a pair
writes shares storage with what another pair still has to read, and a cycle
is broken by saving the values its readers need in locations the allocation
leaves free across the copy, which liveness of the framed function shows, or
else by the set's swap. a move between two registers or
cells is the set's move for their classes, between a register and a slot the
frame code's load or store at the slot's place, and between two memory
locations, slots or cells, of one size, two moves through a free location
that holds the whole value: one the set moves a cell into and back out of,
or a register the frame code loads and stores at a slot's size. where no
location holds it, a copy between two slots is split into exact parts at
offsets into both, each part the widest the frame code loads and stores one
free register at, so no move takes fewer bytes than the slots hold. where
no location is free for either, an allowed register that holds the value
or splits it, of a kind the frame reserves an emergency slot of with one
left, the stack pointer's kind first, is borrowed through that slot, saved
before the moves and restored after them, as a vector register for a copy
between two slots of scaled size. its save and restore take the free
scratches and scavenge more of the stack pointer's kind where the frame
code reaches its slot only through them. a value
saved to break a cycle goes to a free location holding it the same way, by
the one choice `holds` makes. a free location is one the allocator may
assign that a call clobbers or the frame saves, so writing it never reaches
a caller, and the one taken is the first, by class and then by location,
under which every instruction the moves through it make stands against its
row's register constraints, found by making those moves into a function of
their own for each in turn. the frame code is offered every free register
of a class holding the stack pointer's values (`class.addresses`) as its scratch in the same way, and where it
needs more than are free, the fewest allowed registers of that class its
move names none of, each saved to one of the frame's emergency slots
around the move.
every other instruction is copied, and the call frame facts and origins
follow the instructions they name.

with p pairs in a parallel copy, its order is O(p) beside the storage its
locations share, and a free location is found in O(c) of the candidate
locations, each a query of the holds and of the moves and widths indexed
for the selection.

Source: [`src/machine/copy/lower.mach`](../../../../src/machine/copy/lower.mach)

Uses types from [`mirl.machine.alloc.live`](../alloc/live.md), [`mirl.machine.alloc.location`](../alloc/location.md), [`mirl.machine.frame.code`](../frame/code.md), [`mirl.machine.function`](../function.md).

| Type | | |
| :--- | :--- | :--- |
| [`Request`](#request) | `rec` | what the lowering reads beside the framed function |
| [`At`](#at) | `rec` | an operand of a copy, by its position |
| [`Unnumbered`](#unnumbered) | `rec` | an operand of a copy the locations refused |
| [`Breached`](#breached) | `rec` | a copy whose free locations every instruction of the moves through them does not stand under |
| [`Error`](#error) | `tag` | why a function's copies were not lowered |

| Functions | |
| :--- | :--- |
| [`refused_at`](#refused_at) | the instruction a refusal names, of the function read, none for one that names none |
| [`lower`](#lower) | lower the copies of a framed function into the set's moves |

---

## Types

### Request

```mach
pub rec Request {
    at:        *Locations;
    context:   *masc.core.state.Context;
    clobbered: Slice[masc.core.register.Id];
    allowed:   Slice[Physical];
    pool:      Slice[masc.core.register.Id];
    code:      *Admitted;
    moves:     *Index;
}
```

what the lowering reads beside the framed function

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `*Locations` | the locations of the target |
| `context` | `*masc.core.state.Context` | the selection's context, whose view of the registers fixes each location's storage |
| `clobbered` | `Slice[masc.core.register.Id]` | the registers a call clobbers, which a function writes freely |
| `allowed` | `Slice[Physical]` | the locations the allocator was allowed to assign |
| `pool` | `Slice[masc.core.register.Id]` | the allowed registers of a class holding the stack pointer's values, which the frame code may scavenge and a move between memory may borrow |
| `code` | `*Admitted` | the target's frame code bound to the selection, which loads and stores a slot |
| `moves` | `*Index` | the set's moves, indexed for the selection and the locations |

### At

```mach
pub rec At {
    at:       Instruction;
    position: u32;
}
```

an operand of a copy, by its position

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `Instruction` | the copy |
| `position` | `u32` | the operand's position |

### Unnumbered

```mach
pub rec Unnumbered {
    at:      Instruction;
    operand: u32;
    why:     mirl.machine.alloc.location.Unlocated;
}
```

an operand of a copy the locations refused

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `Instruction` | the copy |
| `operand` | `u32` | its position |
| `why` | `mirl.machine.alloc.location.Unlocated` | why the locations refused it |

### Breached

```mach
pub rec Breached {
    at:     Instruction;
    breach: Breach;
}
```

a copy whose free locations every instruction of the moves through them
does not stand under

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `Instruction` | the copy |
| `breach` | `Breach` | the breach under the first free location |

### Error

```mach
pub tag Error: u8 {
    alloc:       std.allocator.Error;
    live:        mirl.machine.alloc.live.Error;
    made:        mirl.machine.function.Error;
    code:        mirl.machine.frame.code.Error;
    unlocated:   mirl.machine.alloc.location.Unlocated;
    operand:     At;
    label:       Instruction;
    implied:     Instruction;
    twice:       At;
    unmoved:     At;
    scratch:     At;
    sizes:       At;
    cycle:       Instruction;
    dropped:     At;
    unnumbered:  Unnumbered;
    constrained: Breached;
}
```

why a function's copies were not lowered

| Case | Payload | |
| :--- | :--- | :--- |
| `alloc` | `std.allocator.Error` | the allocator refused storage |
| `live` | `mirl.machine.alloc.live.Error` | liveness of the framed function was refused |
| `made` | `mirl.machine.function.Error` | the function's maker refused an instruction |
| `code` | `mirl.machine.frame.code.Error` | the frame code refused a load or store |
| `unlocated` | `mirl.machine.alloc.location.Unlocated` | a register the frame or the convention names that the locations refused, and why |
| `operand` | `At` | an operand of a copy that is no register, cell or slot |
| `label` | `Instruction` | a copy a partner names, which may make no instruction |
| `implied` | `Instruction` | a copy that states locations beyond its operands |
| `twice` | `At` | a pair of a copy writing storage another pair writes, by its destination's position |
| `unmoved` | `At` | a pair of a copy the set states no move for, directly or through a register, by its destination's position |
| `scratch` | `At` | a pair of memory locations of a copy with no free location holding its value to go through, no split into parts and no register to borrow for either, by its destination's position, or an address whose base is a frame slot formed apart with no register free or lendable to hold it, by its position |
| `sizes` | `At` | a pair of memory locations of a copy of different sizes, whose value no move between them states, by its destination's position |
| `cycle` | `Instruction` | a copy holding a cycle with no free location to break it and no swap |
| `dropped` | `At` | a slot the frame dropped, by its operand's position, a copy's or an address's whose base it is |
| `unnumbered` | `Unnumbered` | a register or cell operand the locations refused, and why |
| `constrained` | `Breached` | a copy whose free locations every instruction of the moves through them does not stand under, the breach under the first |

## Functions

### refused_at

```mach
pub fun refused_at(e: Error) opt[Instruction]
```

the instruction a refusal names, of the function read, none for one that names none

### lower

```mach
pub fun lower(a: *std.allocator.Allocator, x: *Framed, r: *Request) err[Error]
```

lower the copies of a framed function into the set's moves

| Parameter | |
| :--- | :--- |
| `a` | the allocator the lowered function takes |
| `x` | the framed function, every operand a location or a slot, replaced by the lowered one when the lowering succeeds and unchanged when refused |
| `r` | what the lowering reads beside it |
| **returns** | ok, or why the copies were not lowered |

