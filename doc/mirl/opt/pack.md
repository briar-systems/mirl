[mirl](../README.md) / [opt](README.md) / **pack**

# mirl.opt.pack

the packing of isomorphic operations of one block into vector operations (doc/analysis/pack.md)

Source: [`src/opt/pack.mach`](../../../src/opt/pack.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `PACK` | `Pass` | `Pass{...}` | the pass: it adds instructions in front of each group it takes and changes no edge |
| `MOVES` | `Pass` | `Pass{...}` | the pass over the moves of bytes the legalisations made, a run of loads stored as they were: it adds instructions in front of each group it takes and changes no edge |

