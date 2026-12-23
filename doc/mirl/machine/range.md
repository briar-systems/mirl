[mirl](../README.md) / [machine](README.md) / **range**

# mirl.machine.range

where each source variable is over the code of a framed machine function

the value binding records of the function state where a variable's value is
from a point on. a location holds from its record until a later record of
the variable gives the same bits again, or an instruction writes the
register it is in, or a call clobbers it, or its block ends. at the head of
a block a variable is where every predecessor leaves it, and nowhere when
two leave it in different places. a constant holds until a record replaces
it, and so does a slot, but one a value is spilled to only until a record
states that another value took its storage (`Reading.taken`): such a slot is
a row past the registers', which that record alone writes. a piece holds its
bits alone, and the pieces of a variable at a point are composed in bit
order, a gap between two an unavailable piece of its own.

the state is kept by variable, so a record or a write touches only the
variables it reaches: a write finds the variables in its register through
the register's occupants. a function no record of which reads a register
has no entry a write or a call ends, so its writes are never read. each block is summed up once, as the entries its
records leave standing, the bits they give and the rows it writes, and the
heads come from those summaries by a worklist swept in reverse postorder to
a fixed point.

a state at a block's head or end is a tree of every variable's entries,
shared with the states it was made from and never changed once made, with
the variables that hold an entry in a register row beside it, so a write
reaches them without a look at the rest. a block's summary changes only the
variables its records give and those its writes reach, and meeting or
comparing two states descends only where their trees differ, so a sweep
takes time in the code and in what changes, not in the variables times the
blocks, where a variable in a slot or a constant holds from its record on.

the walk runs on the framed function before layout, where every successor
of a block is a block operand, and states the ranges of the variables a
block's instructions move within that block, from the instruction each
begins before to the one it ends before or the block's end, the first from
the block's head. once layout has ordered the blocks, `follow` takes them
in that order: a variable whose entries at a block's head are those the
block laid out before leaves keeps its range open over it, and one whose
entries differ ends its range there and opens one from the head, so a range
runs over every block laid out in turn that leaves it in one place. a slot is read
as an offset from the canonical frame address through the frame's layout.
a register holds a variable by masc's identity, so a register of a wider
one's storage is its own row.

Source: [`src/machine/range.mach`](../../../src/machine/range.mach)

Uses types from [`mirl.machine.frame.scan`](frame/scan.md).

| Type | | |
| :--- | :--- | :--- |
| [`Range`](#range) | `rec` | where one variable is over a run of blocks layout emits in turn |
| [`Ranges`](#ranges) | `rec` | the ranges of one function |
| [`Error`](#error) | `tag` | why the ranges were not read |
| [`Request`](#request) | `rec` | what the walk reads beside the function |
| [`Store`](#store) | `rec` | the groups and trees states are made of, none changed once made |
| [`State`](#state) | `rec` | a state: every variable's entries, and the variables with an entry in a register row |
| [`Walked`](#walked) | `rec` | what the walk leaves for `follow`: the state at each block's head and end, and the ranges of the variables each block's instructions move |

| Functions | |
| :--- | :--- |
| [`refused_at`](#refused_at) | the instruction a refusal names, of the function read, none for one that names none |
| [`none`](#none) | no ranges at all |
| [`dnit`](#dnit) | give back the storage of a function's ranges |
| [`walked_dnit`](#walked_dnit) | give back what the walk left |
| [`ranges`](#ranges-1) | walk the variables of a framed function before layout, for `follow` to state their ranges once layout has ordered its blocks |
| [`follow`](#follow) | state the ranges of a function's variables over the blocks layout emits in turn, from what the walk left: a range that runs to its block's end runs on over the next block laid out when the variable's entries at that block's head are the ones the block before leaves, and ends there otherwise, where one from that head opens |

---

## Types

### Range

```mach
pub rec Range {
    binding:    Binding;
    local:      u32;
    block:      Block;
    last:       Block;
    from:       Instruction;
    to:         opt[Instruction];
    where:      Where;
    expression: Expression;
    type:       Type;
}
```

where one variable is over a run of blocks layout emits in turn

| Field | Type | |
| :--- | :--- | :--- |
| `binding` | `Binding` | the variable |
| `local` | `u32` | the variable's number among the function's |
| `block` | `Block` | the block it begins in |
| `last` | `Block` | the block it ends in, `block` itself before layout |
| `from` | `Instruction` | the instruction it begins before |
| `to` | `opt[Instruction]` | the instruction it ends before, none for the end of `last` |
| `where` | `Where` | where the variable is, its pieces valid as long as the ranges |
| `expression` | `Expression` | the salvage steps over what a location that is not pieces holds |
| `type` | `Type` | the ir type of what that location holds, which the steps start from |

### Ranges

```mach
pub rec Ranges {
    list:   std.collections.vector.Vector[Range];
    pieces: std.collections.vector.Vector[Piece];
}
```

the ranges of one function

| Field | Type | |
| :--- | :--- | :--- |
| `list` | `std.collections.vector.Vector[Range]` | the ranges, those of one block in code order |
| `pieces` | `std.collections.vector.Vector[Piece]` | the pieces the ranges in pieces hold |

### Error

```mach
pub tag Error: u8 {
    alloc:  std.allocator.Error;
    writes: mirl.machine.frame.scan.Error;
    graph;
}
```

why the ranges were not read

| Case | Payload | |
| :--- | :--- | :--- |
| `alloc` | `std.allocator.Error` | the allocator refused storage |
| `writes` | `mirl.machine.frame.scan.Error` | the registers an instruction writes were not read |
| `graph` |  | the function's blocks have no graph |

### Request

```mach
pub rec Request {
    at:        *Locations;
    context:   *masc.core.state.Context;
    layout:    *Layout;
    clobbered: Slice[masc.core.register.Id];
}
```

what the walk reads beside the function

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `*Locations` | the locations of the target's registers |
| `context` | `*masc.core.state.Context` | the context the effects' footprints are asked under |
| `layout` | `*Layout` | the frame's layout, which places every slot |
| `clobbered` | `Slice[masc.core.register.Id]` | the registers a call clobbers |

### Store

```mach
pub rec Store {
    nodes:  Rows;
    gfirst: Rows;
    gcount: Rows;
    held:   Entries;
    regs:   Rows;
    height: u32;
}
```

the groups and trees states are made of, none changed once made. a group is
the entries of one variable, group 0 holding none. a node is FAN children,
nodes below it or, at the lowest height, groups, and node 0 is a tree that
holds no entry at any height

| Field | Type | |
| :--- | :--- | :--- |
| `nodes` | `Rows` | node n's children from n * FAN |
| `gfirst` | `Rows` | per group, its first entry in held |
| `gcount` | `Rows` | per group, its entries |
| `held` | `Entries` | the entries of every group |
| `regs` | `Rows` | the variables each state's register list names |
| `height` | `u32` | the heights of a tree, a variable's group that many children below its root |

### State

```mach
pub rec State {
    root:   u32;
    rfirst: u32;
    rcount: u32;
}
```

a state: every variable's entries, and the variables with an entry in a register row

| Field | Type | |
| :--- | :--- | :--- |
| `root` | `u32` | the tree of the variables' groups |
| `rfirst` | `u32` | its first variable in the store's register lists |
| `rcount` | `u32` | its variables there |

### Walked

```mach
pub rec Walked {
    store:  Store;
    heads:  std.collections.vector.Vector[State];
    outs:   std.collections.vector.Vector[State];
    made:   Ranges;
    starts: Rows;
    opens:  std.collections.vector.Vector[bool];
    bfirst: Rows;
    count:  usize;
}
```

what the walk leaves for `follow`: the state at each block's head and end, and
the ranges of the variables each block's instructions move

| Field | Type | |
| :--- | :--- | :--- |
| `store` | `Store` | the groups and trees of the states |
| `heads` | `std.collections.vector.Vector[State]` | per block, its state at its head |
| `outs` | `std.collections.vector.Vector[State]` | per block, its state at its end |
| `made` | `Ranges` | the ranges, those of one block next to each other in code order, a range in pieces naming only how many it holds |
| `starts` | `Rows` | per range, its first piece in made's pieces, NONE for one not in pieces |
| `opens` | `std.collections.vector.Vector[bool]` | per range, whether it begins at its block's head with the entries the head holds |
| `bfirst` | `Rows` | per block, its first range, then one past the last block's |
| `count` | `usize` | the variables |

## Functions

### refused_at

```mach
pub fun refused_at(e: Error) opt[Instruction]
```

the instruction a refusal names, of the function read, none for one that names none

### none

```mach
pub fun none(a: *std.allocator.Allocator) Ranges
```

no ranges at all

### dnit

```mach
pub fun dnit(r: *Ranges) err[std.allocator.Error]
```

give back the storage of a function's ranges

### walked_dnit

```mach
pub fun walked_dnit(w: *Walked) err[std.allocator.Error]
```

give back what the walk left

### ranges

```mach
pub fun ranges(a: *std.allocator.Allocator, f: *Function, r: Request) res[Walked, Error]
```

walk the variables of a framed function before layout, for `follow` to state their ranges once layout has
ordered its blocks

| Parameter | |
| :--- | :--- |
| `a` | the allocator the walk's result takes |
| `f` | the function, framed, every operand a location |
| `r` | the locations, the context, the frame and the clobbers |
| **returns** | what the walk leaves, the caller's to release with `walked_dnit`, or why it stopped |

### follow

```mach
pub fun follow(a: *std.allocator.Allocator, wd: *Walked, f: *Function, order: Slice[Block]) res[Ranges, Error]
```

state the ranges of a function's variables over the blocks layout emits in turn, from what the walk left: a range
that runs to its block's end runs on over the next block laid out when the variable's entries at that block's head
are the ones the block before leaves, and ends there otherwise, where one from that head opens

| Parameter | |
| :--- | :--- |
| `a` | the allocator the ranges take |
| `wd` | what the walk of the function left, which stays the caller's |
| `f` | the function |
| `order` | the blocks in the order layout emits them |
| **returns** | the ranges, the caller's to release, or why they were not stated |

