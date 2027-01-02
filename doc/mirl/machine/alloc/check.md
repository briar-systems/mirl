[mirl](../../README.md) / [machine](../README.md) / [alloc](README.md) / **check**

# mirl.machine.alloc.check

the allocation checker: a proof that a rewritten function is its virtual
form under an assignment that holds

the checker trusts nothing the scan built. it computes the virtual form's
liveness again and proves that

- every virtual register live anywhere has a location the target lets the
  allocator assign, of the register's class, and so does every register
  after it that its span covers,
- no two values meet in storage one location shares: for each location,
  the segments of every virtual register a register of whose group shares
  its storage and the location's own holds are sorted and swept once, and a
  position held by two owners is refused when one of them is in the
  location itself, since sharing is not transitive: values in x10 and x11
  each share the pair x10:x11 and never meet,
- every pinned read and write is in the location its row fixes, and
- the rewritten function has the virtual form's blocks and instructions in
  order, with every operand the form's own but each virtual register
  replaced by its location, or by the register of the view its position
  takes within that location, a tuple's first member where the position
  admits its members alone, and a member operand that member of its
  tuple's location, so every rewritten operand names a register of
  its position's class, but a pair of a copy, which may name the register
  holding the low bits of the location its value takes, and every
  instruction of it passed its row's check when made,
- every rewritten instruction stands against its row's register
  constraints,
- and every value the form reads is in its place when it is read, which the
  contents proof shows of the input's values by a rule of its own
  (`mirl.machine.alloc.contents`), not the value map the allocator drops
  copies by, so a spill, a reload or a copy carrying the wrong value, or one
  dropped by a wrong rule of the map, is refused.

with v virtual registers of s segments each, sharing at most k locations,
and h holds, the sweep is O((v s k + h) log (v s k + h)), the class and pin
checks are linear in the virtual registers and their uses, and the shape
and constraint checks are linear in the operands and the constraints. the
contents proof's cost is its own module's.

Source: [`src/machine/alloc/check.mach`](../../../../src/machine/alloc/check.mach)

Uses types from [`mirl.machine.alloc.contents`](contents.md), [`mirl.machine.alloc.live`](live.md).

| Type | | |
| :--- | :--- | :--- |
| [`Meeting`](#meeting) | `rec` | two values in storage one location shares at one position |
| [`Error`](#error) | `tag` | why the checker refused an allocation |
| [`Of`](#of) | `rec` | what the form is of, which the contents proof reads |

| Functions | |
| :--- | :--- |
| [`check`](#check) | prove an allocation |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NONE` | `u32` | `0xffffffff` | no location or owner |

## Types

### Meeting

```mach
pub rec Meeting {
    location: u32;
    position: u32;
    first:    u32;
    second:   u32;
}
```

two values in storage one location shares at one position

| Field | Type | |
| :--- | :--- | :--- |
| `location` | `u32` | the location |
| `position` | `u32` | the position |
| `first` | `u32` | one owner, a virtual register |
| `second` | `u32` | the other, a virtual register, or NONE for a value the location holds of its own |

### Error

```mach
pub tag Error: u8 {
    alloc: std.allocator.Error;
    live:  mirl.machine.alloc.live.Error;
    count;
    unassigned: Virtual;
    outside:    Virtual;
    class:      Virtual;
    meet:       Meeting;
    unpinned:   Site;
    shape:      Site;
    breach:     Constrained;
    contents:   mirl.machine.alloc.contents.Error;
}
```

why the checker refused an allocation

| Case | Payload | |
| :--- | :--- | :--- |
| `alloc` | `std.allocator.Error` | the allocator refused storage |
| `live` | `mirl.machine.alloc.live.Error` | the virtual form's liveness was refused |
| `count` |  | an assignment of another number of virtual registers than the form's |
| `unassigned` | `Virtual` | a live virtual register with no location |
| `outside` | `Virtual` | a virtual register at a location the target does not allow |
| `class` | `Virtual` | a virtual register at a location outside its class |
| `meet` | `Meeting` | two values in storage one location shares at one position |
| `unpinned` | `Site` | a pinned read or write outside the location its row fixes |
| `shape` | `Site` | a rewritten instruction that is not the form's under the assignment |
| `breach` | `Constrained` | a rewritten instruction that does not stand against its row's register constraints, by the form's instruction |
| `contents` | `mirl.machine.alloc.contents.Error` | the contents proof refused the form |

### Of

```mach
pub rec Of {
    input:    *Function;
    module:   *Module;
    origin:   Slice[u32];
    sources:  Slice[u32];
    dropped:  Slice[bool];
    clobbers: Clobbers;
    unset:    Slice[u32];
    stores:   Slice[*masc.core.row.Row];
}
```

what the form is of, which the contents proof reads

| Field | Type | |
| :--- | :--- | :--- |
| `input` | `*Function` | the function the form is of |
| `module` | `*Module` | the module the input is selected from (`remade.of`) |
| `origin` | `Slice[u32]` | each virtual register of the form's register of the input |
| `sources` | `Slice[u32]` | each instruction of the form's instruction of the input, NONE for one the allocator inserted |
| `dropped` | `Slice[bool]` | each instruction of the form, whether the result leaves it out as a copy its destination needs no write of, which the contents proof proves |
| `clobbers` | `Clobbers` | what the input's instructions leave undefined beyond their rows, as selection stated it |
| `unset` | `Slice[u32]` | the locations that hold no value at the function's entry, as the allocation's liveness read them |
| `stores` | `Slice[*masc.core.row.Row]` | the frame code's store row of each class at each size, by class key times 64 plus bytes less one (`stored.plain`) |

## Functions

### check

```mach
pub fun check(a: *std.allocator.Allocator, f: *Function, ctx: *masc.core.state.Context, at: *Locations, clobbers: Clobbers, x: *Allowed, locations: Slice[u32], result: *Function, of: Of) err[Error]
```

prove an allocation

| Parameter | |
| :--- | :--- |
| `a` | the allocator the proof takes |
| `f` | the virtual form |
| `ctx` | the context masc's footprints and groupings are asked under |
| `at` | the locations of its target |
| `clobbers` | the locations its instructions leave undefined beyond their rows |
| `x` | the locations the target lets the allocator assign |
| `locations` | each virtual register's location, NONE for one with none |
| `result` | the rewritten function |
| `of` | what the form is of |
| **returns** | ok, or the first fact that does not hold |

