[mirl](../../README.md) / [machine](../README.md) / [alloc](README.md) / **contents**

# mirl.machine.alloc.contents

the contents proof: every value an allocated form reads is in its place
when it is read, by a rule of its own

the allocator leaves out copies, spills and reloads by the value map
(`mirl.machine.alloc.value`), so a proof that read the map, or repeated its
rules, would share a wrong one. the map asks at each copy whether its two
places hold one value, yes or no. this proof never asks that. it follows the
result as it is emitted, each instruction beside the form's, and counts at
each point how many low bits of each place, a location or a frame slot, are
those of each value of the input. only a read judges: it needs every bit a
reader of the value reads.

- at the function's entry no place holds anything, and at a block's start a
  place holds of a value the fewest bits it holds of it at the end of any
  predecessor the walk has reached, so storage nothing wrote never holds a
  value. the copies left out and the reads are proved on that one state.
- an instruction of the input that writes a virtual register writes its
  value anew: no place holds the value any more, every place sharing storage
  with one it writes, by an operand, its footprint or a clobber, holds
  nothing, and the register's places then hold every bit of the value.
- a copy, a spill or a reload moves as many bits as both operands of the
  result's instruction have storage for, whatever the rewrite meant it to
  move, and its destination holds that many of each value its source holds.
  the bits above are as the move's row leaves them, zeros of an x86 32-bit
  move. selection states of each value the bits a move of which leaves the
  rest as every reader reads it, for a move between registers and for a load
  of a slot (`mirl.machine.function.Width`), so a move of that many of
  them gives every bit again, and a move of fewer or of more leaves what it
  moved. the statement is the input's, and the one thing of a value's bits
  the proof takes from outside itself.
- a copy of the input besides writes its destination's value anew. between
  virtual registers of one class, or one and a register of its class, that
  value is all its source's register holds, so the destination holds as much
  of it as the move carried. a load of a slot and a copy into another class
  state the value by what they leave, so it is there whole. the source of
  any but the last holds the value too, as far as a move back would give it.
- a copy left out writes nothing. its destination keeps what it held, and the
  two places have the low bits in common that some value both hold gives
  them, so each holds that much of what the other does, and the destination
  that much of the value a copy of the input writes anew. nothing else is
  asked of it, since a read that needs more is refused where it stands, but
  for a copy of the input into a register or a slot of its own, which the
  proof follows no read of: the bits it would have moved must already be
  there. any other instruction left out is refused, and so is a copy that
  declassifies.
- a frame slot is the bytes of its root it covers (`stored.slot_bytes`),
  and a write of any of them leaves every slot sharing one holding
  nothing. an instruction of the input writes the bytes of a kept root it
  states (`stored.written`), and a plain store then moves its register to
  the bytes it writes, as a spill would (`stored.plain`). a slot of the
  input whose root lets its address out holds nothing (`stored.escaped`),
  since any write of memory may reach it. the proof reads the input's
  frames itself (`stored.frames`), as it reads `remade.of`.
- a slot address the allocator inserted holds its value when the input
  forms that very frame address, slot and displacement, at every write of
  the value (`remade.of`, a reading of the input the proof shares with
  the allocator, as it does `stored.frames`), and so does a copy the
  allocator inserted of the instruction a constant is formed by, where it is
  that instruction but for the register it writes (`remade.again`). the
  address or constant is one value through the function, so the other places
  holding it keep it: they hold it only where a write put it there.
- a call leaves undefined what its convention lists (`convention.Lost`), each register but for the low bits it states
  kept there. the proof reads the list by the instruction of the input selection stated it for, and never the masks
  nor the width rule the allocator asks of them (`live.clobbered`), so a wrong one is refused here.
- a read of a virtual register is proved when each of its places holds every
  bit of its part of the register's value, or when no path to the read writes
  the value, a read of storage nothing wrote, as a copy into one member of a
  tuple reads the others, or a row reads a register whose bits do not
  matter to it, as the first insert into a vector reads its other lanes.
  a copy of the input whose source no path to it writes is refused: a copy
  only carries a value, so the input moves bits nothing made, as a branch
  whose rule took the compare it passes on an edge once did.

the reads and writes of each instruction are the checker's own liveness's.
the blocks are walked in linear order until no block's end changes, the
bits held only shrinking and the values written only growing, then once
more refusing the first read or copy left out that does not hold. an
instruction left out that is no copy is refused where it is met. the pairs
held are one sorted list, so a write costs the pairs held: slower than the
map, and run only under the checker.

Source: [`src/machine/alloc/contents.mach`](../../../../src/machine/alloc/contents.mach)

Uses types from [`mirl.machine.alloc.live`](live.md).

| Type | | |
| :--- | :--- | :--- |
| [`Given`](#given) | `rec` | what the proof is of |
| [`Error`](#error) | `tag` | why the proof refused a form |

| Functions | |
| :--- | :--- |
| [`prove`](#prove) | prove that every value a form reads is in its place in the result |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NONE` | `u32` | `0xffffffff` | no place, value or instruction |

## Types

### Given

```mach
pub rec Given {
    f:         *Function;
    input:     *Function;
    module:    *Module;
    origin:    Slice[u32];
    sources:   Slice[u32];
    result:    *Function;
    emitted:   Slice[u32];
    clobbers:  Clobbers;
    at:        *Locations;
    locations: Slice[u32];
    l:         *Live;
    events:    mirl.machine.alloc.live.Events;
    graph:     *Graph;
    regs:      *masc.core.register.Available;
    stores:    Slice[*masc.core.row.Row];
}
```

what the proof is of

| Field | Type | |
| :--- | :--- | :--- |
| `f` | `*Function` | the virtual form |
| `input` | `*Function` | the function the form is of |
| `module` | `*Module` | the module the input is selected from (`remade.of`) |
| `origin` | `Slice[u32]` | each virtual register of the form's register of the input, whose value it carries |
| `sources` | `Slice[u32]` | each instruction of the form's instruction of the input, NONE for one the allocator inserted |
| `result` | `*Function` | the function the form was rewritten to, its operands the places the form's are at |
| `emitted` | `Slice[u32]` | each instruction of the form's instruction of the result, NONE for one it leaves out |
| `clobbers` | `Clobbers` | what the input's instructions leave undefined beyond their rows, as selection stated it |
| `at` | `*Locations` | the locations of the target |
| `locations` | `Slice[u32]` | each virtual register's location, NONE for one with none |
| `l` | `*Live` | the form's liveness, as the checker computed it |
| `events` | `mirl.machine.alloc.live.Events` | the form's reads and writes, by linear number |
| `graph` | `*Graph` | the form's blocks' edges |
| `regs` | `*masc.core.register.Available` | the registers of the selection, which fix each place's storage |
| `stores` | `Slice[*masc.core.row.Row]` | the frame code's store row of each class at each size, by class key times 64 plus bytes less one |

### Error

```mach
pub tag Error: u8 {
    alloc:     std.allocator.Error;
    missing:   Site;
    unwritten: Site;
    unequal:   Instruction;
}
```

why the proof refused a form

| Case | Payload | |
| :--- | :--- | :--- |
| `alloc` | `std.allocator.Error` | the allocator refused storage |
| `missing` | `Site` | a read of a virtual register whose place does not hold its value |
| `unwritten` | `Site` | a copy of the input whose source no path to it writes |
| `unequal` | `Instruction` | an instruction left out that is no copy, that declassifies, or that writes a register or a slot of the input's own whose bits it would have changed |

## Functions

### prove

```mach
pub fun prove(a: *std.allocator.Allocator, g: *Given) err[Error]
```

prove that every value a form reads is in its place in the result

| Parameter | |
| :--- | :--- |
| `a` | the allocator the proof takes |
| `g` | the form, its input, its assignment, its liveness and what it was rewritten to |
| **returns** | ok, or the first read or instruction left out that does not hold |

