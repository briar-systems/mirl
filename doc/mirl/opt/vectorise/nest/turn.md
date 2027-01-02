[mirl](../../../README.md) / [opt](../../README.md) / [vectorise](../README.md) / [nest](README.md) / **turn**

# mirl.opt.vectorise.nest.turn

the lanes of a nest taking turns, one level at a time (`mirl.opt.vectorise.nest.ahead`)

a level whose lanes take turns runs what its inner loop needs ahead of it, as vectors or a scalar for each lane
(`apiece`), then the inner loop, and then a loop over the lanes whose trip is the source's own outer trip, with the
values the inner loop left in that loop's place (`taken`). those of one value for each lane go through a slot of the
frame, which the vector is stored to and each lane loads its own of.

where the lanes part the inner loop stands in that trip too. a lane still in it goes round the rest of its trips there,
and one that left enters what runs after it where it left to (`resumed`). what of the trip's start that loop alone reads
is made only for a lane still in it (`lowered`).

Source: [`src/opt/vectorise/nest/turn.mach`](../../../../../src/opt/vectorise/nest/turn.mach)

Uses types from [`mirl.pass.refusal`](../../../pass/refusal.md).

| Functions | |
| :--- | :--- |
| [`kept`](#kept) | make a slot of the frame for each value a turn reads that each lane has one of, with room for `count` of it, in the order of `Turn.given`, and past those of `mask.extras` where the lanes part, with none for the rest |
| [`apiece`](#apiece) | make what the inner loop needs of the prefix where the builder is, a scalar of each lane's own and a vector of those the loop reads as one (`Nest.lent`): what is one value or a step further on each lane is the first lane's scalar, and each lane makes the rest of its own |
| [`taken`](#taken) | run the turns of a level's lanes, one after the other, from the block the builder is at, past the inner loop, to a block after them, where it leaves the builder |

---

## Functions

### kept

```mach
pub fun kept(x: *Run, st: *Site, nest: *Nest, turn: *Turn, count: u32) res[std.collections.vector.Vector[opt[Slot]], mirl.pass.refusal.Error]
```

make a slot of the frame for each value a turn reads that each lane has one of, with room for `count` of it, in the
order of `Turn.given`, and past those of `mask.extras` where the lanes part, with none for the rest. they are made at the
function's start and the builder is left there

| Parameter | |
| :--- | :--- |
| `x` | the run |
| `st` | the site |
| `nest` | the nest |
| `turn` | what each lane runs in its turn |
| `count` | the lanes of the widest level |
| **returns** | the slots, or why one could not be made |

### apiece

```mach
pub fun apiece(x: *Run, nest: *Nest, st: *Site, e: *Lanes) err[mirl.pass.refusal.Error]
```

make what the inner loop needs of the prefix where the builder is, a scalar of each lane's own and a vector of those the
loop reads as one (`Nest.lent`): what is one value or a step further on each lane is the first lane's scalar, and each
lane makes the rest of its own

### taken

```mach
pub fun taken(x: *Run, nest: *Nest, st: *Site, e: *Lanes, turn: *Turn, kept: *std.collections.vector.Vector[opt[Slot]], next: Slice[Value]) err[mirl.pass.refusal.Error]
```

run the turns of a level's lanes, one after the other, from the block the builder is at, past the inner loop, to a block
after them, where it leaves the builder

the loop over the lanes takes the outer parameters as its lane's trip has them, then what each value the turn reads that
steps by lane is for it, and its number. its trip is the prefix, and then the blocks after the inner loop entered with
what that loop left the lane, and where they go back to the outer header it goes on to the next lane

| Parameter | |
| :--- | :--- |
| `x` | the run |
| `nest` | the nest |
| `st` | the site |
| `e` | the level's values, past the inner loop |
| `turn` | what each lane runs in its turn |
| `kept` | the slots of the values it reads (`kept`) |
| `next` | given the outer parameters past the last lane |
| **returns** | ok, or why the turns could not be made |

