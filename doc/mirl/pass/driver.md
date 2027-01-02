[mirl](../README.md) / [pass](README.md) / **driver**

# mirl.pass.driver

the driver: one pass, one row or a whole schedule over a module

a pass that refuses aborts the run with its diagnostic and the module is
given up: the driver takes no mark of the module, so a refusing pass may leave its edits
in the function it was visiting.
the driver keeps the set of functions each pass changed: a function pass
changed each function whose visit said so, and a module pass each function
it marks and each one it added. after a pass, the cache settles the analyses
of the functions it changed (`cache.settle`): one whose row can update it
from the body's journal is brought up to date before it is read again, and
any other the change left behind is dropped. so a pass states nothing of the
analyses its edits reach. it reads only the analyses its record needs, the
rows those need with them, which the cache holds it to. the verifier runs
only in a checked run: on the module it is given before the first pass and
after every pass, and from the last legalisation of the plan on it holds the
module to the rules of legal code over the trees the structure analysis
holds. after a pass it walks the bodies of only the functions that pass
changed, beside the module's own facts, and every body after the last
legalisation. then the oblivious check runs over each changed function that
requires constant time, so a pass that left a secret where none may be is
named, but for a module given with one, which whoever ran the schedule
refuses as the source's. a row's follow-ups run over only the functions the
row's pass changed, as a function they did not reach is as the rows before
left it. an unchecked run verifies nothing, so a caller that reads a module
from text verifies it before handing it over.
a run asked for a report writes, once it has run, a line per function and
optimisation pass that changed it, in the order the passes ran: the pass's
name, the function's and, for a pass whose record counts what it does, the
count, as `vectorise loop_copy.copy_bytes 1`, each line written whole.

Source: [`src/pass/driver.mach`](../../../src/pass/driver.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Options`](#options) | `rec` | how a schedule is run |
| [`Driver`](#driver) | `rec` | a run in progress |

| Functions | |
| :--- | :--- |
| [`init`](#init) | a run over a module for a target and the selection it reads, with an empty cache over the analysis registry, before any legalisation |
| [`dnit`](#dnit) | give back the run's analyses |
| [`drive_family`](#drive_family) | run the neutral prefix and then a family's rows over a module, with the build the family opened for its target |

---

## Types

### Options

```mach
pub rec Options {
    optimise:  Optimise;
    checked:   bool;
    checks:    bool;
    floats:    Relaxations;
    stats:     opt[*Stats];
    warnings:  *std.collections.vector.Vector[Warning];
    remarks:   *std.collections.vector.Vector[Remark];
    applied:   *std.collections.vector.Vector[Applied];
    widenings: opt[*Widenings];
    report:    opt[*std.io.writer.Writer];
    folds:     opt[Folds];
    takes:     opt[Takes];
}
```

how a schedule is run

| Field | Type | |
| :--- | :--- | :--- |
| `optimise` | `Optimise` | whether the build optimises, and the passes it turns on or off one by one |
| `checked` | `bool` | verify the module before the first pass and after every pass, off for none |
| `checks` | `bool` | insert the run-time checks of what the source promises (`mirl.promise.CHECK`), which a debug build asks for and a release build does not |
| `floats` | `Relaxations` | the float relaxations the build permits, none for exact semantics |
| `stats` | `opt[*Stats]` | where the time of the passes, the lowerings and the verifier runs and the count of verifier runs are added, none for none |
| `warnings` | `*std.collections.vector.Vector[Warning]` | the list each pass appends the warnings it gives to, of this module alone, a warning of a call left kept only where the call still stands once the run is done (`answer`) |
| `remarks` | `*std.collections.vector.Vector[Remark]` | the list each pass appends the remarks it gives to, kept to what still holds once the run is done (`settle`), nil for none. a module with a function that requires its loops vectorised is remarked on all the same, into the run's own list where this is nil, since the requirement is checked by them |
| `applied` | `*std.collections.vector.Vector[Applied]` | the list each pass appends the optimizations it made to, for a build that asks for remarks, nil for none |
| `widenings` | `opt[*Widenings]` | the module's table of the selection each function stands on, which a function visit reads as its basis, none where every function stands on the run's |
| `report` | `opt[*std.io.writer.Writer]` | where the report of what each optimisation pass did to each function is written once the run is done, none for no report |
| `folds` | `opt[Folds]` | whether the family's code names an address in the memory operand of its access (`mirl.target.folding`), none where nothing is told |
| `takes` | `opt[Takes]` | whether it reads a vector from memory in the operation that reads it, told as `folds` is |

### Driver

```mach
pub rec Driver {
    m:       *Module;
    t:       *Target;
    basis:   opt[*Basis];
    cache:   Cache;
    options: Options;
    legal:   bool;
    family:  bool;
    changed: std.collections.vector.Vector[bool];
    whole:   bool;
    tally:   Tally;
    entries: std.collections.vector.Vector[Entry];
    clean:   *Slice[Row];
    held:    std.collections.vector.Vector[Remark];
    secret:  bool;
}
```

a run in progress

| Field | Type | |
| :--- | :--- | :--- |
| `m` | `*Module` | the module |
| `t` | `*Target` | the target |
| `basis` | `opt[*Basis]` | the selection the run reads, the build's when a family opened one and none otherwise |
| `cache` | `Cache` | the analyses of the module's functions |
| `options` | `Options` | how it runs |
| `legal` | `bool` | whether the run has reached the last legalisation of its plan, so the module is verified as legal code from that pass on |
| `family` | `bool` | whether the run has reached the family's rows of its plan |
| `changed` | `std.collections.vector.Vector[bool]` | a mark per function the running pass changed |
| `whole` | `bool` | whether the next verification walks every body, since no earlier one holds the bodies the pass did not mark |
| `tally` | `Tally` | what the running pass counted, where the run is asked for a report |
| `entries` | `std.collections.vector.Vector[Entry]` | the report's lines so far, in the order the passes ran |
| `clean` | `*Slice[Row]` | the cleanup rows of the row running (`Row.clean`), nil outside such a row |
| `held` | `std.collections.vector.Vector[Remark]` | the remarks of a run that requires them where the options ask for none (`Options.remarks`) |
| `secret` | `bool` | whether the module a checked run was given already held a secret where none may be, which is the source's and no pass's, so the passes are not held to leaving none |

## Functions

### init

```mach
pub fun init(m: *Module, t: *Target, basis: opt[*Basis], options: Options) res[Driver, Error]
```

a run over a module for a target and the selection it reads, with an empty
cache over the analysis registry, before any legalisation. every pass of
the run reads the selection through its context

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `t` | the target |
| `basis` | the selection, none for a build that reads none |
| `options` | what the run does beside its passes |
| **returns** | the run, or foreign when the basis was selected for another target, the one check that the selection every pass reads is the run's target's |

### dnit

```mach
pub fun dnit(d: *Driver) err[std.allocator.Error]
```

give back the run's analyses

### drive_family

```mach
pub fun drive_family(m: *Module, t: *Target, b: *Build, legal: Slice[Step], options: Options) err[Error]
```

run the neutral prefix and then a family's rows over a module, with the
build the family opened for its target

| Parameter | |
| :--- | :--- |
| `m` | the module, verified against the open rules before anything runs when the run is checked |
| `t` | the target the module is built for, the one the build was opened for |
| `b` | the build |
| `legal` | the family's rows, checked with the prefix when the run is checked |
| `options` | how it runs |
| **returns** | ok, or why the run failed |

