[mirl](../README.md) / [opt](README.md) / **inline**

# mirl.opt.inline

call selection and expansion

Source: [`src/opt/inline.mach`](../../../src/opt/inline.mach)

Uses types from [`mirl.pass.refusal`](../pass/refusal.md).

| Functions | |
| :--- | :--- |
| [`offered`](#offered) | whether another module's inliner may read the body of `f` (`mirl.opt.offer`): `f` is defined here and is no available copy, its binding is seen by other objects and stands alone (not overridable, replaceable, exported or a copy), no loader runs it, it does not state never, is not scalar or branching and is expanded where it promises a fact of its result or is cold, its body can be copied (`movable`) and holds no assembly, whose text may name a symbol, and it states always or measures under SMALL, or SHARED_SMALL where it is shared |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `INLINE` | `Pass` | `Pass{...}` | the pass: it rewrites callers |
| `TINY` | `usize` | `5` | a callee this size or smaller is expanded at every call |
| `SMALL` | `usize` | `25` | a callee smaller than this is expanded at a call standing in a loop |
| `CLEANED_MOST` | `usize` | `3 * SMALL` | the largest size as the target emits it (`emitted`) a callee is cleaned up to be sized at a call standing in a loop (`sized`) |
| `SPREAD` | `usize` | `64` | the most a callee's copies at every call of it may grow the unit by, each copy counted at its size less the call's |

## Functions

### offered

```mach
pub fun offered(m: *Module, f: Function) res[bool, mirl.pass.refusal.Error]
```

whether another module's inliner may read the body of `f` (`mirl.opt.offer`): `f` is defined here and is no available
copy, its binding is seen by other objects and stands alone (not overridable, replaceable, exported or a copy), no
loader runs it, it does not state never, is not scalar or branching and is expanded where it promises a fact of its
result or is cold, its body can be copied (`movable`) and holds no assembly, whose text may name a symbol, and it
states always or measures under SMALL, or SHARED_SMALL where it is shared. what its body names is the offer's rule.
the extensions it names are written with its body, and the importer's inliner holds each caller to them (`unnamed`) as
this module's does

