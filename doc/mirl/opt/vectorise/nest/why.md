[mirl](../../../README.md) / [opt](../../README.md) / [vectorise](../README.md) / [nest](README.md) / **why**

# mirl.opt.vectorise.nest.why

why the outer trips of a nest run in no lanes: the reasons the nest form gives a remark (`mirl.target.remark.Missed.nest`)

each follows "the nest stays scalar because", and says "the outer loop" and "the inner loop" of the two, as a remark of
the inner loop, which its own trips were refused for, stands beside it.

Source: [`src/opt/vectorise/nest/why.mach`](../../../../../src/opt/vectorise/nest/why.mach)

Uses types from [`mirl.target.remark`](../../../target/remark.md).

| Functions | |
| :--- | :--- |
| [`stopping`](#stopping) | why instruction `i` may stop the program or never come back, by what is unknown of it, none where it does neither (`mirl.opt.instance.may_stop`) |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `UNNESTED` | `str` | `"no form the vectoriser makes of a nest fits its loops"` | no form reads the two loops: the outer one holds more than one loop or one that holds another, or one of them is not counted as the form asks |
| `TIMED` | `str` | `"its function is constant time, and no nest of such a one is run in lanes"` | how long lanes run depends on the counts of all of them, and no nest is read for what that tells |
| `LEAVING` | `str` | `"a trip of the outer loop may leave that loop before its count is done, as by a break, a return or a path that ends the program"` | a turn may leave the outer loop, and the loop over the lanes has no way out but its end |
| `UNCOPIED` | `str` | `"what runs around the inner loop cannot be copied for each lane"` | the blocks hold what no copy of them may |
| `CYCLING` | `str` | `"what runs around the inner loop goes round a cycle of several entries, which may never end"` | the blocks around the inner loop hold a cycle no block of it dominates, which nothing says the end of |
| `UNKEPT` | `str` | `"what runs after the inner loop reads a value of it no lane can keep"` | a turn reads what no lane keeps for it |
| `WRITTEN` | `str` | `"what runs around the inner loop may write what a later trip of the outer loop loads"` | what a turn writes, or the suffix the lanes run together, may be what a lane loads ahead of it |
| `FAULTING` | `str` | `"a later trip of the outer loop may fault on a load before an earlier one is done with what is seen from outside"` | a lane's load may fault where the source stops, or is seen to do something, first |
| `CARRIED` | `str` | `"what runs up to the inner loop's end reads a value the trip of the outer loop before left"` | a value the prefix or the inner loop makes reads what an outer trip before it left |
| `EFFECT` | `str` | `"an operation in it does more than compute and load"` | a part does what no lane may do beside the trips before it |
| `HALTING` | `str` | `"an operation in it may stop the program where later trips of the outer loop have loaded already or its own has stored"` | a part may stop the program where the lanes have loaded or stored more than the trips up to it |
| `GATHERED` | `str` | `"an address in it steps by other than one element a trip of the outer loop"` | a load reads neither one address on every outer trip nor the next element on each, or a store writes no next element |
| `STEPPING` | `str` | `"a value that steps with the outer loop is stored or computed with, other than as an address"` | a part reads a value that steps by outer trip as a vector, which no count of lanes makes of it |
| `UNSCALAR` | `str` | `"what differs by trip of the outer loop reads a value that is neither an integer nor a float"` | a part computes a vector of a value no lane holds |
| `CROWDED` | `str` | `"more pairs of its accesses may overlap than are tested ahead of a loop"` | more pairs of accesses than the pass tests ahead of one loop |
| `STRAY` | `str` | `"a lane that has left the inner loop would go on with the others and load what its trip never does"` | a load a lane past its last trip would make, or one past a way out the trip may take |
| `DECIDED` | `str` | `"a secret decides when a lane leaves the inner loop, and what is read after it would be chosen by that secret"` | a lane that leaves by a secret is kept out of the vectors by a mask of it, and all that mask chooses is secret |
| `MASKED` | `str` | `"what a comparison gives is passed to the next trip of the inner loop or out of it, and lanes hold it as a mask alone"` | lanes hold what a comparison gives as its mask, which only what tests it on the same trip reads |
| `DIVIDING` | `str` | `"a lane that has left the inner loop would go on with the others and divide by what its trip never does"` | a division such a lane would make |
| `UNMASKED` | `str` | `"the target keeps no mask of the lanes still in the inner loop at the widths of what it computes and tests"` | the mask of the lanes still in is held in lanes as wide as what goes round the inner loop, and what a way out tests is brought to that width, neither of which every target computes |
| `UNCOUNTED` | `str` | `"the target has neither a sum of a vector's lanes nor their bits in a scalar, which tell how many are still in the inner loop"` | each trip of the inner loop asks whether two lanes are still in, by the sum of their mask or by its bits |
| `UNPAID` | `str` | `"the target's vectors hold no count of its outer trips that can be made and pays"` | no count of lanes of the nest can be made, or none costs less than the nest as it is, or the loop is too short for one |

## Functions

### stopping

```mach
pub fun stopping(x: *Run, i: Instruction) opt[mirl.target.remark.Cause]
```

why instruction `i` may stop the program or never come back, by what is unknown of it, none where it does neither
(`mirl.opt.instance.may_stop`)

