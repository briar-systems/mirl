[mirl](../README.md) / [legal](README.md) / **bulk**

# mirl.legal.bulk

a copy or fill the target cannot do as it stands, made of what it can

the passes that move bytes through memory make a run of word moves up to the
target's bound and one `mem.copy` or `mem.fill` past it (mirl.transform.moves).
this pass runs after the last of them. a copy gives its destination the
bytes its source held before it whether or not the two overlap, so first
each copy that states neither order is marked with the orders it may run in
that its addresses show (mirl.transform.ranges). then:

- a copy or fill of a constant length no instruction does whatever the
  length, not volatile, is moved by units (`rewrite`). the unit
  is the vector of bytes the build's selection serves for the function, the
  widest one a copy of a length not known moves (`packed_lanes`), where the length holds one, and
  otherwise the widest word at most the length, at most the alignment the
  operation states where the target carries out no misaligned access. the
  bytes past the last whole unit are one more unit ending at the length where
  the target carries out a misaligned access, and aligned words otherwise.
  where those accesses are at most the target's in-place bound
  (`BulkMemory.moves`) they stand in a line, every read before every write.
  otherwise they are a counted loop: one offset, stepping by up to PER_TRIP
  units a trip between constant bounds, each trip reading its units then
  writing them, the accesses past the loop read before it and written after
  it. a fill stores the byte repeated across a unit. a copy runs up from the
  bottom where it may ascend, down from the top where it may only descend,
  and otherwise down where the destination lies above the source and up
  where it does not, chosen by the addresses with no branch. each access of
  the loop to a frame slot at a constant offset from it states the range of
  the slot the loop moves (`mirl.ir.metadata.Extent`), the bytes of its
  trips, so what checks the frame takes the access as reaching that range
  and a store as writing all of it. a pass that rewrites such a loop keeps
  each statement true: every byte its access reaches lies in the range, the
  address is still formed from the slot's alloca through `ptr.add`,
  `ptr.member` and `ptr.index`, and a stated store's loop still writes every
  byte of the range before it leaves, else it drops the statement.
  such a loop is made where the copy or fill calls no shared routine
  (`routed`): a kept fill, one of a function that requires constant time,
  one into a call's outgoing arguments, which no call may run between, and
  one on a build that moves no overlapping units.
- where the build moves overlapping units, a copy or fill past what this
  pass moves in place calls the shared routine (`routed`, `called`): the
  helpers' shared copy or fill (mirl.legal.helper.table), whose own copy or fill
  this pass moves by classes and a loop, one a program. its delivery
  (`deliver_shared`) runs before the visits, past the abi legalisation, so every pass
  before it judges the copy's slots by the copy, and each call is lowered
  through the build's convention (`mirl.legal.abi.lower_made`).
- in a function that requires constant time, a copy or fill of a constant
  length to or from a frame slot, not volatile, is moved by
  units as above on every target, whatever instructions the target has, so
  its loop's accesses state the range of the slot they move. a copy moving a secret
  from one frame slot to another is first one copy per run of bytes the two
  slots' public statements agree on, each stated public or secret as its run
  is, so no loop moves a public byte in the same access as a secret one.
- where the target carries out a misaligned access, a copy or fill of a
  length not known that no instruction does whatever the length (`served`),
  not volatile, is moved by classes of its length sized from the target's
  units (`packed`, doc/ir/target.md): its widest vector of bytes, or its
  widest word where it has none. a length its range bounds makes no class
  past the bound (`most_of`), and past its classes (`reach`) one the shared
  routine takes calls it. the routine's own copy or fill makes every class,
  its loop among them, and past the floor of an instruction the target
  states for its long lengths (`BulkMemory.copy`, `BulkMemory.fill`) that
  instruction stands in for the loop (`aside`).

a kept fill is moved the same way, and its expansion holds only kept
stores: each store the pass makes of it carries the kept flag, they write
exactly the fill's bytes, each at least once and none outside them (the
overlapping last unit writes some twice, with the same byte, which a kept
fill allows: it fixes what memory holds after it, not how many writes make
it), and one of them takes the fill's place, as the ir lets no pass erase a
kept write. they all stand between the instructions the fill stood
between, so their order against every other kept write is the fill's. so no
later pass removes, narrows, merges or forwards them
(dce, dse, forwarding, promotion and store merging hold a kept store fixed).
loads are never kept, and a copy is never kept (only stores and fills are
keepable). a kept fill of a constant length of no bytes has no store to stand in
its place, so it stays the helpers legalisation's loop, which runs no trip,
and one its range proves of no bytes keeps the class of a byte, whose store
no run reaches.

any other of a length not constant, a volatile one and a kept fill no
unit serves are the helpers legalisation's, whose helpers are safe for any
overlap. every branch, count and address is made of the
length and the operands' addresses alone and none of the bytes moved, so the
pass keeps constant time where the addresses are public. a value it moves is as secret
as the operation, its addresses, counts and conditions as secret as the
addresses it is given.

Source: [`src/legal/bulk.mach`](../../../src/legal/bulk.mach)

Uses types from [`mirl.pass.refusal`](../pass/refusal.md).

| Functions | |
| :--- | :--- |
| [`length_of`](#length_of) | the bytes a copy or fill of a constant length moves, not volatile, which this pass moves by units, sends to the shared routine (`routed`) or, past the line, leaves to the target's instruction (`lined`) |
| [`served`](#served) | whether an instruction of the target does a copy or fill as it stands, whatever the length, under the build |
| [`copies`](#copies) | whether one instruction of the target copies whatever the ranges are under the build, false where the condition cannot be read, which the target's validation refuses |
| [`fills`](#fills) | whether one instruction of the target fills whatever the length under the build, false where the condition cannot be read, which the target's validation refuses |
| [`read_copy`](#read_copy) | emit just the source loads of a plain copy with a dead destination, before the copy itself |
| [`packed_lanes`](#packed_lanes) | the lanes of the widest byte vector a copy or fill of a length not known moves (`packed`) |
| [`packed_unit`](#packed_unit) | the bytes of the widest unit a copy or fill of a length not known moves by classes of its length (`packed`): its widest vector of bytes (`packed_lanes`), and the widest word where the build has none |
| [`packs`](#packs) | whether a copy or fill is one `packed` moves |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `BULK` | `Lowering` | `Lowering{...}` | the pass: it splits blocks and adds edges |

## Functions

### length_of

```mach
pub fun length_of(m: *Module, b: *Body, d: *InstructionData) opt[u64]
```

the bytes a copy or fill of a constant length moves, not volatile, which this
pass moves by units, sends to the shared routine (`routed`) or, past the
line, leaves to the target's instruction (`lined`). none for any other,
which the helpers legalisation takes, and for a kept fill of no
bytes, which no kept store can stand in place of, so it stays the helpers'
loop, which runs no trip

### served

```mach
pub fun served(b: opt[*Basis], caps: *Capabilities, d: *InstructionData) bool
```

whether an instruction of the target does a copy or fill as it stands, whatever the length, under the build

### copies

```mach
pub fun copies(b: opt[*Basis], caps: *Capabilities) bool
```

whether one instruction of the target copies whatever the ranges are under the build, false where the condition
cannot be read, which the target's validation refuses

### fills

```mach
pub fun fills(b: opt[*Basis], caps: *Capabilities) bool
```

whether one instruction of the target fills whatever the length under the build, false where the condition cannot
be read, which the target's validation refuses

### read_copy

```mach
pub fun read_copy(c: *Context, f: Function, b: *Body, i: Instruction) res[bool, mirl.pass.refusal.Error]
```

emit just the source loads of a plain copy with a dead destination, before the copy itself

| Parameter | |
| :--- | :--- |
| `c` | the pass context |
| `f` | the function |
| `b` | its body |
| `i` | the copy, left for the caller to erase |
| **returns** | true if the reads were made, false if the copy has no in-place plan, or a refusal |

### packed_lanes

```mach
pub fun packed_lanes(c: *Context, f: Function, fill: bool) u32
```

the lanes of the widest byte vector a copy or fill of a length not known moves (`packed`)

| Parameter | |
| :--- | :--- |
| `c` | the pass's context |
| `f` | the function the copy or fill is in |
| `fill` | the operation is a fill, which needs the unit to pack the byte's splat |
| **returns** | the most bytes one piece of the unit the build splits a vector of bytes to holds, where the target carries out a misaligned access and the count is a power of two. 0 where no unit holds one, and the helpers legalisation calls the helper |

### packed_unit

```mach
pub fun packed_unit(c: *Context, f: Function, fill: bool) u32
```

the bytes of the widest unit a copy or fill of a length not known moves by classes of its length (`packed`): its
widest vector of bytes (`packed_lanes`), and the widest word where the build has none

| Parameter | |
| :--- | :--- |
| `c` | the pass's context |
| `f` | the function the copy or fill is in |
| `fill` | the operation is a fill |
| **returns** | that unit where the build moves overlapping units (`mirl.transform.moves.overlaps`), as the classes overlap their units. 0 where it moves none, and the helpers legalisation calls the helper, which moves a byte a step |

### packs

```mach
pub fun packs(c: *Context, f: Function, b: *Body, d: *InstructionData) bool
```

whether a copy or fill is one `packed` moves

| Parameter | |
| :--- | :--- |
| `c` | the pass's context |
| `f` | the function it is in |
| `b` | that function's body |
| `d` | the instruction |
| **returns** | it is a copy or fill of a length not known, not volatile, that no instruction serves, on a build that moves overlapping units (`packed_unit`) |

