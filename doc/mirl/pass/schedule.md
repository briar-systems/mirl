[mirl](../README.md) / [pass](README.md) / **schedule**

# mirl.pass.schedule

the schedule: tables of rows, and the one walk that checks them

a row names a pass and the rows to run after it when it changed something.
the passes of the table's own rows are its registered passes, and a
follow-up names one of them. a neutral row runs a
`Pass`, so it runs on every target. a family's row may run a `Lowering` as
well, so it runs only over the build the family opened, after the neutral
prefix. the two kinds of row are two types, so no row is ever handed a build
that may be absent.

Source: [`src/pass/schedule.mach`](../../../src/pass/schedule.mach)

Uses types from [`mirl.pass.cache`](cache.md).

| Type | | |
| :--- | :--- | :--- |
| [`Row`](#row) | `rec` | one row of the neutral schedule, which every target runs |
| [`LoweringRow`](#loweringrow) | `rec` | a family's own row of a lowering, which runs only over the build the family opened |
| [`Step`](#step) | `tag` | one row of a family's schedule, which runs after the neutral prefix over the build the family opened |

| Functions | |
| :--- | :--- |
| [`check_family`](#check_family) | check a family's run, the neutral prefix and the family's rows after it, as one table, and the analysis registry its passes read rows of |

---

## Types

### Row

```mach
pub rec Row {
    pass:      *Pass;
    after:     Slice[Row];
    clean:     *Slice[Row];
    optimised: bool;
}
```

one row of the neutral schedule, which every target runs

| Field | Type | |
| :--- | :--- | :--- |
| `pass` | `*Pass` | the pass, which reads the target and the selection alone |
| `after` | `Slice[Row]` | the rows run, in order, when it changed something, a function pass among them visiting only the functions it changed |
| `clean` | `*Slice[Row]` | the rows a module run may run over a scratch function of its own through its context (`mirl.pass.record.Clean`), each a function pass, with their follow-ups, as the inliner reads a callee as the code it becomes. nil for every other row |
| `optimised` | `bool` | when true, run a legalisation row only if optimisation is enabled or an individual optimisation pass is explicitly turned on |

### LoweringRow

```mach
pub rec LoweringRow {
    pass:  *Lowering;
    after: Slice[Step];
}
```

a family's own row of a lowering, which runs only over the build the
family opened

| Field | Type | |
| :--- | :--- | :--- |
| `pass` | `*Lowering` | the lowering |
| `after` | `Slice[Step]` | the rows run, in order, when it changed something, a function pass among them visiting only the functions it changed |

### Step

```mach
pub tag Step: u8 {
    unstated;
    row:      *Row;
    lowering: *LoweringRow;
}
```

one row of a family's schedule, which runs after the neutral prefix over the
build the family opened. a family runs a neutral row again by naming it

| Case | Payload | |
| :--- | :--- | :--- |
| `unstated` |  | nothing, a defect of the schedule |
| `row` | `*Row` | a row of a `Pass`: a neutral row the family runs again, or one of the family's own |
| `lowering` | `*LoweringRow` | the family's own row of a lowering |

## Functions

### check_family

```mach
pub fun check_family(prefix: Slice[Row], steps: Slice[Step], analyses: Slice[mirl.pass.cache.Row], listed: Slice[*Pass]) err[Error]
```

check a family's run, the neutral prefix and the family's rows after it, as
one table, and the analysis registry its passes read rows of

every row names a registered pass, every pass record is whole, and no pass
follows itself through its follow-ups, so a run of the schedule ends.

| Parameter | |
| :--- | :--- |
| `prefix` | the neutral rows the run starts with |
| `steps` | the family's rows |
| `analyses` | the analysis registry |
| `listed` | every optimisation pass a setting names |
| **returns** | ok, or the first defect |

