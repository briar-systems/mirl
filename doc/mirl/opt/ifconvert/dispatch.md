[mirl](../../README.md) / [opt](../README.md) / [ifconvert](README.md) / **dispatch**

# mirl.opt.ifconvert.dispatch

the addresses a dispatch loads what it branches on from, which if-conversion leaves to a branch

a dispatch is a multi-way branch, or the chain of tests one is made from, that the target takes through a table: its
jump goes where a loaded value sends it, and a processor guesses where from the branches taken before. an address
chosen by a `select` keeps the choice out of what the guess reads, so a jump that would go one way after each side
goes two ways after both, and the load waits for the condition as well. a branch is guessed by itself, and each side
then reaches the jump with its own past. so the choice of where an interpreter reads its next instruction stays a
branch, whatever its data, where any other choice of values is a select.

the addresses are found from the dispatch back: the value it branches on, through the movable instructions that make
it and the block parameters that carry it, to the loads it comes from, and from their addresses through the same.
a load ends the second walk, since where the address was itself loaded from is no choice between two addresses. each
value is entered once a walk, so the walks cost the body once.

Source: [`src/opt/ifconvert/dispatch.mach`](../../../../src/opt/ifconvert/dispatch.mach)

Uses types from [`mirl.pass.refusal`](../../pass/refusal.md).

| Functions | |
| :--- | :--- |
| [`find`](#find) | the walks a body's dispatches ask for |
| [`addresses`](#addresses) | whether a dispatch loads what it branches on from value `v` |

---

## Functions

### find

```mach
pub fun find(s: *Site, a: *std.allocator.Allocator, tables: Tables) res[Slice[u8], mirl.pass.refusal.Error]
```

the walks a body's dispatches ask for

| Parameter | |
| :--- | :--- |
| `s` | the site |
| `a` | where the answer is made |
| `tables` | when the target branches through a table |
| **returns** | the walks that entered each value, empty where the body holds no dispatch |

### addresses

```mach
pub fun addresses(marks: Slice[u8], v: Value) bool
```

whether a dispatch loads what it branches on from value `v`

| Parameter | |
| :--- | :--- |
| `marks` | what `find` answered of the body |
| `v` | the value, one made since then being none |
| **returns** | whether it is such an address |

