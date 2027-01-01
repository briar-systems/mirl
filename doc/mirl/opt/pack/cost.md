[mirl](../../README.md) / [opt](../README.md) / [pack](README.md) / **cost**

# mirl.opt.pack.cost

whether the target computes a tree packed and its vector form pays

Source: [`src/opt/pack/cost.mach`](../../../../src/opt/pack/cost.mach)

Uses types from [`mirl.pass.refusal`](../../pass/refusal.md).

| Functions | |
| :--- | :--- |
| [`widest`](#widest) | the greatest power of two of lanes a run gives that the function's code holds in one piece |
| [`long`](#long) | whether an operation is a long one |
| [`saved`](#saved) | how many instructions less the vector form of a group takes than its lanes do alone, where the function's code computes every node of its tree packed and the tree is of the kind the visit seeks, computing some operation or a move of a run of loads |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `LONG` | `[2]Opcode` | `[2]Opcode{...}` | the operations a unit takes one after another, or nearly so, each holding it while it computes: an operation of floats that steps through its result's bits |
| `RELOAD` | `u64` | `2` | what a value out of the registers costs, in the instructions `saved` counts: a store of it and a load |

## Functions

### widest

```mach
pub fun widest(w: *Work, lane: Type, count: usize) res[usize, mirl.pass.refusal.Error]
```

the greatest power of two of lanes a run gives that the function's code holds in one piece

| Parameter | |
| :--- | :--- |
| `w` | the visit |
| `lane` | the lanes' type |
| `count` | the lanes of the run, at least one |
| **returns** | the power of two, one where no vector holds two, or why the target could not be read |

### long

```mach
pub fun long(code: Opcode) bool
```

whether an operation is a long one

### saved

```mach
pub fun saved(w: *Work, at: Block) res[u64, mirl.pass.refusal.Error]
```

how many instructions less the vector form of a group takes than its lanes do alone, where the function's code computes
every node of its tree packed and the tree is of the kind the visit seeks, computing some operation or a move of a run
of loads. an operation costs what its row states over the lanes and over one of them (`mirl.target.vector.Price`), a long one
`HELD` times that in a block that `turns`, a load and a splat one, and a gather one per lane.
a root that stores costs the same, and one whose lanes are read costs the taking out of each lane

| Parameter | |
| :--- | :--- |
| `w` | the visit, holding the tree |
| `at` | the group's block |
| **returns** | how many, none where the group does not pay, or why the target could not be read |

