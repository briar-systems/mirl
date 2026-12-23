[mirl](../README.md) / [transform](README.md) / **helper**

# mirl.transform.helper

cost queries for helper expansion

Source: [`src/transform/helper.mach`](../../../src/transform/helper.mach)

| Functions | |
| :--- | :--- |
| [`multiplies`](#multiplies) | whether the target multiplies at a width with an instruction, at the width the narrow integer legalisation widens a product to, or splits a width wider than its arithmetic into products of words it multiplies, where the condition of its multiply is met |

---

## Functions

### multiplies

```mach
pub fun multiplies(t: *Target, met: bool, bits: u32) bool
```

whether the target multiplies at a width with an instruction, at the width
the narrow integer legalisation widens a product to, or splits a width wider
than its arithmetic into products of words it multiplies, where the
condition of its multiply is met

