[mirl](../README.md) / [pass](README.md) / **pipeline**

# mirl.pass.pipeline

the choice of a pipeline: the rows of a schedule a build and its setting run

the choice reads the target's declarations, the build's selection and its setting, and
nothing else of either, so two builds that declare and select the same run
the same pipeline.

Source: [`src/pass/pipeline.mach`](../../../src/pass/pipeline.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Taken`](#taken) | `tag` | one row a run takes, of either table |

| Functions | |
| :--- | :--- |
| [`selected`](#selected) | whether a neutral row runs for a build on this ground under its setting: a legalisation always (unless marked `optimised`, which runs only when optimisation or an explicit optimisation pass is enabled) and an optimisation as the setting says, each only where it applies |
| [`stepped`](#stepped) | whether a family's row runs for a build on this ground under its setting |
| [`legalises`](#legalises) | whether a row a run takes legalises |
| [`choose`](#choose) | the rows a build on this ground runs under its setting, in order: the neutral rows, then the family's rows after them |

---

## Types

### Taken

```mach
pub tag Taken: u8 {
    row:  *Row;
    step: Step;
}
```

one row a run takes, of either table

## Functions

### selected

```mach
pub fun selected(row: *Row, g: *Ground, o: *Optimise) bool
```

whether a neutral row runs for a build on this ground under its setting: a legalisation always
(unless marked `optimised`, which runs only when optimisation or an explicit optimisation pass
is enabled) and an optimisation as the setting says, each only where it applies. an optimisation
the list of them does not hold never runs, which the schedule's check refuses before any row is
chosen

### stepped

```mach
pub fun stepped(step: Step, g: *Ground, o: *Optimise) bool
```

whether a family's row runs for a build on this ground under its setting. a lowering is never an
optimisation, which the schedule's check holds

### legalises

```mach
pub fun legalises(t: Taken) bool
```

whether a row a run takes legalises

### choose

```mach
pub fun choose(a: *std.allocator.Allocator, rows: Slice[Row], steps: Slice[Step], g: *Ground, o: *Optimise) res[std.collections.vector.Vector[Taken], std.allocator.Error]
```

the rows a build on this ground runs under its setting, in order: the neutral
rows, then the family's rows after them

| Parameter | |
| :--- | :--- |
| `a` | the allocator the list takes |
| `rows` | the neutral rows |
| `steps` | the family's rows, none for a neutral run |
| `g` | the target's declarations and the build's selection |
| `o` | whether the build optimises, and the passes it names |
| **returns** | the rows, or the allocator's refusal |

