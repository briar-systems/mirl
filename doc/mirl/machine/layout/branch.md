[mirl](../../README.md) / [machine](../README.md) / [layout](README.md) / **branch**

# mirl.machine.layout.branch

the branches of a laid out function

before layout every successor of a block is a block operand of one of its
instructions, so a conditional branch is followed by a jump. a jump to the
block that follows is dropped, and a conditional branch whose taken arm is
the block that follows is inverted, so it jumps to the other arm and falls
through to the one that follows, and the jump after it is dropped.

the inverse of a conditional branch is the row masc's inverse table states
for its row, with each operand taken from the branch's: the same operand,
its condition flipped or its immediate shifted, and its target the block
the branch did not take. a branch whose row has no inverse, whose inverse
has another operand count, or whose condition or immediate has none, as
aarch64's al or cbgt's #63, stays as it is.

a plan is made without changing the function and applied without failing.

Source: [`src/machine/layout/branch.mach`](../../../../src/machine/layout/branch.mach)

Uses types from [`mirl.machine.instruction`](../instruction.md).

| Type | | |
| :--- | :--- | :--- |
| [`Plan`](#plan) | `rec` | what layout changes beyond the order |
| [`Error`](#error) | `tag` | why a plan was not made |
| [`Invalid`](#invalid) | `rec` | a branch whose inverse is refused |

| Functions | |
| :--- | :--- |
| [`dnit`](#dnit) | give back a plan's storage |
| [`alternate`](#alternate) | the arm opposite `to` if placing that opposite arm next drops the jump |
| [`plan`](#plan-1) | plan the branches of a function laid out in an order |
| [`apply`](#apply) | apply a plan: every operand naming a bypassed block names the block it lands at, the planned branches are inverted and the jumps that fall through go |

---

## Types

### Plan

```mach
pub rec Plan {
    inversions: std.collections.vector.Vector[Inversion];
    drops:      std.collections.vector.Vector[u32];
    store:      std.collections.vector.Vector[Operand];
}
```

what layout changes beyond the order

| Field | Type | |
| :--- | :--- | :--- |
| `inversions` | `std.collections.vector.Vector[Inversion]` | the branches to invert |
| `drops` | `std.collections.vector.Vector[u32]` | the blocks whose last instruction, a jump to the block that follows, goes |
| `store` | `std.collections.vector.Vector[Operand]` | the operands of the inverted branches |

### Error

```mach
pub tag Error: u8 {
    alloc:     std.allocator.Error;
    inverse:   Invalid;
    undecided: Undecided;
}
```

why a plan was not made

| Case | Payload | |
| :--- | :--- | :--- |
| `alloc` | `std.allocator.Error` | the allocator refused storage |
| `inverse` | `Invalid` | the inverse of a branch masc states does not stand against its row |
| `undecided` | `Undecided` | an instruction whose control turns on an operand that names no register |

### Invalid

```mach
pub rec Invalid {
    at:  Instruction;
    why: mirl.machine.instruction.Error;
}
```

a branch whose inverse is refused

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `Instruction` | the branch |
| `why` | `mirl.machine.instruction.Error` | the refusal |

## Functions

### dnit

```mach
pub fun dnit(p: *Plan)
```

give back a plan's storage

### alternate

```mach
pub fun alternate(f: *Function, t: *Threads, b: u32, to: u32) res[u32, std.allocator.Error]
```

the arm opposite `to` if placing that opposite arm next drops the jump. try any inversion with the very
operands and checks planning uses. an unavailable inverse rules out that order, not the function

| Parameter | |
| :--- | :--- |
| `f` | the function, unchanged |
| `t` | where its bypassed blocks land |
| `b` | the block ending in a conditional branch and a jump |
| `to` | the arm to branch to |
| **returns** | the arm to fall through to, NONE if not possible, or the allocator's refusal |

### plan

```mach
pub fun plan(a: *std.allocator.Allocator, f: *Function, t: *Threads, order: Slice[u32]) res[Plan, Error]
```

plan the branches of a function laid out in an order

| Parameter | |
| :--- | :--- |
| `a` | the allocator the plan takes |
| `f` | the function, unchanged |
| `t` | where its bypassed blocks land |
| `order` | the blocks that stay, in the order they are laid out |
| **returns** | what to change, or why it could not be planned |

### apply

```mach
pub fun apply(f: *Function, t: *Threads, p: *Plan)
```

apply a plan: every operand naming a bypassed block names the block it lands at, the planned branches are
inverted and the jumps that fall through go. nothing here fails, the plan having been checked

