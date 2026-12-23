[mirl](../../README.md) / [ir](../README.md) / [cfg](README.md) / **edge**

# mirl.ir.cfg.edge

edges: giving an edge a block of its own, and a set of edges one block to enter through

a branch passes one argument per parameter of its target, and both edits keep
them in step: a split edge's block takes the arguments the edge carried as
its parameters, each as secret as the value it receives, and forwards them.

Source: [`src/ir/cfg/edge.mach`](../../../../src/ir/cfg/edge.mach)

Uses types from [`mirl.ir.body`](../body.md).

| Functions | |
| :--- | :--- |
| [`split`](#split) | give an edge a block of its own, which takes the arguments the edge carried and forwards them to the edge's old target |
| [`gather`](#gather) | give a set of edges into one block a block of their own to enter through, which takes the arguments the edges carry as its parameters, declared as the target's are, and forwards them to the target |

---

## Functions

### split

```mach
pub fun split(m: *Module, f: Function, i: Instruction, edge: u32) res[Block, Error]
```

give an edge a block of its own, which takes the arguments the edge carried
and forwards them to the edge's old target

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `f` | the function |
| `i` | the instruction holding the edge |
| `edge` | the edge's position among its edges |
| **returns** | the new block, or why it was refused, the body left as it was |

### gather

```mach
pub fun gather(m: *Module, f: Function, target: Block, sources: Slice[mirl.ir.body.Source]) res[Block, Error]
```

give a set of edges into one block a block of their own to enter through,
which takes the arguments the edges carry as its parameters, declared as the
target's are, and forwards them to the target

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `f` | the function |
| `target` | the block every edge enters |
| `sources` | the edges, at least one, each into the target |
| **returns** | the new block, or why it was refused, the body left as it was |

