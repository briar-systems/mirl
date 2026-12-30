[mirl](../../../README.md) / [machine](../../README.md) / [select](../README.md) / [engine](README.md) / **metadata**

# mirl.machine.select.engine.metadata

carrying what the ir states beside its instructions into the machine form, its variables' locations above all, and
refusing the accesses and naked bodies the target cannot make as stated

Source: [`src/machine/select/engine/metadata.mach`](../../../../../src/machine/select/engine/metadata.mach)

| Functions | |
| :--- | :--- |
| [`place_points`](#place_points) | each ir record a machine record before the first machine instruction made for the ir instruction it stood before, or for the next one of its block that made any, and none for the records no instruction after them made anything for |
| [`place_homed`](#place_homed) | state on the function where the last of its own parameters bound to storage is declared (`mf.Function.homed`) |
| [`bare`](#bare) | refuse a naked function whose body is more than inline blocks that bind nothing and the terminator that ends it, since it has no frame to hold a value in |
| [`aligned`](#aligned) | on a target that does not carry out a scalar access below its type's own alignment, refuse a load or store that states one, naming its type, never making an access that may trap |

---

## Functions

### place_points

```mach
pub fun place_points(st: *State, stale: *std.collections.vector.Vector[bool]) err[*Error]
```

each ir record a machine record before the first machine instruction made
for the ir instruction it stood before, or for the next one of its block
that made any, and none for the records no instruction after them made
anything for

| Parameter | |
| :--- | :--- |
| `st` | the selection |
| `stale` | per ir record, whether a shared register may have changed, empty where none can |
| **returns** | ok, or why a record could not be placed |

### place_homed

```mach
pub fun place_homed(st: *State)
```

state on the function where the last of its own parameters bound to storage is declared (`mf.Function.homed`)

### bare

```mach
pub fun bare(st: *State) err[*Error]
```

refuse a naked function whose body is more than inline blocks that bind
nothing and the terminator that ends it, since it has no frame to hold a value in

### aligned

```mach
pub fun aligned(st: *State) err[*Error]
```

on a target that does not carry out a scalar access below its type's own
alignment, refuse a load or store that states one, naming its type, never
making an access that may trap

