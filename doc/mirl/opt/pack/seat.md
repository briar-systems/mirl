[mirl](../../README.md) / [opt](../README.md) / [pack](README.md) / **seat**

# mirl.opt.pack.seat

the roots a group of a block may have: its stores and the runs they form, and its long operations

Source: [`src/opt/pack/seat.mach`](../../../../src/opt/pack/seat.mach)

Uses types from [`mirl.pass.refusal`](../../pass/refusal.md).

| Functions | |
| :--- | :--- |
| [`seats_of`](#seats_of) | the stores of a block a group may take: plain stores of a scalar integer or float of its whole bytes at one place |
| [`beside`](#beside) | the candidate store within `WINDOW` of another that writes a number of its elements past it |
| [`longs_of`](#longs_of) | the long operations of a block, each of one value |
| [`alike`](#alike) | the greatest power of two of long operations, the one at `end` and those ahead of it by a fixed number each, that are one operation of one type and stand in their block still |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `APART` | `usize` | `8` | the most long operations of a block two neighbouring roots of one group stand apart |

## Functions

### seats_of

```mach
pub fun seats_of(w: *Work, k: Block, into: *std.collections.vector.Vector[Seat]) err[mirl.pass.refusal.Error]
```

the stores of a block a group may take: plain stores of a scalar integer or float of its whole bytes at one place

| Parameter | |
| :--- | :--- |
| `w` | the visit |
| `k` | the block |
| `into` | the list they are added to, in the block's order |
| **returns** | ok, or why the memory analysis refused |

### beside

```mach
pub fun beside(seats: *std.collections.vector.Vector[Seat], s: usize, lane: i64) opt[usize]
```

the candidate store within `WINDOW` of another that writes a number of its elements past it

| Parameter | |
| :--- | :--- |
| `seats` | the block's candidate stores |
| `s` | the one the run starts at |
| `lane` | how many elements past it, below it where negative |
| **returns** | the candidate's position, none where there is none |

### longs_of

```mach
pub fun longs_of(w: *Work, k: Block, into: *std.collections.vector.Vector[Instruction]) err[mirl.pass.refusal.Error]
```

the long operations of a block, each of one value

| Parameter | |
| :--- | :--- |
| `w` | the visit |
| `k` | the block |
| `into` | the list they are added to, in the block's order |
| **returns** | ok, or the allocator's refusal |

### alike

```mach
pub fun alike(w: *Work, found: *std.collections.vector.Vector[Instruction], end: usize, apart: usize) usize
```

the greatest power of two of long operations, the one at `end` and those ahead of it by a fixed number each, that are
one operation of one type and stand in their block still

| Parameter | |
| :--- | :--- |
| `w` | the visit |
| `found` | the block's long operations |
| `end` | the last one |
| `apart` | how many lie from one to the next |
| **returns** | the power of two, at least one where the last still stands and zero where a group took it |

