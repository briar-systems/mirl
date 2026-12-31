[mirl](../README.md) / [opt](README.md) / **algebraic**

# mirl.opt.algebraic

algebraic simplification: an operation the identities of its opcode make
redundant is replaced by what it gives

the identities are the facts of the algebra table, read against the opcode
rows and never listed here: an element that leaves the other operand as it
is, an element that absorbs it, an element that leaves zero, what two equal
operands give, and what an operation of one operand gives twice over. an
integer constant is such an element when every lane of it at its full width
says so.

an associative operation of a constant on the result of the same operation
of a constant, `(x op a) op b`, becomes `x op c`, where `c` is what the
folder gives for `a op b`: integer sums, products and bitwise operations are
associative at every width, as the algebra table's `associative` field
states, since each wraps the same way however it is grouped. `ptr.add` of the
zero offset is its address, as its table entry states, and `ptr.add` of a
constant on a `ptr.add` of a constant of the same type becomes one `ptr.add`
of the offsets' sum where their type holds it as signed, which is how the address reads each.
the inner operation stays for its other users, and dead code removal takes
it when it has none.

an `extract` of a member reads through the `insert`s that built its aggregate, and through a parameter of a block
one edge enters, which is that edge's argument: one into the member it reads gives
the value inserted, and one into another member of a structure gives what the insert's own aggregate holds there,
since a structure's members never share a byte. a union's do, so an insert into another member of one stops the walk.
a zero aggregate gives the zero of the member. these are the aggregates an expanded call builds on each of its paths
and its caller takes apart, which jump threading (`mirl.opt.thread`) leaves joined on one path.

a rewrite never removes a trap: the opcode's row states what traps, and an
element in the position the trap reads is left alone. the constant an
operation gives on equal operands is asked of the folder, never worked out
here. two constants are the folder's to fold. a float operation is simplified
only where the algebra table states an identity exact for every bit pattern,
which is a sign flip twice and a magnitude taken twice, since both change a
sign bit and nothing else, and the ordered less-than of a value with itself,
which is false for every value, a not-a-number among them. a sum with zero, a product with one and the rest
change a signalling not-a-number, a negative zero or a not-a-number's
payload, so no entry states them.

canonical forms follow, each from a fact that holds of the ir on every target and selects no
instruction. an equality whose first operand is a constant and whose second is not exchanges them, through the
converse the evaluation table states (`mirl.fold.table.converse`), so every later pass and rule may read an
equality's constant on its right. an ordering has no converse opcode, so its constant stays on the side it is
written, and a rule reads `x > c` as the exchanged pattern of `lt(c, x)`. a scalar integer product by a constant 2^k, k at
least one and below the width, on either side, becomes a left shift by k, which is the same product modulo 2^n at
every width n. a float quotient by a constant every lane of which is a power of two, of either sign, whose reciprocal
is a normal number of its format becomes the product by that reciprocal, which is exact: x / 2^k and x * 2^-k are one
number rounded alike, with the same not-a-number, infinity and signed zero for every x, so it needs no relaxation.
a divisor whose reciprocal is subnormal or past the largest finite number stays a quotient. and from the ranges the
range analysis gives where the instruction reads its operands (the pass record needs them): a signed division or
remainder whose dividend is at most 2^(n-1) - 1 and whose divisor lies in
[1, 2^(n-1) - 1] becomes the unsigned one, since both operands read the same signed and unsigned, neither traps for
such operands and the truncated quotient and remainder of non-negative numbers are the unsigned ones, and an
unsigned integer to float conversion whose operand is at most 2^(n-1) - 1 becomes the signed one, which reads the
same number from the same bits and so rounds it alike. a scalar integer compare the facts where it stands decide
(`range.compared`, doc/analysis/decisions.md) is its constant truth. an extension back to type t of a truncation to n bits of a
value of type t is that value where its range leaves the bits the truncation drops as the extension makes them: at
most 2^n - 1 for a zero extension and 2^(n-1) - 1 for a sign extension, as legalisation leaves a narrow result
widened and cut back to be read wide again, and a truncation of an extension back to the type extended is the value
extended, as a byte slot read as an i1 leaves the byte stored. an and of a zero extension of n bits with a constant
whose low n bits are all set is the extension, which already clears every bit above them, as a byte rebuilt in a word
of a slot leaves it masked. and two shifts of one value that together turn it round its width, joined by an or, or by
an exclusive or or a sum where they never meet in a bit, become a rotate where the function runs one at the width
natively (`mirl.transform.rotate.runs`), a scalar's as the target's rotates state and a vector's where a unit packs
it, so a target without it keeps the shifts. a left shift by c and a right shift by n - c of constants are a rotate
left by c. a count read as `k & (n - 1)` one way and `-k & (n - 1)` or `(n - k) & (n - 1)` the other is a rotate by k
that way, since the rotate takes its count modulo the width, and only of an or: where k is a multiple of n both shifts
are the value itself, which an exclusive or makes zero and a sum doubles. a scalar count k one way and `n - k` the
other where k is at most n, the shift by n giving zero, is a rotate by k that way. a vector's constants are each one
integer in every lane (`mirl.ir.uniform.bits`), so every lane turns alike. a scalar
integer difference of a value less a constant becomes the sum of the value and the constant's negation, which the
folder gives, the same number modulo 2^n at every width n, so every rule that reads an offset, the regrouping above
among them, reads one form: `(i + 1) - 1` is `(i + 1) + -1`, which regroups to `i + 0` and so to `i`. an associative,
commutative operation `(p op a) op b` whose result an edge passes back to block parameter `p`, as an accumulator of
a loop takes it, becomes `p op (a op b)`, the same value at every width since the integer operation regroups and
commutes exactly: the parameter is combined once, last, so the loop carries one operation and the vectoriser takes
it as an accumulator. a scalar integer sum `x + (y + c)` of a constant `c` whose inner sum has no other reader
becomes `(x + y) + c`, the constant outermost, so offsets of one value from another share their sum (`lifted`).

lanes: an or of scalars whose leaves are every lane of one vector, each read once by a `vextract` and grouped any way,
with no value below it and no other lane of the vector read elsewhere, as a source ors the words of a lane compare's mask to test whether any lane is set, is the vector's `reduce.or`, the
any-lane operation each target's rules read as one (x86's `pmovmskb` or `ptest`, aarch64's `umaxp`, risc-v's
`vredor`), made where the function's vector units pack that reduction at the vector's lanes as it stands
(`mirl.transform.packs.served_whole`), so the vector legalisation never splits it back into the lanes it read.

a packed integer product by a splat of 2^k + 1 or 2^k - 1 on either side becomes `(x << k) + x` or `(x << k) - x`
only where the target prices the two operations together below the product at those lanes. doubling may use `x + x`.
both steps wrap at the original lane width, so even a shift into the sign bit gives the same low bits. the same rule
runs on explicit vectors and on the pieces left by vector legalisation, including those of a vectorised loop.

a build whose every lane is a `vextract` of one or two vectors of one type is their `vshuffle`, or the one vector
where the lanes are its own in order, where the shuffle takes fewer shuffles, extracts and inserts than the build and
the extracts nothing else reads, as the vector legalisation will take it (`mirl.target.shuffled.steps`). this runs
only ahead of the legalisations, which take a wide shuffle apart (`Context.family`).

a `select` whose condition is constant takes the chosen arm even where that arm is not constant. this includes
a condition decided by the ranges of a comparison, as when a masked shift count is capped before truncation.

truths (`mirl.opt.truth`): an equality or inequality of a truth widened by `ext.u` or `ext.s` against zero or its true
value is the truth or its negation, an equality or inequality with a constant of a `select` whose arms are constants,
or selects of them in turn, is the condition, its negation or a constant, and of nested ones the select of the
compares of its arms, so a tag built on branches and then tested never stands as a value, and a `select` on a
condition one of whose arms is that condition's truth and the other a constant is the and, the or or the exclusive or
of the condition with the other arm, widened back to the select's type. the negation of a comparison is the comparison
that answers the opposite where one has an opcode (`truth.negation`), which every target selects. any other i1 and, or
or exclusive or is made only where the target selects it on single bits as it stands (`truth.served`), since the pass
also runs after the narrow integer legalisation, which widens it everywhere else, and elsewhere an arm that is the
condition's truth becomes the constant it is where the condition chose it. a select on a truth loaded from memory
between a value and the value plus or less one is the value plus or less the truth widened with zeros, since a loaded
i1 is a byte holding 0 or 1 that every target loads as it stands, so the sum takes the select's place and its compare
goes. ranges: an and of a lower and an upper bound on one scalar integer x, `lo <= x` and `x <= hi` of either
signedness, strict ones taken one step in, is `(x - lo) <=u (hi - lo)`, one compare of a sum, with a flip of the sign
bit first for signed bounds folded into the offset, and an or of the two bounds about a range is the same compare
reversed. an and of bounds no value meets both of is false, and an or of bounds every value meets one of is true, as
is one ordering against the extreme of x's width, `x < min` false and `x <= max` true. two such windows of one value
whose starts differ in one bit B that neither window reaches, joined by an or of insides or an and of outsides, are
one window of `x & ~B`, as an ascii letter test of either case is. an equality with a constant is the window of that
one value and an inequality its outside, and two windows of one value that meet or overlap, joined by an or of insides
or an and of outsides, are the one window they cover, taken out of an or (an and) the join alone reads where the other
is its operand, so `x == 1 || x == 2 || x == 3` is `(x - 1) <=u 2` in whatever order its tests come, and a window of
one value is its equality again. each keeps the instruction's flags and secrecy and adds no branch, no memory access
and no variable time instruction an operand did not already reach.

a result keeps its secrecy. in a function that requires constant time a
secret result is never given a public value (`module.secret_in`), since a
constant is public and a secret zero can only be computed from a secret, so
the instruction is left, and so is one marked secret there or kept. the
pass adds no branch on a value, so it keeps constant time. work is queued by what it reads, and a
replaced value queues its users, so the pass reaches a fixed point without
rescanning the function.

Source: [`src/opt/algebraic.mach`](../../../src/opt/algebraic.mach)

Uses types from [`mirl.pass.refusal`](../pass/refusal.md).

| Functions | |
| :--- | :--- |
| [`settle`](#settle) | simplify the instructions `seeds` of one function and what their rewrites reach, as common subexpression elimination asks of the operations its merges left with one value for both operands |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `ALGEBRAIC` | `Pass` | `Pass{...}` | the pass: it adds and removes instructions and never touches the graph |

## Functions

### settle

```mach
pub fun settle(u: *Unit, seeds: Slice[Instruction]) res[bool, mirl.pass.refusal.Error]
```

simplify the instructions `seeds` of one function and what their rewrites reach, as common subexpression elimination
asks of the operations its merges left with one value for both operands

| Parameter | |
| :--- | :--- |
| **returns** | whether the function changed |

