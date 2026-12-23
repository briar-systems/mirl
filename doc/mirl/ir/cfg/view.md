[mirl](../../README.md) / [ir](../README.md) / [cfg](README.md) / **view**

# mirl.ir.cfg.view

the graph view of a function body

a node per block, numbered as the blocks are, the entry block the entry
node, and an edge for every edge of every instruction placed in a block. an
erased block is a node with no edges.

Source: [`src/ir/cfg/view.mach`](../../../../src/ir/cfg/view.mach)

| Functions | |
| :--- | :--- |
| [`of`](#of) | the graph of a function's blocks, valid until the body next changes |

---

## Functions

### of

```mach
pub fun of(m: *Module, f: Function) res[Graph, Error]
```

the graph of a function's blocks, valid until the body next changes

| Parameter | |
| :--- | :--- |
| `m` | the module, whose allocator the graph takes |
| `f` | the function |
| **returns** | its graph, or why it was refused |

