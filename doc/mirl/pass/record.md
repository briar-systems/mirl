[mirl](../README.md) / [pass](README.md) / **record**

# mirl.pass.record

the pass record: what every pass declares of itself, once, in its own module

a function pass is a visit to one function that answers whether it changed
it, and the driver walks the module for it. a module pass runs over the
whole module. a pass reads the target's declarations and never its name.

a pass is one of two kinds by its type. a `Pass` reads the target and the
selection, if a family opened one, so any row may run it. a `Lowering`
reads the build its family opened as well, so only a family's rows run it
and it is never given a build that may be absent.

Source: [`src/pass/record.mach`](../../../src/pass/record.mach)

Uses types from [`mirl.pass.refusal`](refusal.md).

| Type | | |
| :--- | :--- | :--- |
| [`Kind`](#kind) | `tag` | whether a pass optimises or legalises |
| [`Time`](#time) | `tag` | whether a pass keeps a function's constant-time requirement |
| [`Frames`](#frames) | `tag` | what a pass states of the frame accesses of a function it changes, which the plan check reads (`mirl.pass.schedule`): the stale rule's row judges the frame accesses of a body as final, so every row a plan runs after it must keep them |
| [`Context`](#context) | `rec` | what a run of a pass reads |
| [`Clean`](#clean) | `rec` | the cleanup a module run may ask of the driver: the rows its row states (`mirl.pass.schedule.Row.clean`), run over one function the run made and erases after, under the selection of the function it stands for, with nothing counted or marked, so the run reads that function as those rows leave it while the module's own rows never see it |
| [`Cleans`](#cleans) | `def` | a run of the cleanup rows over a scratch function, under the selection a function of the module stands on |
| [`Tally`](#tally) | `rec` | what the running pass counted of what it did to each function, the count its record's `counts` names, for the report a build asks for |
| [`Unit`](#unit) | `rec` | the one function a visit is given |
| [`Changed`](#changed) | `rec` | the functions a run over the whole module changed: one mark per function the module held when the run began, which the run sets for each function whose body, signature, linkage or any fact a pass or the verifier reads of it the run changed, or whose meaning changed with a constant or global it reads |
| [`Visit`](#visit) | `def` | a visit to one function, true when it changed it |
| [`Run`](#run) | `def` | a run over the whole module, true when it changed it, marking every function it changed |
| [`Lower`](#lower) | `def` | a lowering's visit to one function, given the build, true when it changed it |
| [`LowerAll`](#lowerall) | `def` | a lowering's run over the whole module, given the build, true when it changed it, marking every function it changed |
| [`Ground`](#ground) | `rec` | what a pass's choice reads: the target's declarations, the build's selection, which every condition is read against, and the float relaxations the build permits |
| [`Applies`](#applies) | `def` | whether a pass applies to a build, from the target's declarations and the build's selection |
| [`Scope`](#scope) | `tag` | what a pass works on |
| [`Staged`](#staged) | `rec` | a lowering that readies the module once and then visits each function, so what its visits rely on the module holding is made by the same record and no schedule can run one without the other |
| [`Lowered`](#lowered) | `tag` | what a lowering works on, each given the build |
| [`Record`](#record) | `rec` | one pass of either kind, the kind its scope's type |
| [`Pass`](#pass) | `def` | a pass that reads the target and the selection alone, which a neutral row and a family's row may both run |
| [`Lowering`](#lowering) | `def` | a pass that reads the build, which only a family's rows run |

| Functions | |
| :--- | :--- |
| [`clean`](#clean-1) | run the cleanup rows over scratch function `f`, under the selection `like` stands on |
| [`did`](#did) | add `n` to what the running pass did to function `f`, as many of what its record's `counts` names |
| [`remarking`](#remarking) | whether the build asks for remarks, so a pass looks for what it would give one of |
| [`remarked`](#remarked) | give remark `r`, replacing the previous decision at this instruction |
| [`applied`](#applied) | say that an optimization was made |
| [`withdrawn`](#withdrawn) | take back the decision that `missed` was missed at instruction `i` of function `f`, as the optimization was made there after all |
| [`changed`](#changed-1) | mark function `f` as one the run changed |
| [`applies`](#applies-1) | whether a pass applies to a build on this ground |
| [`touches`](#touches) | whether the pass of a run may rewrite a function: one with a body that does not require constant time when the pass may break it |

---

## Types

### Kind

```mach
pub tag Kind: u8 {
    optimise;
    legalise;
}
```

whether a pass optimises or legalises

| Case | Payload | |
| :--- | :--- | :--- |
| `optimise` |  | it improves the code, and runs when the build optimises or names it on, never when it names it off |
| `legalise` |  | it rewrites what the target cannot do, and runs whatever the build's setting |

### Time

```mach
pub tag Time: u8 {
    breaks;
    keeps;
    guards;
}
```

whether a pass keeps a function's constant-time requirement

| Case | Payload | |
| :--- | :--- | :--- |
| `breaks` |  | it may branch on a value or otherwise change how long the code takes, so every function that requires constant time is skipped |
| `keeps` |  | it never changes how long the code takes |
| `guards` |  | it changes how long the code takes, and in a function that requires constant time makes only what that function's proof accepts: no branch on a secret, no access stated other than what it replaces, and only operations the target times for the function as it reads them through the function's requirement. the pass decides each change itself, so the driver runs it everywhere |

### Frames

```mach
pub tag Frames: u8 {
    unstated;
    kept;
    judged;
}
```

what a pass states of the frame accesses of a function it changes, which the plan check reads
(`mirl.pass.schedule`): the stale rule's row judges the frame accesses of a body as final, so every row a plan
runs after it must keep them

| Case | Payload | |
| :--- | :--- | :--- |
| `unstated` |  | nothing, so no plan runs it after the stale rule's row |
| `kept` |  | it adds no access to a frame slot, drops none and reorders none along any path a run takes, and every path of its output a run takes is a path of its input. it may copy an access onto a copy of a block, and a path of its output no run takes may join accesses of paths that never meet |
| `judged` |  | it judges the frame accesses of the body as final, the stale rule's row (`mirl.ct.fresh.FRESH`) |

### Context

```mach
pub rec Context {
    m:        *Module;
    t:        *Target;
    basis:    opt[*Basis];
    build:    opt[*Basis];
    cache:    *Cache;
    time:     Time;
    floats:   Relaxations;
    warnings: *std.collections.vector.Vector[Warning];
    remarks:  *std.collections.vector.Vector[Remark];
    applied:  *std.collections.vector.Vector[Applied];
    tally:    *Tally;
    clean:    opt[Clean];
    folds:    opt[Folds];
    takes:    opt[Takes];
    family:   bool;
}
```

what a run of a pass reads

| Field | Type | |
| :--- | :--- | :--- |
| `m` | `*Module` | the module |
| `t` | `*Target` | the target, for its declarations and data layout |
| `basis` | `opt[*Basis]` | the selection the run reads, none when no family opened a build: in a function visit the visited function's, the build's widened by the extensions it names (`mirl.target.widening`), and in a module run the build's. every extension condition is read against it |
| `build` | `opt[*Basis]` | the build's selection, which every function a pass adds stands on, as a helper it delivers, so what is made for one reads it |
| `cache` | `*Cache` | the analyses of the module's functions, of which the pass being run reads only those it needs |
| `time` | `Time` | whether the pass being run keeps a constant-time requirement |
| `floats` | `Relaxations` | the float relaxations the build permits, none for exact semantics |
| `warnings` | `*std.collections.vector.Vector[Warning]` | the list a pass appends the warnings it gives to |
| `remarks` | `*std.collections.vector.Vector[Remark]` | the list a pass appends the remarks it gives to (`remarked`), nil where the build asks for none. no pass reads it |
| `applied` | `*std.collections.vector.Vector[Applied]` | the list a pass appends what it made to (`applied`), nil where the build asks for no remarks |
| `tally` | `*Tally` | where a pass that counts what it does adds its counts (`did`), nil where the build asks for no report |
| `clean` | `opt[Clean]` | the cleanup the row of a module run states for scratch functions (`Clean`), none for any other run |
| `folds` | `opt[Folds]` | whether the family's code names an address in the memory operand of its access (`mirl.target.folding`), none where nothing is told |
| `takes` | `opt[Takes]` | whether it reads a vector from memory in the operation that reads it, told as `folds` is |
| `family` | `bool` | whether the run is past the neutral rows and in the family's own, whose legalisations leave only what the target computes as it stands |

### Clean

```mach
pub rec Clean {
    ctx: ptr;
    run: Cleans;
}
```

the cleanup a module run may ask of the driver: the rows its row states (`mirl.pass.schedule.Row.clean`), run over
one function the run made and erases after, under the selection of the function it stands for, with nothing counted
or marked, so the run reads that function as those rows leave it while the module's own rows never see it

| Field | Type | |
| :--- | :--- | :--- |
| `ctx` | `ptr` | the driver's |
| `run` | `Cleans` | run the rows over the first function, under the selection the second stands on |

### Cleans

```mach
pub def Cleans: fun(ptr, Function, Function) err[mirl.pass.refusal.Error]
```

a run of the cleanup rows over a scratch function, under the selection a function of the module stands on

### Tally

```mach
pub rec Tally {
    counts: std.collections.vector.Vector[u64];
}
```

what the running pass counted of what it did to each function, the count its
record's `counts` names, for the report a build asks for

| Field | Type | |
| :--- | :--- | :--- |
| `counts` | `std.collections.vector.Vector[u64]` | by function, one per function the module held when the pass began |

### Unit

```mach
pub rec Unit {
    context: *Context;
    f:       Function;
}
```

the one function a visit is given

| Field | Type | |
| :--- | :--- | :--- |
| `context` | `*Context` | the run |
| `f` | `Function` | the function |

### Changed

```mach
pub rec Changed {
    marks: Slice[bool];
}
```

the functions a run over the whole module changed: one mark per function the module held when the run
began, which the run sets for each function whose body, signature, linkage or any fact a pass or the
verifier reads of it the run changed, or whose meaning changed with a constant or global it reads. a function
the run added is changed whether or not it is marked

| Field | Type | |
| :--- | :--- | :--- |
| `marks` | `Slice[bool]` | the marks, all clear when the run begins |

### Visit

```mach
pub def Visit: fun(*Unit) res[bool, mirl.pass.refusal.Error]
```

a visit to one function, true when it changed it

### Run

```mach
pub def Run: fun(*Context, *Changed) res[bool, mirl.pass.refusal.Error]
```

a run over the whole module, true when it changed it, marking every function it changed

### Lower

```mach
pub def Lower: fun(*Unit, *Build) res[bool, mirl.pass.refusal.Error]
```

a lowering's visit to one function, given the build, true when it changed it

### LowerAll

```mach
pub def LowerAll: fun(*Context, *Build, *Changed) res[bool, mirl.pass.refusal.Error]
```

a lowering's run over the whole module, given the build, true when it changed it, marking every function it
changed

### Ground

```mach
pub rec Ground {
    t:      *Target;
    basis:  opt[*Basis];
    floats: Relaxations;
    checks: bool;
}
```

what a pass's choice reads: the target's declarations, the build's
selection, which every condition is read against, and the float
relaxations the build permits

| Field | Type | |
| :--- | :--- | :--- |
| `t` | `*Target` | the target |
| `basis` | `opt[*Basis]` | the build's selection, none when no family opened a build |
| `floats` | `Relaxations` | the float relaxations the build permits, none for exact semantics |
| `checks` | `bool` | the build asks for run-time checks of what its source promises (`mirl.promise.CHECK`) |

### Applies

```mach
pub def Applies: fun(*Ground) bool
```

whether a pass applies to a build, from the target's declarations and the
build's selection

### Scope

```mach
pub tag Scope: u8 {
    unstated;
    function: Visit;
    module:   Run;
    machine;
}
```

what a pass works on

| Case | Payload | |
| :--- | :--- | :--- |
| `unstated` |  | nothing, a defect of the record |
| `function` | `Visit` | one function at a time, by this visit |
| `module` | `Run` | the whole module, by this run |
| `machine` |  | a step of the register machine back end, which `mirl.machine.compile` runs where the setting has it run and no schedule holds |

### Staged

```mach
pub rec Staged {
    ready: LowerAll;
    visit: Lower;
}
```

a lowering that readies the module once and then visits each function, so what its visits rely on the module
holding is made by the same record and no schedule can run one without the other

| Field | Type | |
| :--- | :--- | :--- |
| `ready` | `LowerAll` | the run over the whole module, which may add functions the visits then reach |
| `visit` | `Lower` | the visit to one function |

### Lowered

```mach
pub tag Lowered: u8 {
    unstated;
    function: Lower;
    module:   LowerAll;
    staged:   Staged;
}
```

what a lowering works on, each given the build

| Case | Payload | |
| :--- | :--- | :--- |
| `unstated` |  | nothing, a defect of the record |
| `function` | `Lower` | one function at a time, by this visit |
| `module` | `LowerAll` | the whole module, by this run |
| `staged` | `Staged` | the whole module once, then one function at a time |

### Record

```mach
pub rec Record[S] {
    name:    str;
    kind:    Kind;
    scope:   S;
    needs:   Set;
    time:    Time;
    applies: Applies;
    counts:  str;
    frames:  Frames;
}
```

one pass of either kind, the kind its scope's type

| Field | Type | |
| :--- | :--- | :--- |
| `name` | `str` | its name, unique among the passes of a schedule |
| `kind` | `Kind` | whether it optimises or legalises |
| `scope` | `S` | what it works on, a `Scope` or a `Lowered` |
| `needs` | `Set` | the analyses it reads, which the schedule closes over the rows each needs. the cache refuses it any other |
| `time` | `Time` | whether it keeps a constant-time requirement |
| `applies` | `Applies` | the builds it applies to, from the target's declarations and the build's selection, nil for every build. a legalisation applies where the build lacks what it rewrites |
| `counts` | `str` | what the count the report gives of each function it changed counts, which it adds with `did`, as "loops vectorised", nil for a pass that counts nothing |
| `frames` | `Frames` | what it states of the frame accesses of a function it changes |

### Pass

```mach
pub def Pass: Record[Scope]
```

a pass that reads the target and the selection alone, which a neutral row
and a family's row may both run

### Lowering

```mach
pub def Lowering: Record[Lowered]
```

a pass that reads the build, which only a family's rows run

## Functions

### clean

```mach
pub fun clean(c: *Clean, f: Function, like: Function) err[mirl.pass.refusal.Error]
```

run the cleanup rows over scratch function `f`, under the selection `like` stands on

### did

```mach
pub fun did(c: *Context, f: Function, n: u64)
```

add `n` to what the running pass did to function `f`, as many of what its
record's `counts` names. nothing where the build asks for no report

### remarking

```mach
pub fun remarking(c: *Context) bool
```

whether the build asks for remarks, so a pass looks for what it would give one of. a pass asks this before it
spends anything on a remark, so a build that asks for none pays nothing

### remarked

```mach
pub fun remarked(c: *Context, r: Remark) err[std.allocator.Error]
```

give remark `r`, replacing the previous decision at this instruction.
nothing where the build asks for none

### applied

```mach
pub fun applied(c: *Context, a: Applied) err[std.allocator.Error]
```

say that an optimization was made. nothing where the build asks for no remarks

### withdrawn

```mach
pub fun withdrawn(c: *Context, missed: Missed, f: Function, i: Instruction)
```

take back the decision that `missed` was missed at instruction `i` of function `f`, as the optimization was made
there after all. nothing where there is none

### changed

```mach
pub fun changed(c: *Changed, f: Function)
```

mark function `f` as one the run changed

### applies

```mach
pub fun applies[S](p: *Record[S], g: *Ground) bool
```

whether a pass applies to a build on this ground

### touches

```mach
pub fun touches(c: *Context, f: Function) bool
```

whether the pass of a run may rewrite a function: one with a body that
does not require constant time when the pass may break it. a module pass
asks this of every function it rewrites

