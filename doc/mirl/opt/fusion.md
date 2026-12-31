[mirl](../README.md) / [opt](README.md) / **fusion**

# mirl.opt.fusion

forward a private array between two consecutive counted loops (doc/analysis/fusion.md)

the first writes each element or record field once and the second folds those same values in order. only the
fold moves: it has no observable effect, cannot trap and reads nothing else. the producer still runs in order,
and the accumulator still sees exactly the stored bits.

Source: [`src/opt/fusion.mach`](../../../src/opt/fusion.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `FUSION` | `Pass` | `Pass{...}` | joining the loops removes a branch and memory traffic, so functions requiring constant time keep both loops |

