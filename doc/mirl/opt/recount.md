[mirl](../README.md) / [opt](README.md) / **recount**

# mirl.opt.recount

loop recounting: a counted loop whose header compares a sum of its index with a bound compares the index itself

a loop over a stencil or a window stops short of its bound, as `for (i + 1 < n)` does, and one over a closed range
reads `for (i <= 1023)`. what counts trips (`mirl.opt.vectorise`, `mirl.opt.unroll`) reads a strict test of the
stepping parameter against a value the loop does not define, so the header's `i + c < n` becomes `i < n - c`, and
`i + c <= n` becomes `i < n - c + 1`, the bound made once ahead of the loop. the sum, where the trip reads it too,
moves out of the header into the trip, which leaves the header its test alone.

the bound is one the loop's own test gives, whatever wraps. with a step of one the sum passes from what it is at the
start up to the bound through every number between, so where the first test holds the loop runs until the parameter is
the bound less the constant, counted modulo the width. three facts then choose the test (`Form`):

where neither the start plus the constant nor the bound less it wraps, as the test orders numbers, the order of the
two sides is that of the parameter and the new bound, and the test is the strict one with nothing ahead of it.
where the bound may wrap but the constant moves the sum the way the loop steps, the first test holding puts the bound
far enough along, so the new bound is chosen by that test, and is the start where it fails, which runs no trip.
where the start may wrap as well, the bound is chosen the same way and the test is that the two differ.

a test that they differ counts exactly for every step and constant, so it takes the constant alone.

a loop is left alone where its test holds at its bound and the ranges leave open that the bound is the last number of
its order, since that loop never ends by its test. so is one of an ordered test and a step other than one toward the
bound, one that stays while the two sides are equal, one whose header is its own latch, and one with a secret
parameter, start or bound.

it runs after the rows that make a bound a value of the loop's outside and before the widening of counters, which
reads a compare of the parameter alone. it costs each counted loop its uses and at most four range queries. it reads
the function's dominance, loops, inductions and ranges. it adds what a loop's entry computes, so it breaks constant time and
every function that requires it is skipped.

Source: [`src/opt/recount.mach`](../../../src/opt/recount.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `RECOUNT` | `Pass` | `Pass{...}` | the pass: it rewrites a header's compare and moves no edge, so the graph and the loops hold |

