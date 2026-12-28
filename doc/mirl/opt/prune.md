[mirl](../README.md) / [opt](README.md) / **prune**

# mirl.opt.prune

the end of functions nothing names: each function only its own object's references keep
(`mirl.ir.linkage.object_kept`) that no reference of the unit names any more is erased (`module.erase_function`),
before any later pass reads it. that is a unit function, which only its own unit names, and a merged definition no
image exports, which every object naming it holds a copy of (mink.model.merged), so an object that no longer names
it needs none

the inliner runs before it, so such a function whose calls were all expanded, as the one call the one-call rule
expands, goes here and is never selected, allocated or emitted, where without the mark every unit would compile it
and the link would drop it. the end of available bodies runs before it too, so a reference only an imported copy
made is gone. what names a function is the unit's references to it (`mirl.pass.analysis.named`), and one erased
takes its own references away, so such a function only an erased one named goes in the same run. a recursion nothing
else names is erased whole only where it is one function: a group of functions naming each other keeps itself. a
function the loader runs, one carrying a target family's attributes and one an inline block's text may name are held
and never erased. the pass runs whatever the build's setting, since nothing it erases can run.

it changes no body that runs, so it keeps constant time. cost: one count of what names each function, and per
function erased one walk of its body and the release of its storage.

Source: [`src/opt/prune.mach`](../../../src/opt/prune.mach)

| Functions | |
| :--- | :--- |
| [`erasable`](#erasable) | whether `f` of module m may be erased once nothing names it: a function with a body of its own that only its own object's references keep (`linkage.object_kept`) |
| [`unkept`](#unkept) | push onto `out`, empty, the functions of module m nothing keeps, as the module stands: each erasable one no reference names, and each one only those before it name |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `PRUNE` | `Pass` | `Pass{...}` | the pass: an erased function's analyses go with its mark |

## Functions

### erasable

```mach
pub fun erasable(m: *Module, f: Function) bool
```

whether `f` of module m may be erased once nothing names it: a function with a body of its own that only its own
object's references keep (`linkage.object_kept`)

### unkept

```mach
pub fun unkept(m: *Module, out: *std.collections.vector.Vector[Function]) err[std.allocator.Error]
```

push onto `out`, empty, the functions of module m nothing keeps, as the module stands: each erasable one no reference
names, and each one only those before it name. a body that is a copy of another module's definition
(`FunctionData.available`) names nothing, since it is dropped before this pass runs, so a reader ahead of that finds
what this pass will erase

