[mirl](../../README.md) / [opt](../README.md) / [vectorise](README.md) / **loop**

# mirl.opt.vectorise.loop

apply the chosen vector plan and reconnect the loop

Source: [`src/opt/vectorise/loop.mach`](../../../../src/opt/vectorise/loop.mach)

Uses types from [`mirl.pass.refusal`](../../pass/refusal.md).

| Functions | |
| :--- | :--- |
| [`take`](#take) | take loop `n` where a form of the pass applies, answering whether it did |

---

## Functions

### take

```mach
pub fun take(x: *Run, ind: *Inductions, n: u32) res[bool, mirl.pass.refusal.Error]
```

take loop `n` where a form of the pass applies, answering whether it did

