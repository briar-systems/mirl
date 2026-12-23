[mirl](../../README.md) / [machine](../README.md) / [frame](README.md) / **wrap**

# mirl.machine.frame.wrap

Source: [`src/machine/frame/wrap.mach`](../../../../src/machine/frame/wrap.mach)

Uses types from [`mirl.machine.frame.code`](code.md).

| Type | | |
| :--- | :--- | :--- |
| [`Wrap`](#wrap) | `rec` | where a frame is set up |

| Functions | |
| :--- | :--- |
| [`entry`](#entry) | a frame set up at the entry |
| [`dnit`](#dnit) | give back a wrap's lists |
| [`framed`](#framed) | whether the frame is set up in a block |
| [`target`](#target) | the block a block with the frame set up goes to in place of `b`: its copy where it has one |
| [`place`](#place) | choose where a frame is set up: at the nearest block that dominates every block needing the frame and runs at most once, so a path that needs none leaves before the setup, or at the entry |
| [`reached`](#reached) | by block, whether it runs with the frame set up: every block reached from the start but the start, read before layout drops the jumps to the blocks that follow |
| [`bridge`](#bridge) | state the frame where laid out code passes between blocks that run with it set up and blocks that run without it, so the unwind rules hold in any block order: the rules of `enter` ahead of a framed block that follows one without the frame, those of `leave` ahead of one without it that follows a framed one |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `WRAP` | `Pass` | `Pass{...}` | the step's record, by which a build turns it on or off |
| `NONE` | `u32` | `0xffffffff` | no copy of a block |

## Types

### Wrap

```mach
pub rec Wrap {
    start:  Block;
    framed: std.collections.vector.Vector[bool];
    copies: std.collections.vector.Vector[u32];
    count:  u32;
}
```

where a frame is set up

| Field | Type | |
| :--- | :--- | :--- |
| `start` | `Block` | the block the prologue opens, 0 for the entry |
| `framed` | `std.collections.vector.Vector[bool]` | by block, whether the frame is set up in it: the start and every block it dominates, empty where the start is the entry |
| `copies` | `std.collections.vector.Vector[u32]` | by block, the block a copy of it run with the frame set up is written as, NONE for a block with none |
| `count` | `u32` | how many copies there are |

## Functions

### entry

```mach
pub fun entry(a: *std.allocator.Allocator) Wrap
```

a frame set up at the entry

| Parameter | |
| :--- | :--- |
| `a` | the allocator its lists take |
| **returns** | the wrap, which `dnit` gives back |

### dnit

```mach
pub fun dnit(w: *Wrap) err[std.allocator.Error]
```

give back a wrap's lists

| Parameter | |
| :--- | :--- |
| `w` | the wrap |
| **returns** | ok, or the allocator's refusal |

### framed

```mach
pub fun framed(w: *Wrap, b: Block) bool
```

whether the frame is set up in a block

| Parameter | |
| :--- | :--- |
| `w` | the wrap |
| `b` | a block of the allocated function |
| **returns** | whether it runs with the frame set up |

### target

```mach
pub fun target(w: *Wrap, b: Block) Block
```

the block a block with the frame set up goes to in place of `b`: its copy where it has one

| Parameter | |
| :--- | :--- |
| `w` | the wrap |
| `b` | a block of the allocated function |
| **returns** | the block to go to |

### place

```mach
pub fun place(a: *std.allocator.Allocator, f: *Function, p: *Plan, x: *mirl.machine.frame.code.Admitted, r: Request, most: u32) res[Wrap, std.allocator.Error]
```

choose where a frame is set up: at the nearest block that dominates every block needing the frame and runs at most
once, so a path that needs none leaves before the setup, or at the entry

| Parameter | |
| :--- | :--- |
| `a` | the allocator the wrap takes |
| `f` | the allocated function |
| `p` | the final layout and saves |
| `x` | the target's frame code |
| `r` | the convention and locations |
| `most` | the most instructions the blocks past the framed ones that a framed block goes to may hold, as they are copied to run with the frame set up |
| **returns** | the wrap, which `dnit` gives back, or the allocator's refusal |

### reached

```mach
pub fun reached(a: *std.allocator.Allocator, x: *Framed, out: *std.collections.vector.Vector[bool]) err[std.allocator.Error]
```

by block, whether it runs with the frame set up: every block reached from the start but the start, read before
layout drops the jumps to the blocks that follow

| Parameter | |
| :--- | :--- |
| `a` | the allocator the walk takes |
| `x` | the framed function |
| `out` | by block, whether it runs with the frame set up, filled where the frame is set up past the entry |
| **returns** | ok, or the allocator's refusal |

### bridge

```mach
pub fun bridge(a: *std.allocator.Allocator, x: *Framed, framed: Slice[bool], order: Slice[Block]) err[std.allocator.Error]
```

state the frame where laid out code passes between blocks that run with it set up and blocks that run without it,
so the unwind rules hold in any block order: the rules of `enter` ahead of a framed block that follows one without
the frame, those of `leave` ahead of one without it that follows a framed one. the entry is laid first and runs
without the frame, and the start opens without it and ends with it

| Parameter | |
| :--- | :--- |
| `a` | the allocator the facts take |
| `x` | the framed function, its blocks laid out |
| `framed` | by block, whether it runs with the frame set up, as `reached` read it |
| `order` | the blocks in the order they are emitted |
| **returns** | ok, or the allocator's refusal |

