[mirl](../../README.md) / [machine](../README.md) / [alloc](README.md) / **rewrite**

# mirl.machine.alloc.rewrite

the rewrite of a virtual form under an assignment: every virtual register an
operand names becomes the location assigned to it, or the register of the
view its position takes within that location, the first member of a tuple
at a position admitting its members alone, and a member operand the
register of that member of the tuple's location. a pair of a copy between
two registers names the register each location holds the bits a copy of the
pair's value moves in (`mirl.machine.copy.move.narrowest`), so the copy moves
those bits and not the whole register the value is held in: a 128-bit vector
held in a 256-bit register copies as its 128-bit view, and an x86 i32 held
whole as its 32-bit one (`function.copied_of`). an end that is a physical register,
as a call's argument or a returned value, holds the value its virtual end
gives it, so it is named at the view holding that value's bits as well, and a
pair of two physical registers, which names no value, moves them whole. no pair
moves more than its destination holds, so a value held in more bits than its own,
as selection widens one an expansion reads back, copies into a narrower
register by the bits that register takes

the result has the form's slots, blocks and placed instructions in the same
order, numbered in that order, but for the copies the caller drops, and
declares no virtual register. every
instruction is made through the function's own maker, so each rewritten
operand is checked against its row as it is made.

Source: [`src/machine/alloc/rewrite.mach`](../../../../src/machine/alloc/rewrite.mach)

Uses types from [`mirl.machine.function`](../function.md).

| Type | | |
| :--- | :--- | :--- |
| [`Error`](#error) | `tag` | why a rewrite was refused |

| Functions | |
| :--- | :--- |
| [`rewrite`](#rewrite) | a virtual form rewritten under an assignment |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NONE` | `u32` | `0xffffffff` | no location |

## Types

### Error

```mach
pub tag Error: u8 {
    alloc:      std.allocator.Error;
    refused:    mirl.machine.function.Error;
    unassigned: Site;
    unviewed:   Site;
}
```

why a rewrite was refused

| Case | Payload | |
| :--- | :--- | :--- |
| `alloc` | `std.allocator.Error` | the allocator refused storage |
| `refused` | `mirl.machine.function.Error` | the function's maker refused a rewritten instruction |
| `unassigned` | `Site` | an operand names a virtual register with no location |
| `unviewed` | `Site` | an operand names a virtual register through a view its location holds no register of |

## Functions

### rewrite

```mach
pub fun rewrite(a: *std.allocator.Allocator, f: *Function, at: *Locations, locations: Slice[u32], moves: *Index, regs: *masc.core.register.Available, dropped: Slice[bool]) res[Function, Error]
```

a virtual form rewritten under an assignment

| Parameter | |
| :--- | :--- |
| `a` | the allocator the result takes |
| `f` | the virtual form, every instruction placed in a block |
| `at` | the locations of its target |
| `locations` | each virtual register's location, NONE for one with none |
| `moves` | the set's moves, indexed for the selection and the locations, which name the register a copy moves through |
| `regs` | the registers the selection gives |
| `dropped` | each instruction of the form, whether the result leaves it out |
| **returns** | the rewritten function, or why it was refused |

