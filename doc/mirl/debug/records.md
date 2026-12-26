[mirl](../README.md) / [debug](README.md) / **records**

# mirl.debug.records

a module's debug table and its functions' variable ranges as the debug
records of the object masc made, see doc/ir/debug.md

mirl states the records and mink encodes them: the unit, whose directory is
the one the debug table states or "." for a module that states none, the
source types in debug table order with every size and member offset the
layout routine answers, the globals the debug table describes in module order, each
function in code order with marks at its start and end and how its source
declares it, its variables in the order it binds them, each in its scope with
a range per run of its spans that each take over where the one before ends, in
one place, in address order, where dwarf can state the location and the run
covers some code, the scopes in table order and the runs of code of each
function's scopes. a variable copied by inlining names the callee's own, whose
record stands in no function's variables. a mark is one
per label, so two labels at one place stay two addresses and one label named
twice is one. the object's format lowers the records, as dwarf 5 for every
format with an info row.

a location dwarf cannot state is left out of a variable's ranges, and a
piece of one is nowhere: a frame slot whose offset scales or that steps
which give a value read, a webassembly location with steps over it, a
constant wider than a word, a global or ssa location, and one with a step
dwarf cannot state, an add or subtract of something that is not a one-word
constant or any step past the address of the variable. a step that names no
width is passed over.

Source: [`src/debug/records.mach`](../../../src/debug/records.mach)

Uses types from [`mirl.debug.producer`](producer.md), [`mirl.ir.debug.record`](../ir/debug/record.md), [`mirl.ir.debug.table`](../ir/debug/table.md), [`mirl.ir.id`](../ir/id.md), [`mirl.ir.module`](../ir/module.md), [`mirl.target.record`](../target/record.md).

| Type | | |
| :--- | :--- | :--- |
| [`Span`](#span) | `rec` | where a variable is over part of a function's code |
| [`Run`](#run) | `rec` | a run of code of a debug scope, which every scope around it holds too |
| [`Subprogram`](#subprogram) | `rec` | one function's code |
| [`Request`](#request) | `rec` | everything the records are stated from |
| [`Error`](#error) | `tag` | why the records were not stated |

| Functions | |
| :--- | :--- |
| [`state`](#state) | state a module's debug records on the object masc made of it |

---

## Types

### Span

```mach
pub rec Span {
    binding:    mirl.ir.debug.record.Binding;
    start:      masc.build.state.Label;
    end:        masc.build.state.Label;
    where:      Where;
    expression: Expression;
    type:       Type;
}
```

where a variable is over part of a function's code

| Field | Type | |
| :--- | :--- | :--- |
| `binding` | `mirl.ir.debug.record.Binding` | the variable |
| `start` | `masc.build.state.Label` | the label its range begins at |
| `end` | `masc.build.state.Label` | the label its range ends at |
| `where` | `Where` | where it is, never unavailable |
| `expression` | `Expression` | the salvage steps over a location that is not pieces |
| `type` | `Type` | the ir type of what that location holds |

### Run

```mach
pub rec Run {
    scope: mirl.ir.debug.record.Scope;
    start: masc.build.state.Label;
    end:   masc.build.state.Label;
}
```

a run of code of a debug scope, which every scope around it holds too

| Field | Type | |
| :--- | :--- | :--- |
| `scope` | `mirl.ir.debug.record.Scope` | the innermost scope the code stands in |
| `start` | `masc.build.state.Label` | the label the run begins at |
| `end` | `masc.build.state.Label` | the label it ends at |

### Subprogram

```mach
pub rec Subprogram {
    function: mirl.ir.id.Function;
    start:    masc.build.state.Label;
    end:      masc.build.state.Label;
    spans:    Slice[Span];
    runs:     Slice[Run];
}
```

one function's code

| Field | Type | |
| :--- | :--- | :--- |
| `function` | `mirl.ir.id.Function` | the function of the module |
| `start` | `masc.build.state.Label` | the label of its first instruction |
| `end` | `masc.build.state.Label` | the label after its last |
| `spans` | `Slice[Span]` | where its variables are |
| `runs` | `Slice[Run]` | its code of debug scopes, the function's own body left out |

### Request

```mach
pub rec Request {
    a:         *std.allocator.Allocator;
    m:         *Module;
    l:         *Layout;
    b:         *masc.build.state.Builder;
    context:   *masc.core.state.Context;
    o:         *mink.model.object.Object;
    functions: Slice[Subprogram];
    globals:   Slice[opt[masc.build.state.Label]];
}
```

everything the records are stated from

| Field | Type | |
| :--- | :--- | :--- |
| `a` | `*std.allocator.Allocator` | the allocator the scratch takes |
| `m` | `*Module` | the module, whose debug table is finished |
| `l` | `*Layout` | the layout every size and offset is asked of |
| `b` | `*masc.build.state.Builder` | the builder that made the object, every label of the request its own |
| `context` | `*masc.core.state.Context` | the object's context, under which masc numbers a register's dwarf column |
| `o` | `*mink.model.object.Object` | the object the records are stated on, which holds none yet |
| `functions` | `Slice[Subprogram]` | the functions, in code order |
| `globals` | `Slice[opt[masc.build.state.Label]]` | the label of each global of the module by its id, some for every global the module defines |

### Error

```mach
pub tag Error: u8 {
    alloc:   std.allocator.Error;
    object:  Fail;
    table:   mirl.ir.debug.table.Error;
    module:  mirl.ir.module.Error;
    layout:  mirl.target.record.Error;
    refused: mirl.debug.producer.Error;
    number:  masc.core.register.Id;
    label:   masc.build.state.Label;
}
```

why the records were not stated

| Case | Payload | |
| :--- | :--- | :--- |
| `alloc` | `std.allocator.Error` | the allocator refused storage |
| `object` | `Fail` | mink refused a record or a name |
| `table` | `mirl.ir.debug.table.Error` | the debug table refused a read |
| `module` | `mirl.ir.module.Error` | the module refused a read |
| `layout` | `mirl.target.record.Error` | the layout gave a type no size or offset |
| `refused` | `mirl.debug.producer.Error` | a location dwarf does not write |
| `number` | `masc.core.register.Id` | a register masc's dwarf column numbers none |
| `label` | `masc.build.state.Label` | a label the object holds no place or symbol of |

## Functions

### state

```mach
pub fun state(r: *Request) err[Error]
```

state a module's debug records on the object masc made of it

| Parameter | |
| :--- | :--- |
| `r` | the request, whose module states at least one source file and whose object holds no debug records |
| **returns** | ok, or why the records were not stated, the object holding none of them |

