[mirl](../README.md) / [transform](README.md) / **region**

# mirl.transform.region

track cloned blocks and route live values through loop exits

Source: [`src/transform/region.mach`](../../../src/transform/region.mach)

Uses types from [`mirl.ir.point`](../ir/point.md), [`mirl.pass.refusal`](../pass/refusal.md).

| Type | | |
| :--- | :--- | :--- |
| [`Run`](#run) | `rec` | one run over a function |
| [`Twin`](#twin) | `rec` | an instruction of a region and its copy in the clone |

| Functions | |
| :--- | :--- |
| [`init`](#init) | a run over function `f` marking nothing, given back by `dnit` |
| [`dnit`](#dnit) | give back the marks of a run |
| [`body_of`](#body_of) | the body of the function a run is over, valid until the module takes another function |
| [`declined`](#declined) | the answer of a planner for a loop its form does not take, apart from the allocator's refusal of the plan's storage |
| [`mark`](#mark) | mark the blocks of a list inside, every other outside |
| [`within`](#within) | whether instruction `i` stands in a block marked inside |
| [`entries`](#entries) | the edges into a loop's header from code outside the loop, each once, in the order of the header's predecessors |
| [`leaving`](#leaving) | the edges into a block after a loop from the loop, each once, in the order of the block's predecessors |
| [`exit_of`](#exit_of) | the block every exit of the loop leaves to, NO_BLOCK where it has none, none where it leaves to more than one or to one that code outside the loop enters too |
| [`count`](#count) | the instructions of a loop's blocks, none where they hold a slot (`alloca`) or an inline assembly item, whose text may define a label once, or more than `most` instructions |
| [`together`](#together) | whether a loop holds an instruction the invocations run together (`mirl.ir.together`), which a copy that only some of them enter, or that they enter on different trips, would part them from |
| [`escapes`](#escapes) | whether value `v` is read by an instruction outside the blocks marked inside |
| [`escaping`](#escaping) | the values of the loop's blocks code outside them reads, into `out` |
| [`redirect`](#redirect) | move every edge of instruction `i` into block `from` to block `to`, passing what it passed |
| [`reread`](#reread) | make the records of a run outside the loop that read an escaping value read its parameter |
| [`mark_copies`](#mark_copies) | mark the copy of each of the loop's blocks inside as well |
| [`copy_of`](#copy_of) | the copy block `k` stands in, 0 for the loop's own blocks and i + 1 for a block of the copy the function's blocks from `starts[i]` on hold, the copies appended in order |
| [`route`](#route) | make the loop's value `v` read after it through a new parameter of the exit block, each exit edge passing the value or, from a block of copy i + 1 (`copy_of`), `twins[i]`, answering the parameter |
| [`reroute`](#reroute) | move every reader of `v` outside the loop and its copy to `param`, its instructions and its records |
| [`close`](#close) | make the loop's value `v` read after it, its exits leaving to the blocks `exits`, each entered from the loop and its copies alone: every reader outside reads the value reaching its block (`reaching`), so a block an exit leaves to that a reader reaches back to takes a parameter each exit edge into it passes the value or, from a block of copy i + 1 (`copy_of`), `twins[i]`, and a block outside where paths from several of those join takes one, as ssa construction places them |
| [`twin_of`](#twin_of) | the copy an instruction of a region has in the clone, the instruction itself where none |
| [`twins`](#twins) | pair each instruction of the prefix and the inner body with its copy in the clone, which `copy.region` makes in the same order |
| [`follow`](#follow) | follow the surviving loop when the original becomes a peeled iteration |

---

## Types

### Run

```mach
pub rec Run {
    c:       *Context;
    f:       Function;
    scratch: *std.allocator.Allocator;
    inside:  std.collections.vector.Vector[bool];
    members: std.collections.vector.Vector[Block];
}
```

one run over a function

| Field | Type | |
| :--- | :--- | :--- |
| `c` | `*Context` | the run |
| `f` | `Function` | the function |
| `scratch` | `*std.allocator.Allocator` | storage for one loop's lists |
| `inside` | `std.collections.vector.Vector[bool]` | a mark for each block of the loop being copied, then of its copy too |
| `members` | `std.collections.vector.Vector[Block]` | the blocks marked inside, so a new loop unmarks only them |

### Twin

```mach
pub rec Twin {
    from: Instruction;
    to:   Instruction;
}
```

an instruction of a region and its copy in the clone

## Functions

### init

```mach
pub fun init(c: *Context, f: Function, scratch: *std.allocator.Allocator) Run
```

a run over function `f` marking nothing, given back by `dnit`

| Parameter | |
| :--- | :--- |
| `c` | the run of passes |
| `f` | the function |
| `scratch` | where one loop's lists go |

### dnit

```mach
pub fun dnit(x: *Run)
```

give back the marks of a run

| Parameter | |
| :--- | :--- |
| `x` | the run |

### body_of

```mach
pub fun body_of(x: *Run) *Body
```

the body of the function a run is over, valid until the module takes another function

| Parameter | |
| :--- | :--- |
| `x` | the run |

### declined

```mach
pub fun declined[T]() res[opt[T], std.allocator.Error]
```

the answer of a planner for a loop its form does not take, apart from the allocator's refusal of the plan's storage

### mark

```mach
pub fun mark(x: *Run, blocks: Slice[u32]) err[std.allocator.Error]
```

mark the blocks of a list inside, every other outside

| Parameter | |
| :--- | :--- |
| `x` | the run |
| `blocks` | the blocks |
| **returns** | ok, or the allocator's refusal |

### within

```mach
pub fun within(x: *Run, i: Instruction) bool
```

whether instruction `i` stands in a block marked inside

### entries

```mach
pub fun entries(x: *Run, head: Block, out: *std.collections.vector.Vector[Source]) err[std.allocator.Error]
```

the edges into a loop's header from code outside the loop, each once, in the order of the header's predecessors

| Parameter | |
| :--- | :--- |
| `x` | the run, the loop marked |
| `head` | the loop's header |
| `out` | the list they go on |
| **returns** | ok, or the allocator's refusal |

### leaving

```mach
pub fun leaving(x: *Run, exit: Block, out: *std.collections.vector.Vector[Source]) err[std.allocator.Error]
```

the edges into a block after a loop from the loop, each once, in the order of the block's predecessors

| Parameter | |
| :--- | :--- |
| `x` | the run, the loop marked |
| `exit` | the block |
| `out` | the list they go on |
| **returns** | ok, or the allocator's refusal |

### exit_of

```mach
pub fun exit_of(x: *Run, l: *Loops, n: u32) opt[u32]
```

the block every exit of the loop leaves to, NO_BLOCK where it has none, none where it leaves to more than one or
to one that code outside the loop enters too

### count

```mach
pub fun count(x: *Run, blocks: Slice[u32], most: usize) opt[usize]
```

the instructions of a loop's blocks, none where they hold a slot (`alloca`) or an inline assembly item, whose text may
define a label once, or more than `most` instructions

### together

```mach
pub fun together(x: *Run, blocks: Slice[u32]) bool
```

whether a loop holds an instruction the invocations run together (`mirl.ir.together`), which a copy that only some of
them enter, or that they enter on different trips, would part them from. never on a target with no such instruction

| Parameter | |
| :--- | :--- |
| `x` | the run |
| `blocks` | the loop's blocks |
| **returns** | whether one of them holds one |

### escapes

```mach
pub fun escapes(x: *Run, v: Value) bool
```

whether value `v` is read by an instruction outside the blocks marked inside

### escaping

```mach
pub fun escaping(x: *Run, blocks: Slice[u32], out: *std.collections.vector.Vector[Value]) err[std.allocator.Error]
```

the values of the loop's blocks code outside them reads, into `out`

### redirect

```mach
pub fun redirect(x: *Run, i: Instruction, from: Block, to: Block) err[mirl.pass.refusal.Error]
```

move every edge of instruction `i` into block `from` to block `to`, passing what it passed

### reread

```mach
pub fun reread(x: *Run, run: mirl.ir.point.Run, from: Slice[Value], to: Slice[Value]) err[mirl.pass.refusal.Error]
```

make the records of a run outside the loop that read an escaping value read its parameter

### mark_copies

```mach
pub fun mark_copies(x: *Run, blocks: Slice[u32], r: *Remap) err[mirl.pass.refusal.Error]
```

mark the copy of each of the loop's blocks inside as well. a path that leaves the loop may then leave a copy of it in
its place, so a record outside that reads a value of the loop no instruction outside reads is unavailable from then
on: a value one does read is routed through a parameter (`route`, `close`), and one made for a record alone would be
code the variable makes

### copy_of

```mach
pub fun copy_of(k: Block, starts: Slice[usize]) usize
```

the copy block `k` stands in, 0 for the loop's own blocks and i + 1 for a block of the copy the function's blocks
from `starts[i]` on hold, the copies appended in order

### route

```mach
pub fun route(x: *Run, exit: Block, starts: Slice[usize], v: Value, twins: Slice[Value]) res[Value, mirl.pass.refusal.Error]
```

make the loop's value `v` read after it through a new parameter of the exit block, each exit edge passing the
value or, from a block of copy i + 1 (`copy_of`), `twins[i]`, answering the parameter

### reroute

```mach
pub fun reroute(x: *Run, v: Value, param: Value) err[mirl.pass.refusal.Error]
```

move every reader of `v` outside the loop and its copy to `param`, its instructions and its records

### close

```mach
pub fun close(x: *Run, exits: Slice[Block], starts: Slice[usize], v: Value, twins: Slice[Value]) err[mirl.pass.refusal.Error]
```

make the loop's value `v` read after it, its exits leaving to the blocks `exits`, each entered from the loop and its
copies alone: every reader outside reads the value reaching its block (`reaching`), so a block an exit leaves to that
a reader reaches back to takes a parameter each exit edge into it passes the value or, from a block of copy i + 1
(`copy_of`), `twins[i]`, and a block outside where paths from several of those join takes one, as ssa construction
places them. a record outside reads it where every path into its block leaves the loop, and is unavailable where some
path skips it. a lone exit block dominates every reader outside, so each reads its parameter (`route`, `reroute`)

### twin_of

```mach
pub fun twin_of(twins: Slice[Twin], i: Instruction) Instruction
```

the copy an instruction of a region has in the clone, the instruction itself where none

### twins

```mach
pub fun twins(b: *Body, blocks: Slice[Block], twin: *Remap, out: *std.collections.vector.Vector[Twin]) err[mirl.pass.refusal.Error]
```

pair each instruction of the prefix and the inner body with its copy in the clone, which `copy.region` makes
in the same order

### follow

```mach
pub fun follow(x: *Run, blocks: Slice[Block], clone: *Remap) err[mirl.pass.refusal.Error]
```

follow the surviving loop when the original becomes a peeled iteration

