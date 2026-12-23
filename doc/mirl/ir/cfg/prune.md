[mirl](../../README.md) / [ir](../README.md) / [cfg](README.md) / **prune**

# mirl.ir.cfg.prune

removal of the blocks no path from the entry reaches

an unreached block may use its own values in any order, so every value one
defines is first replaced by a zero of its type, which only unreached code
can still name. the blocks then go with every instruction they hold, a kept
one too, since none of them can run.

Source: [`src/ir/cfg/prune.mach`](../../../../src/ir/cfg/prune.mach)

| Functions | |
| :--- | :--- |
| [`unreached`](#unreached) | take every block the entry does not reach out of a function |

---

## Functions

### unreached

```mach
pub fun unreached(m: *Module, f: Function, d: *Dominance) err[Error]
```

take every block the entry does not reach out of a function

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `f` | the function |
| `d` | the dominance of the function as it is now |
| **returns** | ok, or why an edit was refused, the body then part way through |

