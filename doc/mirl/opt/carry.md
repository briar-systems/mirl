[mirl](../README.md) / [opt](README.md) / **carry**

# mirl.opt.carry

forward stored values across loop iterations (doc/analysis/carry.md)

Source: [`src/opt/carry.mach`](../../../src/opt/carry.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `CARRY` | `Pass` | `Pass{...}` | the pass: it adds loads, and the arithmetic of a moving place's first address, to preheaders, parameters to blocks and arguments to edges, removes loads, makes missing preheaders and splits exits for stores that leave a loop |

