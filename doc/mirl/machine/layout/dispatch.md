[mirl](../../README.md) / [machine](../README.md) / [layout](README.md) / **dispatch**

# mirl.machine.layout.dispatch

dispatch duplication: the dispatch at the head of a loop is copied into each block that returns to it

a loop whose header ends in an indirect jump through a jump table, as an interpreter's does, has every arm jump back
to that one jump, which a processor predicts by its address, so what follows each arm is lost in what follows every
arm. the run from the header to the jump is copied in place of the unconditional jump of each block that returns to
it, so each arm ends in an indirect jump of its own. the table stays where it is and every copy reads it: a copy ends
in the pseudo `targets`, which names the blocks the jump goes to and lays out no table.

a copy leaves the loop entered at every arm, with no block that dominates it, so the step runs once the blocks are
threaded and ordered (`mirl.machine.layout.lay.settle`), the last step to read the loops. it adds no block and leaves
every block reached, as the header is still entered from outside, so the order stands.

a loop is left alone when fewer than two blocks return to it by an unconditional jump, when the run holds more
instructions than the target's `Isa.fan`, the jumps between its blocks aside, when one of them has a call frame rule
stated at it, or when its copies would name more than `MOST_TARGETS` blocks together. a jump of a conditional branch
keeps the header's own dispatch. the caller leaves a function that requires constant time alone, and runs no copy in
a compilation that does not optimise.

Source: [`src/machine/layout/dispatch.mach`](../../../../src/machine/layout/dispatch.mach)

| Functions | |
| :--- | :--- |
| [`duplicate`](#duplicate) | copy the dispatch at the head of each loop into the blocks that return to it, as the header states |

---

## Functions

### duplicate

```mach
pub fun duplicate(a: *std.allocator.Allocator, x: *Framed, t: *Threads, limit: u32) err[Error]
```

copy the dispatch at the head of each loop into the blocks that return to it, as the header states

| Parameter | |
| :--- | :--- |
| `a` | the allocator the step's own storage takes |
| `x` | the framed function, its blocks ordered, changed in place |
| `t` | where its bypassed blocks land |
| `limit` | the most instructions a dispatch copied holds, the target's |
| **returns** | ok, or why it was refused |

