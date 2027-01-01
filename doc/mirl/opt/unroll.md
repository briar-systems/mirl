[mirl](../README.md) / [opt](README.md) / **unroll**

# mirl.opt.unroll

loop unrolling, the pass `UNROLL`: an innermost loop that pays for it is copied, so a trip of the copied loop runs its body two
or more times. each loop is run in the first form that takes it: the full form (`mirl.opt.unroll.full` and
`mirl.opt.unroll.scan`), the pair form (`mirl.opt.unroll.pair`, with the reduction ring of `mirl.opt.unroll.chain`),
or the once form (`mirl.opt.unroll.once`). the lane form is a pass of its own (`mirl.opt.lanes`) that shares the copying
(`mirl.opt.unroll.spread`). it reads the loops and inductions. the schedule runs it after vectorisation and before
rotation (`mirl.pass.rows`), and the design is in doc/analysis/unroll.md

Source: [`src/opt/unroll.mach`](../../../src/opt/unroll.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `UNROLL` | `Pass` | `Pass{...}` | the pass: it changes which branches run, so it breaks constant time |

