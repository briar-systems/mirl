[mirl](../../../README.md) / [machine](../../README.md) / [select](../README.md) / [engine](README.md) / **edges**

# mirl.machine.select.engine.edges

making the edges that leave a block: the parallel copies of their arguments, the blocks those need, and the landings
an indirect jump arrives at

Source: [`src/machine/select/engine/edges.mach`](../../../../../src/machine/select/engine/edges.mach)

| Functions | |
| :--- | :--- |
| [`edges`](#edges) | resolve the root's edges to machine blocks, emitting each edge's parallel copy before the root when it has one edge whose target it does not read, and in a block of its own ended by the table's jump otherwise |
| [`land`](#land) | the jump landing at the head of every block a jump table names, once each, where the function's context admits it, so an indirect jump through a table lands where branch target identification lets it |

---

## Functions

### edges

```mach
pub fun edges(st: *State, b: u32, c: *Choice, md: Metadata) err[*Error]
```

resolve the root's edges to machine blocks, emitting each edge's parallel
copy before the root when it has one edge whose target it does not read,
and in a block of its own ended by the table's jump otherwise

### land

```mach
pub fun land(st: *State) err[*Error]
```

the jump landing at the head of every block a jump table names, once each,
where the function's context admits it, so an indirect jump through a table
lands where branch target identification lets it

