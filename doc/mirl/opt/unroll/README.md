[mirl](../../README.md) / [opt](../README.md) / **unroll**

# mirl.opt.unroll

loop unrolling, the pass `UNROLL`: an innermost loop that pays for it is copied, so a trip of the copied loop runs its body two
or more times. each loop is run in the first form that takes it: the full form (`mirl.opt.unroll.full` and
`mirl.opt.unroll.scan`), the pair form (`mirl.opt.unroll.pair`, with the reduction ring of `mirl.opt.unroll.chain`),
or the once form (`mirl.opt.unroll.once`). the lane form is a pass of its own (`mirl.opt.lanes`) that shares the copying
(`mirl.opt.unroll.spread`). it reads the loops and inductions. the schedule runs it after vectorisation and before
rotation (`mirl.pass.rows`), and the design is in doc/analysis/unroll.md

The directory's root module is [`mirl.opt.unroll`](../unroll.md).

| Module | |
| :--- | :--- |
| [`across`](across.md) | what a pass of a loop's copies holds across the calls its trips make (doc/analysis/unroll.md) |
| [`bits`](bits.md) | what a copy of a loop knows of an integer's low bits, read from what it knows of the stepping parameter: the pair form reads it to fix a trip's parity, the lane form to make an index a constant, through a table of constants the index is read from too, and the saving of the full form to follow a trip through the branches it decides (doc/analysis/unroll.md) |
| [`chain`](chain.md) | the reductions a loop the pair form takes carries, which a pass of its copies keeps as one chain per copy and combines where the loop leaves (doc/analysis/unroll.md, the reduction ring) |
| [`copies`](copies.md) | the edits every form of the unroller makes on the copies of a loop it made with `mirl.ir.cfg.copy.region`: finding a copy, turning a copy's test into a jump, and reading a value of the loop after it |
| [`counted`](counted.md) | what the forms of the unroller, the lane pass and the proof that a loop ends (`mirl.opt.ends`) read of a counted loop (`mirl.pass.analysis.induction`): the relation it stays under, whether its test leaves at a value, its bound as the loop stands, and a number at the width of its stepping parameter (doc/analysis/unroll.md) |
| [`few`](few.md) | the loop of few trips: a counted loop every way into which leaves fewer trips than a pass of its copies runs, as the loop for the rest a loop over vectors leaves |
| [`fields`](fields.md) | the price of spreading a straight-line loop over a fixed table |
| [`full`](full.md) | the full form: a counted loop of a few known trips, run as one copy per trip and the loop itself gone (doc/analysis/unroll.md) |
| [`once`](once.md) | the once form: any loop no other form takes is copied once, so each trip runs the loop's body and then the copy's, each keeping its every exit test (doc/analysis/unroll.md) |
| [`pair`](pair.md) | the pair form: a counted loop run as passes of two trips, or of `WAYS` where it carries a reduction, with one test per pass (doc/analysis/unroll.md) |
| [`saving`](saving.md) | what copying a loop saves (doc/analysis/unroll.md): the instructions a pass of its copies takes fewer than the trips it stands for, read off the loop as it stands, and whether that pays for the code the copies add |
| [`scan`](scan.md) | the full form for a scan that leaves on the first occurrence of a byte in fixed data |
| [`spread`](spread.md) | a loop run as copies, one per trip: the plan the full form (`mirl.opt.unroll.full`, `mirl.opt.unroll.scan`) and the lane form (`mirl.opt.lanes`) both make, and `run_spread`, which runs either (doc/analysis/unroll.md) |

