[mirl](../README.md) / [transform](README.md) / **preheader**

# mirl.transform.preheader

collect incoming edges and form a single loop preheader

Source: [`src/transform/preheader.mach`](../../../src/transform/preheader.mach)

Uses types from [`mirl.pass.refusal`](../pass/refusal.md).

| Functions | |
| :--- | :--- |
| [`sources`](#sources) | the edges into a loop's header from outside the loop |
| [`make`](#make) | the preheader of a loop, made where it has none |

---

## Functions

### sources

```mach
pub fun sources(b: *Body, l: *Loops, lp: u32, header: Block, sources: *std.collections.vector.Vector[Source], outside: *std.collections.vector.Vector[Block]) err[mirl.pass.refusal.Error]
```

the edges into a loop's header from outside the loop

| Parameter | |
| :--- | :--- |
| `b` | the function's body |
| `l` | its loops |
| `lp` | the loop |
| `header` | the loop's header |
| `sources` | given the edges, cleared first |
| `outside` | given the block each edge leaves, cleared first |
| **returns** | ok, or why the edges could not be read |

### make

```mach
pub fun make(m: *Module, f: Function, b: *Body, header: Block, sources: Slice[Source], outside: Slice[Block]) res[Block, mirl.pass.refusal.Error]
```

the preheader of a loop, made where it has none

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `f` | the function |
| `b` | its body |
| `header` | the loop's header |
| `sources` | the edges into the header from outside the loop, at least one (`sources`) |
| `outside` | the block each of them leaves |
| **returns** | the preheader, or why it could not be made |

