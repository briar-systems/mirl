[mirl](../README.md) / [target](README.md) / **record**

# mirl.target.record

the target record: which architecture and system, and what they declare

a target is the tuple of rows the lower layers own: its architecture,
system and environment, rows of mink's catalogs, its calling convention, a
member of the architecture's convention axis, and its baseline, a
requirement over the atoms of masc's catalog of the architecture's
instruction set. it is assembled from those parts by
mirl.target.assemble, every fact it holds read from the axis that owns it,
and adds only the facts code generation reads. its text tuple and name are
spelled from those rows for text and diagnostics, and every decision reads
a declaration.

Source: [`src/target/record.mach`](../../../src/target/record.mach)

Uses types from [`mirl.ir.type.table`](../ir/type/table.md).

| Type | | |
| :--- | :--- | :--- |
| [`Target`](#target) | `rec` | one target, read-only from its assembly until its release so compiles may share it (see doc/ir/target.md, Sharing a target) |
| [`Storage`](#storage) | `rec` | the storage an assembled target holds |
| [`Baseline`](#baseline) | `tag` | the extensions and state every machine of a target has, which code for it may assume |
| [`Placement`](#placement) | `rec` | a member of a structure and where it was asked to be |
| [`Unmodelled`](#unmodelled) | `rec` | a pointer in memory the addressing model the build states gives no representation |
| [`Error`](#error) | `tag` | why a target or its data layout refused a request |
| [`Spelled`](#spelled) | `rec` | a target's tuple as text, each part as its owner spells it, its baseline spelled by masc into storage of its own |
| [`Naming`](#naming) | `tag` | why a target's name was not written |

| Functions | |
| :--- | :--- |
| [`format`](#format) | the format a target's objects are written in: the one mink's link builds the target's images from, so a flat image's objects are ELF and carry their traits |
| [`state`](#state) | state the operating system and environment of a target on the target of an object made for it, from the target's own rows, so a format that writes them or a conversion that reads them finds what the object is for, as mach-o's thread-local descriptors bind an accessor only darwin's loader provides |
| [`declared`](#declared) | whether a target is complete: its architecture and system rows of mink's catalogs with the system running the architecture under its environment, every declaration and layout fact stated, every condition over masc's atoms with the rows of each format under disjoint conditions, and its convention, baseline and addresses declared |
| [`pointer_of`](#pointer_of) | how a pointer into address space row `s` of target `t` is held, an address of the width mink's row of its architecture states for one the row leaves to the architecture, held at its size |
| [`slot_space`](#slot_space) | the address space of a target's frame slots, which every front end and pass reads from here and none restates |
| [`set_of`](#set_of) | masc's instruction set for a target's architecture, whose catalog the atoms of its baseline are rows of, none when masc serves it with none |
| [`request`](#request) | a request over `catalog` holding every atom a target's baseline holds, each extension enabled with what it implies and each state value stated |
| [`selection`](#selection) | the closed selection of a target's baseline in the catalog of its architecture's set, released by `extension.dnit` |
| [`same_selection`](#same_selection) | whether two closed selections of one catalog hold the same extensions and state the same state values |
| [`spell`](#spell) | spell a target's tuple, released by `unspell` |
| [`unspell`](#unspell) | give back a spelled tuple's storage |
| [`name`](#name) | write a target's name, derived from its spelled tuple for diagnostics: the parts it carries in order, joined by `-` |
| [`write_name`](#write_name) | write a target's name, its tuple spelled in storage given back |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NONE` | `str` | `"none"` | the spelling of a tuple's environment part for a system run under no environment, which is a stated part and never an empty one |

## Types

### Target

```mach
pub rec Target {
    arch:       *mink.catalog.arch.Arch;
    sys:        *mink.catalog.os.System;
    env:        opt[*mink.catalog.os.Env];
    caps:       Capabilities;
    data:       Data;
    convention: Declared;
    isa:        Baseline;
    addresses:  Addresses;
    misaligned: bool;
    red:        bool;
    trap:       Trap;
    probe:      opt[Probe];
    resolved:   mink.catalog.target.Target;
    held:       Storage;
}
```

one target, read-only from its assembly until its release so compiles may share it (see doc/ir/target.md, Sharing a target)

| Field | Type | |
| :--- | :--- | :--- |
| `arch` | `*mink.catalog.arch.Arch` | its row in mink's architecture catalog |
| `sys` | `*mink.catalog.os.System` | its row in mink's system catalog |
| `env` | `opt[*mink.catalog.os.Env]` | the system's environment it runs under, none for a system run with none |
| `caps` | `Capabilities` | the code generation declarations |
| `data` | `Data` | the facts data layout reads |
| `convention` | `Declared` | the calling conventions its calls are made under |
| `isa` | `Baseline` | the extensions and state every machine of the target has |
| `addresses` | `Addresses` | how its code reaches an address |
| `misaligned` | `bool` | whether it carries out a scalar access below its type's natural alignment, which a register family refuses where it does not |
| `red` | `bool` | whether a convention's red zone holds on it, as its system leaves the bytes below the stack pointer alone |
| `trap` | `Trap` | what the handler of a trap writes on it, which an inline block that traps is taken to write |
| `probe` | `opt[Probe]` | the routine that reads whether the processor provides the timing mode a constant-time function switches, none where user code cannot read it |
| `resolved` | `mink.catalog.target.Target` | the target mink's catalog resolves it to, whose instruction set masc checked for its baseline and which a link of its objects is for |
| `held` | `Storage` | the storage its assembly took, given back by its release |

### Storage

```mach
pub rec Storage {
    atoms:        Slice[masc.core.requirement.Id];
    alternatives: Slice[masc.core.requirement.Alternative];
    others:       Slice[*Convention];
    spelling:     Slice[char];
}
```

the storage an assembled target holds

| Field | Type | |
| :--- | :--- | :--- |
| `atoms` | `Slice[masc.core.requirement.Id]` | the atoms of its baseline's one alternative |
| `alternatives` | `Slice[masc.core.requirement.Alternative]` | that alternative |
| `others` | `Slice[*Convention]` | its convention rows beside the default |
| `spelling` | `Slice[char]` | the baseline's spelling and its terminator, which the resolved target's instruction set names |

### Baseline

```mach
pub tag Baseline: u8 {
    unstated;
    uncarried: str;
    required:  masc.core.requirement.Requirement;
}
```

the extensions and state every machine of a target has, which code for it
may assume

| Case | Payload | |
| :--- | :--- | :--- |
| `unstated` |  | nothing, a defect of the target |
| `uncarried` | `str` | masc serves the architecture with no set yet, so the baseline is this spelling, read by no catalog, and no convention resolves |
| `required` | `masc.core.requirement.Requirement` | one alternative over the atoms of masc's catalog of the architecture's instruction set, stated through its extension handles: the extensions and state values every machine holds, and those none holds. it holds no atom at a level of the set's core alone, as wasm's mvp |

### Placement

```mach
pub rec Placement {
    member: u32;
    offset: u64;
    align:  u64;
}
```

a member of a structure and where it was asked to be

| Field | Type | |
| :--- | :--- | :--- |
| `member` | `u32` | the member's index |
| `offset` | `u64` | its stated offset |
| `align` | `u64` | the alignment the target requires of it |

### Unmodelled

```mach
pub rec Unmodelled {
    pointer: Type;
    model:   *Choice;
}
```

a pointer in memory the addressing model the build states gives no
representation

| Field | Type | |
| :--- | :--- | :--- |
| `pointer` | `Type` | the pointer type |
| `model` | `*Choice` | the model, mink's choice of it |

### Error

```mach
pub tag Error: u8 {
    types:    mirl.ir.type.table.Error;
    unstated: Fact;
    arch;
    sys;
    runs;
    space:      u32;
    unsized:    Type;
    unmodelled: Unmodelled;
    misaligned: Placement;
    overlap:    Placement;
    member:     u32;
    kind:       Kind;
    overflow:   Type;
    stride:     Type;
    ruled:      Type;
    set;
    baseline;
    selection: masc.core.extension.Error;
    spelling:  std.allocator.Error;
    abi:       Unadmitted;
}
```

why a target or its data layout refused a request

| Case | Payload | |
| :--- | :--- | :--- |
| `types` | `mirl.ir.type.table.Error` | the type table refused a read |
| `unstated` | `Fact` | the target leaves this fact unstated or states it inconsistently |
| `arch` |  | the target names no architecture row |
| `sys` |  | the target names no system row |
| `runs` |  | the system runs the architecture under no host for the target's environment |
| `space` | `u32` | a pointer into an address space the target has no row for |
| `unsized` | `Type` | a type with no representation in memory on this target |
| `unmodelled` | `Unmodelled` | a pointer with no representation in memory under the addressing model the build states, named by the model |
| `misaligned` | `Placement` | a stated offset the member's alignment does not divide |
| `overlap` | `Placement` | a stated offset inside the member before it |
| `member` | `u32` | a member index past the type's member count |
| `kind` | `Kind` | an offset asked of a type that is not a structure or union |
| `overflow` | `Type` | a type whose size does not fit in 64 bits |
| `stride` | `Type` | an array whose stated stride its alignment does not divide, or that is shorter than its element |
| `ruled` | `Type` | a type vulkan's block rules give no alignment, such as a vector of five lanes or a scalar of three bytes |
| `set` |  | masc serves the architecture with no instruction set |
| `baseline` |  | the target states no baseline to select |
| `selection` | `masc.core.extension.Error` | masc refused the baseline's selection |
| `spelling` | `std.allocator.Error` | the storage of a spelling was refused |
| `abi` | `Unadmitted` | a convention row's psABI name gives no row of mink's catalog for the target's architecture, as ilp32e on riscv32 |

### Spelled

```mach
pub rec Spelled {
    tuple:    Tuple;
    baseline: std.collections.vector.Vector[u8];
}
```

a target's tuple as text, each part as its owner spells it, its baseline
spelled by masc into storage of its own

| Field | Type | |
| :--- | :--- | :--- |
| `tuple` | `Tuple` | the tuple, its baseline a view of `baseline` |
| `baseline` | `std.collections.vector.Vector[u8]` | the spelling of the baseline's selection in its catalog's syntax |

### Naming

```mach
pub tag Naming: u8 {
    spelled: Error;
    write:   WriteError;
}
```

why a target's name was not written

| Case | Payload | |
| :--- | :--- | :--- |
| `spelled` | `Error` | its tuple was not spelled |
| `write` | `WriteError` | the writer refused |

## Functions

### format

```mach
pub fun format(t: *Target) *Format
```

the format a target's objects are written in: the one mink's link builds the
target's images from, so a flat image's objects are ELF and carry their traits

### state

```mach
pub fun state(t: *Target, o: *mink.model.target.Target)
```

state the operating system and environment of a target on the target of an
object made for it, from the target's own rows, so a format that writes
them or a conversion that reads them finds what the object is for, as
mach-o's thread-local descriptors bind an accessor only darwin's loader
provides. freestanding is no operating system, so an object for it states
none, and the architecture the object's maker stated stays

| Parameter | |
| :--- | :--- |
| `t` | the target |
| `o` | the object's target, changed in place |

### declared

```mach
pub fun declared(t: *Target) err[Error]
```

whether a target is complete: its architecture and system rows of mink's
catalogs with the system running the architecture under its environment,
every declaration and layout fact stated, every condition over masc's atoms
with the rows of each format under disjoint conditions, and its convention,
baseline and addresses declared

| Parameter | |
| :--- | :--- |
| `t` | the target |
| **returns** | ok, or the first thing it leaves out |

### pointer_of

```mach
pub fun pointer_of(t: *Target, s: *Space) Pointer
```

how a pointer into address space row `s` of target `t` is held, an
address of the width mink's row of its architecture states for one the row
leaves to the architecture, held at its size. unstated when the target
names no architecture row or the row states no width

| Parameter | |
| :--- | :--- |
| `t` | the target |
| `s` | the address space row |
| **returns** | how the pointer is held |

### slot_space

```mach
pub fun slot_space(t: *Target) res[u32, Error]
```

the address space of a target's frame slots, which every front end and
pass reads from here and none restates

| Parameter | |
| :--- | :--- |
| `t` | the target |
| **returns** | the space, or the refusal of a target that states none or a space it has no row for |

### set_of

```mach
pub fun set_of(t: *Target) opt[*masc.core.set.Set]
```

masc's instruction set for a target's architecture, whose catalog the
atoms of its baseline are rows of, none when masc serves it with none

### request

```mach
pub fun request(a: *std.allocator.Allocator, t: *Target, catalog: *masc.core.extension.Catalog) res[masc.core.extension.Request, Error]
```

a request over `catalog` holding every atom a target's baseline holds, each
extension enabled with what it implies and each state value stated

| Parameter | |
| :--- | :--- |
| `a` | the allocator its storage comes from |
| `t` | the target |
| `catalog` | the catalog of the set of the target's architecture |
| **returns** | the request, released by its close or `extension.request_dnit`, or why it was not made |

### selection

```mach
pub fun selection(a: *std.allocator.Allocator, t: *Target) res[masc.core.extension.Selection, Error]
```

the closed selection of a target's baseline in the catalog of its
architecture's set, released by `extension.dnit`

| Parameter | |
| :--- | :--- |
| `a` | the allocator the selection takes |
| `t` | the target |
| **returns** | the selection, or why the baseline has none |

### same_selection

```mach
pub fun same_selection(a: *masc.core.extension.Selection, b: *masc.core.extension.Selection) bool
```

whether two closed selections of one catalog hold the same extensions and
state the same state values

| Parameter | |
| :--- | :--- |
| `a` | one selection |
| `b` | the other |
| **returns** | true if they are the same |

### spell

```mach
pub fun spell(a: *std.allocator.Allocator, t: *Target) res[Spelled, Error]
```

spell a target's tuple, released by `unspell`

| Parameter | |
| :--- | :--- |
| `a` | the allocator the spelling's storage comes from |
| `t` | the target |
| **returns** | the spelled tuple, or why it was not spelled, leaving nothing |

### unspell

```mach
pub fun unspell(s: *Spelled)
```

give back a spelled tuple's storage

### name

```mach
pub fun name(w: *std.io.writer.Writer, s: *Spelled) err[WriteError]
```

write a target's name, derived from its spelled tuple for diagnostics: the
parts it carries in order, joined by `-`

| Parameter | |
| :--- | :--- |
| `w` | the writer |
| `s` | the spelled tuple |
| **returns** | ok, or the writer's refusal |

### write_name

```mach
pub fun write_name(w: *std.io.writer.Writer, a: *std.allocator.Allocator, t: *Target) err[Naming]
```

write a target's name, its tuple spelled in storage given back

| Parameter | |
| :--- | :--- |
| `w` | the writer |
| `a` | the allocator the spelled tuple takes for the call |
| `t` | the target |
| **returns** | ok, or why it was not written |

