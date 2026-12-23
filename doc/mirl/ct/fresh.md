[mirl](../README.md) / [ct](README.md) / **fresh**

# mirl.ct.fresh

the stale rule's row: a function that requires constant time is refused when its own frame reads a slot no store
of it reaches first (`mirl.ct.fresh`), since its walk seeds no frame memory and would take that read as public

the rule judges the body where its frame accesses are final, which each family's plan states by where it runs the
row: last for a register family, and ahead of the structurizer for a family whose control is structured. every row
after it states that it keeps the frame accesses along every path a run takes (`mirl.pass.record.Frames`), which
the plan check holds (`mirl.pass.schedule`), so the verdict stands for the code the target emits. the structurizer
is such a row: the paths its dispatch adds are paths no run takes, which the rule must not judge, since it asks of
every path from the entry whether a read precedes every store. it changes nothing.

Source: [`src/ct/fresh.mach`](../../../src/ct/fresh.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `FRESH` | `Pass` | `Pass{...}` | the pass over each function, as the schedule runs it |

