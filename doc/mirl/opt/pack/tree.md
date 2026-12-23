[mirl](../../README.md) / [opt](../README.md) / [pack](README.md) / **tree**

# mirl.opt.pack.tree

the tree of nodes read down from a group's stores

Source: [`src/opt/pack/tree.mach`](../../../../src/opt/pack/tree.mach)

Uses types from [`mirl.pass.refusal`](../../pass/refusal.md).

| Functions | |
| :--- | :--- |
| [`took`](#took) | note an instruction the group stands for |
| [`node`](#node) | read the node of a run of lanes down into the tree: a splat of one value, a load run, an operation over nodes below it, or else a gather |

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

### node

```mach
pub fun node(w: *Work, at: Block, lanes: *Value, readers: *Instruction) res[opt[usize], mirl.pass.refusal.Error]
```

read the node of a run of lanes down into the tree: a splat of one value, a load run, an operation over nodes
below it, or else a gather

| Parameter | |
| :--- | :--- |
| `w` | the visit |
| `at` | the group's block |
| `lanes` | the value of each lane, the group's count of them |
| `readers` | the instruction that reads each lane, which alone may read a value the tree takes |
| **returns** | the node's position, none where the tree grows past `NODES`, or why a query was refused |

