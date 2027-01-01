[mirl](../README.md) / [opt](README.md) / **leave**

# mirl.opt.leave

whether the stores of a place may leave a loop for its exits, each of which then stores what the last trip would have
(doc/analysis/carry.md)

carrying asks it of a loop it is about to take the stores out of (`mirl.opt.carry`), and loop versioning on fields
asks it ahead of the test that would hold the loop's other accesses apart from the place (`mirl.opt.fields.gain`), so
no test is made for a store that stays whatever the test shows.

the caller finds what its own walk of the loop knows: whether every way out is behind a store of its own trip, and
which accesses need not be asked about, as they are the place's own or held apart. it edits nothing.

Source: [`src/opt/leave.mach`](../../../src/opt/leave.mach)

Uses types from [`mirl.pass.refusal`](../pass/refusal.md).

| Type | | |
| :--- | :--- | :--- |
| [`Passed`](#passed) | `def` | whether an access of the loop may not see or change the place, or is one of its own, by the caller's own record |
| [`Loop`](#loop) | `rec` | the loop the question is asked of, one record for all its places |
| [`Stored`](#stored) | `rec` | the place the question is asked of |

| Functions | |
| :--- | :--- |
| [`may`](#may) | whether the stores of a place may leave the loop for its exits |

---

## Types

### Passed

```mach
pub def Passed: fun(ptr, Instruction) bool
```

whether an access of the loop may not see or change the place, or is one of its own, by the caller's own record

### Loop

```mach
pub rec Loop {
    c:      *Context;
    f:      Function;
    mem:    *Memory;
    n:      u32;
    header: Block;
    blocks: Slice[Block];
    ending: opt[bool];
}
```

the loop the question is asked of, one record for all its places

| Field | Type | |
| :--- | :--- | :--- |
| `c` | `*Context` | the context of the pass that asks, whose needs hold `ends.NEEDS` where it states no `ending` |
| `f` | `Function` | the function |
| `mem` | `*Memory` | its memory analysis |
| `n` | `u32` | the loop, by its index in the loops analysis |
| `header` | `Block` | its header |
| `blocks` | `Slice[Block]` | its blocks |
| `ending` | `opt[bool]` | whether it surely ends, none until a place asks (`mirl.opt.ends`) where the caller does not know |

### Stored

```mach
pub rec Stored {
    place:   Place;
    store:   Instruction;
    written: bool;
    lent:    bool;
    passed:  Passed;
    of:      ptr;
}
```

the place the question is asked of

| Field | Type | |
| :--- | :--- | :--- |
| `place` | `Place` | the place, at an address the loop does not define |
| `store` | `Instruction` | one of the stores of the loop that write it |
| `written` | `bool` | whether every way out of the loop is behind a store of it of the same trip |
| `lent` | `bool` | whether a call of the loop is lent it |
| `passed` | `Passed` | whether an access need not be asked about |
| `of` | `ptr` | what `passed` reads |

## Functions

### may

```mach
pub fun may(x: *Loop, s: *Stored) res[bool, mirl.pass.refusal.Error]
```

whether the stores of a place may leave the loop for its exits

no access of the loop but those passed may observe or change the place. then either the call holds it writable
throughout, or it lies in a live private slot, so a store an exit adds cannot fault, or every way out is behind a store
of the trip, so the program would have stored there and an exit's store faults only where one of the loop's would have.
the loop's first store may fault in one that never leaves, so the place is then writable memory (`writable`) or the
loop surely ends (`ending`). equal entry and exit bits do not rule out a write that faults.

a store that leaves passes the other accesses of the loop. ir.md §6.1 lets a plain write pass the fault of another
plain access, and holds it ahead of any other instruction that may trap and any call that may never return, so none of
those may stand in the loop unless the place is a private slot, which nothing reads once the program stops. the ir
promises no more to another thread or a signal handler: §6.5 orders accesses between agents by atomics and fences
alone, and one in the loop conflicts with every place.

| Parameter | |
| :--- | :--- |
| `x` | the loop |
| `s` | the place |
| **returns** | whether they may, or why a query was refused |

