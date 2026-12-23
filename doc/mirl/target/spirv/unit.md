[mirl](../../README.md) / [target](../README.md) / [spirv](README.md) / **unit**

# mirl.target.spirv.unit

what every instruction of a module is made against

the module's ids are numbered from 1 in the order they are asked for, and
every instruction is held in the buffer's section of the logical layout it
belongs to. a type spir-v holds once, a scalar, vector, pointer or function
type, is made once by its shape, and an aggregate once for each layout its
storage classes lay it out by. every function's signature is read before
any body, since a pointer parameter's type is what it points to, which only
its function's code states.

Source: [`src/target/spirv/unit.mach`](../../../../src/target/spirv/unit.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Shape`](#shape) | `rec` | a type spir-v declares once by its shape |
| [`Made`](#made) | `rec` | what a scalar constant is made once by |
| [`Signature`](#signature) | `rec` | what a function is called as |
| [`Lines`](#lines) | `tag` | how a module states where its code came from |
| [`Debug`](#debug) | `rec` | what a module's debug information is made of |
| [`Unit`](#unit) | `rec` | a module laid out for its bodies |
| [`Imported`](#imported) | `rec` | an extended instruction set the module imports |

| Functions | |
| :--- | :--- |
| [`init`](#init) | a unit of no instructions over a module and its build |
| [`beside_of`](#beside_of) | the extension a refusal of the capability `id` names beside it: the one that brings it to target `t`, whose environment has it by no other way, and that the context `ctx` does not hold, none for an atom that needs none |
| [`beside`](#beside) | the extension a refusal of the capability `id` names beside it, under the unit's build |
| [`remedy`](#remedy) | the atom a refusal of the unmet requirement `r` names, what the target can change, under the unit's build |
| [`remedy_of`](#remedy_of) | the atom a refusal of the unmet requirement `r` names under the context `ctx` of target `t`, what the target can change: the first atom the context lacks of the first way the environment's bound admits, which the target names in `ext`, else the version the bound lacks for the first way a newer environment admits, else the first atom the context lacks of the first way |
| [`dnit`](#dnit) | give back a unit's storage |
| [`fail`](#fail) | keep the first refusal |
| [`lost`](#lost) | keep the allocator's refusal |
| [`ok`](#ok) | whether nothing was refused yet |
| [`keep`](#keep) | keep a refusal of storage |
| [`fresh`](#fresh) | the next id |
| [`put`](#put) | hold an instruction of a row in a section |
| [`holds`](#holds) | whether a context holds an atom, Linkage and the extension link-once linkage needs held of every module, as only an object states linkage |
| [`meets`](#meets) | whether a context meets one way of a requirement |
| [`admits`](#admits) | whether the build meets some way of a requirement, as a row with none is met |
| [`import_of`](#import_of) | the id of the import of an extended instruction set, imported the first time it is asked for and never twice |
| [`need`](#need) | an atom the module needs that no row states |
| [`list`](#list) | a run of ids held as a list of slots |
| [`numbers`](#numbers) | a run of immediates held as a list of slots |
| [`slots`](#slots) | a run of slots held |
| [`text`](#text) | a string's bytes held |
| [`words`](#words) | a number's whole words held |
| [`keep_list`](#keep_list) | a run of the unit's lists, copied |
| [`enumerant`](#enumerant) | the slot of an enumerant of no params |
| [`enumerant_of`](#enumerant_of) | the slot of an enumerant of params |
| [`signature`](#signature-1) | the signature of a function |
| [`cache_key`](#cache_key) | the key an ir type and a layout are cached by |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NONE` | `u32` | `0` | no id, and no type of a pointer's pointee |

## Types

### Shape

```mach
pub rec Shape {
    row:   u32;
    a:     u32;
    b:     u32;
    list:  Span;
    id:    u32;
    prior: u32;
}
```

a type spir-v declares once by its shape

| Field | Type | |
| :--- | :--- | :--- |
| `row` | `u32` | the row that declares it |
| `a` | `u32` | its first operand |
| `b` | `u32` | its second |
| `list` | `Span` | its operand list, a function type's parameters |
| `id` | `u32` | its id |
| `prior` | `u32` | one past the index of the shape of the same hash declared before it, 0 for none |

### Made

```mach
pub rec Made {
    type:  u32;
    value: u64;
}
```

what a scalar constant is made once by

| Field | Type | |
| :--- | :--- | :--- |
| `type` | `u32` | its type's id |
| `value` | `u64` | its bits |

### Signature

```mach
pub rec Signature {
    type:     u32;
    result:   u32;
    results:  u32;
    params:   Span;
    pointees: Span;
    keys:     Span;
}
```

what a function is called as

| Field | Type | |
| :--- | :--- | :--- |
| `type` | `u32` | its function type's id |
| `result` | `u32` | the id of the type it returns: void for no result, its result's for one and a structure of them for more |
| `results` | `u32` | how many results it has |
| `params` | `Span` | the id of each parameter's type, a run of the unit's lists |
| `pointees` | `Span` | the ir type each pointer parameter points to, its index, NONE for a parameter that is no pointer, a run of the unit's lists |
| `keys` | `Span` | the layout key each pointer parameter's pointee is held by, the one its calls pass, a run of the unit's lists |

### Lines

```mach
pub tag Lines: u8 {
    none;
    lines;
    semantic;
}
```

how a module states where its code came from

| Case | Payload | |
| :--- | :--- | :--- |
| `none` |  | it states nothing, as its module has no source files |
| `lines` |  | by OpString and OpLine |
| `semantic` |  | by NonSemantic.Shader.DebugInfo.100 |

### Debug

```mach
pub rec Debug {
    lines:   Lines;
    files:   std.collections.vector.Vector[u32];
    sources: std.collections.vector.Vector[u32];
    set:     u32;
    unit:    u32;
}
```

what a module's debug information is made of

| Field | Type | |
| :--- | :--- | :--- |
| `lines` | `Lines` | how it states lines |
| `files` | `std.collections.vector.Vector[u32]` | the OpString of each source file's path |
| `sources` | `std.collections.vector.Vector[u32]` | the DebugSource of each source file |
| `set` | `u32` | the NonSemantic.Shader.DebugInfo.100 import |
| `unit` | `u32` | the DebugCompilationUnit |

### Unit

```mach
pub rec Unit {
    a:          *std.allocator.Allocator;
    m:          *Module;
    b:          *Build;
    t:          *Target;
    l:          *Layout;
    cache:      *Cache;
    buf:        Buffer;
    next:       u32;
    shapes:     std.collections.vector.Vector[Shape];
    heads:      std.collections.map.Map[u64, u32];
    lists:      std.collections.vector.Vector[u32];
    types:      std.collections.map.Map[u64, u32];
    constants:  std.collections.map.Map[u64, u32];
    made:       std.collections.map.Map[Made, u32];
    specs:      std.collections.map.Map[u32, u32];
    closed:     bool;
    held:       std.collections.vector.Vector[bool];
    globals:    std.collections.vector.Vector[u32];
    classes:    std.collections.vector.Vector[u32];
    keys:       std.collections.vector.Vector[u32];
    scopes:     std.collections.vector.Vector[opt[u32]];
    coherent:   bool;
    images:     bool;
    functions:  std.collections.vector.Vector[u32];
    signatures: std.collections.vector.Vector[Signature];
    sets:       std.collections.vector.Vector[Imported];
    relaxed:    Relaxations;
    floats:     u32;
    debug:      Debug;
    failed:     opt[Error];
}
```

a module laid out for its bodies

| Field | Type | |
| :--- | :--- | :--- |
| `a` | `*std.allocator.Allocator` | the allocator every stage takes |
| `m` | `*Module` | the module |
| `b` | `*Build` | the build |
| `t` | `*Target` | the target |
| `l` | `*Layout` | the layout of the module's types |
| `cache` | `*Cache` | the analyses of the module's functions |
| `buf` | `Buffer` | the module's instructions |
| `next` | `u32` | the next id |
| `shapes` | `std.collections.vector.Vector[Shape]` | the types declared once by their shape |
| `heads` | `std.collections.map.Map[u64, u32]` | one past the index of the newest shape of each shape hash |
| `lists` | `std.collections.vector.Vector[u32]` | the runs shapes and signatures hold |
| `types` | `std.collections.map.Map[u64, u32]` | each ir type's id, by its index and the key of its layout |
| `constants` | `std.collections.map.Map[u64, u32]` | each constant's id, by its index and the key of its layout |
| `made` | `std.collections.map.Map[Made, u32]` | each scalar constant's id, by its type and bits |
| `specs` | `std.collections.map.Map[u32, u32]` | each specialization constant's id, by its SpecId |
| `closed` | `bool` | whether the module holds only what its entry points reach (mirl.target.spirv.module) |
| `held` | `std.collections.vector.Vector[bool]` | whether the module holds each global |
| `globals` | `std.collections.vector.Vector[u32]` | each global's variable, NONE for one it does not hold |
| `classes` | `std.collections.vector.Vector[u32]` | each global's storage class |
| `keys` | `std.collections.vector.Vector[u32]` | the key of the layout of what each global holds |
| `scopes` | `std.collections.vector.Vector[opt[u32]]` | the scope each global's non-private accesses are made at, none for a global whose accesses are private |
| `coherent` | `bool` | whether the module binds a coherent buffer |
| `images` | `bool` | whether the module binds a coherent storage image |
| `functions` | `std.collections.vector.Vector[u32]` | each function's id |
| `signatures` | `std.collections.vector.Vector[Signature]` | each function's signature |
| `sets` | `std.collections.vector.Vector[Imported]` | the extended instruction sets imported, each once, when first asked for |
| `relaxed` | `Relaxations` | the float relaxations the build permits every function |
| `floats` | `u32` | the widths of the float types the module declares, a bit per width: 1 for 16, 2 for 32 and 4 for 64 |
| `debug` | `Debug` | its debug information |
| `failed` | `opt[Error]` | the first refusal, after which nothing more is made |

### Imported

```mach
pub rec Imported {
    name: View;
    id:   u32;
}
```

an extended instruction set the module imports

| Field | Type | |
| :--- | :--- | :--- |
| `name` | `View` | the set's name, as OpExtInstImport imports it |
| `id` | `u32` | the id of its import |

## Functions

### init

```mach
pub fun init(a: *std.allocator.Allocator, m: *Module, b: *Build, t: *Target, l: *Layout, cache: *Cache, relaxed: Relaxations) Unit
```

a unit of no instructions over a module and its build

### beside_of

```mach
pub fun beside_of(a: *std.allocator.Allocator, t: *Target, catalog: *masc.core.extension.Catalog, ctx: *masc.core.state.Context, id: masc.core.requirement.Id) opt[masc.core.requirement.Id]
```

the extension a refusal of the capability `id` names beside it: the one that
brings it to target `t`, whose environment has it by no other way, and that
the context `ctx` does not hold, none for an atom that needs none

### beside

```mach
pub fun beside(u: *Unit, id: masc.core.requirement.Id) opt[masc.core.requirement.Id]
```

the extension a refusal of the capability `id` names beside it, under the
unit's build

### remedy

```mach
pub fun remedy(u: *Unit, r: masc.core.requirement.Requirement) opt[masc.core.requirement.Id]
```

the atom a refusal of the unmet requirement `r` names, what the target can
change, under the unit's build

### remedy_of

```mach
pub fun remedy_of(a: *std.allocator.Allocator, t: *Target, catalog: *masc.core.extension.Catalog, ctx: *masc.core.state.Context, r: masc.core.requirement.Requirement) opt[masc.core.requirement.Id]
```

the atom a refusal of the unmet requirement `r` names under the context
`ctx` of target `t`, what the target can change: the first atom the context
lacks of the first way the environment's bound admits, which the target names
in `ext`, else the version the bound lacks for the first way a newer
environment admits, else the first atom the context lacks of the first way. a
host that states no bound admits every way. a front end that refuses a call
before the back end runs names the same atom through it

### dnit

```mach
pub fun dnit(u: *Unit)
```

give back a unit's storage

### fail

```mach
pub fun fail(u: *Unit, why: Error)
```

keep the first refusal

### lost

```mach
pub fun lost(u: *Unit, why: std.allocator.Error)
```

keep the allocator's refusal

### ok

```mach
pub fun ok(u: *Unit) bool
```

whether nothing was refused yet

### keep

```mach
pub fun keep(u: *Unit, got: err[std.allocator.Error])
```

keep a refusal of storage

### fresh

```mach
pub fun fresh(u: *Unit) u32
```

the next id

### put

```mach
pub fun put(u: *Unit, section: usize, row: u32, slots: *Slot, n: usize)
```

hold an instruction of a row in a section

### holds

```mach
pub fun holds(ctx: *masc.core.state.Context, id: masc.core.requirement.Id) bool
```

whether a context holds an atom, Linkage and the extension link-once
linkage needs held of every module, as only an object states linkage

### meets

```mach
pub fun meets(ctx: *masc.core.state.Context, alt: masc.core.requirement.Alternative) bool
```

whether a context meets one way of a requirement

### admits

```mach
pub fun admits(u: *Unit, r: masc.core.requirement.Requirement) bool
```

whether the build meets some way of a requirement, as a row with none is met

### import_of

```mach
pub fun import_of(u: *Unit, name: View) u32
```

the id of the import of an extended instruction set, imported the first
time it is asked for and never twice

### need

```mach
pub fun need(u: *Unit, id: masc.core.requirement.Id)
```

an atom the module needs that no row states

### list

```mach
pub fun list(u: *Unit, ids: *u32, n: usize) Span
```

a run of ids held as a list of slots

### numbers

```mach
pub fun numbers(u: *Unit, values: *u32, n: usize) Span
```

a run of immediates held as a list of slots

### slots

```mach
pub fun slots(u: *Unit, values: *Slot, n: usize) Span
```

a run of slots held

### text

```mach
pub fun text(u: *Unit, v: View) Span
```

a string's bytes held

### words

```mach
pub fun words(u: *Unit, value: u64, n: u32) Span
```

a number's whole words held

### keep_list

```mach
pub fun keep_list(u: *Unit, ids: *u32, n: usize) Span
```

a run of the unit's lists, copied

### enumerant

```mach
pub fun enumerant(value: u32) Slot
```

the slot of an enumerant of no params

### enumerant_of

```mach
pub fun enumerant_of(value: u32, params: Span) Slot
```

the slot of an enumerant of params

### signature

```mach
pub fun signature(u: *Unit, f: Function) *Signature
```

the signature of a function

### cache_key

```mach
pub fun cache_key(ty: Type, key: u32) u64
```

the key an ir type and a layout are cached by

