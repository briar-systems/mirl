[mirl](../../README.md) / [opt](../README.md) / [vectorise](README.md) / **slide**

# mirl.opt.vectorise.slide

loads of one array a level's loop forms by sliding the vector of another stream of it it carries from trip to trip

streams of one base address, element type and stride one whose indices share their terms (`access.alike`) lie a constant
number of elements apart on every trip. where one lies `d` elements below the highest of them, `0 < d` and `d`
fewer than a level's count, its vector at a trip is lanes `count - d` onward of the highest one's vector at the trip
before joined with its vector at the trip, so the level's loop loads the highest one each trip, passes that vector
to the next trip, and forms the lower one by the target's slide (`mirl.ir.form`'s slide) in place of its load.
its first trip takes in place of the trip before's vector the lowest slid stream's vector at that trip moved up by
its distance, whose lanes past the distance are those the slides read, each an element some trip reads. a load
lying the same elements as the highest one takes its vector

the bytes a carried vector holds were read a trip earlier, so every stream of the group must lie apart from every one
the loop stores (`mirl.opt.vectorise.pairs.unstored`): a store a test only proves a vector's length away could still
write a byte the carried vector holds. a stream is slid only where the function's code computes the slide at the
level's count on one unit as one instruction or a pair (`packs.packed_any` with `direct`) and its own vector at the
level is not proven aligned to the vector's size (`generate.vector_align`): an aligned vector load splits no cache
line and costs a load where the slide costs a shuffle, while a misaligned one may cost two

Source: [`src/opt/vectorise/slide.mach`](../../../../src/opt/vectorise/slide.mach)

Uses types from [`mirl.pass.refusal`](../../pass/refusal.md).

| Functions | |
| :--- | :--- |
| [`carry`](#carry) | the streams level `lv`'s loop carries and the loads it slides from them, into its `carried` and `slid` |

---

## Functions

### carry

```mach
pub fun carry(x: *Run, s: *Shape, acc: *Accesses, list: *std.collections.vector.Vector[Pair], lv: *Level) err[mirl.pass.refusal.Error]
```

the streams level `lv`'s loop carries and the loads it slides from them, into its `carried` and `slid`

| Parameter | |
| :--- | :--- |
| `x` | the run |
| `s` | the loop's shape |
| `acc` | its accesses |
| `list` | the loop's pairs of accesses |
| `lv` | the level |

