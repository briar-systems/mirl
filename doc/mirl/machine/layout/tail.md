[mirl](../../README.md) / [machine](../README.md) / [layout](README.md) / **tail**

# mirl.machine.layout.tail

tail duplication: a short run of blocks an unconditional jump reaches is copied into the block that jumps

the run starts at the block a predecessor's only transfer, an unconditional jump, goes to, follows each block that
ends in an unconditional jump alone to the block it goes to, and ends at a block that ends in a return or in a
conditional branch and the jump after it. where its instructions, less the jumps between its blocks, number at most
the target's `Isa.tail`, they are copied in place of the predecessor's jump, so the predecessor runs them and leaves
as the run's last block leaves. a dispatch loop's arms then each end in their own copy of the latch and the loop
test, so the loop branch keeps the arm's history, and a small function returns where it is rather than through a
shared return. the step runs on the framed function before the range walk and layout, where every successor of a
block is a block operand and every value is in the register allocation gave it, so a copy reads and writes what
its instruction read and wrote, with the operands as they stand.

the dispatch of a loop is copied by its own step (`mirl.machine.layout.dispatch`), which makes its copies through
this one.

a run is left alone when a block of it is the entry, is not reached, is the predecessor itself or comes twice, holds
an instruction that carries a label partner operands name or one the frame states a call frame rule at, as a rule
is stated once, or is a loop header the predecessor is outside of: a copy may close a loop from inside it, as a
latch running the test of the header it jumps to, but never enter one from outside, and a run through a header
copied into a latch ends in at most one block of that header's loop other than the header itself: the copy lets
the latch bypass the header, so the loop is entered again at each such block, and two would leave no block that
dominates the loop, which layout then cannot keep together. a predecessor is left alone
when its jump carries a label or an earlier instruction of it jumps. each copy keeps its instruction's metadata,
vector state, implicit locations and call places, and each value binding record at an instruction of the run is
stated again at its copy, after every record already made, in the order the run states them, a record at a jump
between two of its blocks at the copy of the instruction after it and a record at the predecessor's jump at the first
copy. a copy takes its instruction's origin.
every run is decided on the function as it came and copies the instructions it held then, so a copy is never copied
again, and the records at a predecessor's jump move to its first copy only once every copy is made, since the jump
may be one between two blocks of a later run, which states them too. a block stays for any other predecessor, and
layout drops it when none remains. the caller leaves a function that requires constant time alone, as a copy moves a
branch the proof read, and runs no copy in a compilation that does not optimise.

Source: [`src/machine/layout/tail.mach`](../../../../src/machine/layout/tail.mach)

Uses types from [`mirl.machine.function`](../function.md).

| Type | | |
| :--- | :--- | :--- |
| [`Error`](#error) | `tag` | why tail duplication was refused |
| [`Item`](#item) | `rec` | an instruction of a run |
| [`Copy`](#copy) | `rec` | a predecessor that takes a copy of a run |
| [`Plan`](#plan) | `rec` | the copies to make and the instructions each copies |

| Functions | |
| :--- | :--- |
| [`ruled`](#ruled) | whether a call frame fact masc is handed is stated at an instruction of a block |
| [`jumps_to`](#jumps_to) | the block block `p` ends in an unconditional, unlabelled jump to, its only transfer, none for any other |
| [`seen`](#seen) | whether a chain of blocks holds a block |
| [`take`](#take) | list the run the chain holds as a copy into predecessor `p` |
| [`plan_of`](#plan_of) | a plan of no copies |
| [`dnit`](#dnit) | give back a plan's storage |
| [`make`](#make) | make every copy of a plan |
| [`duplicate`](#duplicate) | copy each short run of blocks an unconditional jump reaches into the block that jumps, as the header states |

---

## Types

### Error

```mach
pub tag Error: u8 {
    alloc:     std.allocator.Error;
    copy:      mirl.machine.function.Error;
    undecided: Undecided;
}
```

why tail duplication was refused

| Case | Payload | |
| :--- | :--- | :--- |
| `alloc` | `std.allocator.Error` | the allocator refused storage |
| `copy` | `mirl.machine.function.Error` | a copy was refused against its row |
| `undecided` | `Undecided` | an instruction whose control turns on an operand that names no register |

### Item

```mach
pub rec Item {
    at:   Instruction;
    skip: bool;
}
```

an instruction of a run

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `Instruction` | the instruction |
| `skip` | `bool` | it is the jump between two blocks of the run, which is not copied |

### Copy

```mach
pub rec Copy {
    from:  u32;
    first: usize;
    count: usize;
}
```

a predecessor that takes a copy of a run

| Field | Type | |
| :--- | :--- | :--- |
| `from` | `u32` | the predecessor, whose last instruction jumps to the run |
| `first` | `usize` | where the run's instructions start in the plan's items |
| `count` | `usize` | how many items the run has |

### Plan

```mach
pub rec Plan {
    copies: std.collections.vector.Vector[Copy];
    items:  std.collections.vector.Vector[Item];
    chain:  std.collections.vector.Vector[u32];
}
```

the copies to make and the instructions each copies

| Field | Type | |
| :--- | :--- | :--- |
| `copies` | `std.collections.vector.Vector[Copy]` | the copies |
| `items` | `std.collections.vector.Vector[Item]` | every run's instructions, in order |
| `chain` | `std.collections.vector.Vector[u32]` | scratch for the blocks of the run being followed |

## Functions

### ruled

```mach
pub fun ruled(x: *Framed, list: Slice[Instruction]) bool
```

whether a call frame fact masc is handed is stated at an instruction of a block

| Parameter | |
| :--- | :--- |
| `x` | the framed function |
| `list` | the block's instructions |
| **returns** | true if one is |

### jumps_to

```mach
pub fun jumps_to(f: *Function, p: u32) res[opt[u32], Undecided]
```

the block block `p` ends in an unconditional, unlabelled jump to, its only transfer, none for any other

| Parameter | |
| :--- | :--- |
| `f` | the function |
| `p` | the block |
| **returns** | the block it jumps to, or the instruction whose control is undecided |

### seen

```mach
pub fun seen(chain: *std.collections.vector.Vector[u32], b: u32) bool
```

whether a chain of blocks holds a block

| Parameter | |
| :--- | :--- |
| `chain` | the chain |
| `b` | the block |
| **returns** | true if it does |

### take

```mach
pub fun take(f: *Function, p: u32, pl: *Plan) err[std.allocator.Error]
```

list the run the chain holds as a copy into predecessor `p`

| Parameter | |
| :--- | :--- |
| `f` | the function |
| `p` | the predecessor |
| `pl` | the plan, whose chain is the run and whose copies and items grow |
| **returns** | ok, or the allocator's refusal |

### plan_of

```mach
pub fun plan_of(a: *std.allocator.Allocator) Plan
```

a plan of no copies

### dnit

```mach
pub fun dnit(pl: *Plan)
```

give back a plan's storage

### make

```mach
pub fun make(a: *std.allocator.Allocator, x: *Framed, pl: *Plan) err[Error]
```

make every copy of a plan

| Parameter | |
| :--- | :--- |
| `a` | the allocator the step's own storage takes |
| `x` | the framed function, changed in place |
| `pl` | the plan |
| **returns** | ok, or why a copy was refused |

### duplicate

```mach
pub fun duplicate(a: *std.allocator.Allocator, x: *Framed, limit: u32) err[Error]
```

copy each short run of blocks an unconditional jump reaches into the block that jumps, as the header states

| Parameter | |
| :--- | :--- |
| `a` | the allocator the step's own storage takes |
| `x` | the framed function, changed in place |
| `limit` | the most instructions a run copied holds, the jumps between its blocks aside, the target's |
| **returns** | ok, or why it was refused |

