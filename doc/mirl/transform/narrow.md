[mirl](../README.md) / [transform](README.md) / **narrow**

# mirl.transform.narrow

available arithmetic widths and required promotions

Source: [`src/transform/narrow.mach`](../../../src/transform/narrow.mach)

| Functions | |
| :--- | :--- |
| [`runs_at`](#runs_at) | the width the pass makes an opcode at a width run at on a target, at least twice the width for one exact only at twice it, none where the target computes it at the width itself or at no wider one |

---

## Functions

### runs_at

```mach
pub fun runs_at(caps: *Capabilities, code: Opcode, width: u32) opt[u32]
```

the width the pass makes an opcode at a width run at on a target, at least
twice the width for one exact only at twice it, none where the target
computes it at the width itself or at no wider one

