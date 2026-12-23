[mirl](../../README.md) / [target](../README.md) / [wasm](README.md) / **code**

# mirl.target.wasm.code

the code of one function: its structured control from the region tree, and
the selection of each instruction

the regions are laid out in their tree's order. a block's instructions run
in their own order, each that is no operand on the stack pushing its
operands and leaving its results in their locals. a selection is an `if`
for a two-way branch, and for a switch a block per target nested about a
`br_table` or a chain of tests, its merge the result of the construct, so
one block parameter of a merge is a block result: every edge into the merge
pushes its argument and branches out, and the merge takes it off the stack
into its parameter's local. a merge of several parameters is entered by a
parallel copy into their locals before the branch, as a block of several
results needs multivalue, which no build of wasm1 holds. a loop is a `loop` whose label is its
header, inside a block whose result is its merge, about a block whose
result is its latch when the latch is not the header. an edge to the next
block in a sequence or into an arm writes the target's parameters' locals
as a parallel copy, every argument pushed before any is written, and so
does an edge back to a loop's header before its branch. no code falls off
the end of a construct: every arm ends in a branch, so after a construct
no edge leaves, the code is unreachable and says so.

a frame of linear memory is taken from the stack pointer's global at entry
when the function has stack slots and given back before every return, its
base in a local. the stack pointer is 16 aligned, so a frame holding a slot
aligned past that has its base aligned down to the slot's alignment, and the
stack pointer at entry is kept in a local of its own to give back. an atomic
access is an ordinary one where one thread runs, and the threads proposal's
atomic instruction of it where threads run (`shared`).

a block that ends in a return of the results of the call just before it, as
the call leaves them, makes the call a tail call through the tail call
proposal's `return_call` or `return_call_indirect` where the build holds
that proposal, the function keeps no frame of linear memory and is not held
to constant time. where the build does not hold it the call and the return
are written as they stand, which mean the same, as the ir states no call
that must be a tail call.

where the module states source files and is written as a relocatable
object, each change of source location along the code is a row at the
offset its code begins at (mirl.target.wasm.line): an instruction's tree
at its start, the instruction's own code again after the operands it
pushes, and a terminator before the code of its edges.

an inline assembly block (mirl.target.wasm.assembly) reads every operand from
where it is held into a local of its own, so no operand of it stays on the
stack, and pushes each result from its local once its code has run. in a
constant-time function each of its instructions is an inline seed
(`walk.Seed.inline`), so a secret it stores is refused, as nothing states
what memory a block writes.

a constant-time function's code is walked once written. each memory
instruction a load, a store or an atomic access is written in whose metadata
states its secrecy, secret with its secret mark or public with the public
flag, seeds the walk with that secrecy at its offset (`walk.Seed.access`), by
its one access, the first of its footprint, as on a machine target. a load or
store of a frame slot is placed in the frame off the frame base local
(`placement`, a within seed of origin `walk.Origin.base`), and each slot is
stated private, or one object with its public bytes typed, as on a machine
target (`frame_seeds`).

each call in such a function is walked through a model of its callee
(`mirl.machine.emit.timed`, `stream_model`), its extents off the local that
holds the base of the frame, the decisions those of every other target. each
result of a call the ir declares secret seeds the walk at the call
(`walk.Seed.after`), as a load's does through its access, since nothing the
walk reads there need hold the secret.

Source: [`src/target/wasm/code.mach`](../../../../src/target/wasm/code.mach)

Uses types from [`mirl.target.wasm.line`](line.md).

| Type | | |
| :--- | :--- | :--- |
| [`Frame`](#frame) | `rec` | one open block, loop or if of the code |
| [`Site`](#site) | `rec` | a call in a constant-time function's code |
| [`Emitter`](#emitter) | `rec` | what the code of one function is emitted with |

| Functions | |
| :--- | :--- |
| [`function`](#function) | the body of one defined function: its locals vector, then its code |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `OFFSET_MOST` | `i64` | `0xFFFF_FFFF` | the largest memarg offset an address folds, the owner's bound for every address type |

## Types

### Frame

```mach
pub rec Frame {
    block:    u32;
    carries:  bool;
    branched: bool;
}
```

one open block, loop or if of the code

| Field | Type | |
| :--- | :--- | :--- |
| `block` | `u32` | the ir block a branch to it reaches, NONE for one none reaches by its label alone |
| `carries` | `bool` | a branch to it carries its block's parameters, as a merge's |
| `branched` | `bool` | some branch reaches it |

### Site

```mach
pub rec Site {
    at:     u64;
    callee: opt[Declared];
    call:   Instruction;
}
```

a call in a constant-time function's code

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `u64` | where the call instruction starts |
| `callee` | `opt[Declared]` | the declaration it trusts its callee to keep: the function it names, or the declaration a call through the table states (`Metadata.stated`), none for one stating none |
| `call` | `Instruction` | the instruction it is written for |

### Emitter

```mach
pub rec Emitter {
    u:      *Unit;
    f:      Function;
    b:      *Body;
    s:      *Structure;
    l:      *Locals;
    w:      *Writer;
    frames: std.collections.vector.Vector[Frame];
    slots:  std.collections.vector.Vector[u64];
    pushed: std.collections.vector.Vector[bool];
    frame:  u64;
    base:   u32;
    entry:  u32;
    stated: std.collections.vector.Vector[masc.walk.Seed];
    points: std.collections.vector.Vector[masc.walk.Declassify];
    opened: usize;
    sites:  std.collections.vector.Vector[Site];
    rows:   std.collections.vector.Vector[mirl.target.wasm.line.Row];
    tail:   u32;
    failed: opt[Error];
}
```

what the code of one function is emitted with

| Field | Type | |
| :--- | :--- | :--- |
| `u` | `*Unit` | the unit the function is part of |
| `f` | `Function` | the function |
| `b` | `*Body` | its body |
| `s` | `*Structure` | its region tree |
| `l` | `*Locals` | where its values are held |
| `w` | `*Writer` | the writer its code goes to |
| `frames` | `std.collections.vector.Vector[Frame]` | the open blocks, loops and ifs, the innermost last |
| `slots` | `std.collections.vector.Vector[u64]` | per instruction, the offset of the stack slot it makes from the frame's base |
| `pushed` | `std.collections.vector.Vector[bool]` | per instruction, whether a push wrote its tree, which is done once, as a second would run it again |
| `frame` | `u64` | the bytes of linear memory its stack slots take |
| `base` | `u32` | the local holding the frame's address, `local.NONE` for a function with no frame |
| `entry` | `u32` | the local holding the stack pointer at entry, `local.NONE` where the frame's size alone restores it |
| `stated` | `std.collections.vector.Vector[masc.walk.Seed]` | the seeds its constant-time walk starts from, as each access and inline block of its code states them |
| `points` | `std.collections.vector.Vector[masc.walk.Declassify]` | where its code declassifies a value, for the same walk |
| `opened` | `usize` | where the code of the instruction being selected begins, the pushes of its operands included |
| `sites` | `std.collections.vector.Vector[Site]` | the calls its code makes, for the same walk |
| `rows` | `std.collections.vector.Vector[mirl.target.wasm.line.Row]` | each change of source location, by offset in its code |
| `tail` | `u32` | the call made as the return of the block being emitted, NONE for none |
| `failed` | `opt[Error]` | the first failure met, none while the code is good |

## Functions

### function

```mach
pub fun function(u: *Unit, f: Function, out: *std.collections.vector.Vector[u8], fixups: *std.collections.vector.Vector[masc.core.field.Fixup], rows: *std.collections.vector.Vector[mirl.target.wasm.line.Row]) err[Error]
```

the body of one defined function: its locals vector, then its code

| Parameter | |
| :--- | :--- |
| `u` | the module laid out |
| `f` | the function |
| `out` | where the body is written |
| `fixups` | where a fixup of each symbolic operand is added, its offset from the start of the body, its site holding its provisional value |
| `rows` | where each change of source location is added, its offset from the start of the body, none where the module states no line records |
| **returns** | ok, or why the function's code was refused |

