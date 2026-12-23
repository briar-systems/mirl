[mirl](../README.md) / [cli](README.md) / **readout**

# mirl.cli.readout

what a command writes for a person while it runs, in the toolchain's one output language:
a result on stdout for what it did, the same at every level; under -v a log line on stderr for
each stage as it closes, and under -vv a line for each function a stage finished and the
target's facts; each diagnostic a block on stderr with a blank line owed after it; and on a
terminal a live line saying what runs now

a log line is a stamp, the seconds since the command began to a hundredth, then the stage's
label in LABEL_W columns, its time right-aligned in TIME_W, and what it did:

  [  0.07] select      2.4ms  41 functions

an item's line is indented two inside the label's column and names the function after its
time. a fact sits at FACT_LEAD, its key in FACT_KEY_W columns. the live line takes a log line's
columns with the stamp left blank, and is drawn only where stderr is a terminal whose TERM is
set and not `dumb`: redrawn every LIVE_PERIOD when it changes, cut to the terminal's width, and
erased before anything else is written on either stream. a blank line owed after a diagnostic
is written before whatever is written next on either stream, and dropped when nothing is.

the library's stages reach the readout through the progress hooks of mirl.base.stats; the
command's own stages, reading the file, settling the target and writing the output, through
begin and end. mach's `doc/language/readout.md` is the contract, and mirl's lines read as
mach's do.

Source: [`src/cli/readout.mach`](../../../src/cli/readout.mach)

Uses types from [`mirl.cli.layout`](layout.md).

| Type | | |
| :--- | :--- | :--- |
| [`Readout`](#readout) | `rec` | a command's readout, made in place by `init`, as its writers and hooks point into it, and closed by `close` |

| Functions | |
| :--- | :--- |
| [`sample`](#sample) | the instant now, none when the clock refused |
| [`since`](#since) | the time since `from`, zero when either read is absent |
| [`init`](#init) | start a readout in place, its command beginning now |
| [`close`](#close) | the readout is done: the live line stopped and erased |
| [`follow`](#follow) | follow a compilation's stats: the library calls the readout's hooks as it runs, and the readout reads the stats when a stage closes |
| [`elapsed`](#elapsed) | the time since the command began, a result's `time` |
| [`begin`](#begin) | one of the command's own stages begins: the live line shows it running from now |
| [`end`](#end) | one of the command's own stages closed: the live line goes, and under -v its log line |
| [`fact`](#fact) | one of the target's facts beneath its log line, under -vv: its key in a column, then its value |
| [`result`](#result) | a result on stdout, the same at every level: its verb and what it acted on, then its fields |
| [`shown_path`](#shown_path) | a path as a result shows it, its leading `./` dropped |
| [`settled`](#settled) | a diagnostic's block is whole: a blank line is owed before whatever is written next |
| [`refused`](#refused) | the first write stdout refused, none when it refused none |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `RESULTS` | `u8` | `0` | the levels -v sets: results alone, then a log line per stage, then a line per item and the target's facts |
| `STAGES` | `u8` | `1` |  |
| `ITEMS` | `u8` | `2` |  |

## Types

### Readout

```mach
pub rec Readout {
    level:     u8;
    origin:    opt[Instant];
    err:       std.io.writer.Writer;
    diag:      std.io.writer.Writer;
    out:       std.io.writer.Writer;
    unwritten: opt[std.io.writer.WriteError];
    progress:  Progress;
    stats:     *Stats;
    rows:      [stats.STAGE_COUNT]Row;
    lock:      std.sync.mutex.Mutex;
    err_bare:  bool;
    out_bare:  bool;
    out_tty:   bool;
    open:      bool;
    owed:      bool;
    label:     str;
    started:   opt[Instant];
    done:      u32;
    total:     u32;
    name:      [LIVE_NAME]u8;
    name_len:  usize;
    drawing:   bool;
    stop:      bool;
    wake:      std.sync.condition.Condition;
    drawer:    std.sync.thread.Thread;
    width:     usize;
    shown:     [LIVE_LINE]u8;
    shown_len: usize;
}
```

a command's readout, made in place by `init`, as its writers and hooks point into it, and
closed by `close`

| Field | Type | |
| :--- | :--- | :--- |
| `level` | `u8` | RESULTS, STAGES or ITEMS, as -v and -vv set it |
| `origin` | `opt[Instant]` | when the command began, which a stamp and a result's time count from |
| `err` | `std.io.writer.Writer` | stderr for log lines |
| `diag` | `std.io.writer.Writer` | stderr for diagnostics, each write of which opens a block |
| `out` | `std.io.writer.Writer` | stdout for results and the command's output |
| `unwritten` | `opt[std.io.writer.WriteError]` | the first write stdout refused, which fails the command at its close |
| `progress` | `Progress` | the hooks the library calls, pointing back at the readout |
| `stats` | `*Stats` | the compilation's sink the readout follows, nil while it follows none |
| `rows` | `[stats.STAGE_COUNT]Row` | the library's stages, indexed by mirl.base.stats.index  the console both streams share with the live line: `lock` serialises their writes, the live slot and the drawer; `err_bare` and `out_bare` say the last byte written to stderr, and to stdout, ended a line; `open` that a diagnostic's block is being written; `owed` that a blank line is owed before the next write  the live line: its label, nil when nothing runs, when it began, its count, the name it shows, whether the drawer runs and is told to stop, what wakes it, its thread, the terminal's width and the line on screen, none when shown_len is 0 |

## Functions

### sample

```mach
pub fun sample() opt[Instant]
```

the instant now, none when the clock refused

### since

```mach
pub fun since(from: opt[Instant]) Duration
```

the time since `from`, zero when either read is absent

### init

```mach
pub fun init(rd: *Readout, level: u8)
```

start a readout in place, its command beginning now

| Parameter | |
| :--- | :--- |
| `rd` | the readout, which stays where it is until `close` |
| `level` | RESULTS, STAGES or ITEMS |

### close

```mach
pub fun close(rd: *Readout)
```

the readout is done: the live line stopped and erased

### follow

```mach
pub fun follow(rd: *Readout, s: *Stats)
```

follow a compilation's stats: the library calls the readout's hooks as it runs, and the
readout reads the stats when a stage closes

### elapsed

```mach
pub fun elapsed(rd: *Readout) Duration
```

the time since the command began, a result's `time`

### begin

```mach
pub fun begin(rd: *Readout, label: str) opt[Instant]
```

one of the command's own stages begins: the live line shows it running from now

| Parameter | |
| :--- | :--- |
| `rd` | the readout |
| `label` | the stage, a word of at most LABEL_W bytes, which outlives the stage |
| **returns** | when it began, which `end` measures from |

### end

```mach
pub fun end(rd: *Readout, label: str, from: opt[Instant], detail: str)
```

one of the command's own stages closed: the live line goes, and under -v its log line

| Parameter | |
| :--- | :--- |
| `rd` | the readout |
| `label` | the stage |
| `from` | what `begin` gave |
| `detail` | what it did, as `41 functions`, nil for nothing |

### fact

```mach
pub fun fact(rd: *Readout, key: str, value: View)
```

one of the target's facts beneath its log line, under -vv: its key in a column, then its value

### result

```mach
pub fun result(rd: *Readout, v: mirl.cli.layout.Verb, subject: str, fields: *mirl.cli.layout.Field, n: usize)
```

a result on stdout, the same at every level: its verb and what it acted on, then its fields

| Parameter | |
| :--- | :--- |
| `rd` | the readout |
| `v` | what was done |
| `subject` | what it was done to, a path dropping its leading `./` |
| `fields` | the result's fields in the order they show, n of them, one with nothing left out |

### shown_path

```mach
pub fun shown_path(p: str) str
```

a path as a result shows it, its leading `./` dropped

### settled

```mach
pub fun settled(rd: *Readout)
```

a diagnostic's block is whole: a blank line is owed before whatever is written next

### refused

```mach
pub fun refused(rd: *Readout) opt[std.io.writer.WriteError]
```

the first write stdout refused, none when it refused none

