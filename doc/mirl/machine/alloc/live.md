[mirl](../../README.md) / [machine](../README.md) / [alloc](README.md) / **live**

# mirl.machine.alloc.live

liveness and the live intervals a register allocator reads

instructions are numbered in the shape's linear order (`mirl.machine.shape`):
the blocks the entry reaches in reverse postorder of the graph view, but for each natural loop's
blocks, which stand together from its header on, then every block the entry
does not reach in its own order. every edge but a back edge runs forward in
it, and a loop's blocks hold no block outside the loop between them, so a
value live around a loop is not live past the loop's exits for a block the
postorder put last. instruction n has two positions, its use slot 2n, where it
reads, and its def slot 2n + 1, where it writes, so a value one instruction
reads and a value it writes never overlap and may share a location. a loop
writes before it has read all it reads, so its writes take its use slot and
share a location with none of its reads. a register a step reads is read by
the loop only when no earlier step writes it, and of its steps' flags only
the writes show, since a step reads only flags an earlier step wrote. a
segment is the positions from `from` up to, not including, `to`, and a block
spans from the use slot of its first instruction to the use slot after its
last.

liveness is the backward dataflow over the graph view, one bit for each
virtual register and each location the function touches, so its sets are
sized by the function and not by the register file: a location is numbered
as an instruction first names it, as a register of its effects, a physical
operand, a physical half of a tie or an implicit location, and `Known` holds
that numbering and its way back to the locations for every round. a
location of a clobber set that no instruction names holds no value any
instruction reads, so the dataflow leaves it out. the machine form has no
block parameters: an edge's parallel copy reads every source at its use slot and
writes every destination at its def slot, so the copies on edges are the
uses and a destination is defined where its copy stands.

a virtual register's interval is its segments, sorted and disjoint, with a
hole wherever its value is dead inside its range, and its uses in position
order, each weighted by the frequency of its block. a location's holds are
where it is not free: where it holds a value of its own, read or written by
the instruction as masc's footprint states it, register or flag, or a
location the instruction or the caller states, and the slot a virtual
register is pinned to it at, by its row's fixed register or the physical
half of a tie. holds of one location never overlap, and a function holding
two values in one location at one position is refused. the clobbers the
caller states at a call are one set, a mask over the register rows, held
as one mark over the call's def slot, not as a hold of each register: a
location of the set is held there as by a hold of its own, and one a later
instruction reads holds the value the call left it to that read.

a location holds a value only from a write that reaches it, or from the
entry when the caller does not name it among those the entry hands no
value in, as the allocator names every register it may assign that is no
parameter's, link's or carrier's. a read no such write reaches reads
nothing the program can name, so it holds its location at its own
instruction alone and is live nowhere before it, on no path that does not
define it.

every register and flag a row's instruction touches comes from masc's
footprint of its operand values under the context and the configuration it
states, read once per function as its effects (`mirl.machine.effects`), which
the caller hands the first round: each physical operand's whole group, as both registers of an even
pair, the implicit registers its values decide and its flags. its reads are
live in, and every register of its written and every flag it leaves
unspecified is a kill and a new definition after the reads, since masc
states a write that may keep any of the old value as a read as well. an
instruction whose footprint masc leaves undecided refuses the liveness, and
so does one whose grouping is refused. a pseudo's physical operands are one
register each, and its write of one ends every register lying within it,
whose bits it all writes, as a copy to rax ends al for a rep stosb reading
it. a virtual operand is read and written by its role under the state the
instruction states (`instruction.stated_role`), so a risc-v vector
destination a tail agnostic, unmasked vtype leaves only written is not live
before its instruction.

a value whose group covers several registers, as a vector group under a
multiplier of two, is one virtual register of the tuple class masc names
for the group, whose location's storage is every register of it, so it
covers them all through the locations' sharing, and one of any other class
there refuses the liveness (`constraint.grouped`). a list's virtual first
names a value covering the whole list, the one value of several registers
of its class: its span is the most members a list naming it holds.

a physical write ends the value of the location it names and of every
location sharing its storage that the write leaves no bit of, by the storage
model's kills over masc's footprint: a write of a low part that zeroes the
rest ends the whole's value, and one that keeps the rest keeps it, which
masc states as a read as well. a tuple of registers holds no storage of its
own, so a physical read or write of one, as x86 cmpxchg16b's of rdx:rax, is
one of each member: the members are as a rule written one at a time, and a
value of the tuple's own would be ended by none of those writes and hold
every member back to the entry. a write through a view of a virtual register, an operand naming it at
a position of a class viewed within its own, ends its value where the
view's write kills the whole, or where the value is its register's low bits
alone (`function.virtual`) and the write fills them: the view lies at the
bottom of the register and the row writes at least the value's bits there,
so every bit the write keeps is none of the value's. it is a read of the
value otherwise. a copy's write
of a member of a virtual register of a tuple class is a read of it as well,
since it keeps the other members, unless the one instruction writes every
member, which together end its value. an instruction naming one virtual
register through several members reads and writes it once.

the rounds of an allocation compute the liveness of forms of one function,
and what its first round gathered holds for the rest (`Known`). a form has
the input's blocks and edges, so its block order and loop depths. a virtual
operand reaches masc as no value, whatever its number, so an instruction a
form carries with its operands renamed keeps its registers' and flags'
events, and one carried unchanged keeps all it has, since a form keeps the
input's virtual registers at their numbers. only an event's location moves,
by the virtual registers the form added. an instruction a form inserted is a
pseudo, with no row, implicit location or clobber, and is gathered anew, or a
copy of the instruction a constant is made again by, which names a register
of its own and keeps the rest of that instruction's events, as the length and
type a risc-v vector constant is formed under.

with b blocks, n instructions, e operand and effect events, v virtual
registers, l locations the function touches and s the values live into or
out of a block summed over the blocks, liveness takes O(v + l + b + e + s)
and the edges of each block a value is live into (`mirl.ir.cfg.flow`),
intervals O(e + s), and the holds
O(h log h) and a pass over every location. overlap is O(s + t) in two
intervals' segments, and blocked_over the sum over the locations sharing
storage of O(s + h log o) in their holds and owners.

Source: [`src/machine/alloc/live.mach`](../../../../src/machine/alloc/live.mach)

Uses types from [`mirl.ir.cfg.flow`](../../ir/cfg/flow.md), [`mirl.machine.alloc.location`](location.md), [`mirl.machine.instruction`](../instruction.md).

| Type | | |
| :--- | :--- | :--- |
| [`Segment`](#segment) | `rec` | positions from `from` up to, not including, `to` |
| [`Hold`](#hold) | `rec` | positions a location is not free over |
| [`Use`](#use) | `rec` | one read or write of a virtual register |
| [`Clobber`](#clobber) | `rec` | the set of locations an instruction leaves undefined beyond what its row states, as a calling convention's clobbers at a call |
| [`Clobbers`](#clobbers) | `rec` | the locations a function's instructions leave undefined beyond their rows: a few sets, each a mask over the register rows the locations number first, and the set each instruction names, so a call's clobbers are one set however many registers it holds |
| [`Left`](#left) | `rec` | a location a set of clobbers leaves undefined but for its low bits, as a call under aapcs64 does v8 but for its low 64 |
| [`Mark`](#mark) | `rec` | a set of clobbers held over one position, the def slot of its instruction |
| [`Site`](#site) | `rec` | an operand, or an instruction as a whole when operand is NONE |
| [`Unplaced`](#unplaced) | `rec` | a location of a site the locations refused |
| [`Conflict`](#conflict) | `rec` | two values held in one location at one position |
| [`Error`](#error) | `tag` | why liveness was refused |
| [`Live`](#live) | `rec` | the liveness of a function |
| [`Event`](#event) | `rec` | one read or write an instruction makes |
| [`Known`](#known) | `rec` | what the first round of a function's allocation knows that holds for each form of it, as the file's head says, empty until that round fills it |
| [`Carried`](#carried) | `rec` | how a form stands to the function a `Known` was filled from |
| [`Scratch`](#scratch) | `rec` | the storage one computation works in, which the caller keeps across computations |
| [`Events`](#events) | `rec` | the reads and writes of the last computation's form |
| [`SelfConstant`](#selfconstant) | `rec` | a self-constant register operation of an instruction: one whose result is a constant independent of what its sources hold because `to`, `from` and `with` name one virtual register, the write fills it, no other operand names it, and every position takes one view and one fixed pin |

| Functions | |
| :--- | :--- |
| [`by_place`](#by_place) | the order of a list of them, by set and then by location |
| [`left_of`](#left_of) | how many low bits of location `at` set `set` leaves as they were, of a list ordered by set and then by location, 0 for none of them |
| [`unclobbered`](#unclobbered) | no clobbers at all |
| [`refused_at`](#refused_at) | the instruction a refusal names, of the function read, none for one that names none |
| [`partly`](#partly) | whether a write of virtual register `v` at operand `k` of an instruction of opcode `op` in function `f` goes through a view of its class that leaves some bit of its value, so the write reads it as well: the view's write keeps the rest of the register, and the value is not its register's low bits alone or the row does not write all of them |
| [`self_constant`](#self_constant) | the self-constant register operation of instruction `d` in `f`, none when it is any other instruction |
| [`scratch`](#scratch-1) | storage for computations, holding none yet |
| [`scratch_dnit`](#scratch_dnit) | give back the storage of computations |
| [`init`](#init) | a liveness of no function, holding no storage, for `round` to fill |
| [`compute`](#compute) | the liveness and live intervals of a function |
| [`known`](#known-1) | nothing known yet |
| [`known_clear`](#known_clear) | nothing known again, for another function, the storage kept |
| [`forget`](#forget) | give back what is known |
| [`round`](#round) | the liveness and live intervals of one round's form of a function, which fills `k` in the first round, of the function itself, and reads it after |
| [`dnit`](#dnit) | give back the storage of a function's liveness |
| [`use_slot`](#use_slot) | an instruction's use slot, none when no block holds it |
| [`def_slot`](#def_slot) | an instruction's def slot, none when no block holds it |
| [`segments`](#segments) | a virtual register's segments, sorted and disjoint |
| [`uses`](#uses) | a virtual register's uses, in position order |
| [`span`](#span) | a virtual register's span, the registers of its class its value covers from its location, one but for a list's first member, since a tuple's location is one register whose storage is its members' |
| [`holds`](#holds) | a location's holds, sorted and disjoint, but for the clobber marks |
| [`together`](#together) | whether positions `a` and `b`, `a` the lower, are in one block with no clobber mark between them, so a register any call leaves undefined may hold a value from the one to the other |
| [`unmarked`](#unmarked) | whether no clobber mark lies from position `from` up to position `to` |
| [`marks`](#marks) | the clobber marks, ascending by position, each holding every location of its set over its position |
| [`left_in`](#left_in) | how many low bits of location `at` clobber set `set` leaves as they were, 0 for none of them (`left_of`) |
| [`clobbered`](#clobbered) | whether clobber set `set` leaves a value in the low `bits` of a location undefined, 0 for one in the whole of it |
| [`needed`](#needed) | the low bits of its register a value has to find again after a call, 0 for the whole register: its own width where it is held in those bits alone (`function.Width`) |
| [`events`](#events-1) | the reads and writes of the last computation in `w`, with what `k` knows |
| [`marked_over`](#marked_over) | the first position a list of segments covers at which a clobber mark leaves a value in the low `bits` of location `at` undefined (`clobbered`), none when no such mark falls in them |
| [`meet`](#meet) | the first position two sorted, disjoint lists of segments both cover, none when they never meet |
| [`overlap`](#overlap) | the first position two virtual registers are both live at, none when their intervals are disjoint |
| [`blocked_over`](#blocked_over) | the first position a list of segments covers while storage of a location is held by a value of none of the owners, none when the location is free over them all |
| [`held_over`](#held_over) | the first position a list of segments covers while location `at` itself, not one sharing its storage, is held by a value of none of the owners or by a clobber, none when it is free over them all |
| [`held_any`](#held_any) | whether storage of a location is held over a list of segments by a value of none of the owners, or lost to a clobber for a value in its low `bits`, 0 for one in the whole of it, stopping at the first |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NONE` | `u32` | `0xffffffff` | no position, virtual register, location or operand |

## Types

### Segment

```mach
pub rec Segment {
    from: u32;
    to:   u32;
}
```

positions from `from` up to, not including, `to`

| Field | Type | |
| :--- | :--- | :--- |
| `from` | `u32` | its first position |
| `to` | `u32` | the position past its last |

### Hold

```mach
pub rec Hold {
    from:  u32;
    to:    u32;
    owner: u32;
}
```

positions a location is not free over

| Field | Type | |
| :--- | :--- | :--- |
| `from` | `u32` | the first position |
| `to` | `u32` | one past the last |
| `owner` | `u32` | the virtual register pinned to it there, NONE when the location holds a value of its own |

### Use

```mach
pub rec Use {
    position:    u32;
    weight:      u64;
    write:       bool;
    instruction: Instruction;
    operand:     u32;
    fixed:       u32;
    tied:        u32;
}
```

one read or write of a virtual register

| Field | Type | |
| :--- | :--- | :--- |
| `position` | `u32` | the use slot of a read, the def slot of a write |
| `weight` | `u64` | the estimated frequency of its block (`cost.frequency`) |
| `write` | `bool` | whether it writes the register |
| `instruction` | `Instruction` | the instruction |
| `operand` | `u32` | the operand position |
| `fixed` | `u32` | the location it must be in there, NONE when it may be in any of its class |
| `tied` | `u32` | the virtual register tied to it there, NONE when none is |

### Clobber

```mach
pub rec Clobber {
    instruction: Instruction;
    set:         u32;
}
```

the set of locations an instruction leaves undefined beyond what its row
states, as a calling convention's clobbers at a call

| Field | Type | |
| :--- | :--- | :--- |
| `instruction` | `Instruction` | the instruction |
| `set` | `u32` | the set, numbered in its Clobbers |

### Clobbers

```mach
pub rec Clobbers {
    words: u32;
    masks: Slice[u64];
    left:  Slice[Left];
    lost:  Slice[Lost];
    calls: Slice[Clobber];
}
```

the locations a function's instructions leave undefined beyond their rows:
a few sets, each a mask over the register rows the locations number first,
and the set each instruction names, so a call's clobbers are one set however
many registers it holds

| Field | Type | |
| :--- | :--- | :--- |
| `words` | `u32` | the words of one set's mask, one bit per register row |
| `masks` | `Slice[u64]` | each set's mask, `words` words each |
| `left` | `Slice[Left]` | the rows of the masks whose low bits hold all the same, by set and then by row |
| `lost` | `Slice[Lost]` | what each set states as the convention spells it, which the contents proof reads in place of the masks |
| `calls` | `Slice[Clobber]` | each instruction and the set it leaves undefined |

### Left

```mach
pub rec Left {
    set:  u32;
    at:   u32;
    bits: u64;
}
```

a location a set of clobbers leaves undefined but for its low bits, as a call under aapcs64 does v8 but for its low 64

| Field | Type | |
| :--- | :--- | :--- |
| `set` | `u32` | the set |
| `at` | `u32` | the location |
| `bits` | `u64` | how many of its low bits hold what they held |

### Mark

```mach
pub rec Mark {
    position: u32;
    set:      u32;
}
```

a set of clobbers held over one position, the def slot of its instruction

| Field | Type | |
| :--- | :--- | :--- |
| `position` | `u32` | the position |
| `set` | `u32` | the set, numbered as the liveness's masks are |

### Site

```mach
pub rec Site {
    instruction: Instruction;
    operand:     u32;
}
```

an operand, or an instruction as a whole when operand is NONE

| Field | Type | |
| :--- | :--- | :--- |
| `instruction` | `Instruction` | the instruction |
| `operand` | `u32` | the operand, NONE for the instruction as a whole |

### Unplaced

```mach
pub rec Unplaced {
    site: Site;
    why:  mirl.machine.alloc.location.Unlocated;
}
```

a location of a site the locations refused

| Field | Type | |
| :--- | :--- | :--- |
| `site` | `Site` | the operand, or the instruction for a location it states |
| `why` | `mirl.machine.alloc.location.Unlocated` | why the locations refused it |

### Conflict

```mach
pub rec Conflict {
    location: u32;
    position: u32;
}
```

two values held in one location at one position

| Field | Type | |
| :--- | :--- | :--- |
| `location` | `u32` | the location |
| `position` | `u32` | the position |

### Error

```mach
pub tag Error: u8 {
    alloc: std.allocator.Error;
    foreign;
    unlocated: Site;
    refused:   Unplaced;
    conflict:  Conflict;
    ungrouped: Constrained;
    undecided: Undecided;
    size;
}
```

why liveness was refused

| Case | Payload | |
| :--- | :--- | :--- |
| `alloc` | `std.allocator.Error` | the allocator refused storage |
| `foreign` |  | the locations are of another register file than the function's |
| `unlocated` | `Site` | an effect register or a clobber the locations do not number, or a clobber naming a set the clobbers do not have |
| `refused` | `Unplaced` | a register or cell of an operand or a stated location that the locations refused, and why |
| `conflict` | `Conflict` | two values held in one location at one position |
| `ungrouped` | `Constrained` | an instruction whose grouping is refused, and why |
| `undecided` | `Undecided` | an instruction whose footprint masc leaves undecided, and why |
| `size` |  | the positions do not fit |

### Live

```mach
pub rec Live {
    virtuals: u32;
    order:    std.collections.vector.Vector[u32];
    starts:   std.collections.vector.Vector[u32];
    ends:     std.collections.vector.Vector[u32];
    numbers:  std.collections.vector.Vector[u32];
    segments: Lists[Segment];
    uses:     Lists[Use];
    holds:    Lists[Hold];
    words:    u32;
    masks:    std.collections.vector.Vector[u64];
    any:      std.collections.vector.Vector[u64];
    left:     std.collections.vector.Vector[Left];
    marks:    std.collections.vector.Vector[Mark];
    spans:    std.collections.vector.Vector[u32];
}
```

the liveness of a function

| Field | Type | |
| :--- | :--- | :--- |
| `virtuals` | `u32` | how many virtual registers there are |
| `order` | `std.collections.vector.Vector[u32]` | the blocks in linear order |
| `starts` | `std.collections.vector.Vector[u32]` | each block's first position |
| `ends` | `std.collections.vector.Vector[u32]` | each block's position past its last |
| `numbers` | `std.collections.vector.Vector[u32]` | each instruction's place in linear order, NONE when no block holds it |
| `segments` | `Lists[Segment]` | each virtual register's segments, sorted and disjoint |
| `uses` | `Lists[Use]` | each virtual register's uses, in position order |
| `holds` | `Lists[Hold]` | each location's holds, sorted and disjoint, but for clobbers |
| `words` | `u32` | the words of one clobber set's mask |
| `masks` | `std.collections.vector.Vector[u64]` | each clobber set's mask over the register rows |
| `any` | `std.collections.vector.Vector[u64]` | the mask of the rows any clobber set holds |
| `left` | `std.collections.vector.Vector[Left]` | the rows of the sets whose low bits hold all the same, by set and then by row |
| `marks` | `std.collections.vector.Vector[Mark]` | each clobber set held, by position, ascending: the holds of every location of its set over the position |
| `spans` | `std.collections.vector.Vector[u32]` | each virtual register's span, the registers of its class its value covers from its location, past one only for a list's first |

### Event

```mach
pub rec Event {
    value:   u32;
    write:   bool;
    early:   bool;
    operand: u32;
    fixed:   u32;
    tied:    u32;
    set:     u32;
}
```

one read or write an instruction makes

| Field | Type | |
| :--- | :--- | :--- |
| `value` | `u32` | a virtual register's index, or the virtual count plus a touched location's number |
| `write` | `bool` | whether it writes, which ends the value held before it |
| `early` | `bool` | a write at the use slot, a loop's |
| `operand` | `u32` | the operand position, NONE for an effect or a clobber |
| `fixed` | `u32` | the location a virtual register is pinned to, NONE |
| `tied` | `u32` | the virtual register tied to it, NONE |
| `set` | `u32` | a clobber set, whose every location the event writes, value NONE, or NONE for an event of one value |

### Known

```mach
pub rec Known {
    ready:    bool;
    virtuals: u32;
    numbers:  std.collections.vector.Vector[u32];
    events:   std.collections.vector.Vector[Event];
    first:    std.collections.vector.Vector[u32];
    tails:    std.collections.vector.Vector[u32];
    spans:    std.collections.vector.Vector[u32];
    index:    std.collections.vector.Vector[u32];
    touched:  std.collections.vector.Vector[u32];
}
```

what the first round of a function's allocation knows that holds for each
form of it, as the file's head says, empty until that round fills it

| Field | Type | |
| :--- | :--- | :--- |
| `ready` | `bool` | whether the first round has filled it |
| `virtuals` | `u32` | the first round's virtual registers, the values below locations |
| `numbers` | `std.collections.vector.Vector[u32]` | each instruction's place in linear order |
| `events` | `std.collections.vector.Vector[Event]` | the reads and writes of the instructions, in linear order |
| `first` | `std.collections.vector.Vector[u32]` | each place's first event, then one past the last |
| `tails` | `std.collections.vector.Vector[u32]` | each place's first event past its operands' own |
| `spans` | `std.collections.vector.Vector[u32]` | each virtual register's span |
| `index` | `std.collections.vector.Vector[u32]` | each location's number among those the function touches, NONE for one it does not |
| `touched` | `std.collections.vector.Vector[u32]` | each touched location, by its number |

### Carried

```mach
pub rec Carried {
    sources: Slice[u32];
    remakes: Slice[u32];
    renamed: Slice[bool];
}
```

how a form stands to the function a `Known` was filled from

| Field | Type | |
| :--- | :--- | :--- |
| `sources` | `Slice[u32]` | each of its instructions' instruction there, spill.NONE for one inserted |
| `remakes` | `Slice[u32]` | the instruction there each one inserted is a copy of, spill.NONE for any other |
| `renamed` | `Slice[bool]` | whether each of its instructions names other values than its source |

### Scratch

```mach
pub rec Scratch {
    a:         *std.allocator.Allocator;
    before:    std.collections.vector.Vector[u64];
    ends:      std.collections.vector.Vector[u64];
    linear:    std.collections.vector.Vector[Instruction];
    events:    std.collections.vector.Vector[Event];
    first:     std.collections.vector.Vector[u32];
    clobbers:  Lists[u32];
    sets:      Lists[u32];
    gen:       Lists[u32];
    kill:      Lists[u32];
    live_out:  Lists[u32];
    flow:      mirl.ir.cfg.flow.Work;
    seen:      std.collections.vector.Vector[u32];
    seg_keys:  std.collections.vector.Vector[u32];
    seg_items: std.collections.vector.Vector[Segment];
    use_keys:  std.collections.vector.Vector[u32];
    use_items: std.collections.vector.Vector[Use];
    hold_keys: std.collections.vector.Vector[u32];
    holds:     std.collections.vector.Vector[Hold];
    open:      std.collections.vector.Vector[u32];
    opened:    std.collections.vector.Vector[u32];
    place:     std.collections.vector.Vector[u32];
    carried:   std.collections.vector.Vector[u32];
    hands:     u32;
    keys:      std.collections.vector.Vector[u32];
    items:     std.collections.vector.Vector[u32];
    segments:  Lists[Segment];
    held:      Lists[Hold];
    blind:     std.collections.vector.Vector[bool];
    wrote:     std.collections.vector.Vector[u64];
    defs:      std.collections.vector.Vector[u64];
    reach:     std.collections.vector.Vector[u64];
    later:     bool;
}
```

the storage one computation works in, which the caller keeps across
computations. it holds nothing from one computation to the next: each
empties every table it takes

| Field | Type | |
| :--- | :--- | :--- |
| `a` | `*std.allocator.Allocator` | the allocator its storage takes |
| `before` | `std.collections.vector.Vector[u64]` | a loop's earlier steps' writes, fw words |
| `ends` | `std.collections.vector.Vector[u64]` | what one row's write ends, fw words |
| `linear` | `std.collections.vector.Vector[Instruction]` | the instructions in linear order |
| `events` | `std.collections.vector.Vector[Event]` | the reads and writes of the instructions, in linear order |
| `first` | `std.collections.vector.Vector[u32]` | each place's first event, then one past the last |
| `clobbers` | `Lists[u32]` | the clobber sets each instruction names |
| `sets` | `Lists[u32]` | each clobber set's touched locations, as values |
| `gen` | `Lists[u32]` | each block's values read before written in it |
| `kill` | `Lists[u32]` | each block's values written in it |
| `live_out` | `Lists[u32]` | each block's values live out, ascending |
| `flow` | `mirl.ir.cfg.flow.Work` | the storage the dataflow works in |
| `seen` | `std.collections.vector.Vector[u32]` | each value's mark of the block `local` is in, where the block wrote it already |
| `seg_keys` | `std.collections.vector.Vector[u32]` | each segment's virtual register, as the walk finds them |
| `seg_items` | `std.collections.vector.Vector[Segment]` | the segments, as the walk finds them |
| `use_keys` | `std.collections.vector.Vector[u32]` | each use's virtual register, in linear order |
| `use_items` | `std.collections.vector.Vector[Use]` | the uses, in linear order |
| `hold_keys` | `std.collections.vector.Vector[u32]` | each hold's location, as the walk finds them |
| `holds` | `std.collections.vector.Vector[Hold]` | the holds, as the walk finds them |
| `open` | `std.collections.vector.Vector[u32]` | the walk's open end of each value, NONE for one not open |
| `opened` | `std.collections.vector.Vector[u32]` | the values the walk has open, those whose end is not NONE |
| `place` | `std.collections.vector.Vector[u32]` | each open value's place in `opened` |
| `carried` | `std.collections.vector.Vector[u32]` | each value's mark of the hand over the walk is at, where the block before holds it out |
| `hands` | `u32` | how many hand overs the walk has made |
| `keys` | `std.collections.vector.Vector[u32]` | the clobbers' instructions |
| `items` | `std.collections.vector.Vector[u32]` | the clobbers' sets |
| `segments` | `Lists[Segment]` | the segments grouped by virtual register |
| `held` | `Lists[Hold]` | the holds grouped by location |
| `blind` | `std.collections.vector.Vector[bool]` | each event, whether it reads a location no write and not the entry reaches, which holds no value there |
| `wrote` | `std.collections.vector.Vector[u64]` | each block's touched locations a write in it defines |
| `defs` | `std.collections.vector.Vector[u64]` | each block's touched locations defined out of it |
| `reach` | `std.collections.vector.Vector[u64]` | the touched locations defined at one point |
| `later` | `bool` | whether the last computation carried what was known, so its events are the scratch's and not the known's |

### Events

```mach
pub rec Events {
    events:  Slice[Event];
    first:   Slice[u32];
    touched: Slice[u32];
}
```

the reads and writes of the last computation's form

| Field | Type | |
| :--- | :--- | :--- |
| `events` | `Slice[Event]` | every instruction's reads and writes, in linear order |
| `first` | `Slice[u32]` | each linear number's first event, then one past the last |
| `touched` | `Slice[u32]` | each touched location, by its number past the virtual registers |

### SelfConstant

```mach
pub rec SelfConstant {
    virtual: Virtual;
    to:      u32;
    from:    u32;
    with:    u32;
}
```

a self-constant register operation of an instruction: one whose result is a constant independent of what its
sources hold because `to`, `from` and `with` name one virtual register, the write fills it, no other operand names
it, and every position takes one view and one fixed pin

| Field | Type | |
| :--- | :--- | :--- |
| `virtual` | `Virtual` | the virtual register written |
| `to` | `u32` | the written operand index |
| `from` | `u32` | the first source operand index |
| `with` | `u32` | the second source operand index |

## Functions

### by_place

```mach
pub fun by_place(a: *Left, b: *Left) i64
```

the order of a list of them, by set and then by location

### left_of

```mach
pub fun left_of(left: Slice[Left], set: u32, at: u32) u64
```

how many low bits of location `at` set `set` leaves as they were, of a list ordered by set and then by location, 0 for
none of them

### unclobbered

```mach
pub fun unclobbered() Clobbers
```

no clobbers at all

### refused_at

```mach
pub fun refused_at(e: Error) opt[Instruction]
```

the instruction a refusal names, of the function read, none for one that names none

### partly

```mach
pub fun partly(f: *Function, op: Opcode, k: u32, v: Virtual) bool
```

whether a write of virtual register `v` at operand `k` of an instruction of
opcode `op` in function `f` goes through a view of its class that leaves
some bit of its value, so the write reads it as well: the view's write keeps
the rest of the register, and the value is not its register's low bits
alone or the row does not write all of them

### self_constant

```mach
pub fun self_constant(f: *Function, d: *InstructionData, room: *mirl.machine.instruction.Room) opt[SelfConstant]
```

the self-constant register operation of instruction `d` in `f`, none when it is any other instruction

### scratch

```mach
pub fun scratch(a: *std.allocator.Allocator) Scratch
```

storage for computations, holding none yet

### scratch_dnit

```mach
pub fun scratch_dnit(w: *Scratch) err[std.allocator.Error]
```

give back the storage of computations

### init

```mach
pub fun init(a: *std.allocator.Allocator) Live
```

a liveness of no function, holding no storage, for `round` to fill

### compute

```mach
pub fun compute(a: *std.allocator.Allocator, f: *Function, ctx: *masc.core.state.Context, at: *Locations, clobbers: Clobbers) res[Live, Error]
```

the liveness and live intervals of a function

| Parameter | |
| :--- | :--- |
| `a` | the allocator the result takes |
| `f` | the function |
| `ctx` | the context the effects' footprints are asked under |
| `at` | the locations of its target, of its register file |
| `clobbers` | locations instructions leave undefined beyond their rows, as a calling convention states them at its calls |
| **returns** | the liveness, or why it was refused |

### known

```mach
pub fun known(a: *std.allocator.Allocator) Known
```

nothing known yet

### known_clear

```mach
pub fun known_clear(k: *Known)
```

nothing known again, for another function, the storage kept

### forget

```mach
pub fun forget(k: *Known) err[std.allocator.Error]
```

give back what is known

### round

```mach
pub fun round(w: *Scratch, l: *Live, f: *Function, s: *Shape, ctx: *masc.core.state.Context, at: *Locations, fx: *Effects, clobbers: Clobbers, k: *Known, carried: Carried, unset: Slice[u32]) err[Error]
```

the liveness and live intervals of one round's form of a function, which
fills `k` in the first round, of the function itself, and reads it after

| Parameter | |
| :--- | :--- |
| `w` | the storage it works in |
| `l` | the liveness, filled in place of what it held, of no use after a refusal |
| `f` | the form |
| `s` | the shape of the first round's function, whose blocks and edges every form has |
| `ctx` | the context a row's grouping is read under |
| `at` | the locations of its target, of its register file |
| `fx` | the effects of the first round's function, read only in that round |
| `clobbers` | locations instructions leave undefined beyond their rows, as the first round's, at this form's instructions |
| `k` | what the first round knows |
| `carried` | how the form stands to the first round's function, read past it |
| `unset` | the locations that hold no value at the function's entry, sorted, whose reads no write reaches hold them at their instruction alone. empty when every location holds one, as after a frame is laid out, when every preserved register holds its caller's |
| **returns** | ok, or why the liveness was refused |

### dnit

```mach
pub fun dnit(l: *Live) err[std.allocator.Error]
```

give back the storage of a function's liveness

### use_slot

```mach
pub fun use_slot(l: *Live, i: Instruction) opt[u32]
```

an instruction's use slot, none when no block holds it

### def_slot

```mach
pub fun def_slot(l: *Live, i: Instruction) opt[u32]
```

an instruction's def slot, none when no block holds it

### segments

```mach
pub fun segments(l: *Live, v: Virtual) Slice[Segment]
```

a virtual register's segments, sorted and disjoint

### uses

```mach
pub fun uses(l: *Live, v: Virtual) Slice[Use]
```

a virtual register's uses, in position order

### span

```mach
pub fun span(l: *Live, v: Virtual) u32
```

a virtual register's span, the registers of its class its value covers from
its location, one but for a list's first member, since a tuple's location is
one register whose storage is its members'

### holds

```mach
pub fun holds(l: *Live, at: u32) Slice[Hold]
```

a location's holds, sorted and disjoint, but for the clobber marks

### together

```mach
pub fun together(l: *Live, a: u32, b: u32) bool
```

whether positions `a` and `b`, `a` the lower, are in one block with no clobber mark between them, so a register any
call leaves undefined may hold a value from the one to the other

### unmarked

```mach
pub fun unmarked(l: *Live, from: u32, to: u32) bool
```

whether no clobber mark lies from position `from` up to position `to`

### marks

```mach
pub fun marks(l: *Live) Slice[Mark]
```

the clobber marks, ascending by position, each holding every location of
its set over its position

### left_in

```mach
pub fun left_in(l: *Live, set: u32, at: u32) u64
```

how many low bits of location `at` clobber set `set` leaves as they were, 0 for none of them (`left_of`)

### clobbered

```mach
pub fun clobbered(l: *Live, set: u32, at: u32, bits: u64) bool
```

whether clobber set `set` leaves a value in the low `bits` of a location undefined, 0 for one in the whole of it

### needed

```mach
pub fun needed(l: *Live, f: *Function, v: Virtual) u64
```

the low bits of its register a value has to find again after a call, 0 for the whole register: its own width where it
is held in those bits alone (`function.Width`). one a spill keeps in fewer bits is not, as its reload extends them
into the bits above and a call leaves those undefined, nor is a group of registers

### events

```mach
pub fun events(w: *Scratch, k: *Known) Events
```

the reads and writes of the last computation in `w`, with what `k` knows

### marked_over

```mach
pub fun marked_over(l: *Live, at: u32, segments: Slice[Segment], bits: u64) opt[u32]
```

the first position a list of segments covers at which a clobber mark leaves a value in the low `bits` of location `at`
undefined (`clobbered`), none when no such mark falls in them

### meet

```mach
pub fun meet(a: Slice[Segment], b: Slice[Segment]) opt[u32]
```

the first position two sorted, disjoint lists of segments both cover, none
when they never meet. each segment of the shorter list finds the first of
the longer one ending past its start by a galloping search from where the
last one stopped, so a short list against a long one costs O(s log t)

### overlap

```mach
pub fun overlap(l: *Live, v: Virtual, w: Virtual) opt[u32]
```

the first position two virtual registers are both live at, none when their
intervals are disjoint

### blocked_over

```mach
pub fun blocked_over(l: *Live, at: *Locations, loc: u32, segments: Slice[Segment], owners: Slice[u32]) opt[u32]
```

the first position a list of segments covers while storage of a location is
held by a value of none of the owners, none when the location is free over
them all

| Parameter | |
| :--- | :--- |
| `l` | the liveness |
| `at` | the locations |
| `loc` | the location |
| `segments` | sorted, disjoint segments |
| `owners` | the virtual registers whose own pins never block, ascending |
| **returns** | the first blocked position, or none |

### held_over

```mach
pub fun held_over(l: *Live, at: u32, segments: Slice[Segment], owners: Slice[u32]) opt[u32]
```

the first position a list of segments covers while location `at` itself,
not one sharing its storage, is held by a value of none of the owners or by
a clobber, none when it is free over them all

| Parameter | |
| :--- | :--- |
| `l` | the liveness |
| `at` | the location |
| `segments` | sorted, disjoint segments |
| `owners` | the virtual registers whose own pins never block, ascending |
| **returns** | the first held position, or none |

### held_any

```mach
pub fun held_any(l: *Live, at: *Locations, loc: u32, segments: Slice[Segment], owners: Slice[u32], bits: u64) bool
```

whether storage of a location is held over a list of segments by a value of
none of the owners, or lost to a clobber for a value in its low `bits`, 0
for one in the whole of it, stopping at the first

