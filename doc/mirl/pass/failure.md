[mirl](../README.md) / [pass](README.md) / **failure**

# mirl.pass.failure

why a run of the schedule stopped

Source: [`src/pass/failure.mach`](../../../src/pass/failure.mach)

Uses types from [`mirl.ct`](../ct.md), [`mirl.pass.refusal`](refusal.md), [`mirl.verify.failure`](../verify/failure.md).

| Type | | |
| :--- | :--- | :--- |
| [`Problem`](#problem) | `tag` | what a walk of the schedule found wrong with it |
| [`Defect`](#defect) | `rec` | a defect of the schedule |
| [`Refusal`](#refusal) | `rec` | a pass that refused, which gives up the run and may leave its edits in the function or module |
| [`Oblivious`](#oblivious) | `rec` | a function that requires constant time, which a pass left holding a secret where the oblivious check admits none, in a checked run |
| [`Unverified`](#unverified) | `rec` | a module the verifier refused after a pass |
| [`Error`](#error) | `tag` | why a run of the schedule failed |

---

## Types

### Problem

```mach
pub tag Problem: u8 {
    unnamed;
    unscoped;
    renamed;
    unregistered;
    cycle;
    needs;
    analysis: u32;
    unlisted;
    listed;
    unkept;
    judged;
    whole;
}
```

what a walk of the schedule found wrong with it

| Case | Payload | |
| :--- | :--- | :--- |
| `unnamed` |  | a row with no pass, or a pass with no name |
| `unscoped` |  | a pass with no visit or run to call |
| `renamed` |  | two different pass records with one name |
| `unregistered` |  | a follow-up whose pass has no row of its own |
| `cycle` |  | a pass that follows itself through its follow-ups |
| `needs` |  | a pass that reads an analysis no registry row declares |
| `analysis` | `u32` | a registry row that needs itself or a row after it, or a registry too large for a set to hold |
| `unlisted` |  | an optimisation pass the list of them a setting names does not hold |
| `listed` |  | more optimisation passes than a setting can name |
| `unkept` |  | a row the plan runs after the stale rule's row that does not state it keeps the frame accesses |
| `judged` |  | the stale rule's row a second time, or as a follow-up |
| `whole` |  | a cleanup row (`mirl.pass.schedule.Row.clean`) whose pass runs over the whole module |

### Defect

```mach
pub rec Defect {
    pass:    str;
    problem: Problem;
}
```

a defect of the schedule

| Field | Type | |
| :--- | :--- | :--- |
| `pass` | `str` | the name of the pass it was found at, nil when it has none |
| `problem` | `Problem` | what is wrong |

### Refusal

```mach
pub rec Refusal {
    pass:     str;
    function: opt[Function];
    why:      mirl.pass.refusal.Error;
}
```

a pass that refused, which gives up the run and may leave its edits in the
function or module

| Field | Type | |
| :--- | :--- | :--- |
| `pass` | `str` | the pass's name |
| `function` | `opt[Function]` | the function it refused, none for a pass over the whole module |
| `why` | `mirl.pass.refusal.Error` | why |

### Oblivious

```mach
pub rec Oblivious {
    pass:    str;
    refused: mirl.ct.Refused;
}
```

a function that requires constant time, which a pass left holding a secret where the oblivious check admits
none, in a checked run

| Field | Type | |
| :--- | :--- | :--- |
| `pass` | `str` | the name of the pass that left it so |
| `refused` | `mirl.ct.Refused` | what the check found |

### Unverified

```mach
pub rec Unverified {
    pass:  str;
    error: mirl.verify.failure.Error;
}
```

a module the verifier refused after a pass

| Field | Type | |
| :--- | :--- | :--- |
| `pass` | `str` | the name of the pass that left it so |
| `error` | `mirl.verify.failure.Error` | the verifier's answer |

### Error

```mach
pub tag Error: u8 {
    schedule: Defect;
    input:    mirl.verify.failure.Failure;
    foreign;
    refused:      Refusal;
    unverified:   Unverified;
    oblivious:    Oblivious;
    unvectorised: Remark;
    alloc:        std.allocator.Error;
    report:       std.io.writer.WriteError;
}
```

why a run of the schedule failed

| Case | Payload | |
| :--- | :--- | :--- |
| `schedule` | `Defect` | the schedule is malformed, and nothing ran |
| `input` | `mirl.verify.failure.Failure` | the module given breaks a rule of the verifier, and nothing ran |
| `foreign` |  | the selection given was made for another target than the run's, and nothing ran |
| `refused` | `Refusal` | a pass refused |
| `unverified` | `Unverified` | the verifier refused the module after a pass |
| `oblivious` | `Oblivious` | a pass left a constant-time function holding a secret, in a checked run |
| `unvectorised` | `Remark` | a function that requires its loops vectorised (`mirl.ir.function.Vectorising.required`) holds one the run left scalar, the vectoriser's remark on it saying why, after the run |
| `alloc` | `std.allocator.Error` | the allocator refused the run's own storage |
| `report` | `std.io.writer.WriteError` | the report of what the passes did was not written, after the run |

