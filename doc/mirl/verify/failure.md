[mirl](../README.md) / [verify](README.md) / **failure**

# mirl.verify.failure

the verifier's refusals: the rule a module broke, where, and why

a refusal is a defect of the producer that made the module, never a
diagnostic about the program it was made from.

Source: [`src/verify/failure.mach`](../../../src/verify/failure.mach)

Uses types from [`mirl.target.record`](../target/record.md).

| Type | | |
| :--- | :--- | :--- |
| [`Rule`](#rule) | `def` | a rule, as an id into the rule table |
| [`Where`](#where) | `rec` | where a refusal happened, each id none when it does not apply |
| [`Failure`](#failure) | `rec` | one refusal, an internal failure of the module's producer |
| [`Error`](#error) | `tag` | why the verifier did not answer valid, or a check did not hold |
| [`Tree`](#tree) | `def` | the region tree of a function, read from what holds it, refused as a finding that says in a few words why the structure analysis refused the function |
| [`Trees`](#trees) | `rec` | the region trees of a module's functions, as the structure analysis holds them |
| [`Stage`](#stage) | `tag` | how far a module has come through its schedule |
| [`Scope`](#scope) | `tag` | whose bodies a run walks |
| [`Run`](#run) | `rec` | what every check reads |
| [`Check`](#check) | `def` | a rule's check: ok, or the first place the module breaks the rule, whose rule the walker states |

| Functions | |
| :--- | :--- |
| [`walks`](#walks) | whether a run walks the body of function `f` |
| [`module_wide`](#module_wide) | nowhere in particular, a module-wide fact |
| [`in_function`](#in_function) | a function, named |
| [`in_block`](#in_block) | a block of a function |
| [`at_instruction`](#at_instruction) | an instruction of a block of a function |
| [`at_global`](#at_global) | a global, named |
| [`at_constant`](#at_constant) | a constant |
| [`at_type`](#at_type) | a type |
| [`finding`](#finding) | a check's finding that its rule does not hold, the rule left to the walker |
| [`broken`](#broken) | a check's finding that its rule does not hold |
| [`unlaid`](#unlaid) | the finding of a failed query of the data layout: the allocator's refusal where storage was refused, else that the rule does not hold |
| [`probed`](#probed) | keep the allocator's refusal of a layout query whose check reads only that it failed, which the run then reports in place of what the check finds |
| [`exhausted`](#exhausted) | the allocator's refusal, which is never an answer of valid |

---

## Types

### Rule

```mach
pub def Rule: u32
```

a rule, as an id into the rule table

### Where

```mach
pub rec Where {
    function:    opt[Function];
    block:       opt[Block];
    instruction: opt[Instruction];
    location:    opt[Location];
    global:      opt[Global];
    constant:    opt[Constant];
    type:        opt[Type];
    name:        View;
    referenced:  View;
    set:         View;
    op:          View;
    form:        View;
    extension:   View;
}
```

where a refusal happened, each id none when it does not apply

| Field | Type | |
| :--- | :--- | :--- |
| `function` | `opt[Function]` | the function |
| `block` | `opt[Block]` | the block of the function |
| `instruction` | `opt[Instruction]` | the instruction of the function |
| `location` | `opt[Location]` | the source location the instruction was built for, none for none |
| `global` | `opt[Global]` | the global |
| `constant` | `opt[Constant]` | the constant |
| `type` | `opt[Type]` | the type |
| `name` | `View` | the symbol name of the function or global, empty for neither |
| `referenced` | `View` | the symbol name of the symbol a refusal finds the address of, empty for none |
| `set` | `View` | the instruction set a refused target op names, empty for none |
| `op` | `View` | the op that target op names in its set, empty for none |
| `form` | `View` | how a program writes a refused target op instead, in the words of its catalog's refusal, empty for none |
| `extension` | `View` | the extension a function admits that its target's instruction set does not know, empty for none |

### Failure

```mach
pub rec Failure {
    rule: Rule;
    at:   Where;
    what: str;
}
```

one refusal, an internal failure of the module's producer

| Field | Type | |
| :--- | :--- | :--- |
| `rule` | `Rule` | the rule broken, which the walker states of what a check found |
| `at` | `Where` | where |
| `what` | `str` | a short description of the fact that does not hold |

### Error

```mach
pub tag Error: u8 {
    alloc:   std.allocator.Error;
    refused: Failure;
}
```

why the verifier did not answer valid, or a check did not hold

| Case | Payload | |
| :--- | :--- | :--- |
| `alloc` | `std.allocator.Error` | the allocator refused storage, so nothing was verified |
| `refused` | `Failure` | the module breaks a rule |

### Tree

```mach
pub def Tree: fun(ptr, Function) res[*Structure, Error]
```

the region tree of a function, read from what holds it, refused as a finding
that says in a few words why the structure analysis refused the function

### Trees

```mach
pub rec Trees {
    holder: ptr;
    of:     Tree;
}
```

the region trees of a module's functions, as the structure analysis holds
them

| Field | Type | |
| :--- | :--- | :--- |
| `holder` | `ptr` | what the lookup reads |
| `of` | `Tree` | the tree of one function, valid until the holder changes |

### Stage

```mach
pub tag Stage: u8 {
    given;
    open;
    legal: Trees;
}
```

how far a module has come through its schedule

| Case | Payload | |
| :--- | :--- | :--- |
| `given` |  | as a front end gives it to a schedule, before any pass, so it holds no opcode only a pass makes, no body whose entry is placed, and no rule that holds of legal code applies |
| `open` |  | before legalisation, so no rule that holds of legal code applies |
| `legal` | `Trees` | past every legalisation, with the region tree of each function |

### Scope

```mach
pub tag Scope: u8 {
    whole;
    changed: Slice[bool];
}
```

whose bodies a run walks. the module-wide facts, its globals, signatures,
declarations and type table, are held whatever the scope

| Case | Payload | |
| :--- | :--- | :--- |
| `whole` |  | every function's |
| `changed` | `Slice[bool]` | the functions a pass changed, one mark per function, every other one held to the rules by the run before it. a function past the marks is one the pass added, and is walked |

### Run

```mach
pub rec Run {
    m:       *Module;
    target:  *Target;
    layout:  Layout;
    stage:   Stage;
    scope:   Scope;
    secrecy: opt[Failure];
    starved: opt[std.allocator.Error];
}
```

what every check reads

| Field | Type | |
| :--- | :--- | :--- |
| `m` | `*Module` | the module |
| `target` | `*Target` | the target it was built for |
| `layout` | `Layout` | the module's types laid out for that target |
| `stage` | `Stage` | how far the module has come |
| `scope` | `Scope` | whose bodies the run walks |
| `secrecy` | `opt[Failure]` | the first instruction whose results' secrecy is not its row's, as the typing walk found it for the secrecy rule, none for none |
| `starved` | `opt[std.allocator.Error]` | the allocator's refusal of a layout query a check answered as a yes or no (`probed`), none for none |

### Check

```mach
pub def Check: fun(*Run) err[Error]
```

a rule's check: ok, or the first place the module breaks the rule, whose
rule the walker states

## Functions

### walks

```mach
pub fun walks(run: *Run, f: usize) bool
```

whether a run walks the body of function `f`

### module_wide

```mach
pub fun module_wide() Where
```

nowhere in particular, a module-wide fact

### in_function

```mach
pub fun in_function(m: *Module, f: Function) Where
```

a function, named

### in_block

```mach
pub fun in_block(m: *Module, f: Function, k: Block) Where
```

a block of a function

### at_instruction

```mach
pub fun at_instruction(m: *Module, f: Function, k: Block, i: Instruction) Where
```

an instruction of a block of a function

### at_global

```mach
pub fun at_global(m: *Module, g: Global) Where
```

a global, named

### at_constant

```mach
pub fun at_constant(c: Constant) Where
```

a constant

### at_type

```mach
pub fun at_type(ty: Type) Where
```

a type

### finding

```mach
pub fun finding(at: Where, what: str) Failure
```

a check's finding that its rule does not hold, the rule left to the walker

### broken

```mach
pub fun broken(at: Where, what: str) err[Error]
```

a check's finding that its rule does not hold

### unlaid

```mach
pub fun unlaid(e: mirl.target.record.Error, at: Where, what: str) err[Error]
```

the finding of a failed query of the data layout: the allocator's refusal where storage was refused, else
that the rule does not hold

### probed

```mach
pub fun probed(run: *Run, e: mirl.target.record.Error)
```

keep the allocator's refusal of a layout query whose check reads only that it failed, which the run then reports
in place of what the check finds

| Parameter | |
| :--- | :--- |
| `run` | the run |
| `e` | why the layout did not answer |

### exhausted

```mach
pub fun exhausted(e: std.allocator.Error) err[Error]
```

the allocator's refusal, which is never an answer of valid

