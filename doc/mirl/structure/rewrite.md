[mirl](../README.md) / [structure](README.md) / **rewrite**

# mirl.structure.rewrite

the rewrites that mend each flaw of a graph's shape

a funnel moves a set of edges to one new block made through the builder,
with no location. when the edges enter one block it forwards them there, as
a synthetic merge, a loop's synthetic exit or its one latch. when they enter
several it is a dispatch: it takes an integer selector naming the target and
one parameter for each parameter of every target, and tests the selector
against each target in turn. every edge passes its target's case, its own
arguments in that target's place and zero in the others. the selector is
secret when a branch that chose among the edges branched on a secret. a value
a target's code uses that the new block leaves undominated is first made a
parameter of the target, except an address step of operands that stay
dominated, which is made again at the target's start instead, so an address
stays formed from its slot's alloca (`mirl.structure.repair`).

a tangle is mended by splitting the blocks reached from its later entries
before its first one, when they hold no more instructions than the dispatch
that would replace them, hold no cycle, none of their values is used outside
them and none holds an instruction the invocations run together
(`mirl.ir.together`), and by a dispatch over its entries otherwise. a
dispatch over k targets is k - 1 tests and k - 1 branches, so splitting never
grows code more than the dispatch it saves. a copied barrier would be waited
at apart by the invocations each entry brought.

Source: [`src/structure/rewrite.mach`](../../../src/structure/rewrite.mach)

Uses types from [`mirl.pass.refusal`](../pass/refusal.md).

| Functions | |
| :--- | :--- |
| [`mend`](#mend) | mend the flaws one search of a graph found |

---

## Functions

### mend

```mach
pub fun mend(m: *Module, f: Function, g: *Graph, d: *Dominance, apart: Slice[bool], flaws: *std.collections.vector.Vector[Mending]) err[mirl.pass.refusal.Error]
```

mend the flaws one search of a graph found

what each target takes from past the block that will enter it is made its
parameter for every flaw first, while the graph is the one the dominance
answers for, and the edges move after

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `f` | the function |
| `g` | its graph, which the flaw was found in |
| `d` | the graph's dominance |
| `apart` | per block, whether it holds an instruction the invocations run together, so is never copied, empty where none does |
| `flaws` | the flaws and the edges each is mended by (`shape.find`) |
| **returns** | ok, or why one cannot be mended |

