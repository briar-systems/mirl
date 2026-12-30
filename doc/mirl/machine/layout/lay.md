[mirl](../../README.md) / [machine](../README.md) / [layout](README.md) / **lay**

# mirl.machine.layout.lay

block layout of an allocated and framed register machine function

ahead of the ranges, a small block an unconditional jump reaches is copied into the block that jumps
(`mirl.machine.layout.tail`). a block that only jumps is threaded away by retargeting everything that
names it, and a block the entry does not reach is dropped. blocks are then
ordered so the successor a loop keeps running through follows it, and a
cold block, one ending in a fault or calling a cold function and those only
cold code leads to or from (`mirl.machine.cold`), goes last. the dispatch
of a loop is then copied into the blocks that return to it (`mirl.machine.layout.dispatch`). a jump to the
block that follows is dropped, and a conditional branch whose taken arm ends
up next is inverted. the function keeps its instruction ids, so what names
an instruction, the frame's call frame facts and the labels, still does, and
a dropped block keeps its instructions, so what is at one is known to be gone.
settling the order may share identical register copies on entry and on a
latch. settling and laying the branches each change the function only on success.

Source: [`src/machine/layout/lay.mach`](../../../../src/machine/layout/lay.mach)

Uses types from [`mirl.machine.function`](../function.md), [`mirl.machine.layout.branch`](branch.md), [`mirl.machine.layout.thread`](thread.md).

| Type | | |
| :--- | :--- | :--- |
| [`Laid`](#laid) | `rec` | a laid out function |
| [`Error`](#error) | `tag` | why a function was not laid out |
| [`Settled`](#settled) | `rec` | a function whose blocks are ordered and whose branches are not yet laid |

| Functions | |
| :--- | :--- |
| [`refused_at`](#refused_at) | the instruction a refusal names, of the function read, none for one that names none |
| [`duplicate`](#duplicate) | copy each small block an unconditional jump reaches into the block that jumps (`mirl.machine.layout.tail`), before the ranges are walked and the blocks laid out |
| [`fan`](#fan) | copy the dispatch at the head of a loop into the blocks that return to it (`mirl.machine.layout.dispatch`), once the blocks are ordered and before the ranges are walked |
| [`dnit`](#dnit) | give back a laid out function's storage |
| [`discard`](#discard) | give back an order no function is laid out in |
| [`settle`](#settle) | thread a function's blocks and order those that stay |
| [`lay`](#lay) | lay the branches of a function whose blocks are ordered |

---

## Types

### Laid

```mach
pub rec Laid {
    order:      std.collections.vector.Vector[Block];
    boundaries: std.collections.vector.Vector[u32];
    spans:      std.collections.vector.Vector[u32];
}
```

a laid out function

| Field | Type | |
| :--- | :--- | :--- |
| `order` | `std.collections.vector.Vector[Block]` | the blocks that stay in the order they are emitted, the entry first. a block thread removed or nothing reaches is in none |
| `boundaries` | `std.collections.vector.Vector[u32]` | alignment requested at each block, empty when none |
| `spans` | `std.collections.vector.Vector[u32]` | by block, the block whose end closes the span its alignment keeps within its least lines (`mirl.machine.layout.order`), NONE for none, empty when no block states one |

### Error

```mach
pub tag Error: u8 {
    alloc:     std.allocator.Error;
    copy:      mirl.machine.function.Error;
    inverse:   mirl.machine.layout.branch.Invalid;
    undecided: Undecided;
}
```

why a function was not laid out

| Case | Payload | |
| :--- | :--- | :--- |
| `alloc` | `std.allocator.Error` | the allocator refused storage |
| `copy` | `mirl.machine.function.Error` | a copy tail duplication made was refused against its row |
| `inverse` | `mirl.machine.layout.branch.Invalid` | the inverse of a branch masc states does not stand against its row |
| `undecided` | `Undecided` | an instruction whose control turns on an operand that names no register |

### Settled

```mach
pub rec Settled {
    threads: mirl.machine.layout.thread.Threads;
    laid:    Laid;
}
```

a function whose blocks are ordered and whose branches are not yet laid

| Field | Type | |
| :--- | :--- | :--- |
| `threads` | `mirl.machine.layout.thread.Threads` | where its bypassed blocks land |
| `laid` | `Laid` | the order |

## Functions

### refused_at

```mach
pub fun refused_at(e: Error) opt[Instruction]
```

the instruction a refusal names, of the function read, none for one that names none

### duplicate

```mach
pub fun duplicate(a: *std.allocator.Allocator, x: *Framed, limit: u32) err[Error]
```

copy each small block an unconditional jump reaches into the block that jumps (`mirl.machine.layout.tail`), before
the ranges are walked and the blocks laid out

| Parameter | |
| :--- | :--- |
| `a` | the allocator the step's own storage takes |
| `x` | the framed function, changed in place |
| `limit` | the most instructions a block copied holds, the target's |

### fan

```mach
pub fun fan(a: *std.allocator.Allocator, x: *Framed, s: *Settled, limit: u32) err[Error]
```

copy the dispatch at the head of a loop into the blocks that return to it (`mirl.machine.layout.dispatch`), once the
blocks are ordered and before the ranges are walked

| Parameter | |
| :--- | :--- |
| `a` | the allocator the step's own storage takes |
| `x` | the framed function, changed in place |
| `s` | its blocks' order |
| `limit` | the most instructions a dispatch copied holds, the target's |

### dnit

```mach
pub fun dnit(l: *Laid) err[std.allocator.Error]
```

give back a laid out function's storage

### discard

```mach
pub fun discard(s: *Settled) err[std.allocator.Error]
```

give back an order no function is laid out in

### settle

```mach
pub fun settle(a: *std.allocator.Allocator, m: *Module, x: *Framed, target: *Isa, ctx: *masc.core.state.Context, line: u32) res[Settled, Error]
```

thread a function's blocks and order those that stay

| Parameter | |
| :--- | :--- |
| `a` | the allocator the result takes |
| `m` | the module, whose declarations state which functions are cold |
| `x` | the framed function, whose matching entry and latch copies may be shared on success |
| `target` | the layout rules to optimise under, nil when not optimising |
| `ctx` | the context that admits the function's branch forms |
| `line` | the line a hot innermost loop is kept within as few of as its length allows, 0 for none |
| **returns** | the order its blocks are emitted in, which `lay` takes, or why it has none |

### lay

```mach
pub fun lay(a: *std.allocator.Allocator, f: *Function, s: Settled) res[Laid, Error]
```

lay the branches of a function whose blocks are ordered

| Parameter | |
| :--- | :--- |
| `a` | the allocator the step's own storage takes |
| `f` | the function, changed in place only when this succeeds |
| `s` | the order, given back whatever comes of it |
| **returns** | the function laid out, or why it was not |

