# Loops that end

`mirl.opt.ends` (`ends`) answers whether a loop surely ends: every time it is entered, it leaves after some number of trips. Idle loop removal asks it before a loop goes ([idle](idle.md)), and carrying before a store leaves a loop for its exits ([carry](carry.md)). It answers false where nothing shows that a loop ends.

It is a fact about the loop's branches alone. A trap, or a call that never returns, stops the program inside the loop, and a reader that minds asks that of the loop's instructions (`mirl.opt.instance.may_stop`).

## Every trip comes to the test

No edge of a trip may go back to a block of the same trip, so a loop that holds another loop, or a cycle no block dominates, is one that may not end. Each trip then runs every block that dominates the loop's latches. One such block has to leave the loop by a compare of a stepping parameter, or of the sum passed to the next trip, with a value the loop does not define (`mirl.pass.analysis.induction.tested`). It may stand at the top of the loop or at the bottom, where rotation leaves it, and other blocks may leave the loop as well.

## Some trip leaves at the test

Let the step be an odd multiple of `d`, a power of two. The numbers of `w` bits wrap, so over `2^w / d` trips the operand takes every number that differs from its start by a multiple of `d`. The loop ends exactly where the test leaves at one of those:

| test | it ends where |
|---|---|
| stays while the two are equal | always, as the next trip's number is another |
| stays while the two differ | `d` is 1, or every start lies a multiple of `d` from the bound |
| stays while strictly below or above the bound | `d` is 1, or every start lies a multiple of `d` from the bound, or the bound is a constant and the test leaves at the number `d - 1` short of an end of the order |
| stays at the bound too | the bound is a constant and the test leaves at such a number |

The last two rows hold since a test for order leaves at every number from some one on to an end of the order, and any `d` numbers next to each other hold one the operand takes. A strict test leaves at the bound itself, which the operand takes where the start lies a multiple of `d` from it. A loop that stays while `i <= n` for an `n` nothing is known of never ends where `n` is the greatest number.

## Starts a multiple of the step from the bound

A loop that runs two trips of another in one, as the pair form of the unroller makes ([unroll](unroll.md)), steps by two toward the other's bound, past a test that runs the odd trip alone. That test is what shows each start is as even or odd as the bound.

The start and the bound are taken apart as sums modulo `d`, and the edge that passes the start is good where their difference comes to zero. Where values are left in it, a compare that takes the edge or dominates its source may fix them: one of its operands is the same sum but for a constant, or its negative, and the ranges give that operand one number on the edge. So `n & 1 != 0` fixes `n` modulo 2 on both of its edges. Where the start is the parameter of a block several edges enter, each of them is asked in turn.

The walk reads at most 32 edges ahead of a loop and 32 blocks above each, and takes a sum apart 8 operations deep. Past any of these the loop is one that may not end.
