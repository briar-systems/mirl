[mirl](../README.md) / [failure](README.md) / **report**

# mirl.failure.report

what a failure of mirl's states beside its words: its class, the rule the source or the target breaks, what it is
about and where it stands

the words of a failure and its report are stated together (`mirl.failure.word`), so a front end reads the rule, the
subject, the function and the location here and derives none of them from the error again. a rule stands in no class
but `refused`, so what breaks an invariant of mirl's names none. a refusal the source or the target can clear that no
rule here covers takes a rule of its own, which every reader then answers for

Source: [`src/failure/report.mach`](../../../src/failure/report.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Rule`](#rule) | `tag` | the rule of the source's or the target's a refusal breaks |
| [`Class`](#class) | `tag` | what a failure's leaf is, which a tool's exit code follows |
| [`Subject`](#subject) | `tag` | what a failure is about beside the function it stands in |
| [`Report`](#report) | `rec` | a failure as data |

| Functions | |
| :--- | :--- |
| [`refused`](#refused) | a refusal by `rule` of no one function |
| [`refused_in`](#refused_in) | a refusal by `rule` of the function `f` at `at` |
| [`internal`](#internal) | a broken invariant of mirl's |
| [`environment`](#environment) | storage or output the environment refused |
| [`within`](#within) | `r` in the function `f` at `at` |
| [`about`](#about) | `r` about `s` |

---

## Types

### Rule

```mach
pub tag Rule: u8 {
    module;
    target;
    extension;
    operation;
    value;
    float;
    layout;
    convention;
    thread;
    pointer;
    name;
    pure;
    vectorised;
    section;
    relocation;
    format;
    registers;
    frame;
    size;
    secret;
    unclassified;
    unguaranteed;
    text;
    head;
    unadmitted;
    operand;
    block;
    naked;
    capability;
    shader;
    stage;
    interface;
    readonly;
    writeonly;
    argument;
    constant;
    kind;
    flow;
    recursion;
}
```

the rule of the source's or the target's a refusal breaks

| Case | Payload | |
| :--- | :--- | :--- |
| `module` |  | the module breaks a rule of the ir, which whoever made the module clears |
| `target` |  | the target as it is declared states or serves none of what the module needs, as a back end, an output, a convention row or a fact a legalisation reads |
| `extension` |  | an extension the target's instruction set does not know, or two that are not selected together |
| `operation` |  | an operation the build cannot make |
| `value` |  | a value of a type the target holds none of |
| `float` |  | a value of a float format the target holds no unit for and nothing computes |
| `layout` |  | a type the target's data layout gives no size or offset |
| `convention` |  | a value the calling convention passes none of |
| `thread` |  | a thread-local global the target or its image keeps none of |
| `pointer` |  | a pointer the target keeps in no memory or carries across no join that stays in one |
| `name` |  | a symbol of the module under a name mirl gives one of its own |
| `pure` |  | a function stated pure that reaches memory outside its frame |
| `vectorised` |  | a loop left scalar in a function that requires its loops vectorised |
| `section` |  | a section two symbols name with different kinds |
| `relocation` |  | an address the target's object format has no relocation for |
| `format` |  | what the format of the object or the image has no form for |
| `registers` |  | an instruction whose values no registers of the target meet its constraints with |
| `frame` |  | a frame of a size or shape the target's frame code does not write |
| `size` |  | a function larger than mirl numbers the positions of |
| `secret` |  | code that requires constant time and holds a secret where none may be, or whose check cannot follow it |
| `unclassified` |  | constant time required on a target that classifies no instruction's timing |
| `unguaranteed` |  | hard constant time required of code the build's target does not guarantee the timing of |
| `text` |  | an inline assembly block that does not read |
| `head` |  | the selection an inline assembly block states does not read |
| `unadmitted` |  | an inline assembly block that uses what its selection does not hold |
| `operand` |  | what an inline assembly block binds an operand to |
| `block` |  | what an inline assembly block does that no block may |
| `naked` |  | what a naked function holds or needs that none may |
| `capability` |  | a capability or an extension of a shader module's the build's selection or its environment does not hold |
| `shader` |  | what a shader module has no form of |
| `stage` |  | the shape of a shader stage's entry point |
| `interface` |  | what a shader stage reads, writes or binds |
| `readonly` |  | a store that reaches a binding nothing writes |
| `writeonly` |  | a load that reaches a binding nothing reads |
| `argument` |  | the value of an argument an intrinsic call does not admit, or the stage it runs in |
| `constant` |  | an argument of an intrinsic call that is no constant and must be |
| `kind` |  | an argument of a kind an intrinsic call does not take |
| `flow` |  | a result used where its instruction's result cannot flow |
| `recursion` |  | a call that reaches back to its caller where there is no call stack |

### Class

```mach
pub tag Class: u8 {
    refused: Rule;
    internal;
    environment;
}
```

what a failure's leaf is, which a tool's exit code follows

| Case | Payload | |
| :--- | :--- | :--- |
| `refused` | `Rule` | the input or its target breaks this rule, which the source or the target clears, or asks what mirl does not do yet |
| `internal` |  | a broken invariant of mirl's |
| `environment` |  | the allocator refused storage, or the output was not written |

### Subject

```mach
pub tag Subject: u8 {
    none;
    symbol: Symbol;
    ty:     Type;
    opcode: Opcode;
    name:   View;
}
```

what a failure is about beside the function it stands in

| Case | Payload | |
| :--- | :--- | :--- |
| `none` |  | nothing it names |
| `symbol` | `Symbol` | a function or global of the module |
| `ty` | `Type` | a type of the module |
| `opcode` | `Opcode` | an operation |
| `name` | `View` | what neither the module nor the opcode table holds, as an extension or a capability, borrowed from the failure |

### Report

```mach
pub rec Report {
    class:    Class;
    subject:  Subject;
    function: opt[Function];
    location: opt[Location];
}
```

a failure as data

| Field | Type | |
| :--- | :--- | :--- |
| `class` | `Class` | its class, and the rule of a refusal |
| `subject` | `Subject` | what it is about beside the function |
| `function` | `opt[Function]` | the function it stands in, none for the module, the build or a global |
| `location` | `opt[Location]` | the source location it stands at, none for one about the function as a whole or built for none |

## Functions

### refused

```mach
pub fun refused(rule: Rule) Report
```

a refusal by `rule` of no one function

### refused_in

```mach
pub fun refused_in(rule: Rule, f: Function, at: opt[Location]) Report
```

a refusal by `rule` of the function `f` at `at`

### internal

```mach
pub fun internal() Report
```

a broken invariant of mirl's

### environment

```mach
pub fun environment() Report
```

storage or output the environment refused

### within

```mach
pub fun within(r: Report, f: opt[Function], at: opt[Location]) Report
```

`r` in the function `f` at `at`

### about

```mach
pub fun about(r: Report, s: Subject) Report
```

`r` about `s`

