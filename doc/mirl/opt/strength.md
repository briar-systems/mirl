[mirl](../README.md) / [opt](README.md) / **strength**

# mirl.opt.strength

strength reduction: a product of a loop's stepping parameter by a value the loop does not change becomes a parameter
of the loop's header that steps by the step times that value, so a trip adds where it multiplied

a stepping parameter (`mirl.pass.analysis.induction`) of an integer type steps by `c` on every trip. a product in a
block of its loop of the parameter by a factor `k` is taken:
- a `mul` by a constant `k`, of the parameter or of the parameter plus or less a constant `j`.
- where the target's addresses are numbers (`physical`), an element address (`ptr.index`) of either whose array's
  stride `k` is no power of two and whose index is as wide as the address, which address folding
  (`mirl.legal.address`) would make the address plus the index times the stride.
- a `mul` of the parameter by a public value `k` defined outside the loop, where the loop holds no loop and one edge
  enters it.
where all a `mul` is read by is one sum with a public value `v` defined outside the loop, as the row and the column of
`m[i * n + j]` in a walk down a column, the sum is what is taken.

the header gets one new parameter per stepping parameter, factor and `v`, holding the parameter times `k` plus `v`
(`mirl.transform.stepping`): each edge into the header from outside the loop passes the start times `k` plus `v`,
made ahead of the edge's branch or folded where all are constants, and each edge from inside passes the new parameter
plus `c * k`, made ahead of its branch, or ahead of the loop's one entry where `k` is no constant. a product of the
parameter reads the new parameter, and one of the parameter plus `j` becomes the new parameter plus `j * k` in its
place. an element address becomes its address plus that offset in its place. every product and sum wraps at the
parameter's width as the multiply did, and address folding reads an index as wide as the address as it stands, so
each trip reads the value or the address it read.

the products by constants this finds are the element addresses of records whose size is no power of two, as `a[i].f`
of a 24-byte record, and the offsets of rows of a matrix walked by an inner index, which no target's addressing
scales: an element of a power of two in size is addressed by a scale where the target has one, or by a pointer that
walks the array where it has none (`mirl.opt.walk`), and a product by a power of two is a shift by the time the pass
runs (`mirl.opt.algebraic`). a stepping parameter that is secret, or whose start is, is left alone, as is a loop
whose header is the function's entry, which no edge enters from outside. a factor that is no constant costs one
multiply ahead of the loop, or two where the step is not one, so it is taken in a loop that holds no other, where each
trip would run it.

an index narrower than an address is read through its extension, which counter widening (`mirl.opt.widen`) has made a
stepping parameter of the address's width where it may.

a counter j from zero by one while j \< n unsigned may instead step two shared array indices, x = base + j and
y = x + offset. the first x equal to base + n comes after exactly n trips, even at zero or across wrap, since
adding base permutes the counter's values. both indices step at their original width. no pointer moves.

take only two sums by public values not constant, with no other use of the counter, in a single trip block. two
independent steps replace two dependent sums and one step. that costs one more carried index, seed copies and up
to two adds on entry (one when the second seed doubles as the limit), plus unrolling's subtraction for parity.
leave constant counts to unrolling. require reuse of both indices and a family that takes the adjacent element
by displacement as well as the scale, so neither lane needs the sums and no walking pointers are called for.

it runs after vectorisation, which reads the products as the strides of its streams, and before unrolling, which
steps the new parameter twice once per pair as any other. running it after rotation was measured and loses products
(mirl#1533), as the parameter of a loop copied by then reaches a product through the parameters of other blocks, where
it is neither the stepping one nor it plus a constant.

it costs each loop one walk of its body per stepping parameter, factor and value added. it reads the function's loops
and inductions. it adds a parameter the loop carries and changes which registers a loop holds, so it breaks constant
time and every function that requires it is skipped.

Source: [`src/opt/strength.mach`](../../../src/opt/strength.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `STRENGTH` | `Pass` | `Pass{...}` | the pass: it adds header parameters and edge arguments and moves no edge, so the graph and the loops hold |

