[mirl](../../README.md) / [opt](../README.md) / [pack](README.md) / **seat**

# mirl.opt.pack.seat

the stores of a block a group may take and the runs they form

Source: [`src/opt/pack/seat.mach`](../../../../src/opt/pack/seat.mach)

Uses types from [`mirl.pass.refusal`](../../pass/refusal.md).

| Functions | |
| :--- | :--- |
| [`seats_of`](#seats_of) | the stores of a block a group may take: plain stores of a scalar integer or float of its whole bytes at one place |
| [`beside`](#beside) | the candidate store within `WINDOW` of another that writes a number of its elements past it |

---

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

