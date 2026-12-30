[mirl](../../README.md) / [opt](../README.md) / [vectorise](README.md) / **flags**

# mirl.opt.vectorise.flags

reduce a group of flags already packed in one byte, without treating the byte as a stream of the bit loop

Source: [`src/opt/vectorise/flags.mach`](../../../../src/opt/vectorise/flags.mach)

Uses types from [`mirl.pass.refusal`](../../pass/refusal.md).

| Functions | |
| :--- | :--- |
| [`flags`](#flags) | take a loop reducing the bits of one byte per eight trips |

---

## Functions

### flags

```mach
pub fun flags(x: *Run, n: u32, s: *Shape) res[bool, mirl.pass.refusal.Error]
```

take a loop reducing the bits of one byte per eight trips. only the test and reductions may vary within a
group. this is word arithmetic, not a vector instruction for a function that requires vectors

| Parameter | |
| :--- | :--- |
| `x` | the function run |
| `n` | the loop |
| `s` | its counted shape |
| **returns** | whether the grouped loop took its place, or why the edit failed |

