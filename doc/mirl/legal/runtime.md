[mirl](../README.md) / [legal](README.md) / **runtime**

# mirl.legal.runtime

the runtime symbols a target's lowered code names that no source declares:
the thread-local lookup function and index cell, the stack probe routine and
the routine returns leave through

the abi legalisation asks for them before it lowers any function, so
selection and the frame code name each as they name what the module
declares.

Source: [`src/legal/runtime.mach`](../../../src/legal/runtime.mach)

Uses types from [`mirl.pass.refusal`](../pass/refusal.md).

| Functions | |
| :--- | :--- |
| [`declare`](#declare) | declare every runtime symbol the module's lowered code names that it does not declare already |

---

## Functions

### declare

```mach
pub fun declare(c: *Context, b: *Build, ptr: Type) res[bool, mirl.pass.refusal.Error]
```

declare every runtime symbol the module's lowered code names that it does not
declare already

| Parameter | |
| :--- | :--- |
| `c` | the pass |
| `b` | the build, whose resolved rows state their prologue and return routines |
| `ptr` | the pointer type an address has |
| **returns** | whether the module changed, or why a symbol was not declared |

