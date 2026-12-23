[mirl](../README.md) / [machine](README.md) / **frame**

# mirl.machine.frame

the stack frame of a register machine function, see doc/machine/frame.md

the frame reads every fact from the target's convention row, its stack
alignment at a call, red zone, shadow space, return address, frame pointer
and record, its preserved and reserved registers, and from masc's rows, the
stack pointer, each register's storage and each instruction's transfer and
writes. it lays out the slots, saves the preserved registers the function
writes, writes the prologue and epilogues through the target's frame code
in the shape the convention row's prologue states, and states the call
frame rules as mink's frame records, which masc's cfi calls take.

Source: [`src/machine/frame.mach`](../../../src/machine/frame.mach)

Uses types from [`mirl.machine.frame.finish`](frame/finish.md), [`mirl.machine.frame.scavenge`](frame/scavenge.md).

| Functions | |
| :--- | :--- |
| [`frame`](#frame) | frame an allocated function, laid out again with the emergency slots its moves could need, of each kind, until it holds as many as it needs |

---

## Functions

### frame

```mach
pub fun frame(a: *std.allocator.Allocator, x: *Allocation, from: *Facts, r: Request, code: *Admitted, n: mirl.machine.frame.scavenge.Need, most: opt[u32]) res[Framed, mirl.machine.frame.finish.Error]
```

frame an allocated function, laid out again with the emergency slots its
moves could need, of each kind, until it holds as many as it needs

| Parameter | |
| :--- | :--- |
| `a` | the allocator the framed function takes |
| `x` | the allocation, its function unchanged on a refusal, and left no operand storage once framed |
| `from` | the facts of the function it was allocated from, as lay.facts reads them |
| `r` | the convention and locations |
| `code` | the target's frame code bound to the build's selection |
| `n` | what counting the emergency slots reads beside the frame |
| `most` | where the frame's setup may move past the entry, the most instructions the blocks it copies to run with the frame set up may hold, none where it stays at the entry |
| **returns** | the framed function, or why it was refused |

