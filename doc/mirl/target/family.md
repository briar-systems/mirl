[mirl](../README.md) / [target](README.md) / **family**

# mirl.target.family

a target family: the targets one back end serves, as one registered record

a family admits a target by its declared capabilities alone, opens the
target's build, states the rows the target runs after the neutral prefix,
hands the scheduled module to its back end and gives back what it opened.
compile picks the one family that admits a target. a family lists the opcode
rows it serves, which only a target one of the families listing them serves
admits.

a family is added at these places:
- its record, and its row of mirl.target.families.
- its axes, a row of the list in mirl.target.assemble, which lies below every
  back end and so cannot read them off the records.
- where its back end refuses in errors of its own, a case of `Error` here,
  which mirl.failure.word words. a refusal of storage in it is read by its
  type (`mirl.base.fail.starved`).

Source: [`src/target/family.mach`](../../../src/target/family.mach)

Uses types from [`mirl.ct`](../ct.md), [`mirl.ir.text.printer`](../ir/text/printer.md), [`mirl.machine.compile`](../machine/compile.md), [`mirl.pass.failure`](../pass/failure.md), [`mirl.target.basis`](basis.md), [`mirl.target.spirv.error`](spirv/error.md), [`mirl.target.wasm.error`](wasm/error.md).

| Type | | |
| :--- | :--- | :--- |
| [`Foreign`](#foreign) | `rec` | an instruction whose opcode row is listed only by families that do not serve the target |
| [`Error`](#error) | `tag` | why a module was not compiled or its object not written |
| [`Admits`](#admits) | `def` | whether a family admits a target with these declarations |
| [`Open`](#open) | `def` | open a target's build in place with the extensions a build adds, leaving nothing to close when it refuses |
| [`Compile`](#compile) | `def` | compile a scheduled module over the build into mink's object, each function under the selection the module's table names, appending each warning it gives to the list it is handed |
| [`Close`](#close) | `def` | give back what `open` made |
| [`Grain`](#grain) | `tag` | the span of a program one compile of a family's back end takes |
| [`Family`](#family) | `rec` | one family |

---

## Types

### Foreign

```mach
pub rec Foreign {
    row:         *Row;
    function:    Function;
    instruction: Instruction;
}
```

an instruction whose opcode row is listed only by families that do not serve
the target

| Field | Type | |
| :--- | :--- | :--- |
| `row` | `*Row` | the row |
| `function` | `Function` | the function that holds it |
| `instruction` | `Instruction` | the instruction |

### Error

```mach
pub tag Error: u8 {
    unserved;
    several;
    foreign:    Foreign;
    open:       mirl.target.basis.Error;
    schedule:   mirl.pass.failure.Error;
    introduced: Foreign;
    scheduled:  mirl.ir.text.printer.Error;
    timing:     mirl.ct.Refused;
    alloc:      std.allocator.Error;
    output:     Output;
    register:   mirl.machine.compile.Failed;
    wasm:       mirl.target.wasm.error.Error;
    spirv:      mirl.target.spirv.error.Error;
    format:     Fail;
    link:       Fail;
    write:      std.io.writer.WriteError;
    unlisted;
    widened: Unwidened;
    extended;
}
```

why a module was not compiled or its object not written

| Case | Payload | |
| :--- | :--- | :--- |
| `unserved` |  | no family serves the target's declarations, and nothing ran |
| `several` |  | more than one family admits the target's declarations, and nothing ran |
| `foreign` | `Foreign` | the module of a checked build holds a row the target does not admit, and nothing ran |
| `open` | `mirl.target.basis.Error` | the family did not open the target's build |
| `schedule` | `mirl.pass.failure.Error` | the pass schedule failed |
| `introduced` | `Foreign` | the schedule left a row the target does not admit in the module of a checked build, and the back end did not run |
| `scheduled` | `mirl.ir.text.printer.Error` | the module's text after the schedule was not written to the writer the options name for it, and the back end did not run |
| `timing` | `mirl.ct.Refused` | a function that requires constant time holds a secret where it may hold none, or the target's set classifies no timing, and the back end did not run |
| `alloc` | `std.allocator.Error` | the allocator refused storage |
| `output` | `Output` | the family's back end writes no output of this kind |
| `register` | `mirl.machine.compile.Failed` | the register family's back end, mirl.machine.compile, refused the scheduled module, with where in it |
| `wasm` | `mirl.target.wasm.error.Error` | the webassembly family's back end, mirl.target.wasm.module, refused the scheduled module |
| `spirv` | `mirl.target.spirv.error.Error` | the spir-v family's back end, mirl.target.spirv.module, refused the scheduled module |
| `format` | `Fail` | mink does not lay out the system's object format, or refused the object |
| `link` | `Fail` | mink's link of the object into the image refused it, holding until the build is closed |
| `write` | `std.io.writer.WriteError` | the object's bytes were not written |
| `unlisted` |  | a listing was asked of a family whose back end writes none, and nothing ran |
| `widened` | `Unwidened` | the extensions a function names past the build's were not opened |
| `extended` |  | the module's target statement states extensions other than those the build was opened with |

### Admits

```mach
pub def Admits: fun(*Capabilities) bool
```

whether a family admits a target with these declarations

### Open

```mach
pub def Open: fun(*Build, *std.allocator.Allocator, *Target, Slice[str]) err[Error]
```

open a target's build in place with the extensions a build adds, leaving
nothing to close when it refuses

### Compile

```mach
pub def Compile: fun(*std.allocator.Allocator, *Module, *Build, *Target, Options, *Widenings, *std.collections.vector.Vector[Warning]) res[mink.model.object.Object, Error]
```

compile a scheduled module over the build into mink's object, each function
under the selection the module's table names, appending each warning it
gives to the list it is handed

### Close

```mach
pub def Close: fun(*Build)
```

give back what `open` made

### Grain

```mach
pub tag Grain: u8 {
    module;
    artifact;
}
```

the span of a program one compile of a family's back end takes

| Case | Payload | |
| :--- | :--- | :--- |
| `module` |  | each source module apart, as a relocatable object a link joins to the others, since every rule of what it writes holds of one function or one object |
| `artifact` |  | every module an artifact holds, its dependencies' included, as one module, since the rules of what it writes span the whole of it: a call tree from an entry point, an id unique across the module |

### Family

```mach
pub rec Family {
    name:    str;
    admits:  Admits;
    legal:   Slice[Step];
    open:    Open;
    back:    Compile;
    close:   Close;
    opcodes: Slice[*Row];
    lists:   bool;
    grain:   Grain;
    widens:  opt[Judge];
    folds:   Folds;
    takes:   Takes;
}
```

one family

| Field | Type | |
| :--- | :--- | :--- |
| `name` | `str` | its name, for diagnostics alone |
| `admits` | `Admits` | the targets it serves, by their declarations |
| `legal` | `Slice[Step]` | its rows, which run after the neutral prefix over the build it opened: every legalisation, and the neutral rows it runs again after them |
| `open` | `Open` | the opening of a target's build |
| `back` | `Compile` | its back end |
| `close` | `Close` | the release of a build it opened |
| `opcodes` | `Slice[*Row]` | the opcode rows it lists, by their identity, which a target no family listing them serves refuses |
| `lists` | `bool` | whether its back end writes masc's listing of the objects it makes, which only a family handing its code to masc's builder does |
| `grain` | `Grain` | the span of a program one compile takes |
| `widens` | `opt[Judge]` | the judge of a basis the module's table opens, where its back end compiles a function under the extensions it names past the build's, none where it compiles none (`mirl.target.widening`) |
| `folds` | `Folds` | whether its code names an address in the memory operand of the access that reads it (`mirl.target.folding`) |
| `takes` | `Takes` | whether its code reads a vector from memory in the operation that reads it, as `folds` is told |

