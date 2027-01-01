[mirl](../README.md) / [opt](README.md) / **inline**

# mirl.opt.inline

call selection and expansion

Source: [`src/opt/inline.mach`](../../../src/opt/inline.mach)

Uses types from [`mirl.pass.refusal`](../pass/refusal.md).

| Functions | |
| :--- | :--- |
| [`offered`](#offered) | whether another module's inliner may read the body of `f` (`mirl.opt.offer`): `f` is defined here and is no available copy, its binding is seen by other objects and stands alone (not overridable, replaceable, exported or a copy), no loader runs it, it does not state never, is not scalar or branching and is expanded where it promises a fact of its result or is cold, its body can be copied (`movable`) and holds no assembly, whose text may name a symbol, and it states always or measures under OFFERED, or OFFERED_SHARED where it is shared |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `INLINE` | `Pass` | `Pass{...}` | the pass: it rewrites callers |
| `GIVES` | `usize` | `12` | the instructions one run of an expanded call gives back, which its copy may add for each run the call is expected to have (`mirl.opt.inline.runs`): the call, the moves of what it passes, the return, the registers saved around it, and what the caller then works out once |

## Functions

### offered

```mach
pub fun offered(m: *Module, f: Function) res[bool, mirl.pass.refusal.Error]
```

whether another module's inliner may read the body of `f` (`mirl.opt.offer`): `f` is defined here and is no available
copy, its binding is seen by other objects and stands alone (not overridable, replaceable, exported or a copy), no
loader runs it, it does not state never, is not scalar or branching and is expanded where it promises a fact of its
result or is cold, its body can be copied (`movable`) and holds no assembly, whose text may name a symbol, and it
states always or measures under OFFERED, or OFFERED_SHARED where it is shared. what its body names is the offer's rule.
the extensions it names are written with its body, and the importer's inliner holds each caller to them (`unnamed`) as
this module's does

