[mirl](../README.md) / [opt](README.md) / **lanes**

# mirl.opt.lanes

the lane form, the pass `LANES`: a counted loop that reaches a slot (`alloca`) at an offset its stepping parameter
moves, itself or through a table of constants it indexes, is copied as many times as make each such offset a constant, so the slot can leave memory, which splitting and
promotion over the functions it changed then do (`mirl.opt.split`, `mirl.transform.promote`). it is a pass of its own,
ahead of unrolling (`mirl.opt.unroll`), so those run over the functions it changed alone. `lanes_of` reads a loop's
plan, the plans of a function are judged together (`judge`), and the unroller's spread form runs each taken
(`mirl.opt.unroll.spread`). the design is in doc/analysis/unroll.md

Source: [`src/opt/lanes.mach`](../../../src/opt/lanes.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `LANES` | `Pass` | `Pass{...}` | the pass: it changes which branches run, so it breaks constant time |

