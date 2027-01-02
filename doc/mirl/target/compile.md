[mirl](../README.md) / [target](README.md) / **compile**

# mirl.target.compile

the compilation of a module for a target, the entry mach calls

the pipeline is the one the target's family states, chosen by the target's
declarations, never its name. what depends on the target alone is made once
per build, in a `Prepared` the caller holds across every module it
compiles: `init` reads the family registry and takes the one family that
admits the target, refusing a target none or several admit before anything
runs, lists the owners of the registry's opcode rows and has the family
open the build, whose back end validates its static tables there. each
`compile` of a checked build refuses a module holding an opcode row a
family that does not serve the target owns, before the schedule and before
the back end, a rule the caller upholds otherwise. it runs the neutral
prefix and the family's rows over the build, and hands the scheduled module
to the family's back end, so the schedule and the back end read the one
build. it makes the module's table of the selection each function stands on
first (`mirl.target.widening`), which both read. before the back end, a module holding a function
that requires constant time is refused when the target's set classifies no
timing, as spir-v's, and when the ir's oblivious check finds a secret where
it may hold none, so every family keeps the discipline, wasm's whose timing
is not guaranteed among them. `write` lays the object out in the default
object format the target's system states, through the build's registry of
mink's formats.

Source: [`src/target/compile.mach`](../../../src/target/compile.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Prepared`](#prepared) | `rec` | a target made ready once per build, which every module the build compiles for it reads: the one family that serves it, the owners of the registry's opcode rows and the build the family opened, with its format registry and what the family keeps of its own |
| [`Compiled`](#compiled) | `rec` | what a compilation made: the object, the warnings it gave and the remarks, which the caller owns and gives back with `compiled_dnit` |

| Functions | |
| :--- | :--- |
| [`init`](#init) | make a target ready over mirl's registry, once per build |
| [`init_in`](#init_in) | make a target ready over a registry of families, once per build: a target no one family serves is refused, and so is one whose index of the owners of the opcode rows the allocator refuses storage for |
| [`dnit`](#dnit) | give back what `init` made, once no module is being compiled over it |
| [`compile`](#compile) | compile a module for a prepared target |
| [`widen`](#widen) | the selection each function of `m` stands on, the module's table made in place of `w` before the schedule, which the schedule and the back end read |
| [`compiled_dnit`](#compiled_dnit) | give back what a compilation made: its object, its warnings, its remarks and what it says it made |
| [`optimise`](#optimise) | run the pass schedule a prepared target runs over a module, without compiling it: the neutral prefix and the family's rows over the build |
| [`write`](#write) | write an object in the object format of the target's system, through the build's format registry: as the object it is, or where the output is the final image and the object is relocatable, as the module mink's link makes of it alone |

---

## Types

### Prepared

```mach
pub rec Prepared {
    target: *Target;
    added:  Slice[str];
    family: *Family;
    owners: Owners;
    build:  Build;
    found:  mink.link.search.Found;
}
```

a target made ready once per build, which every module the build compiles
for it reads: the one family that serves it, the owners of the registry's
opcode rows and the build the family opened, with its format registry and
what the family keeps of its own. the caller makes it with `init` before
its first module, hands it to `compile` and `write` for each, and gives it
back with `dnit` after its last. it is made in place and stays put until
`dnit`, since the build points into itself

| Field | Type | |
| :--- | :--- | :--- |
| `target` | `*Target` | the target, which outlives it |
| `family` | `*Family` | the family that serves the target |
| `owners` | `Owners` | the owners of the registry's opcode rows |
| `build` | `Build` | the build the family opened for the target |
| `found` | `mink.link.search.Found` | what mink's link of an image holds, the names its refusal carries, so a refusal `write` returns holds until `dnit` |

### Compiled

```mach
pub rec Compiled {
    object:   mink.model.object.Object;
    warnings: std.collections.vector.Vector[Warning];
    remarks:  std.collections.vector.Vector[Remark];
    applied:  std.collections.vector.Vector[Applied];
}
```

what a compilation made: the object, the warnings it gave and the remarks, which the
caller owns and gives back with `compiled_dnit`

| Field | Type | |
| :--- | :--- | :--- |
| `object` | `mink.model.object.Object` | mink's object in memory |
| `warnings` | `std.collections.vector.Vector[Warning]` | the warnings the compilation gave, in the order it gave them |
| `remarks` | `std.collections.vector.Vector[Remark]` | the remarks the schedule gave (`mirl.target.remark`), empty where the build asked for none |
| `applied` | `std.collections.vector.Vector[Applied]` | the optimizations it made that it says so of (`mirl.target.remark.Applied`), empty as `remarks` is |

## Functions

### init

```mach
pub fun init(p: *Prepared, a: *std.allocator.Allocator, t: *Target, added: Slice[str]) err[Error]
```

make a target ready over mirl's registry, once per build

| Parameter | |
| :--- | :--- |
| `p` | where it is made, and stays until `dnit` |
| `a` | the allocator the owners index and the build take |
| `t` | the target, which outlives it |
| `added` | extension names the build adds to the target's baseline, which outlive it |
| **returns** | ok, or why it was not made, leaving nothing to close |

### init_in

```mach
pub fun init_in(p: *Prepared, registry: Slice[*Family], a: *std.allocator.Allocator, t: *Target, added: Slice[str]) err[Error]
```

make a target ready over a registry of families, once per build: a target
no one family serves is refused, and so is one whose index of the owners of
the opcode rows the allocator refuses storage for

| Parameter | |
| :--- | :--- |
| `p` | where it is made, and stays until `dnit` |
| `registry` | the families, which outlive it |
| `a` | the allocator the owners index and the build take |
| `t` | the target, which outlives it |
| `added` | extension names the build adds to the target's baseline, which outlive it |
| **returns** | ok, or why it was not made, leaving nothing to close |

### dnit

```mach
pub fun dnit(p: *Prepared)
```

give back what `init` made, once no module is being compiled over it

### compile

```mach
pub fun compile(p: *Prepared, a: *std.allocator.Allocator, m: *Module, o: Options) res[Compiled, Error]
```

compile a module for a prepared target. a checked build refuses a module
holding an opcode row the target does not admit before the schedule, and one
the schedule left holding such a row before the back end. the object states
the target's operating system and environment whatever family made it. a
warning, and a remark where the build asks for them, is returned with the
object, never written, and a refused module returns none. where the options name a writer for it, the module's text is
written there once the schedule has run, before the constant-time gate and
the back end, so a module they refuse still has it

| Parameter | |
| :--- | :--- |
| `p` | the target, made ready for the build |
| `a` | the allocator every stage, the object and the warnings take |
| `m` | the module, which the pass schedule rewrites |
| `o` | the setting, whether it is checked, and the texts it writes besides the object |
| **returns** | the object and the warnings, or why it was not made |

### widen

```mach
pub fun widen(p: *Prepared, a: *std.allocator.Allocator, m: *Module, w: *Widenings) err[Error]
```

the selection each function of `m` stands on, the module's table made in
place of `w` before the schedule, which the schedule and the back end read.
`widening.dnit` gives it back, refused or not. a module whose target
statement states extensions other than those the build was opened with is
refused, so its text never names a build other than the one it is compiled by

| Parameter | |
| :--- | :--- |
| `p` | the target, made ready for the build, whose family decides whether any set is opened |
| `a` | the allocator the table's storage comes from |
| `m` | the module |
| `w` | where the table is made |
| **returns** | ok, or the module's extensions that are not the build's, or the first function whose extensions were not opened |

### compiled_dnit

```mach
pub fun compiled_dnit(c: *Compiled)
```

give back what a compilation made: its object, its warnings, its remarks and what it says it made

### optimise

```mach
pub fun optimise(p: *Prepared, m: *Module, o: Options, w: *Widenings, warnings: *std.collections.vector.Vector[Warning], remarks: *std.collections.vector.Vector[Remark], applied: *std.collections.vector.Vector[Applied]) err[Error]
```

run the pass schedule a prepared target runs over a module, without
compiling it: the neutral prefix and the family's rows over the build. a
checked build refuses a module holding an opcode row the target does not
admit before the schedule, and one the schedule left holding such a row
after it. the caller upholds that rule, so an unchecked build reads neither

| Parameter | |
| :--- | :--- |
| `p` | the target, made ready for the build |
| `m` | the module, which the schedule rewrites |
| `o` | how the module is compiled, of which the schedule reads the setting, whether every pass is verified, the float relaxations and the counters it fills |
| `w` | the module's table, from `widen`, whose function passes each read the selection their function stands on |
| `warnings` | the list the schedule's passes append the warnings they give to |
| `remarks` | the list the schedule's passes append the remarks they give to, nil for none |
| `applied` | the list they append what they made to, nil for none |
| **returns** | ok, or why the schedule refused the module |

### write

```mach
pub fun write(p: *Prepared, a: *std.allocator.Allocator, o: *mink.model.object.Object, output: Output, w: *std.io.writer.Writer) err[Error]
```

write an object in the object format of the target's system, through the
build's format registry: as the object it is, or where the output is the
final image and the object is relocatable, as the module mink's link makes
of it alone

| Parameter | |
| :--- | :--- |
| `p` | the target the object was made for, made ready for the build |
| `a` | the allocator the format's model and its bytes take |
| `o` | the object, as compile made it |
| `output` | what is written, the output compile was asked for |
| `w` | where the bytes are written |
| **returns** | ok, or why nothing or only part was written |

