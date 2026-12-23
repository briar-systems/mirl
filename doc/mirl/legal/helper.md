[mirl](../README.md) / [legal](README.md) / **helper**

# mirl.legal.helper

helpers for division, multiplication, float remainders, conversion and bulk
memory: what no instruction of the target does is a call of a helper mirl
delivers, and what one does with an operand the ir's operation traps on is
given the test of that trap

- a division or remainder the target runs, on a target whose division gives
  a result for a zero divisor or a signed overflow, is given the test the
  opcode's row states for each such trap, a branch to an `unreachable` that
  is the trap, and the checked mark, so it is never tested twice. one whose
  every such trap a constant operand rules out is marked checked with no
  test, since selection takes only a checked division there. on a target
  whose `unreachable` is undefined behaviour, as spir-v's, no trap of any
  division is tested, since a branch to one promises nothing: the division
  is emitted as it stands, untested.
- a division at a width the target has no division for, an integer wider
  than its arithmetic among them, is given the tests of every trap its row
  states, since a helper traps on none, and calls the helper of its width.
  a public one at a width the target computes at and divides at a wider
  width, as x86-64's 8 and 16 bits, runs there instead with the same tests,
  its operands extended and its result truncated, and calls nothing.
  where the divisor's magnitude fits half a word, a chain of the target's
  divisions runs instead, two a word of the dividend from the top, each
  dividing the remainder so far and the next half word, so the common case
  never calls. where the target divides a two-word dividend by a word
  divisor at the word, the chain runs one such division a word, each of the
  remainder so far and the next word, for any divisor that fits a word.
- a division of a two-word dividend by a word divisor at a width the target
  has no instruction for is given the tests of both traps its row states,
  and runs as the division of the dividend joined at twice the width, which
  the target divides, or the chain or the helper of that width runs. the
  remainder is the low word less the quotient times the divisor, a call of
  the product's helper too where the target has no multiply for the word.
- a division with an operand the secrecy facts (`mirl.ct.oblivious`) do
  not prove public, on a set that classifies its rows' timing, is given the
  tests of every trap its row states and calls the helper of its width at
  any width, its register's among them, since no native division of such a
  set is data independent. it never runs the target's division or the
  chain. a public one keeps the target's division.
- a conversion between a float and an integer wider than the target's
  arithmetic calls the helper of its width and format. where the integer's
  value fits a word, or the float's does, the target's own conversion at
  the word runs instead.
- a product at a width the target has no multiply for, at the width itself
  or one the narrow integer legalisation widens it to (`narrow.runs_at`),
  calls the helper of its width, constants and a high half's double width
  product included,
  so no product reaches the integer legalisations there, but for a product
  by a constant of few terms, as an index's stride is, which is the shifts
  and adds of its terms. a
  high multiply
  there extends its operands, as it reads them, to twice its width, calls the
  helper of that width and takes the high half of what it gives. where the
  target multiplies at the word, an integer wider than it is left to the wide
  legalisation, which splits it into products of words.
- a float operation a held format computes no native form of under the
  build's selection, where a helper row stands in for it, calls the helper of
  its format.
- a float, or a vector of floats, of a format the target holds no unit for
  that the half precision legalisation left, other than at a boundary, is
  refused by its type: a vector, or a format no held one admits and no soft
  helper computes.
- a copy or fill no instruction of the target serves (`mirl.legal.bulk.served`),
  of a length not constant or volatile, calls the helper of the length's
  width, but where the build has a unit for it the bulk legalisation moves it
  by classes of its length (`mirl.legal.bulk.packs`). one of a constant length is the
  bulk legalisation's units (mirl.legal.bulk), a kept one in kept stores. a
  kept fill never calls anything another module could define: one the bulk
  legalisation does not take, as of no bytes or on a build with no unit, is
  a loop of kept stores of a byte at a time, in place.

the helpers are the rows of mirl.legal.helper.table, delivered into the
module before the function is rewritten. the tests and the native paths read
as the instruction they stand for, its location, scope and secrecy, and the
call's results are as secret as the instruction's. whether a division traps
is public, since the trap shows it, so a test of a secret value is
declassified before its branch, as any declassify is public to the
oblivious check. the native path branches on the value, so
it is left out of a function that requires constant time, which calls the
helper whatever the value, and every helper runs in a time that depends on
no value but a length. a copy or fill whose length is secret is refused in
such a function. so the pass keeps constant time.

Source: [`src/legal/helper.mach`](../../../src/legal/helper.mach)

| Functions | |
| :--- | :--- |
| [`takes`](#takes) | whether an opcode is one the pass rewrites where the target has no instruction for it at every width wider than its arithmetic: a division, a conversion between a float and an integer, a copy or a fill |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `HELPERS` | `Pass` | `Pass{...}` | the pass: it splits blocks and adds edges |

## Functions

### takes

```mach
pub fun takes(code: Opcode) bool
```

whether an opcode is one the pass rewrites where the target has no
instruction for it at every width wider than its arithmetic: a division, a
conversion between a float and an integer, a copy or a fill. a product is
not, since the wide legalisation splits it where the target multiplies at
the word

