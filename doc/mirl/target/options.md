[mirl](../README.md) / [target](README.md) / **options**

# mirl.target.options

how a module is compiled for a target, the one record every layer of a
compilation reads: the pass schedule, the family's back end and the
register machine's steps

Source: [`src/target/options.mach`](../../../src/target/options.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Output`](#output) | `tag` | what a back end writes |
| [`Options`](#options) | `rec` | how a module is compiled |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `UNWIND` | `bool` | `true` | whether a build keeps unwind tables when it does not say |
| `RELAX` | `bool` | `true` | whether a build lets the linker relax its code when it does not say owner ruling 2026-10-23 (#286): risc-v linker relaxation is on by default |

## Types

### Output

```mach
pub tag Output: u8 {
    object;
    image;
}
```

what a back end writes

| Case | Payload | |
| :--- | :--- | :--- |
| `object` |  | a relocatable object, which a link takes with others |
| `image` |  | a final image the target loads as it is, as a whole wasm module |

### Options

```mach
pub rec Options {
    output:    Output;
    optimise:  Optimise;
    checked:   bool;
    checks:    bool;
    machine:   opt[*std.io.writer.Writer];
    listing:   opt[*std.io.writer.Writer];
    relax:     bool;
    floats:    Relaxations;
    stats:     opt[*Stats];
    name:      str;
    unwind:    bool;
    report:    opt[*std.io.writer.Writer];
    scheduled: opt[*std.io.writer.Writer];
    closed:    bool;
    debug:     bool;
    remarks:   bool;
}
```

how a module is compiled

| Field | Type | |
| :--- | :--- | :--- |
| `output` | `Output` | what the back end writes, a relocatable object or a final image |
| `optimise` | `Optimise` | whether the build optimises, and the passes it turns on or off one by one |
| `checked` | `bool` | turn on every opt-in check together, off by default: verify the module before the first pass and after every pass, every function after every stage, prove every allocation and check every machine instruction against its row as it is appended. a module read from text is verified by its reader's caller whatever this says |
| `checks` | `bool` | insert the run-time checks of what the module promises (`mirl.promise.CHECK`), off by default, which a front end asks for in a build that checks its source at run time |
| `machine` | `opt[*std.io.writer.Writer]` | where the machine form text of the laid out functions is written, none for none |
| `listing` | `opt[*std.io.writer.Writer]` | where masc's listing of the object is written, none for none |
| `relax` | `bool` | whether the linker may relax the code, which a back end hands to its set's relax mode, RELAX unless the build says otherwise |
| `floats` | `Relaxations` | the float relaxations the build permits, read through mirl.ir.relaxation, none for exact semantics |
| `stats` | `opt[*Stats]` | where the compilation adds the time of each stage and its counts, read through mirl.base.stats, none to time and count nothing |
| `name` | `str` | the object's name, no other object's in a link it is linked in, as the module path a front end builds it from, which a format names what each object must hold apart from every other after |
| `unwind` | `bool` | whether the object states its functions' frames, from which the link writes unwind tables, UNWIND unless the build says otherwise. a naked function states none but where it is `noreturn`, whose frame is the outermost one |
| `report` | `opt[*std.io.writer.Writer]` | where the report of each optimisation pass that changed each function, and what it did, is written once the schedule ran (mirl.pass.driver), none for none |
| `scheduled` | `opt[*std.io.writer.Writer]` | where the module's text is written once the pass schedule has run and before the back end, as `mirl compile --emit ir` prints it, none for none |
| `closed` | `bool` | whether nothing outside the object refers to a definition of it, as a link that makes a finished module of it alone, so a back end may leave out what no root of its own reaches. false unless the build says so |
| `debug` | `bool` | whether the object states debug information: line facts from the locations its instructions carry, and the records of its debug table. a module may carry locations with this off, for remarks or a front end's own use, and then no back end writes them. it never changes the code |
| `remarks` | `bool` | whether the schedule records what it left undone and why (`mirl.target.remark`), given back with the object. it never changes the code |

