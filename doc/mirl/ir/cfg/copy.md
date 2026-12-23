[mirl](../../README.md) / [ir](../README.md) / [cfg](README.md) / **copy**

# mirl.ir.cfg.copy

copies of blocks: a region of a function's blocks, or its whole body, made in
the same function or another through the builder

each copied block takes its source's parameters, and each copied instruction
its source's whole metadata record, with every value and block of the region
read through the map. a value from outside the region stands for itself in
the same function, and must be bound in the map in another, except a
constant, whose value in the copy's function stands for it. the copies keep
the source's debug scope and variables, and an inliner gives them scopes and
variables of their own (`mirl.opt.scopes`). each copied block takes its
source's value binding records at the same positions among its instructions,
each reading through the map as an operand does.

Source: [`src/ir/cfg/copy.mach`](../../../../src/ir/cfg/copy.mach)

| Functions | |
| :--- | :--- |
| [`region`](#region) | copy a region of a function's blocks into a function, the same one or another |

---

## Functions

### region

```mach
pub fun region(m: *Module, from: Function, to: Function, blocks: Slice[Block], r: *Remap) err[Error]
```

copy a region of a function's blocks into a function, the same one or another

a refusal leaves the body of to exactly as it was, and r with bindings to
copies that no longer exist.

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `from` | the function the region is in |
| `to` | the function the copies are made in |
| `blocks` | the region, each block once |
| `r` | the map, read for values from outside the region and given every source block, parameter and result of the region bound to its copy |
| **returns** | ok, or why it was refused |

