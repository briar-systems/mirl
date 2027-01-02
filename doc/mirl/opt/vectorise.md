[mirl](../README.md) / [opt](README.md) / **vectorise**

# mirl.opt.vectorise

loop vectorisation, the pass `VECTORISE`: `visit` sweeps a function's loops, and each loop gets one attempt
(`attempt`): the loop taken in a vector form (`mirl.opt.vectorise.loop.take`), or else a search extracted from it
and taken (`mirl.opt.vectorise.search.extract`), and its outcome is reported once. a loop around one that stays scalar
may run its own trips side by side instead (`take_nest`). the forms, their plans and the code they generate sit in the
modules under `mirl.opt.vectorise`, and the design is in doc/analysis/vectorise.md

Source: [`src/opt/vectorise.mach`](../../../src/opt/vectorise.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `VECTORISE` | `Pass` | `Pass{...}` | the pass: it adds blocks and moves an edge |

