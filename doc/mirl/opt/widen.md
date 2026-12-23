[mirl](../README.md) / [opt](README.md) / **widen**

# mirl.opt.widen

counter widening: a loop's stepping parameter whose readers extend it takes the type they extend it to

an index narrower than an address is extended at each access, so a trip pays for the extension, and what reads the
loop's addresses as steps of its counter (`mirl.opt.vectorise`, `mirl.opt.strength`) finds an extension in between.
the header gets a stepping parameter of the wider integer beside the narrow one (`mirl.transform.stepping`), each
extension of the narrow one, or of it plus a constant, becomes the wide one plus that constant, and each compare of
it compares the wide one with the other operand extended ahead of the loop. nothing but its own step then reads the
narrow parameter, which dead code removal takes, so the loop holds no more registers than before.

the wide parameter is the extension of the narrow one, signed or unsigned, on every trip where two things hold.
neither the step, in each block that goes back to the header, nor a constant added to the narrow parameter, in the
block that reads the sum extended, wraps it as that extension reads it (`mirl.pass.analysis.range.unwrapped`): in
`for (i < n)` a trip's index is below its bound, so one more still is a number of the narrow type, whatever `n` is.
and each extension and compare reads it alike: a signed extension keeps the order of a signed and of an unsigned
compare, and an unsigned one that of an unsigned compare alone. where the readers disagree the ranges must put
every value read at most 2^(n-1) - 1, which the two extensions and the two orders read alike.

the rule by which a parameter is left alone: a reader that is none of the above keeps the narrow parameter and
would have the loop carry both (its value stored, summed or passed out of the loop), extensions to two types, a
compare with a value the loop makes, more than one branch entering the loop, a header that is the function's entry,
and a secret parameter, start or compared value. so is one extended to a type wider than the target's arithmetic,
whose wide counter would step and compare in words where the narrow one takes one instruction for each.

it runs after the rows that move loads and values out of loops, so a bound read from memory is one value by then,
and before the rows that read a loop's accesses as steps of its counter. it costs each stepping parameter its uses
and a range query for each back edge and each sum. it reads the function's loops, inductions and ranges. it changes
which registers a loop holds, so it breaks constant time and every function that requires it is skipped.

Source: [`src/opt/widen.mach`](../../../src/opt/widen.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `WIDEN` | `Pass` | `Pass{...}` | the pass: it adds header parameters and edge arguments and moves no edge, so the graph and the loops hold |

