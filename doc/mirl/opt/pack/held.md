[mirl](../../README.md) / [opt](../README.md) / [pack](README.md) / **held**

# mirl.opt.pack.held

the registers a group holds (doc/analysis/pack.md): its vector form is made at the last root, so what the first lanes
read stays alive down to there and what their results go to waits past it, and each value more than the registers hold
is stored and loaded again. the count of those live past each instruction of the block is made once (`count`), and a
group is then weighed by a walk over the instructions it changes the order of alone (`spilled`)

Source: [`src/opt/pack/held.mach`](../../../../src/opt/pack/held.mach)

Uses types from [`mirl.pass.refusal`](../../pass/refusal.md).

| Functions | |
| :--- | :--- |
| [`spilled`](#spilled) | the floats and vectors a group puts out of the registers: how many more than the registers hold are live at once once it is made, over the instructions it changes the order of, less how many more are as the block stands |

---

## Functions

### spilled

```mach
pub fun spilled(w: *Work, at: Block, first: Instruction, last: Instruction, late: *std.collections.vector.Vector[Instruction]) res[u64, mirl.pass.refusal.Error]
```

the floats and vectors a group puts out of the registers: how many more than the registers hold are live at once once it
is made, over the instructions it changes the order of, less how many more are as the block stands

| Parameter | |
| :--- | :--- |
| `w` | the visit, holding the tree, the block numbered |
| `at` | the group's block |
| `first` | the root that stands first |
| `last` | the root that stands last |
| `late` | what goes past it (`mirl.opt.pack.late.mark`) |
| **returns** | how many, none where the build states no registers, or why a query was refused |

