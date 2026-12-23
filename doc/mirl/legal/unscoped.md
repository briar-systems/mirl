[mirl](../README.md) / [legal](README.md) / **unscoped**

# mirl.legal.unscoped

the markers of where a slot's storage begins and ends erased, for a family
whose frames give every slot storage of its own

`slot.begin` and `slot.end` state where a local's storage lasts, which the
sharing of frame slots reads (`mirl.machine.frame.share`). a family that
never lays two slots in one storage has no reader of them, and erases them
after the last of its rows that may make one (a legalisation may, as the
aggregates one does for the slot of a large value), so the rows after it
and its emitter meet none, and every row before it carries them as a
register family's does.
erasing a marker changes no access, so the pass keeps constant time.

Source: [`src/legal/unscoped.mach`](../../../src/legal/unscoped.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `UNSCOPED` | `Pass` | `Pass{...}` | the lowering over each function |

