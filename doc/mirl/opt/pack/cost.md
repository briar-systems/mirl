[mirl](../../README.md) / [opt](../README.md) / [pack](README.md) / **cost**

# mirl.opt.pack.cost

whether the target computes a tree packed and its vector form pays

Source: [`src/opt/pack/cost.mach`](../../../../src/opt/pack/cost.mach)

Uses types from [`mirl.pass.refusal`](../../pass/refusal.md).

| Functions | |
| :--- | :--- |
| [`served`](#served) | whether the function's code computes every node of the group's tree packed, the tree is of the kind the visit seeks, computing some operation or a move of a run of loads, and its vector form costs fewer instructions than its lanes do alone, each node one and each lane of it one where it is scalar, a gather one per lane |

---

## Functions

### served

```mach
pub fun served(w: *Work) res[bool, mirl.pass.refusal.Error]
```

whether the function's code computes every node of the group's tree packed, the tree is of the kind the visit seeks,
computing some operation or a move of a run of loads, and its vector form costs fewer instructions than its lanes do
alone, each node one and each lane of it one where it is scalar, a gather one per lane

| Parameter | |
| :--- | :--- |
| `w` | the visit, holding the tree |
| **returns** | whether the group pays, or why the target could not be read |

