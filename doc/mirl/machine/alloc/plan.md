[mirl](../../README.md) / [machine](../README.md) / [alloc](README.md) / **plan**

# mirl.machine.alloc.plan

what the rounds of allocation have decided about the input function

every round builds its virtual form from the input and this plan, so a
decision is a fact about the input and never about a form a round made.
a virtual register of the input lives whole, in one location over its
interval, or whole but at home across the calls cut, in one location but
stored just before each cut call and reloaded into its location just
after each call it is cut at, so it is live across none of them, or in
pieces, with its value in a frame slot, stored after each write and reloaded
for each run of reads. a value goes from whole to cut to pieces and never
back. an operand half, the read or the
write one operand of one instruction of the input makes, may also be given
a value of its own: a copy of the value just before the instruction, or a
copy back just after it, so the half can sit in a location its row fixes or
its tie needs while the value lives elsewhere. a decision is only ever
added, so the rounds end.

a round that placed every value may still give up a preserved register its
values do not earn (`mirl.machine.alloc.scan.earn`). every other decision was
made while they held it, so the ones made for want of a register may not be
needed any more. the plan then starts over with what was decided of those
values alone (`restart`). they never go back either, and each start adds to
them, so the starts end as well.

in an optimised compilation a value in pieces may hold loop ranges: across
a loop whose every instruction names it only as a plain read or an address
register, it is one value of its own, reloaded once at the end of the
loop's preheader, in place of a piece reloaded in each block. a preheader is
the one block outside the loop that enters its header, which enters nothing
else and ends in an instruction naming no virtual register. the value in
memory stays current, since the loop never writes it, so the loop's exits
need nothing. a value's candidate ranges are every such loop that reads it,
found once, and the ones it holds are the outermost of them not refused.
refusing a range the scan cannot place is a decision like any other, only
added, and it hands the value's loops inside it their own ranges in turn.
a range whose loop's calls it is live across are all cold may be cut at
them before it is refused: its value of its own is reloaded just after each,
and needs no store before, since its home is current through the loop.

in an optimised compilation the write half of a value in pieces keeps the
value in its register up to the first instruction after it that reads it,
where the block has one, the store beside it putting the value at home for
the rest. giving that half a value of its own, as a round does that holds no
location for it, ends it at the store.

Source: [`src/machine/alloc/plan.mach`](../../../../src/machine/alloc/plan.mach)

Uses types from [`mirl.machine.alloc.stored`](stored.md).

| Type | | |
| :--- | :--- | :--- |
| [`Cut`](#cut) | `rec` | a call boundary: an input virtual register at home across an input call, reloaded into its location just after it, whole or in one loop range's value of its own |
| [`Range`](#range) | `rec` | a loop range a value may hold: the value in a register of its own across a loop, entered by a reload at the end of the loop's preheader |
| [`Plan`](#plan) | `rec` | the decisions of the rounds |

| Functions | |
| :--- | :--- |
| [`init`](#init) | a plan of no function, holding no storage, for `reset` to fill |
| [`reset`](#reset) | a plan of function `f` with every virtual register whole and no half on its own, in place of what it held, its storage kept, and each register's candidate loop ranges when `optimized` |
| [`stand`](#stand) | let the mode of input virtual register `v` stand when the plan starts over |
| [`restart`](#restart) | start over: every decision forgotten but the modes that stand and the calls their values are cut at |
| [`range`](#range-1) | a candidate range |
| [`range_count`](#range_count) | the number of candidate ranges |
| [`ranges_of`](#ranges_of) | an input virtual register's candidate ranges, outer loops first |
| [`entered`](#entered) | the ranges block `k` is the preheader of |
| [`range_at`](#range_at) | the range of input virtual register `v` at loop `l`, NONE for none: its ranges stand in the order of their loops |
| [`refuse`](#refuse) | refuse a range for good: the value's ranges inside it are its own from the next `settle` on |
| [`refuse_nest`](#refuse_nest) | refuse a range its value took only once the range around it was refused, and every range inside it: the trials of the round that refused the range around it already gave the loops inside their chance, so trying them one level a round would only add rounds |
| [`settle`](#settle) | which ranges each value holds once the refusals are made, and the cuts by call once they are made: a range is taken when it is not refused and no range of its value around it is open, one not refused or around one that is not |
| [`covered`](#covered) | the nearest range from `r` outward that is not refused, NONE for none |
| [`dnit`](#dnit) | give back a plan's storage |
| [`mode`](#mode) | the mode of an input virtual register |
| [`spill`](#spill) | carry an input virtual register in pieces from now on |
| [`cut`](#cut-1) | hold an input virtual register at home across input call `i` from now on, a value whole or already cut |
| [`cut_range`](#cut_range) | hold range `r`'s value of its own at home across input call `i` of its loop from now on, the range not yet refused |
| [`cut_at`](#cut_at) | the call boundaries at input instruction `i`, as indices into the cuts, whose value or range may have been carried another way since |
| [`cut_of`](#cut_of) | call boundary `k`, an index `cut_at` gave |
| [`owns`](#owns) | whether a half of an operand of an input instruction has a value of its own |
| [`owns_any`](#owns_any) | whether any half of an input instruction's `count` operands has a value of its own |
| [`give`](#give) | give a half of an operand of an input instruction a value of its own |
| [`home`](#home) | the home of input virtual register `v`, its store NONE where it has none or none was found |
| [`unhome`](#unhome) | refuse input virtual register `v` its home from now on, the piece its write opens up to the store being one no location holds, so it is spilled at its write as a value with none |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NONE` | `u32` | `0xffffffff` | no loop, block or range |
| `WHOLE` | `u8` | `0` | a virtual register held in one location over its interval |
| `PIECES` | `u8` | `1` | a virtual register held in a frame slot and carried in pieces |
| `CUT` | `u8` | `2` | a virtual register held in one location but at home across the calls it is cut at |

## Types

### Cut

```mach
pub rec Cut {
    value:       u32;
    range:       u32;
    instruction: Instruction;
}
```

a call boundary: an input virtual register at home across an input call, reloaded into its location just after it,
whole or in one loop range's value of its own

| Field | Type | |
| :--- | :--- | :--- |
| `value` | `u32` | the virtual register |
| `range` | `u32` | the range whose value is reloaded, NONE for the whole value |
| `instruction` | `Instruction` | the call |

### Range

```mach
pub rec Range {
    value:   u32;
    loop:    u32;
    entry:   u32;
    over:    u32;
    refused: bool;
    taken:   bool;
    cut:     bool;
}
```

a loop range a value may hold: the value in a register of its own across a loop, entered by a reload at the end
of the loop's preheader

| Field | Type | |
| :--- | :--- | :--- |
| `value` | `u32` | the input virtual register |
| `loop` | `u32` | the loop |
| `entry` | `u32` | the loop's preheader |
| `over` | `u32` | the value's nearest range around this one, NONE for none |
| `refused` | `bool` | whether a round has refused the range, for good |
| `taken` | `bool` | whether the value holds the range while in pieces: not refused, and every range of it around this one is |
| `cut` | `bool` | whether the range is at home across the cold calls of its loop it was live across |

### Plan

```mach
pub rec Plan {
    modes:   std.collections.vector.Vector[u8];
    base:    std.collections.vector.Vector[u64];
    own:     std.collections.vector.Vector[u64];
    bare:    bool;
    gave:    bool;
    keeps:   bool;
    remade:  std.collections.vector.Vector[Made];
    making:  std.collections.vector.Vector[u64];
    frames:  mirl.machine.alloc.stored.Frames;
    homes:   std.collections.vector.Vector[Home];
    unhomed: std.collections.vector.Vector[bool];
    stands:  std.collections.vector.Vector[bool];
    ranges:  std.collections.vector.Vector[Range];
    held:    Lists[u32];
    entered: Lists[u32];
    cuts:    std.collections.vector.Vector[Cut];
    after:   Lists[u32];
}
```

the decisions of the rounds

| Field | Type | |
| :--- | :--- | :--- |
| `modes` | `std.collections.vector.Vector[u8]` | each input virtual register's mode |
| `base` | `std.collections.vector.Vector[u64]` | each input instruction's first operand among all operands |
| `own` | `std.collections.vector.Vector[u64]` | one bit per operand half, set when the half has a value of its own |
| `bare` | `bool` | whether nothing has been spilled or given a value of its own yet |
| `gave` | `bool` | whether any half has been given a value of its own |
| `keeps` | `bool` | whether a write of a value in pieces keeps it for the first instruction that reads it, in an optimised compilation |
| `remade` | `std.collections.vector.Vector[Made]` | what each virtual register is made again from, its frame address or the constant every write of it gives (`remade.of`), found once by the first form that is not the input |
| `making` | `std.collections.vector.Vector[u64]` | what making each such value once costs, found with `remade` |
| `frames` | `mirl.machine.alloc.stored.Frames` | the input's frame reading, found with `remade` (`stored.frames`) |
| `homes` | `std.collections.vector.Vector[Home]` | each virtual register's home, the bytes a plain store of the input leaves it in where it is reloaded, found with `remade` in an optimised compilation (`stored.homes`) |
| `unhomed` | `std.collections.vector.Vector[bool]` | whether each is refused its home, as no location holds the piece its write opens up to the store (`unhome`) |
| `stands` | `std.collections.vector.Vector[bool]` | whether each virtual register's mode stands when the plan starts over, as it gave up its register (`stand`) |
| `ranges` | `std.collections.vector.Vector[Range]` | every candidate loop range, outer loops first |
| `held` | `Lists[u32]` | each input virtual register's candidate ranges, outer loops first |
| `entered` | `Lists[u32]` | each block's ranges it is the preheader of |
| `cuts` | `std.collections.vector.Vector[Cut]` | every call boundary, in the order they were made |
| `after` | `Lists[u32]` | each input instruction's call boundaries, as indices into `cuts` |

## Functions

### init

```mach
pub fun init(a: *std.allocator.Allocator) Plan
```

a plan of no function, holding no storage, for `reset` to fill

### reset

```mach
pub fun reset(p: *Plan, f: *Function, sh: *Shape, optimized: bool) err[std.allocator.Error]
```

a plan of function `f` with every virtual register whole and no half on its
own, in place of what it held, its storage kept, and each register's
candidate loop ranges when `optimized`

### stand

```mach
pub fun stand(p: *Plan, v: Virtual)
```

let the mode of input virtual register `v` stand when the plan starts over

| Parameter | |
| :--- | :--- |
| `p` | the plan |
| `v` | a virtual register whose preserved register a round that placed every value gave up |

### restart

```mach
pub fun restart(p: *Plan) err[std.allocator.Error]
```

start over: every decision forgotten but the modes that stand and the calls their values are cut at. what the plan
read of the input is kept

| Parameter | |
| :--- | :--- |
| `p` | the plan |
| **returns** | ok, or the allocator's refusal |

### range

```mach
pub fun range(p: *Plan, r: u32) *Range
```

a candidate range

### range_count

```mach
pub fun range_count(p: *Plan) u32
```

the number of candidate ranges

### ranges_of

```mach
pub fun ranges_of(p: *Plan, v: Virtual) Slice[u32]
```

an input virtual register's candidate ranges, outer loops first

### entered

```mach
pub fun entered(p: *Plan, k: Block) Slice[u32]
```

the ranges block `k` is the preheader of

### range_at

```mach
pub fun range_at(p: *Plan, v: Virtual, l: u32) u32
```

the range of input virtual register `v` at loop `l`, NONE for none: its ranges stand in the order of their loops

### refuse

```mach
pub fun refuse(p: *Plan, r: u32)
```

refuse a range for good: the value's ranges inside it are its own from the next `settle` on

### refuse_nest

```mach
pub fun refuse_nest(p: *Plan, r: u32)
```

refuse a range its value took only once the range around it was refused, and every range inside it: the trials
of the round that refused the range around it already gave the loops inside their chance, so trying them one level
a round would only add rounds

### settle

```mach
pub fun settle(p: *Plan) err[std.allocator.Error]
```

which ranges each value holds once the refusals are made, and the cuts by call once they are made: a range is taken when it is not refused and no range of
its value around it is open, one not refused or around one that is not. ranges stand outer loops first, so a
range's `over` is settled before it

### covered

```mach
pub fun covered(p: *Plan, r: u32) u32
```

the nearest range from `r` outward that is not refused, NONE for none

### dnit

```mach
pub fun dnit(p: *Plan) err[std.allocator.Error]
```

give back a plan's storage

### mode

```mach
pub fun mode(p: *Plan, v: Virtual) u8
```

the mode of an input virtual register

### spill

```mach
pub fun spill(p: *Plan, v: Virtual)
```

carry an input virtual register in pieces from now on

### cut

```mach
pub fun cut(p: *Plan, v: Virtual, i: Instruction) err[std.allocator.Error]
```

hold an input virtual register at home across input call `i` from now on, a value whole or already cut

### cut_range

```mach
pub fun cut_range(p: *Plan, r: u32, i: Instruction) err[std.allocator.Error]
```

hold range `r`'s value of its own at home across input call `i` of its loop from now on, the range not yet refused

### cut_at

```mach
pub fun cut_at(p: *Plan, i: Instruction) Slice[u32]
```

the call boundaries at input instruction `i`, as indices into the cuts, whose value or range may have been carried
another way since

### cut_of

```mach
pub fun cut_of(p: *Plan, k: u32) Cut
```

call boundary `k`, an index `cut_at` gave

### owns

```mach
pub fun owns(p: *Plan, i: Instruction, operand: u32, write: bool) bool
```

whether a half of an operand of an input instruction has a value of its own

### owns_any

```mach
pub fun owns_any(p: *Plan, i: Instruction, count: u32) bool
```

whether any half of an input instruction's `count` operands has a value of its own

### give

```mach
pub fun give(p: *Plan, i: Instruction, operand: u32, write: bool)
```

give a half of an operand of an input instruction a value of its own

### home

```mach
pub fun home(p: *Plan, v: u32) Home
```

the home of input virtual register `v`, its store NONE where it has none or none was found

### unhome

```mach
pub fun unhome(p: *Plan, v: u32)
```

refuse input virtual register `v` its home from now on, the piece its write opens up to the store being one no
location holds, so it is spilled at its write as a value with none

