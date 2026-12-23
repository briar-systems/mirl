[mirl](../README.md) / [structure](README.md) / **repair**

# mirl.structure.repair

threading values to the uses a rewrite of the graph left them not dominating

a rewrite that moves edges through a new block keeps where every path goes,
but a value may stop dominating a use it reached along every path before,
since the new block joins paths it was defined along with paths it was not.
an address step (`ptr.add`, `ptr.member`, `ptr.index`) reads no memory and
cannot trap, so where its base still dominates such a use, or is such a step
itself, it is made again just ahead of the use from the same operands, which
gives the value it had along every path it reached the use by: its base made
again the same way, and an offset or index that no longer dominates the use
left for the next round to thread, as any other value. every def of that
operand dominates the step's, so the def that reaches the use is the one the
step read. an address then stays formed from its slot's alloca through those
steps, which the frame statements of the accesses through it, the slot
markers and the stale stack rule require (`mirl.pass.analysis.slots`), and
the structurizer adds or drops no frame access. any other such value is passed to each
of those uses through block parameters on the iterated dominance frontier of
its definition, as ssa construction places them, and a path it is not
defined along passes a zero, which no run carries to the use. a parameter
whose every argument is one value, or itself, is replaced by that value and
taken out.

Source: [`src/structure/repair.mach`](../../../src/structure/repair.mach)

Uses types from [`mirl.pass.refusal`](../pass/refusal.md).

| Functions | |
| :--- | :--- |
| [`remakeable`](#remakeable) | whether value `v` of body `b` can be made again in code placed under block `k`, read as `holds` reads it: it holds there, or it is an address step whose base can, its other operands made again where they can and left for the next round to thread where they cannot |
| [`remade`](#remade) | value `v`, which `remakeable` admits under block `k`, made again where the builder is from the operands that hold there, or are made again so, each step once, bound in `r` |
| [`drop_unused`](#drop_unused) | take out the address step that defines value `v` once a remake leaves it no use, and each step of its base it leaves with none in turn, each record reading one salvaged as a step over its base as dce salvages (`mirl.ir.body.salvage_bound`) |
| [`repair`](#repair) | thread every value of a function to the reached uses it does not dominate |

---

## Functions

### remakeable

```mach
pub fun remakeable(b: *Body, d: *Dominance, v: Value, k: u32, inside: bool) bool
```

whether value `v` of body `b` can be made again in code placed under block `k`, read as `holds` reads it: it holds
there, or it is an address step whose base can, its other operands made again where they can and left for the
next round to thread where they cannot

### remade

```mach
pub fun remade(m: *Module, f: Function, bld: *Builder, d: *Dominance, v: Value, k: u32, inside: bool, r: *Remap) res[Value, mirl.pass.refusal.Error]
```

value `v`, which `remakeable` admits under block `k`, made again where the builder is from the operands that hold
there, or are made again so, each step once, bound in `r`. an operand past the base that is neither stays as it
is, a use its def no longer dominates, which the next round threads

### drop_unused

```mach
pub fun drop_unused(m: *Module, f: Function, v: Value) err[mirl.pass.refusal.Error]
```

take out the address step that defines value `v` once a remake leaves it no use, and each step of its base it
leaves with none in turn, each record reading one salvaged as a step over its base as dce salvages
(`mirl.ir.body.salvage_bound`)

### repair

```mach
pub fun repair(m: *Module, f: Function, d: *Dominance) res[bool, mirl.pass.refusal.Error]
```

thread every value of a function to the reached uses it does not dominate

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `f` | the function |
| `d` | the dominance of its graph as it is, which parameters do not change |
| **returns** | whether a value was threaded, or why it was refused |

