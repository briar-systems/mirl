[mirl](../README.md) / [target](README.md) / **assemble**

# mirl.target.assemble

a target assembled from the five parts of its tuple

a tuple names an architecture, a system and an environment, rows of mink's
catalogs, a member of the architecture's convention axis and a baseline
over masc's catalog of the architecture's set. every part is stated and
none is filled in, so mirl supplies no default for any of them. the
combination is checked by plain rules read from each part's owner: the
system runs the architecture under the environment, the environment is the
system's, the baseline enters the architecture, the convention is the
architecture's and its requirements hold over the baseline. every fact of
the target is then read from the axis that owns it, see mirl.target.axis,
and no list of targets exists.

a caller that has resolved the target through mink and checked it through
masc assembles it from those with `assemble_resolved`, and the tuple's text
path is a front that spells, resolves and checks before calling it.

Source: [`src/target/assemble.mach`](../../../src/target/assemble.mach)

Uses types from [`mirl.target.axis`](axis.md).

| Type | | |
| :--- | :--- | :--- |
| [`Part`](#part) | `tag` | a part of a tuple |
| [`Lacking`](#lacking) | `rec` | what a baseline lacks of one alternative of a requirement |
| [`Requires`](#requires) | `rec` | what a baseline lacks of a convention's requirement, as atoms of the architecture's extension catalog, one entry per alternative in the order the requirement states them |
| [`Error`](#error) | `tag` | why a tuple assembles to no target, by the rule it breaks |

| Functions | |
| :--- | :--- |
| [`rule`](#rule) | the rule a refusal names, for diagnostics |
| [`machine_of`](#machine_of) | the capabilities row of an architecture, which decides the family that serves its targets (`mirl.target.families.serving`), none for an architecture mirl has no machine for |
| [`unmet_dnit`](#unmet_dnit) | release the storage a refusal for unmet requirements holds |
| [`nearest`](#nearest) | the alternative with the fewest atoms to change, the first of equals, none for a requirement with no alternative |
| [`unmet_name`](#unmet_name) | the name the architecture's catalog gives an atom of an unmet requirement, none for a refusal with no set or a state value past the catalog |
| [`assemble`](#assemble) | assemble a target from its tuple, refusing a combination its parts' owners rule out, its addresses under the code model mink's catalog gives its architecture and system when a target names none |
| [`assemble_coded`](#assemble_coded) | assemble a target from its tuple under a code model the build picks, the output it builds into and the facts it declares |
| [`assemble_resolved`](#assemble_resolved) | assemble a target from the target mink's catalog resolved and the selection masc checked of its instruction set, refusing a combination mirl does not carry |
| [`dnit`](#dnit) | give back the storage an assembled target holds |
| [`names`](#names) | whether a tuple assembles to a target: the same rows of mink's catalogs, the same convention row and the same baseline selection |

---

## Types

### Part

```mach
pub tag Part: u8 {
    arch;
    sys;
    env;
    abi;
    isa;
}
```

a part of a tuple

### Lacking

```mach
pub rec Lacking {
    lacks: masc.core.requirement.Ids;
    bars:  masc.core.requirement.Ids;
}
```

what a baseline lacks of one alternative of a requirement

| Field | Type | |
| :--- | :--- | :--- |
| `lacks` | `masc.core.requirement.Ids` | the atoms of the alternative's `all` the baseline does not hold, to add |
| `bars` | `masc.core.requirement.Ids` | the atoms of the alternative's `none` the baseline holds, to drop |

### Requires

```mach
pub rec Requires {
    set:          opt[*masc.core.set.Set];
    alternatives: Slice[Lacking];
    atoms:        Slice[masc.core.requirement.Id];
}
```

what a baseline lacks of a convention's requirement, as atoms of the
architecture's extension catalog, one entry per alternative in the order the
requirement states them. the entry with the fewest atoms is the cheapest
change that admits the convention, see `nearest`. the atoms lie in storage
the refusal owns until `unmet_dnit`

| Field | Type | |
| :--- | :--- | :--- |
| `set` | `opt[*masc.core.set.Set]` | the architecture's set, whose catalog names the atoms, none when the baseline is uncarried and holds no atom |
| `alternatives` | `Slice[Lacking]` | each alternative's missing atoms |
| `atoms` | `Slice[masc.core.requirement.Id]` | the storage the alternatives' atoms point into |

### Error

```mach
pub tag Error: u8 {
    empty: Part;
    arch;
    sys;
    env;
    none;
    runs;
    machine;
    convention;
    uncarried: str;
    baseline;
    enters;
    requires: Requires;
    code;
    declined: str;
    alloc:    std.allocator.Error;
    refused:  Fail;
}
```

why a tuple assembles to no target, by the rule it breaks

| Case | Payload | |
| :--- | :--- | :--- |
| `empty` | `Part` | the tuple leaves this part empty |
| `arch` |  | no row of mink's architecture catalog has the architecture's name |
| `sys` |  | no row of mink's system catalog has the system's name |
| `env` |  | the system has no environment of the name |
| `none` |  | the environment is `none` and the system runs every host under an environment |
| `runs` |  | the system does not run the architecture under the environment |
| `machine` |  | no family states the capabilities of the architecture |
| `convention` |  | the architecture has no convention of the name |
| `uncarried` | `str` | the architecture has the convention and mirl declines it, with why, naming the convention |
| `baseline` |  | masc refuses the baseline's spelling in the catalog of the architecture's set, or the atoms a target states are no selection of it |
| `enters` |  | the baseline does not hold the state masc's set says the architecture enters, as an rv32 baseline for riscv64 |
| `requires` | `Requires` | the convention's requirements do not hold over the baseline, with what the baseline lacks of each alternative, released by `unmet_dnit` |
| `code` |  | the build picks a code model mirl carries no row for under the architecture and system |
| `declined` | `str` | the build picks a code model the architecture under the system names and mirl does not carry, with why, naming the model and the target |
| `alloc` | `std.allocator.Error` | the allocator refused storage |
| `refused` | `Fail` | mink's resolution or masc's check refused the tuple or a fact the build declares, in their own words, which name the part, what it names and what the part accepts. what a part of the tuple was given is the tuple's own text, read while the tuple is |

## Functions

### rule

```mach
pub fun rule(r: Error) str
```

the rule a refusal names, for diagnostics

### machine_of

```mach
pub fun machine_of(arch: *mink.catalog.arch.Arch) opt[*mirl.target.axis.Machine]
```

the capabilities row of an architecture, which decides the family that serves its targets
(`mirl.target.families.serving`), none for an architecture mirl has no machine for

### unmet_dnit

```mach
pub fun unmet_dnit(a: *std.allocator.Allocator, u: *Requires)
```

release the storage a refusal for unmet requirements holds

### nearest

```mach
pub fun nearest(u: *Requires) opt[usize]
```

the alternative with the fewest atoms to change, the first of equals, none
for a requirement with no alternative

### unmet_name

```mach
pub fun unmet_name(u: *Requires, id: masc.core.requirement.Id) opt[str]
```

the name the architecture's catalog gives an atom of an unmet requirement,
none for a refusal with no set or a state value past the catalog

### assemble

```mach
pub fun assemble(a: *std.allocator.Allocator, t: Tuple) res[Target, Error]
```

assemble a target from its tuple, refusing a combination its parts' owners
rule out, its addresses under the code model mink's catalog gives its
architecture and system when a target names none

| Parameter | |
| :--- | :--- |
| `a` | the allocator the target's storage comes from, given back by `dnit` |
| `t` | the tuple, each part as its owner spells it |
| **returns** | the target, or the rule the tuple breaks, leaving nothing |

### assemble_coded

```mach
pub fun assemble_coded(a: *std.allocator.Allocator, t: Tuple, code: opt[*CodeModel], kind: opt[*mink.catalog.output.Kind], facts: Slice[str]) res[Target, Error]
```

assemble a target from its tuple under a code model the build picks, the
output it builds into and the facts it declares. none is part of the tuple: objects of two
code models of one target link into one image, so the build picks it as it
picks a level, and the kind is the artifact's, which decides what another
image may preempt. the tuple's parts are read as rows of mink's catalogs,
resolved through mink and checked through masc, and the target is then
assembled by `assemble_resolved`

| Parameter | |
| :--- | :--- |
| `a` | the allocator the target's storage comes from, given back by `dnit` |
| `t` | the tuple, each part as its owner spells it |
| `code` | the code model, a row of mink's catalog, none for the one mink's hosts of the architecture and system take where a target names none |
| `kind` | the output the code is built into, as `assemble_resolved` reads it |
| `facts` | the facts the build declares the target's consumer states (`mink.catalog.target.Narrowing.facts`), each a fact the host offers by its name, which the target borrows |
| **returns** | the target, or the rule the tuple, the code model or a fact breaks, leaving nothing |

### assemble_resolved

```mach
pub fun assemble_resolved(a: *std.allocator.Allocator, r: mink.catalog.target.Target, checked: opt[masc.isa.Checked], code: opt[*CodeModel], kind: opt[*mink.catalog.output.Kind]) res[Target, Error]
```

assemble a target from the target mink's catalog resolved and the selection
masc checked of its instruction set, refusing a combination mirl does not
carry. it reads no text and resolves and selects nothing: the caller has
made both decisions, once, through their owners. the target reaches every
address under the resolved code model and the output, and a code model
the build picked for a pair mirl carries no address model of is refused

| Parameter | |
| :--- | :--- |
| `a` | the allocator the target's storage comes from, given back by `dnit` |
| `r` | the target `mink.catalog.target.resolve` gave, whose text the target borrows for as long as it is read |
| `checked` | what `masc.isa.check` gave for `r`, none where no registered set serves the architecture. the assembly owns it and gives it back through `masc.isa.dnit` whatever it returns |
| `code` | the code model the build picked, the one the narrowing that resolved `r` names, none where `r` takes its host's default. a picked one is refused on a pair no family carries an address model of, whose addresses are otherwise uncarried |
| `kind` | the output the code is built into, a row of mink's output catalog (`mink.catalog.output`). a shared library takes the row's shared model, and none or any other output the code model's |
| **returns** | the target, or the rule the combination breaks, leaving nothing |

### dnit

```mach
pub fun dnit(a: *std.allocator.Allocator, t: *Target)
```

give back the storage an assembled target holds

### names

```mach
pub fun names(a: *std.allocator.Allocator, t: Tuple, of: *Target) res[bool, Error]
```

whether a tuple assembles to a target: the same rows of mink's catalogs,
the same convention row and the same baseline selection

| Parameter | |
| :--- | :--- |
| `a` | the allocator the assembly takes, given back |
| `t` | the tuple |
| `of` | the target |
| **returns** | whether the tuple is the target's, or the rule it breaks |

