[mirl](../README.md) / [verify](README.md) / **debug**

# mirl.verify.debug

the debug rule: every location, scope and binding an instruction carries names
a live entry of the module's debug table, and every global's debug variable is
one of its bindings, with no parameter position and in no scope, and every
function's description one of its own

Source: [`src/verify/debug.mach`](../../../src/verify/debug.mach)

| Functions | |
| :--- | :--- |
| [`entries`](#entries) | every walked instruction's location, scope and bindings, every global's variable and every function's description are entries of the debug table |

---

## Functions

### entries

```mach
pub fun entries(run: *Run) err[Error]
```

every walked instruction's location, scope and bindings, every global's variable and every function's description are
entries of the debug table

