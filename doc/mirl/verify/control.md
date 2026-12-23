[mirl](../README.md) / [verify](README.md) / **control**

# mirl.verify.control

the structured control rule: past legalisation on a target that declares
structured control, every function is the tree of regions its structure
analysis holds, and the tree keeps the rules of structured control

the rules are stated here from what the tree means, apart from the finder
that builds it, so a flaw the finder misses is refused here. a selection or
a loop is a construct whose header strictly dominates its merge, and no
block is the merge or the continue target of two constructs. each region of
a sequence goes on to the next, and the last one ends at the merge of the
construct around it, by a break to the innermost loop's merge, by a
continue to its continue target, or by leaving the function. a selection's
arms start at its header's edges in order, a loop's body at its header and
its continue sequence at its continue target, and a loop is entered back by
exactly one edge, from that target. every block the entry reaches is in
exactly one region, so every edge is one the tree allows: a construct is
entered only at its header and left only to its merge, a break or a
continue.

Source: [`src/verify/control.mach`](../../../src/verify/control.mach)

| Functions | |
| :--- | :--- |
| [`structured`](#structured) | past legalisation on a target that declares structured control, every function with a body is the structured tree its structure analysis holds |

---

## Functions

### structured

```mach
pub fun structured(run: *Run) err[Error]
```

past legalisation on a target that declares structured control, every
function with a body is the structured tree its structure analysis holds

