[mirl](../../../README.md) / [opt](../../README.md) / [vectorise](../README.md) / [nest](README.md) / **emit**

# mirl.opt.vectorise.nest.emit

the vector form of a nest, one level at a time

a level's block takes the outer parameters at the first lane's trip and runs the prefix, the inner loop and the suffix
for all its lanes. a value that is one on every trip or a step further on each stays a scalar, the first lane's, and
its vector is made of it only where a step reads one. each part reads what the parts before it left (`Lanes`), so the
inner loop is emitted by a function of its own (`inner`) that gives the suffix the inner parameters and nothing else.
lanes that take turns at what runs after the inner loop do so in a loop of their own (`mirl.opt.vectorise.nest.turn`).
lanes that part go round for as long as two are in, with the mask of those and what the others left with beside the
loop's own parameters (`mirl.opt.vectorise.nest.mask`).

Source: [`src/opt/vectorise/nest/emit.mach`](../../../../../src/opt/vectorise/nest/emit.mach)

Uses types from [`mirl.pass.refusal`](../../../pass/refusal.md).

| Functions | |
| :--- | :--- |
| [`level`](#level) | run level `lv` from the outer parameters `at` up to `end`, the value of the outer counter it stops at, which the trips left reach by a whole number of its lanes, or past it where it is there already |

---

## Functions

### level

```mach
pub fun level(x: *Run, nest: *Nest, st: *Site, lv: *Level, kept: *std.collections.vector.Vector[opt[Slot]], end: Value, at: Slice[Value], twins: *std.collections.vector.Vector[Twin], heads: *std.collections.map.Map[Block, bool]) err[mirl.pass.refusal.Error]
```

run level `lv` from the outer parameters `at` up to `end`, the value of the outer counter it stops at, which the trips
left reach by a whole number of its lanes, or past it where it is there already. `at` is given the parameters past it.
the builder is at the block the level is entered from and is left at the block after it

| Parameter | |
| :--- | :--- |
| `x` | the run |
| `nest` | the nest |
| `st` | the site |
| `lv` | the level |
| `kept` | the slots of what the lanes' turns read, where they take turns (`mirl.opt.vectorise.nest.turn.kept`) |
| `end` | the counter's value after its last trip |
| `at` | the outer parameters |
| `twins` | given each access of the nest with its copies in the level |
| `heads` | given the header of the level's inner loop |
| **returns** | ok, or why the level could not be made |

