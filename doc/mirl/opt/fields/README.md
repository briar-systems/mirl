[mirl](../../README.md) / [opt](../README.md) / **fields**

# mirl.opt.fields

loop versioning for invariant field loads, the pass `FIELDS`: a loop that reloads what a record holds on every
trip, since a store of it might land there, is entered on a test that the bytes its stores reach share none with the
bytes it reads that way, and the loads the test holds apart run once ahead of it. `visit` takes each loop in turn,
`mirl.opt.fields.shape` reads whether a loop is one the pass takes, `mirl.opt.fields.guard` whether the test is worth
it and the values it forms, and `version` makes the guard and the copy. the design is in doc/analysis/fields.md

The directory's root module is [`mirl.opt.fields`](../fields.md).

| Module | |
| :--- | :--- |
| [`gain`](gain.md) | what the test of a loop takes out of each trip (`freed`): the accesses that stay in the loop without it and leave the loop it guards, so the guard is priced by what it buys and no loop is versioned for a test that frees nothing (doc/analysis/fields.md) |
| [`guard`](guard.md) | the guard of a versioned loop: whether the test is worth its cost (`plan`), and the values it forms ahead of the loop, the bytes each access of a root covers over every trip (doc/analysis/fields.md) |
| [`shape`](shape.md) | the shape of a loop the field pass takes: its counted bound, the accesses it moves at a fixed stride each trip, the loads at addresses it does not define that a store of it may touch, and the values a guard ahead of it may form as the loop does (doc/analysis/fields.md) |

