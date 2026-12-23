[mirl](../../README.md) / [opt](../README.md) / [unroll](README.md) / **once**

# mirl.opt.unroll.once

the once form: any loop no other form takes is copied once, so each trip runs the loop's body and then the copy's,
each keeping its every exit test (doc/analysis/unroll.md)

Source: [`src/opt/unroll/once.mach`](../../../../src/opt/unroll/once.mach)

Uses types from [`mirl.pass.refusal`](../../pass/refusal.md), [`mirl.transform.region`](../../transform/region.md).

| Functions | |
| :--- | :--- |
| [`run_once`](#run_once) | copy a loop once: every back edge of the loop then enters the copy's header and every back edge of the copy enters the loop's header, so a trip runs the loop's body and then the copy's, each keeping every exit test of its own |

---

## Functions

### run_once

```mach
pub fun run_once(x: *mirl.transform.region.Run, l: *Loops, n: u32, exit: u32, out: *std.collections.vector.Vector[Value]) res[bool, mirl.pass.refusal.Error]
```

copy a loop once: every back edge of the loop then enters the copy's header and every back edge of the copy enters
the loop's header, so a trip runs the loop's body and then the copy's, each keeping every exit test of its own

| Parameter | |
| :--- | :--- |
| `x` | the run over the function, the loop marked |
| `l` | the function's loops |
| `n` | the loop |
| `exit` | the one block the loop's exits leave to, or `mirl.ir.cfg.graph.NONE` where it has no exit |
| `out` | the values of the loop read after it (`mirl.transform.region.escaping`), each routed through `exit` |
| **returns** | true, or why it was refused |

