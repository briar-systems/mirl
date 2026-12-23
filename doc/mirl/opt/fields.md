[mirl](../README.md) / [opt](README.md) / **fields**

# mirl.opt.fields

loop versioning for invariant field loads, the pass `FIELDS`: a loop that reloads what a record holds on every
trip, since a store of it might land there, is entered on a test that the bytes its stores reach share none with the
bytes it reads that way, and the loads the test holds apart run once ahead of it. `visit` takes each loop in turn,
`mirl.opt.fields.shape` reads whether a loop is one the pass takes, `mirl.opt.fields.guard` whether the test is worth
it and the values it forms, and `version` makes the guard and the copy. the design is in doc/analysis/fields.md

Source: [`src/opt/fields.mach`](../../../src/opt/fields.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `FIELDS` | `Pass` | `Pass{...}` | the pass: it adds blocks and moves edges |

