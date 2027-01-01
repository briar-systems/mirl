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
| stays while the two differ | `d` is 1, or the bound and every start are constants that agree modulo `d` |
| stays while strictly below or above the bound | `d` is 1, or the bound is a constant and the test leaves at the number `d - 1` short of an end of the order |
| stays at the bound too | the bound is a constant and the test leaves at such a number |

The last two rows hold since a test for order leaves at every number from some one on to an end of the order, and any `d` numbers next to each other hold one the operand takes. A loop that stays while `i <= n` for an `n` nothing is known of never ends where `n` is the greatest number.

## Loops that step by two

The pair form of the unroller ([unroll](unroll.md)) runs two trips of a loop in one and steps by two toward the other's bound, past a test that runs the odd trip alone. Such a loop does end, since that test makes its start as even or odd as the bound. Nothing here reads that, so it is one that may not end. A store it makes on every trip stays in it, unless the place is known to be writable.
