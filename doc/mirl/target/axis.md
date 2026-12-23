[mirl](../README.md) / [target](README.md) / **axis**

# mirl.target.axis

the axes a target is assembled from, each a list of rows of its own

a target is never a row. its tuple names an architecture, a system and an
environment, rows of mink's catalogs, a member of the architecture's
convention axis and a baseline over masc's catalog of the architecture's
set, and every fact it holds is read from the row of the axis that owns it:
its capabilities from its architecture's row, read under its baseline, its
data layout from its convention member, which is of one architecture, and
its address model from the row of its architecture and system. a family
states its rows on each axis, so a new architecture, convention or system
is one row on its own axis and never a row per combination.

Source: [`src/target/axis.mach`](../../../src/target/axis.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Machine`](#machine) | `rec` | the capabilities of one architecture of a family, whose conditions the build reads under the baseline |
| [`Member`](#member) | `rec` | one member of an architecture's convention axis |
| [`Declined`](#declined) | `rec` | a convention mink names for an architecture that mirl refuses to compile under, for a reason the row states, since it would take more than a row |
| [`Model`](#model) | `rec` | the address models of one architecture under one system |
| [`Probe`](#probe) | `rec` | the routine that sets the availability byte of a timing mode from what the processor reports |
| [`Trap`](#trap) | `tag` | the registers the handler of a trap writes beyond what the trapping instruction writes by the architecture, as rcx and r11 of x86's syscall, which masc's footprint of the instruction holds |
| [`Axes`](#axes) | `rec` | a family's rows on every axis |

---

## Types

### Machine

```mach
pub rec Machine {
    arch: *mink.catalog.arch.Arch;
    caps: Capabilities;
}
```

the capabilities of one architecture of a family, whose conditions the
build reads under the baseline

| Field | Type | |
| :--- | :--- | :--- |
| `arch` | `*mink.catalog.arch.Arch` | the architecture's row in mink's catalog |
| `caps` | `Capabilities` | its code generation declarations |

### Member

```mach
pub rec Member {
    abi:  *mink.catalog.arch.Abi;
    row:  opt[*Convention];
    data: Data;
}
```

one member of an architecture's convention axis

| Field | Type | |
| :--- | :--- | :--- |
| `abi` | `*mink.catalog.arch.Abi` | mink's psabi row it is, of the architecture it is a convention of, which a tuple names it by |
| `row` | `opt[*Convention]` | the row its calls are made under, none for a member mirl carries no row for yet, whose calls are refused and whose requirements are not read |
| `data` | `Data` | the data layout of the architecture under it |

### Declined

```mach
pub rec Declined {
    abi: *mink.catalog.arch.Abi;
    why: str;
}
```

a convention mink names for an architecture that mirl refuses to compile
under, for a reason the row states, since it would take more than a row

| Field | Type | |
| :--- | :--- | :--- |
| `abi` | `*mink.catalog.arch.Abi` | mink's psabi row it is, which a tuple names it by |
| `why` | `str` | why mirl does not carry it, naming the convention |

### Model

```mach
pub rec Model {
    arch:       *mink.catalog.arch.Arch;
    sys:        *mink.catalog.os.System;
    misaligned: bool;
    red:        bool;
    codes:      Slice[Code];
    shared:     Offer;
    trap:       Trap;
    probe:      opt[Probe];
}
```

the address models of one architecture under one system

| Field | Type | |
| :--- | :--- | :--- |
| `arch` | `*mink.catalog.arch.Arch` | the architecture's row in mink's catalog |
| `sys` | `*mink.catalog.os.System` | the system's row in mink's catalog |
| `misaligned` | `bool` | whether the pair carries out a scalar access below its type's natural alignment, as x86-64 does everywhere, aarch64 and risc-v under an operating system that keeps it working and wasm whose alignment is a hint. where it does not, as on a freestanding aarch64 or risc-v, such an access is refused |
| `red` | `bool` | whether the pair leaves the bytes below the stack pointer to the code that runs, so a convention's red zone holds there: a system whose kernel takes interrupts and signals clear of them does, and a freestanding image or a firmware's, interrupted on the stack it runs on, does not |
| `codes` | `Slice[Code]` | what mirl makes of each code model mink's hosts of the pair offer, keyed by mink's row. which one a target takes when it names none is mink's |
| `shared` | `Offer` | the address model of a shared object of the pair, whose exported definitions another image may preempt, or why mirl declines one. every other product takes its code model's |
| `trap` | `Trap` | what the handler of a trap writes, as a system call's result, which masc leaves to its consumer |
| `probe` | `opt[Probe]` | the routine that reads whether the processor provides the timing mode a constant-time function switches, none where user code has no read of it, so only the system's own answer, which a runtime asks for, sets the byte that says so (`mirl.ct.AVAILABLE`) |

### Probe

```mach
pub rec Probe {
    routine: Routine;
    loaded:  bool;
}
```

the routine that sets the availability byte of a timing mode from what the processor reports

| Field | Type | |
| :--- | :--- | :--- |
| `routine` | `Routine` | its code, which sets the byte named `$byte` and stands under the decorator `$init` |
| `loaded` | `bool` | whether the image holds it in its table of load-time functions, ahead of every other (`mirl.ct.PROBE_PRIORITY`), where whatever starts the image runs that table: a loader for a shared object and the C run time's start for an executable, a library of either archived or linked in among them. where it does not, or a start of its own runs no table, the image calls the routine or sets the byte itself |

### Trap

```mach
pub tag Trap: u8 {
    unstated;
    writes: Slice[masc.core.register.Id];
}
```

the registers the handler of a trap writes beyond what the trapping instruction writes by the architecture, as
rcx and r11 of x86's syscall, which masc's footprint of the instruction holds. a system's call convention states
where its result and any status come back, and the kernel keeps every other register. a pair whose handler no
convention fixes, as a firmware's or a freestanding image's own, is unstated, and an inline block that traps there
is taken to write every register a block whose footprint masc leaves undecided is

| Case | Payload | |
| :--- | :--- | :--- |
| `unstated` |  | no convention fixes what the handler writes |
| `writes` | `Slice[masc.core.register.Id]` | the registers it writes, each of the architecture's file |

### Axes

```mach
pub rec Axes {
    machines: Slice[Machine];
    members:  Slice[Member];
    declined: Slice[Declined];
    models:   Slice[Model];
}
```

a family's rows on every axis

| Field | Type | |
| :--- | :--- | :--- |
| `machines` | `Slice[Machine]` | one per architecture it serves |
| `members` | `Slice[Member]` | every convention of its architectures |
| `declined` | `Slice[Declined]` | the conventions it names and does not carry, each refused with its reason. any convention neither list names is simply unknown |
| `models` | `Slice[Model]` | the address models it carries, a pair of architecture and system with no row carrying none |

