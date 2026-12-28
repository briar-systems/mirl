[mirl](../../README.md) / [opt](../README.md) / [pack](README.md) / **tree**

# mirl.opt.pack.tree

the tree of nodes read down from a group's stores

Source: [`src/opt/pack/tree.mach`](../../../../src/opt/pack/tree.mach)

Uses types from [`mirl.pass.refusal`](../../pass/refusal.md).

| Functions | |
| :--- | :--- |
| [`took`](#took) | note an instruction the group stands for |
| [`grow`](#grow) | read the tree of a group down from the lanes of its root: a node is opened into a load run or an operation over nodes of its own once every read of its lanes is through it, so one that two nodes read waits for both, and one that never is stays a gather |

---

## Functions

### took

```mach
pub fun took(w: *Work, i: Instruction) err[mirl.pass.refusal.Error]
```

note an instruction the group stands for

| Parameter | |
| :--- | :--- |
| `w` | the visit |
| `i` | the instruction |
| **returns** | ok, or the allocator's refusal |

### grow

```mach
pub fun grow(w: *Work, at: Block, lanes: *Value) res[bool, mirl.pass.refusal.Error]
```

read the tree of a group down from the lanes of its root: a node is opened into a load run or an operation over nodes
of its own once every read of its lanes is through it, so one that two nodes read waits for both, and one that never
is stays a gather

| Parameter | |
| :--- | :--- |
| `w` | the visit, holding the group's roots |
| `at` | the group's block |
| `lanes` | the value of each lane, the group's count of them |
| **returns** | whether the tree is whole, false where it grows past `NODES`, or why a query was refused |

