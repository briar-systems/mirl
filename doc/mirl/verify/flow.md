[mirl](../README.md) / [verify](README.md) / **flow**

# mirl.verify.flow

the ssa rule: every use is dominated by its definition, and the binding
rule: every value binding record stands at a point of its block and reads a
value that dominates that point

dominance is mirl.ir.cfg's over the body's graph. a block parameter is
defined at its block's entry, a result just after its instruction, and a
constant everywhere. an edge argument is used at the instruction that holds
the edge. a block the entry does not reach is dominated by every block, so
each use in it holds vacuously, while a definition in it dominates no use in
a reached block. a record is a point just before the instruction it names,
so it reads a value as an operand of that instruction would.

Source: [`src/verify/flow.mach`](../../../src/verify/flow.mach)

| Functions | |
| :--- | :--- |
| [`shape`](#shape) | the graph of a function's body and its dominance, both the caller's to give back once this is ok |
| [`ssa`](#ssa) | every use in a block the entry reaches is dominated by its definition |
| [`bindings`](#bindings) | every value binding record stands before an instruction of its block, in the order of their points, names a variable of the debug table, and reads a defined value through an expression that applies to it, a value that dominates its point when the entry reaches its block |

---

## Functions

### shape

```mach
pub fun shape(m: *Module, f: Function, g: *Graph, d: *Dominance) err[Error]
```

the graph of a function's body and its dominance, both the caller's to give
back once this is ok

### ssa

```mach
pub fun ssa(run: *Run) err[Error]
```

every use in a block the entry reaches is dominated by its definition

### bindings

```mach
pub fun bindings(run: *Run) err[Error]
```

every value binding record stands before an instruction of its block, in
the order of their points, names a variable of the debug table, and reads a
defined value through an expression that applies to it, a value that
dominates its point when the entry reaches its block

