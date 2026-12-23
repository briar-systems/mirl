[mirl](../../README.md) / [machine](../README.md) / [frame](README.md) / **rewrite**

# mirl.machine.frame.rewrite

a framed function written anew by a stage, instruction by instruction

a stage after the frame that inserts, drops or replaces instructions writes the function out again in the order of
its blocks. this is what every such stage needs beside what it writes: the function being made with the virtual
registers, slots, blocks and entry of the one read, how many instructions each one read became, and with that the
call frame facts, origins and binding records following the instructions they name. the function read stands
untouched until `commit` puts the one written in its place, so a stage that refuses leaves it as it was.

a stage takes `begin`, then an instruction to write for from each `next`, making what it makes of it at the end of
`block` or in blocks of its own, and `commit` after the last. it gives the rewrite back with `dnit` whether it
committed or not.

Source: [`src/machine/frame/rewrite.mach`](../../../../src/machine/frame/rewrite.mach)

Uses types from [`mirl.machine.function`](../function.md).

| Type | | |
| :--- | :--- | :--- |
| [`Rewrite`](#rewrite) | `rec` | a framed function being written anew |

| Functions | |
| :--- | :--- |
| [`begin`](#begin) | start writing a framed function anew |
| [`dnit`](#dnit) | give back what a rewrite holds: the function written, where it was not committed, and its tables |
| [`next`](#next) | go on to the next instruction read, in the order of the blocks, what was written since the last one standing for that |
| [`carry`](#carry) | write the instruction at hand as it is |
| [`commit`](#commit) | put the function written in the place of the one read, its facts and binding records at the instructions written for those they named |

---

## Types

### Rewrite

```mach
pub rec Rewrite {
    src:      *Framed;
    function: Function;
    facts:    std.collections.vector.Vector[Fact];
    origins:  std.collections.vector.Vector[u32];
    first:    std.collections.vector.Vector[u32];
    made:     std.collections.vector.Vector[u32];
    within:   Block;
    list:     Slice[Instruction];
    place:    usize;
    at:       Instruction;
    d:        *InstructionData;
    block:    Block;
    open:     bool;
}
```

a framed function being written anew

| Field | Type | |
| :--- | :--- | :--- |
| `src` | `*Framed` | the framed function read |
| `function` | `Function` | the function written, whose blocks up to those of the one read are the same blocks |
| `facts` | `std.collections.vector.Vector[Fact]` | its call frame facts, made by `commit` |
| `origins` | `std.collections.vector.Vector[u32]` | by instruction of it, the instruction of the input it stands for, as the one it was made for states |
| `first` | `std.collections.vector.Vector[u32]` | by instruction read, the first instruction written for it |
| `made` | `std.collections.vector.Vector[u32]` | by instruction read, how many were written for it |
| `within` | `Block` | the block being read |
| `list` | `Slice[Instruction]` | its instructions |
| `place` | `usize` | where the instruction being written for stands in them |
| `at` | `Instruction` | that instruction |
| `d` | `*InstructionData` | its record |
| `block` | `Block` | the block written to, `within` at its first instruction and after it whichever the stage moves on to |
| `open` | `bool` | whether an instruction is being written for |

## Functions

### begin

```mach
pub fun begin(a: *std.allocator.Allocator, x: *Framed) res[Rewrite, mirl.machine.function.Error]
```

start writing a framed function anew

| Parameter | |
| :--- | :--- |
| `a` | the allocator the written function takes |
| `x` | the framed function, which must outlive the rewrite |
| **returns** | the rewrite before the first instruction, or why the function was not set out |

### dnit

```mach
pub fun dnit(r: *Rewrite) err[std.allocator.Error]
```

give back what a rewrite holds: the function written, where it was not committed, and its tables

### next

```mach
pub fun next(r: *Rewrite) res[bool, mirl.machine.function.Error]
```

go on to the next instruction read, in the order of the blocks, what was written since the last one standing for that

| Parameter | |
| :--- | :--- |
| `r` | the rewrite, `at`, `d`, `within`, `place` and `block` set to the instruction |
| **returns** | whether there is one, or the allocator's refusal |

### carry

```mach
pub fun carry(r: *Rewrite) err[mirl.machine.function.Error]
```

write the instruction at hand as it is

### commit

```mach
pub fun commit(r: *Rewrite) err[mirl.machine.function.Error]
```

put the function written in the place of the one read, its facts and binding records at the instructions written for
those they named

| Parameter | |
| :--- | :--- |
| `r` | the rewrite, past its last instruction |
| **returns** | ok, or the allocator's refusal: of storage, the function read then standing as it was, or of giving that one's back, the one written then standing in its place |

