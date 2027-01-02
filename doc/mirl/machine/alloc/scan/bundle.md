[mirl](../../../README.md) / [machine](../../README.md) / [alloc](../README.md) / [scan](README.md) / **bundle**

# mirl.machine.alloc.scan.bundle

the bundles of a round: virtual registers a tie joins are one bundle, given one location, its segments its members'
merged, its weight their weights summed. a tie whose halves meet or a bundle whose members are pinned apart gives a
half a value of its own instead (doc/machine/scan.md)

Source: [`src/machine/alloc/scan/bundle.mach`](../../../../../src/machine/alloc/scan/bundle.mach)

| Functions | |
| :--- | :--- |
| [`whole`](#whole) | refused when a virtual register's value covers several registers, which no copy carries |
| [`join_ties`](#join_ties) | join the halves of every tie that never meet in one tie union, and give a half of each that does a value of its own |
| [`form_bundles`](#form_bundles) | form the bundles from the tie unions and the trials: each bundle's members and its segments, sorted with the touching merged, the positions they cover, and whether any two of its members meet |
| [`split_clashes`](#split_clashes) | give a half of every tie inside a bundle whose members meet a value of its own |
| [`free_pins`](#free_pins) | give every pinned half of a bundle's members, but a half's own value, a value of its own |
| [`held_of`](#held_of) | how virtual register `v` is held once spilled: made again where it is a whole value of the input `remade.of` makes again or a piece or range of one, loaded from the slot a store of the input puts it in where it is a whole value with a home, loaded from the slot it is at all the same where it is any other piece or range, else stored |
| [`charge`](#charge) | what giving up bundle `b` costs at the uses of its members over a list of segments: the stores and reloads its values need there instead, less what enters a value from its home, which goes with it |
| [`making_kept`](#making_kept) | what making virtual register `v`, a value made again, once at each of its writes costs, to be kept in a register |
| [`remaking`](#remaking) | what making virtual register `v`, a value made again, costs over the whole function: at each run of its reads, or once ahead of a loop no call is in, where a register calls leave undefined carries it through |
| [`lift_makings`](#lift_makings) | find the loops a value made again is made ahead of in place of at each run of its reads in them: the outermost of its trials' loops that no call is in and that are entered less than they make it |
| [`describe_bundles`](#describe_bundles) | describe each bundle: its weight, its pin, its span, and whether each member lives only beside one instruction or it holds members of more than one class |

---

## Functions

### whole

```mach
pub fun whole(s: *Scan, v: u32) err[Error]
```

refused when a virtual register's value covers several registers, which no copy carries

| Parameter | |
| :--- | :--- |
| `s` | the scan |
| `v` | the virtual register |
| **returns** | ok for a value of one register, else `Error.grouped` |

### join_ties

```mach
pub fun join_ties(s: *Scan) err[Error]
```

join the halves of every tie that never meet in one tie union, and give a half of each that does a value of its own.
a tie that is a choice is handled by `choose_tie` first

| Parameter | |
| :--- | :--- |
| `s` | the scan, every virtual register its own union |
| **returns** | ok, or why the round was refused |

### form_bundles

```mach
pub fun form_bundles(s: *Scan) err[Error]
```

form the bundles from the tie unions and the trials: each bundle's members and its segments, sorted with the
touching merged, the positions they cover, and whether any two of its members meet. a trial's bundle follows the
unions', its carrier's segments within the trial's loop

| Parameter | |
| :--- | :--- |
| `s` | the scan, its ties joined |
| **returns** | ok, or the allocator's refusal |

### split_clashes

```mach
pub fun split_clashes(s: *Scan) err[Error]
```

give a half of every tie inside a bundle whose members meet a value of its own

| Parameter | |
| :--- | :--- |
| `s` | the scan, its bundles formed |
| **returns** | ok, or why the round was refused |

### free_pins

```mach
pub fun free_pins(s: *Scan, b: u32) res[bool, Error]
```

give every pinned half of a bundle's members, but a half's own value, a value of its own

| Parameter | |
| :--- | :--- |
| `s` | the scan |
| `b` | the bundle |
| **returns** | whether there was any to give, or why the round was refused |

### held_of

```mach
pub fun held_of(s: *Scan, v: u32) u8
```

how virtual register `v` is held once spilled: made again where it is a whole value of the input `remade.of` makes
again or a piece or range of one, loaded from the slot a store of the input puts it in where it is a whole value with
a home, loaded from the slot it is at all the same where it is any other piece or range, else stored

### charge

```mach
pub fun charge(s: *Scan, b: u32, over: Slice[Segment]) u64
```

what giving up bundle `b` costs at the uses of its members over a list of segments: the stores and reloads its values
need there instead, less what enters a value from its home, which goes with it. a trial is charged for its
carrier's uses in its loop alone

| Parameter | |
| :--- | :--- |
| `s` | the scan, its bundles formed |
| `b` | the bundle |
| `over` | the segments, sorted and disjoint |
| **returns** | the cost |

### making_kept

```mach
pub fun making_kept(s: *Scan, v: u32) u64
```

what making virtual register `v`, a value made again, once at each of its writes costs, to be kept in a register

### remaking

```mach
pub fun remaking(s: *Scan, v: u32) u64
```

what making virtual register `v`, a value made again, costs over the whole function: at each run of its reads, or once
ahead of a loop no call is in, where a register calls leave undefined carries it through

### lift_makings

```mach
pub fun lift_makings(s: *Scan) err[std.allocator.Error]
```

find the loops a value made again is made ahead of in place of at each run of its reads in them: the outermost of its
trials' loops that no call is in and that are entered less than they make it. the trials stand outer loops first
and name the nearest around them, so a loop inside one lifted is never charged again. two natural loops hold one
another or share no block, and the linear order keeps each loop's blocks together (`mirl.machine.shape`), so the
positions of two that do not hold one another never meet. a run of reads ends with its block, so none crosses a loop's
first or last position. each read is then saved at most once, and a value's `ahead` is at most its makings

| Parameter | |
| :--- | :--- |
| `s` | the scan, its bundles formed |
| **returns** | the allocator's refusal |

### describe_bundles

```mach
pub fun describe_bundles(s: *Scan) err[Error]
```

describe each bundle: its weight, its pin, its span, and whether each member lives only beside one instruction or it
holds members of more than one class. a bundle whose members are pinned to different locations has its pins given
values of their own and holds no pin

| Parameter | |
| :--- | :--- |
| `s` | the scan, its bundles formed |
| **returns** | ok, or why the round was refused, a pin the target lets no bundle take or a clash no pin can settle |

