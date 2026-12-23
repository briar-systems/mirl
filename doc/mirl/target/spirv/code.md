[mirl](../../README.md) / [target](../README.md) / [spirv](README.md) / **code**

# mirl.target.spirv.code

the code of one function: its structured control from the region tree,
and the selection of each instruction. a target op is lowered by
`intrinsic`

the regions are laid out in their tree's order, which is an order of
dominance, every block after the blocks that dominate it and every merge
after its construct. a block parameter is an OpPhi with one entry per
predecessor the tree reaches, from the label its edge leaves. a selection
declares its merge, or a block of its own that is never reached where
control never meets again, unless every edge out of its header breaks out
of the innermost loop or continues it. a loop header's phis and its loop
merge stand in a block of their own that branches to the header's code, so
a header that also selects declares its selection's merge in the block
after, and a header that is its own latch continues at a block of its own
that branches back. a branch with one target that the tree makes a
selection is a switch on a constant with its one target the default, so a
break out of it is a branch to its merge.

Source: [`src/target/spirv/code.mach`](../../../../src/target/spirv/code.mach)

| Functions | |
| :--- | :--- |
| [`function`](#function) | the code of one function: its OpFunction, its parameters and, for one it defines, its blocks |

---

## Functions

### function

```mach
pub fun function(u: *Unit, f: Function, varying: *Uniform)
```

the code of one function: its OpFunction, its parameters and, for one it
defines, its blocks

| Parameter | |
| :--- | :--- |
| `u` | the module's unit |
| `f` | the function |
| `varying` | which values of each function may differ between invocations |

