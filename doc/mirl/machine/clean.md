[mirl](../README.md) / [machine](README.md) / **clean**

# mirl.machine.clean

the insertion of the instruction that cleans a register state the convention wants clean at calls and returns

a set's cleaning (`isa.Cleaning`) names a state of its register file that an
instruction naming a register of some classes leaves dirty and one row makes
clean, as x86's upper halves of the ymm registers and vzeroupper. the state
is clean at the function's entry and after a call, since the convention
wants every callee to leave it so, and dirty after an instruction naming a
register of the classes or an inline block, whose registers nothing here
reads. a block starts dirty where any block before it may end dirty. the
cleaning row is written before a call, a return, a jump out of the
function and an instruction of a row the cleaning calls slow, wherever the
state may be dirty there, so no callee, caller or slow instruction runs
beside a dirty state. where the frame closes before an exit, the row is
written before the epilogue's first instruction, for the exit past it, as an
unwinder may know an epilogue by its instructions alone, windows' x64 one by
the pops and the return after them. it is not written where it would clear a
value: before an exit that reads a register of the classes, or its epilogue,
as a call passing or a return giving a vector in one, or before a slow
instruction while a register sharing storage with one of the classes holds a
value into or across it. the row is written only where the build admits it,
so a build without the extension that dirties the state writes none. this
runs after encoding, the last stage that changes a row, and before layout.
every other instruction is copied, and the call frame facts and origins
follow the instructions they name.

nothing here names a set: the classes, the row and what is slow are the
set's cleaning, read as data.

Source: [`src/machine/clean.mach`](../../../src/machine/clean.mach)

Uses types from [`mirl.machine.alloc.live`](alloc/live.md), [`mirl.machine.function`](function.md).

| Type | | |
| :--- | :--- | :--- |
| [`Request`](#request) | `rec` | what the insertion reads beside the framed function |
| [`Error`](#error) | `tag` | why a function's state was not cleaned |

| Functions | |
| :--- | :--- |
| [`refused_at`](#refused_at) | the instruction a refusal names, of the function read, none for one that names none |
| [`clean`](#clean) | insert the cleaning row of a set's cleaning before each call, return, jump out and slow instruction of a framed function where the state may be dirty, before the epilogue of an exit that has one |

---

## Types

### Request

```mach
pub rec Request {
    at:       *Locations;
    context:  *masc.core.state.Context;
    cleaning: *Cleaning;
}
```

what the insertion reads beside the framed function

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `*Locations` | the locations of the target |
| `context` | `*masc.core.state.Context` | the build's context, which admits the cleaning row |
| `cleaning` | `*Cleaning` | the set's cleaning, nil for a set with none |

### Error

```mach
pub tag Error: u8 {
    alloc: std.allocator.Error;
    live:  mirl.machine.alloc.live.Error;
    made:  mirl.machine.function.Error;
    classes;
}
```

why a function's state was not cleaned

| Case | Payload | |
| :--- | :--- | :--- |
| `alloc` | `std.allocator.Error` | the allocator refused storage |
| `live` | `mirl.machine.alloc.live.Error` | the liveness of the framed function was refused |
| `made` | `mirl.machine.function.Error` | the function's maker refused an instruction or a block |
| `classes` |  | the cleaning names more classes than the stage holds, or one of no row of the register file |

## Functions

### refused_at

```mach
pub fun refused_at(e: Error) opt[Instruction]
```

the instruction a refusal names, of the function read, none for one that names none

### clean

```mach
pub fun clean(a: *std.allocator.Allocator, x: *Framed, r: *Request) err[Error]
```

insert the cleaning row of a set's cleaning before each call, return, jump out and slow instruction of a framed
function where the state may be dirty, before the epilogue of an exit that has one

| Parameter | |
| :--- | :--- |
| `a` | the allocator the written function takes |
| `x` | the framed function, every operand a location or a slot, replaced by the one written when the row is written somewhere and unchanged when none is or a cleaning is refused |
| `r` | what the insertion reads beside it |
| **returns** | ok, or why the state was not cleaned |

