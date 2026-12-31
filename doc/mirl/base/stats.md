[mirl](../README.md) / [base](README.md) / **stats**

# mirl.base.stats

per-stage timings and counts of one compilation

a compilation handed a sink fills it as it runs: the nanoseconds each stage
took on std's monotonic clock, summed over every run of the stage, and what
mirl counts on the way. every time and count is a u64, as masc's stats are, so
masc's layout and encoding times read beside these on the one clock. one
handed none reads no clock and counts nothing, so every helper here returns
at once on an absent sink. mirl owns the clock reads, so a caller never
times mirl's internals itself. a refused clock read is kept, the first one
alone, and the stage it would have timed adds nothing.

the stages, in the order a compilation runs them

Source: [`src/base/stats.mach`](../../../src/base/stats.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Stage`](#stage) | `tag` | a stage of a compilation, as the header lists them |
| [`Progress`](#progress) | `rec` | the hooks a compilation calls as it runs, each on the thread the compilation runs on and in the order its events happen |
| [`Timings`](#timings) | `rec` | optional per-pass and per-machine-stage timing hooks, each called on the compilation's thread with the step's name and the nanoseconds it took |
| [`Stats`](#stats) | `rec` | the stats of one compilation |

| Functions | |
| :--- | :--- |
| [`index`](#index) | a stage's place in the header's order, from 0, as a reader indexes a row per stage |
| [`make`](#make) | stats with nothing timed or counted yet |
| [`start`](#start) | the start of a timed stage |
| [`start_detail`](#start_detail) | the start of a detailed sub-step timing, reading no clock unless `timings` is attached |
| [`stop`](#stop) | the end of a timed stage, which adds the time since its start to the stage |
| [`stop_pass`](#stop_pass) | the end of a timed pass or lowering, adding its duration to stage `k` and reporting it to `timings.pass` when attached, in one clock read |
| [`stop_share`](#stop_share) | the end of frame slot sharing inside `alloc`, adding its duration to `share` and reporting `"share"` to `timings.machine` when attached, in one clock read |
| [`stop_machine`](#stop_machine) | the end of a detailed machine sub-step, reporting it to `timings.machine` when attached without adding to any stage total |
| [`lap_took`](#lap_took) | the end of a timed stage that starts the next, as one clock read: adds the time since its start to the stage and to `took`, as an item counts its own part of a stage, and gives the instant the next stage starts at |
| [`lap_step`](#lap_step) | the end of a timed machine step that starts the next, as one clock read: matches `lap_took` and also reports `name` to `timings.machine` when attached |
| [`opened`](#opened) | a stage opens, with how many items it is known to finish one by one, 0 for a stage that works whole |
| [`grew`](#grew) | an open stage learns of `more` items it will finish |
| [`begun`](#begun) | an item starts its part of an open stage |
| [`finished`](#finished) | an item's part of an open stage is done, after `ns` nanoseconds in it |
| [`closed`](#closed) | a stage closed, its time and counts final |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `STAGE_COUNT` | `usize` | `7` | how many stages there are |

## Types

### Stage

```mach
pub tag Stage: u8 {
    lower;
    verify;
    passes;
    select;
    alloc;
    frame;
    emit;
}
```

a stage of a compilation, as the header lists them

### Progress

```mach
pub rec Progress {
    ctx:      ptr;
    opened:   fun(ptr, Stage, u32);
    grew:     fun(ptr, Stage, u32);
    begun:    fun(ptr, Stage, View);
    finished: fun(ptr, Stage, View, u64);
    closed:   fun(ptr, Stage);
}
```

the hooks a compilation calls as it runs, each on the thread the compilation
runs on and in the order its events happen. a stage that refuses is never
closed, and stages that close together close in the header's order

| Field | Type | |
| :--- | :--- | :--- |
| `ctx` | `ptr` | what each hook is handed back |
| `opened` | `fun(ptr, Stage, u32)` | a stage opens, with how many items it is known to finish one by one, 0 for a stage that works whole |
| `grew` | `fun(ptr, Stage, u32)` | an open stage learns of more items it will finish, by how many, as a register machine learns which probe routines its frames call |
| `begun` | `fun(ptr, Stage, View)` | an item starts its part of an open stage, named by its symbol |
| `finished` | `fun(ptr, Stage, View, u64)` | that item's part is done, with the nanoseconds it took in the stage |
| `closed` | `fun(ptr, Stage)` | a stage closed, its time and counts in the stats final |

### Timings

```mach
pub rec Timings {
    ctx:     ptr;
    pass:    fun(ptr, str, u64);
    machine: fun(ptr, str, u64);
}
```

optional per-pass and per-machine-stage timing hooks, each called on the
compilation's thread with the step's name and the nanoseconds it took. none
costs nothing beyond a tag check

| Field | Type | |
| :--- | :--- | :--- |
| `ctx` | `ptr` | what each hook is handed back |
| `pass` | `fun(ptr, str, u64)` | a pass or lowering of the schedule ran |
| `machine` | `fun(ptr, str, u64)` | a step of the register machine's stages ran, or a sub-step inside one such as `allocate` or `share` |

### Stats

```mach
pub rec Stats {
    lower:        u64;
    verify:       u64;
    passes:       u64;
    select:       u64;
    alloc:        u64;
    share:        u64;
    frame:        u64;
    emit:         u64;
    verified:     u64;
    functions:    u64;
    instructions: u64;
    selected:     u64;
    allocated:    u64;
    rounds:       u64;
    masc:         masc.build.stats.Stats;
    clock:        opt[std.io.error.Error];
    analysis:     *std.io.writer.Writer;
    progress:     opt[*Progress];
    timings:      opt[*Timings];
}
```

the stats of one compilation

| Field | Type | |
| :--- | :--- | :--- |
| `lower` | `u64` | nanoseconds in the family's lowering rows |
| `verify` | `u64` | nanoseconds in every ir verifier run |
| `passes` | `u64` | nanoseconds in the neutral rows of the schedule |
| `select` | `u64` | nanoseconds in selection |
| `alloc` | `u64` | nanoseconds in register allocation |
| `share` | `u64` | nanoseconds in frame slot sharing, a part of `alloc` |
| `frame` | `u64` | nanoseconds in the frame and the steps that finish framed code |
| `emit` | `u64` | nanoseconds in layout and emission |
| `verified` | `u64` | how many times the ir verifier ran |
| `functions` | `u64` | the functions with a body after the schedule |
| `instructions` | `u64` | the ir instructions those functions hold after the schedule |
| `selected` | `u64` | the machine instructions selection made, over every function |
| `allocated` | `u64` | the machine instructions after allocation, over every function |
| `rounds` | `u64` | the rounds of register allocation, over every function |
| `masc` | `masc.build.stats.Stats` | masc's own measures of the object it builds, as masc.build.stats states them: nanoseconds in layout and in encoding, on the same clock |
| `clock` | `opt[std.io.error.Error]` | the first refusal of the clock, none when every read was given |
| `analysis` | `*std.io.writer.Writer` | optional destination for per-function analysis counts |
| `progress` | `opt[*Progress]` | the hooks the compilation calls as it runs, none for none |
| `timings` | `opt[*Timings]` | optional per-pass and per-machine-stage timing hooks, none for none |

## Functions

### index

```mach
pub fun index(k: Stage) usize
```

a stage's place in the header's order, from 0, as a reader indexes a row per stage

### make

```mach
pub fun make() Stats
```

stats with nothing timed or counted yet

### start

```mach
pub fun start(s: opt[*Stats]) opt[Instant]
```

the start of a timed stage

| Parameter | |
| :--- | :--- |
| `s` | the sink, none for none |
| **returns** | the instant it starts, none when there is no sink or the clock refused |

### start_detail

```mach
pub fun start_detail(s: opt[*Stats]) opt[Instant]
```

the start of a detailed sub-step timing, reading no clock unless `timings`
is attached

| Parameter | |
| :--- | :--- |
| `s` | the sink, none for none |
| **returns** | the instant it starts, none when there is no sink, no timings hook, or the clock refused |

### stop

```mach
pub fun stop(s: opt[*Stats], k: Stage, from: opt[Instant])
```

the end of a timed stage, which adds the time since its start to the stage

| Parameter | |
| :--- | :--- |
| `s` | the sink, none for none |
| `k` | the stage |
| `from` | what `start` gave |

### stop_pass

```mach
pub fun stop_pass(s: opt[*Stats], k: Stage, name: str, from: opt[Instant])
```

the end of a timed pass or lowering, adding its duration to stage `k` and
reporting it to `timings.pass` when attached, in one clock read

| Parameter | |
| :--- | :--- |
| `s` | the sink, none for none |
| `k` | the stage |
| `name` | the pass or lowering name |
| `from` | what `start` gave |

### stop_share

```mach
pub fun stop_share(s: opt[*Stats], from: opt[Instant])
```

the end of frame slot sharing inside `alloc`, adding its duration to `share`
and reporting `"share"` to `timings.machine` when attached, in one clock read

| Parameter | |
| :--- | :--- |
| `s` | the sink, none for none |
| `from` | what `start` gave |

### stop_machine

```mach
pub fun stop_machine(s: opt[*Stats], name: str, from: opt[Instant])
```

the end of a detailed machine sub-step, reporting it to `timings.machine`
when attached without adding to any stage total

| Parameter | |
| :--- | :--- |
| `s` | the sink, none for none |
| `name` | the sub-step name |
| `from` | what `start_detail` gave |

### lap_took

```mach
pub fun lap_took(s: opt[*Stats], k: Stage, from: opt[Instant], took: *u64) opt[Instant]
```

the end of a timed stage that starts the next, as one clock read: adds the
time since its start to the stage and to `took`, as an item counts its own
part of a stage, and gives the instant the next stage starts at

| Parameter | |
| :--- | :--- |
| `s` | the sink, none for none |
| `k` | the stage |
| `from` | what `start` or the last lap gave |
| `took` | where the time added to the stage is summed too |
| **returns** | the instant the next stage starts, none when there is no sink or the clock refused |

### lap_step

```mach
pub fun lap_step(s: opt[*Stats], k: Stage, name: str, from: opt[Instant], took: *u64) opt[Instant]
```

the end of a timed machine step that starts the next, as one clock read:
matches `lap_took` and also reports `name` to `timings.machine` when attached

| Parameter | |
| :--- | :--- |
| `s` | the sink, none for none |
| `k` | the stage |
| `name` | the machine step name |
| `from` | what `start` or the last lap gave |
| `took` | where the time added to the stage is summed too |
| **returns** | the instant the next stage starts, none when there is no sink or the clock refused |

### opened

```mach
pub fun opened(s: opt[*Stats], k: Stage, total: u32)
```

a stage opens, with how many items it is known to finish one by one, 0 for
a stage that works whole

### grew

```mach
pub fun grew(s: opt[*Stats], k: Stage, more: u32)
```

an open stage learns of `more` items it will finish

### begun

```mach
pub fun begun(s: opt[*Stats], k: Stage, name: View)
```

an item starts its part of an open stage

### finished

```mach
pub fun finished(s: opt[*Stats], k: Stage, name: View, ns: u64)
```

an item's part of an open stage is done, after `ns` nanoseconds in it

### closed

```mach
pub fun closed(s: opt[*Stats], k: Stage)
```

a stage closed, its time and counts final

