[mirl](../../README.md) / [target](../README.md) / [spirv](README.md) / **error**

# mirl.target.spirv.error

why the spir-v back end refused a scheduled module

Source: [`src/target/spirv/error.mach`](../../../../src/target/spirv/error.mach)

Uses types from [`mirl.ir.module`](../../ir/module.md), [`mirl.pass.refusal`](../../pass/refusal.md), [`mirl.target.basis`](../basis.md), [`mirl.target.record`](../record.md).

| Type | | |
| :--- | :--- | :--- |
| [`At`](#at) | `rec` | an instruction of a function |
| [`Unmet`](#unmet) | `rec` | a capability, extension or version the module needs that the selection does not hold |
| [`Passed`](#passed) | `rec` | a pointer a call passes into a storage class logical addressing lets no call pass it into |
| [`Mixed`](#mixed) | `rec` | a function whose pointer parameter one call passes a whole block variable and another a member or an element of one, which spir-v types apart |
| [`Exposed`](#exposed) | `rec` | an integer of a width the build carries (mirl.legal.narrow) reached where its 32-bit carrier would show: a pointer steps through a lone one, or an access reads or writes it as another type of its bits, and the carrier's bytes are not the integer's |
| [`Atomic`](#atomic) | `rec` | an atomic on memory of a storage class vulkan admits no atomic in |
| [`Site`](#site) | `tag` | where a refusal stands |
| [`Builtin`](#builtin) | `rec` | a built-in an entry point reaches from a stage it does not exist in |
| [`Handled`](#handled) | `rec` | a binding of a handle an entry point reaches from a stage the handle does not exist in, as the target's handle catalog states its stages |
| [`Staged`](#staged) | `rec` | an entry point that reaches what its stage does not have |
| [`Flat`](#flat) | `rec` | an integer or 64-bit input a fragment stage reads, which it reads only as Flat, read by a vertex stage too, whose inputs Flat may not decorate |
| [`Pushed`](#pushed) | `rec` | a push-constant block an entry point uses beside another, where it may use one |
| [`Specialized`](#specialized) | `rec` | a specialization constant whose id another one has |
| [`Sized`](#sized) | `rec` | compute stages whose workgroup sizes differ, one named by a specialization constant, where one WorkgroupSize built-in sizes every compute stage of the module |
| [`Layout`](#layout) | `rec` | a block whose layout places a byte where the rules of its class place it elsewhere |
| [`Pointee`](#pointee) | `rec` | memory a physical pointer reaches, laid out against the rules of a storage buffer |
| [`Rule`](#rule) | `tag` | the rule of a stage's interface a module breaks |
| [`Interface`](#interface) | `rec` | a stage's interface the module breaks a rule of |
| [`Unwritable`](#unwritable) | `tag` | why a binding admits no store |
| [`Stored`](#stored) | `rec` | a store that reaches a binding nothing may write |
| [`Loaded`](#loaded) | `rec` | a load that reaches a binding the program qualifies `writeonly` |
| [`Unadmitted`](#unadmitted) | `tag` | why an operand's value was refused |
| [`Brought`](#brought) | `rec` | the operands a value brings after the instruction's others, against what a call passes |
| [`Operand`](#operand) | `rec` | an operand of an intrinsic call |
| [`Valued`](#valued) | `rec` | an operand value an intrinsic call passes that its instruction does not admit |
| [`Imaged`](#imaged) | `rec` | an image an intrinsic call passes that its instruction does not take |
| [`Signature`](#signature) | `rec` | an operand of a kind its instruction does not admit there |
| [`Given`](#given) | `rec` | a result of a type its instruction does not give |
| [`Executed`](#executed) | `rec` | an instruction an entry point of an execution model it does not execute in reaches, as masc's typing of its row states the models |
| [`Encoding`](#encoding) | `rec` | what masc refused of the module |
| [`Import`](#import) | `tag` | what an image imports, which no other object defines for it |
| [`Bounded`](#bounded) | `rec` | an atom of a build's selection its environment does not hold: a capability past its bound that no extension the selection holds enables, an extension that needs a version past it, or such a version |
| [`Error`](#error) | `tag` | why a module was not compiled |

| Functions | |
| :--- | :--- |
| [`placement`](#placement) | the bytes a layout refusal places apart, after the subject a front end words in its own terms: `holds a value at byte n that rules place at byte m`, as `the block holds a value at byte 12 that std430 places at byte 16` |

---

## Types

### At

```mach
pub rec At {
    function:    Function;
    instruction: Instruction;
    location:    opt[Location];
}
```

an instruction of a function

| Field | Type | |
| :--- | :--- | :--- |
| `function` | `Function` | the function |
| `instruction` | `Instruction` | the instruction |
| `location` | `opt[Location]` | the source location it was built for, none for none |

### Unmet

```mach
pub rec Unmet {
    name: str;
    by:   str;
    at:   opt[At];
}
```

a capability, extension or version the module needs that the selection
does not hold

| Field | Type | |
| :--- | :--- | :--- |
| `name` | `str` | the atom, as the target names it |
| `by` | `str` | the extension that brings the capability to the environment, which the selection does not hold either, nil for none |
| `at` | `opt[At]` | the instruction that first named the need, none for one the module itself needs |

### Passed

```mach
pub rec Passed {
    at:    At;
    class: str;
    whole: bool;
}
```

a pointer a call passes into a storage class logical addressing lets no
call pass it into

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `At` | the call |
| `class` | `str` | the storage class, as spir-v names it |
| `whole` | `bool` | it is the whole variable or a parameter, where a part of one is not |

### Mixed

```mach
pub rec Mixed {
    at:        At;
    callee:    Function;
    parameter: u32;
    whole:     bool;
}
```

a function whose pointer parameter one call passes a whole block variable
and another a member or an element of one, which spir-v types apart

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `At` | the second call |
| `callee` | `Function` | the function |
| `parameter` | `u32` | the parameter, from 0 |
| `whole` | `bool` | the second call passes the whole variable, and the first a part |

### Exposed

```mach
pub rec Exposed {
    site:  Site;
    width: u32;
    needs: str;
}
```

an integer of a width the build carries (mirl.legal.narrow) reached where its
32-bit carrier would show: a pointer steps through a lone one, or an access
reads or writes it as another type of its bits, and the carrier's bytes are
not the integer's

| Field | Type | |
| :--- | :--- | :--- |
| `site` | `Site` | the instruction that takes the step or makes the access |
| `width` | `u32` | the integer's width |
| `needs` | `str` | the capability the width needs, as the target names it |

### Atomic

```mach
pub rec Atomic {
    at:    At;
    class: str;
}
```

an atomic on memory of a storage class vulkan admits no atomic in

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `At` | the atomic |
| `class` | `str` | the storage class, as spir-v names it |

### Site

```mach
pub tag Site: u8 {
    at:     At;
    global: Global;
}
```

where a refusal stands

| Case | Payload | |
| :--- | :--- | :--- |
| `at` | `At` | an instruction of a function |
| `global` | `Global` | a global as a whole, where no one instruction is the cause |

### Builtin

```mach
pub rec Builtin {
    entry:   Function;
    stage:   str;
    builtin: str;
    exists:  str;
}
```

a built-in an entry point reaches from a stage it does not exist in

| Field | Type | |
| :--- | :--- | :--- |
| `entry` | `Function` | the entry point |
| `stage` | `str` | its execution model, as spir-v names it |
| `builtin` | `str` | the built-in, as spir-v names it |
| `exists` | `str` | the execution models the built-in exists in, as spir-v names them |

### Handled

```mach
pub rec Handled {
    entry:  Function;
    stage:  str;
    exists: str;
    why:    str;
}
```

a binding of a handle an entry point reaches from a stage the handle does not
exist in, as the target's handle catalog states its stages

| Field | Type | |
| :--- | :--- | :--- |
| `entry` | `Function` | the entry point |
| `stage` | `str` | its execution model, as spir-v names it |
| `exists` | `str` | the execution models the handle exists in, as spir-v names them |
| `why` | `str` | the rule, as the catalog quotes it |

### Staged

```mach
pub rec Staged {
    entry: Function;
    stage: str;
}
```

an entry point that reaches what its stage does not have

| Field | Type | |
| :--- | :--- | :--- |
| `entry` | `Function` | the entry point |
| `stage` | `str` | its execution model, as spir-v names it |

### Flat

```mach
pub rec Flat {
    fragment: Function;
    vertex:   Function;
}
```

an integer or 64-bit input a fragment stage reads, which it reads only as
Flat, read by a vertex stage too, whose inputs Flat may not decorate

| Field | Type | |
| :--- | :--- | :--- |
| `fragment` | `Function` | the fragment entry point |
| `vertex` | `Function` | the vertex entry point |

### Pushed

```mach
pub rec Pushed {
    entry: Function;
    other: Global;
}
```

a push-constant block an entry point uses beside another, where it may use
one

| Field | Type | |
| :--- | :--- | :--- |
| `entry` | `Function` | the entry point |
| `other` | `Global` | the other block |

### Specialized

```mach
pub rec Specialized {
    id:    u32;
    other: Global;
}
```

a specialization constant whose id another one has

| Field | Type | |
| :--- | :--- | :--- |
| `id` | `u32` | the id |
| `other` | `Global` | the other constant's var |

### Sized

```mach
pub rec Sized {
    first:  Function;
    second: Function;
}
```

compute stages whose workgroup sizes differ, one named by a specialization
constant, where one WorkgroupSize built-in sizes every compute stage of the
module

| Field | Type | |
| :--- | :--- | :--- |
| `first` | `Function` | one stage |
| `second` | `Function` | the other |

### Layout

```mach
pub rec Layout {
    rules:   str;
    offset:  u64;
    placed:  u64;
    offered: opt[*Fact];
}
```

a block whose layout places a byte where the rules of its class place it
elsewhere

| Field | Type | |
| :--- | :--- | :--- |
| `rules` | `str` | the rules, as std140 or std430 |
| `offset` | `u64` | the first byte of the first scalar the two place apart, as the layout places it |
| `placed` | `u64` | where the rules place that byte |
| `offered` | `opt[*Fact]` | a fact the target's host offers and the build does not declare, under which the layout keeps the rules as written, none where no fact does |

### Pointee

```mach
pub rec Pointee {
    at:     At;
    layout: Layout;
}
```

memory a physical pointer reaches, laid out against the rules of a storage buffer

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `At` | the access that first reaches it |
| `layout` | `Layout` | where its layout and the rules place a byte apart |

### Rule

```mach
pub tag Rule: u8 {
    builtin:   Builtin;
    handle:    Handled;
    shared:    Staged;
    output:    Staged;
    flat:      Flat;
    push:      Pushed;
    spec:      Specialized;
    workgroup: Sized;
    narrow:    u32;
    layout:    Layout;
    unbound:   str;
}
```

the rule of a stage's interface a module breaks

| Case | Payload | |
| :--- | :--- | :--- |
| `builtin` | `Builtin` | a built-in reached from a stage it does not exist in |
| `handle` | `Handled` | a handle binding reached from a stage its handle does not exist in |
| `shared` | `Staged` | a Workgroup variable reached from a stage other than compute |
| `output` | `Staged` | an Output variable reached from a stage that has none |
| `flat` | `Flat` | an input that must be Flat for one stage and may not be for another |
| `push` | `Pushed` | two push-constant blocks one entry point uses |
| `spec` | `Specialized` | two specialization constants with one id |
| `workgroup` | `Sized` | compute stages whose workgroup sizes disagree |
| `narrow` | `u32` | a stage input or output of integers of this many bits, which no stage's interface carries |
| `layout` | `Layout` | a block laid out against the rules of its class |
| `unbound` | `str` | a variable of a storage class the host reaches by descriptor that lacks its descriptor set or binding: the class, as spir-v names it |

### Interface

```mach
pub rec Interface {
    site: Site;
    rule: Rule;
}
```

a stage's interface the module breaks a rule of

| Field | Type | |
| :--- | :--- | :--- |
| `site` | `Site` | where it breaks it |
| `rule` | `Rule` | the rule |

### Unwritable

```mach
pub tag Unwritable: u8 {
    qualified;
    push;
}
```

why a binding admits no store

| Case | Payload | |
| :--- | :--- | :--- |
| `qualified` |  | the program qualifies it `readonly` |
| `push` |  | it is a push-constant block, which only the host writes |

### Stored

```mach
pub rec Stored {
    site:    Site;
    binding: Global;
    why:     Unwritable;
}
```

a store that reaches a binding nothing may write

| Field | Type | |
| :--- | :--- | :--- |
| `site` | `Site` | the store, or the global that holds the binding's address |
| `binding` | `Global` | the binding |
| `why` | `Unwritable` | why it admits no store |

### Loaded

```mach
pub rec Loaded {
    site:    Site;
    binding: Global;
}
```

a load that reaches a binding the program qualifies `writeonly`

| Field | Type | |
| :--- | :--- | :--- |
| `site` | `Site` | the load, or the global that holds the binding's address |
| `binding` | `Global` | the binding |

### Unadmitted

```mach
pub tag Unadmitted: u8 {
    outside: str;
    brought: Brought;
}
```

why an operand's value was refused

| Case | Payload | |
| :--- | :--- | :--- |
| `outside` | `str` | no value the operand admits: the values it admits, as spir-v names them or their enumeration |
| `brought` | `Brought` | a value whose operands the call does not pass |

### Brought

```mach
pub rec Brought {
    brings: u32;
    passed: u32;
}
```

the operands a value brings after the instruction's others, against what a
call passes

| Field | Type | |
| :--- | :--- | :--- |
| `brings` | `u32` | the operands it brings |
| `passed` | `u32` | the operands the call passes in their place |

### Operand

```mach
pub rec Operand {
    at:      At;
    operand: u32;
}
```

an operand of an intrinsic call

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `At` | the call |
| `operand` | `u32` | the argument's position among the call's, from zero |

### Valued

```mach
pub rec Valued {
    operand: Operand;
    value:   u32;
    why:     Unadmitted;
}
```

an operand value an intrinsic call passes that its instruction does not admit

| Field | Type | |
| :--- | :--- | :--- |
| `operand` | `Operand` | the call and the operand |
| `value` | `u32` | the value |
| `why` | `Unadmitted` | why it is refused |

### Imaged

```mach
pub rec Imaged {
    operand: Operand;
    why:     str;
}
```

an image an intrinsic call passes that its instruction does not take

| Field | Type | |
| :--- | :--- | :--- |
| `operand` | `Operand` | the call and the image's operand |
| `why` | `str` | what the instruction takes of its image or its Image Operands |

### Signature

```mach
pub rec Signature {
    operand: Operand;
    admits:  str;
    why:     str;
}
```

an operand of a kind its instruction does not admit there

| Field | Type | |
| :--- | :--- | :--- |
| `operand` | `Operand` | the call and the operand |
| `admits` | `str` | what the operand admits, as gpu.md's operand kinds name it |
| `why` | `str` | the rule that says so, as masc quotes it, nil where `admits` says all of it |

### Given

```mach
pub rec Given {
    at:    At;
    gives: str;
    why:   str;
}
```

a result of a type its instruction does not give

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `At` | the call |
| `gives` | `str` | what the instruction gives |
| `why` | `str` | the rule that says so, as masc quotes it, nil where `gives` says all of it |

### Executed

```mach
pub rec Executed {
    at:     At;
    entry:  Function;
    stage:  str;
    models: str;
}
```

an instruction an entry point of an execution model it does not execute in
reaches, as masc's typing of its row states the models

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `At` | the instruction |
| `entry` | `Function` | the entry point |
| `stage` | `str` | the entry point's execution model, as spir-v names it |
| `models` | `str` | the models the instruction executes in, as spir-v names them |

### Encoding

```mach
pub rec Encoding {
    function: Function;
    message:  str;
}
```

what masc refused of the module

| Field | Type | |
| :--- | :--- | :--- |
| `function` | `Function` | the function whose code it refused, or past the module's functions for the module's own instructions |
| `message` | `str` | masc's words |

### Import

```mach
pub tag Import: u8 {
    function: Function;
    global:   Global;
}
```

what an image imports, which no other object defines for it

| Case | Payload | |
| :--- | :--- | :--- |
| `function` | `Function` | a function the module only declares |
| `global` | `Global` | a Private global the module only declares |

### Bounded

```mach
pub rec Bounded {
    atom: str;
    env:  str;
    by:   str;
}
```

an atom of a build's selection its environment does not hold: a
capability past its bound that no extension the selection holds enables,
an extension that needs a version past it, or such a version

| Field | Type | |
| :--- | :--- | :--- |
| `atom` | `str` | the atom, as the instruction set names it |
| `env` | `str` | the environment, or the system where it has none |
| `by` | `str` | the extension that would bring the capability to the environment, nil where nothing does |

### Error

```mach
pub tag Error: u8 {
    alloc:         std.allocator.Error;
    ir:            mirl.ir.module.Error;
    layout:        mirl.target.record.Error;
    basis:         mirl.target.basis.Error;
    analysis:      mirl.pass.refusal.Error;
    unselected:    At;
    untyped:       Type;
    unpointed:     At;
    reinterpreted: At;
    variable:      At;
    lone_payload:  Type;
    relaid:        At;
    storage:       Global;
    slot:          At;
    passed:        Passed;
    mixed:         Mixed;
    atomic:        Atomic;
    entry:         Function;
    workgroup:     Function;
    imported:      Import;
    replaceable:   Import;
    unmet:         Unmet;
    exposed:       Exposed;
    interface:     Interface;
    pointee:       Pointee;
    readonly:      Stored;
    writeonly:     Loaded;
    operand_value: Valued;
    not_constant:  Operand;
    signature:     Signature;
    result:        Given;
    flow:          At;
    unstructured:  Function;
    recursion:     At;
    encoding:      Encoding;
    builder:       masc.build.refusal.Refusal;
    container:     Fail;
    bound:         masc.core.extension.Error;
    bounded:       Bounded;
    image:         Imaged;
    executed:      Executed;
}
```

why a module was not compiled

| Case | Payload | |
| :--- | :--- | :--- |
| `alloc` | `std.allocator.Error` | the allocator refused storage |
| `ir` | `mirl.ir.module.Error` | the module refused a read |
| `layout` | `mirl.target.record.Error` | the data layout gave a type no extent |
| `basis` | `mirl.target.basis.Error` | the selection a linkage unit is read under was not opened |
| `analysis` | `mirl.pass.refusal.Error` | a function's structure was not read |
| `unselected` | `At` | an instruction spir-v has no form of yet |
| `untyped` | `Type` | a type spir-v has no form of here, as a pointer in memory, a handle of a kind the family states none of or a vector of a lane count spir-v has no vector of |
| `unpointed` | `At` | a pointer whose pointee no definition or use states |
| `reinterpreted` | `At` | an access through a pointer at a type other than what it points to, which logical addressing cannot reach |
| `variable` | `At` | a pointer chosen at run time, through a block parameter, a select or a call's result, which logical addressing reaches only through variable pointers |
| `lone_payload` | `Type` | a union that states cases stored to memory the host shares without the discriminant that selects one of them |
| `relaid` | `At` | a copy between two memories that lay the payloads of a tag out differently |
| `storage` | `Global` | a global whose address is used in another storage class than its own, or one whose class holds no value of its type |
| `slot` | `At` | a stack slot whose pointer is not into the target's slot class |
| `passed` | `Passed` | a call that passes a pointer no call may pass |
| `mixed` | `Mixed` | a pointer parameter one call passes a whole block and another a part of one |
| `atomic` | `Atomic` | an atomic on memory of a storage class it may not operate on |
| `entry` | `Function` | an entry point that takes or returns a value |
| `workgroup` | `Function` | an entry point whose workgroup names a dimension by a specialization constant the module has no 32-bit integer of |
| `imported` | `Import` | an image that imports a function or a global |
| `replaceable` | `Import` | a linkage unit that defines a replaceable function or global, which spir-v's linkage states no form of, and which binds a call by the id of the definition, never by its name |
| `unmet` | `Unmet` | a capability, extension or version the module needs that the selection does not hold |
| `exposed` | `Exposed` | an integer of a width the build carries reached where its carrier would show |
| `interface` | `Interface` | a rule of a stage's interface the module breaks |
| `pointee` | `Pointee` | memory a physical pointer reaches laid out against the rules of a storage buffer |
| `readonly` | `Stored` | a store that reaches a binding nothing may write |
| `writeonly` | `Loaded` | a load that reaches a binding nothing may read |
| `operand_value` | `Valued` | an intrinsic call's operand value its instruction does not admit |
| `not_constant` | `Operand` | an intrinsic call's operand that must be a constant and is not one |
| `signature` | `Signature` | an intrinsic call's operand of a kind its instruction does not admit there |
| `result` | `Given` | an intrinsic call's result of a type its instruction does not give |
| `flow` | `At` | an intrinsic call whose result is used where its instruction's result cannot flow |
| `unstructured` | `Function` | a function whose region tree the emitter cannot follow |
| `recursion` | `At` | a call an entry point's call tree holds back to the function that makes it, which no static call graph of spir-v holds |
| `encoding` | `Encoding` | masc refused an instruction |
| `builder` | `masc.build.refusal.Refusal` | masc's builder refused the module |
| `container` | `Fail` | mink's object refused the module |
| `bound` | `masc.core.extension.Error` | masc did not read the bound the target's host states |
| `bounded` | `Bounded` | the selection holds what the target's environment can hold no way |
| `image` | `Imaged` | an intrinsic call's image or Image Operands its instruction does not take |
| `executed` | `Executed` | an instruction reached from an entry point of an execution model it does not execute in |

## Functions

### placement

```mach
pub fun placement(w: *std.io.writer.Writer, l: Layout) res[usize, std.format.FormatError]
```

the bytes a layout refusal places apart, after the subject a front end words in its own terms: `holds a
value at byte n that rules place at byte m`, as `the block holds a value at byte 12 that std430 places
at byte 16`

| Parameter | |
| :--- | :--- |
| `w` | the writer the words go to |
| `l` | the refusal |
| **returns** | the bytes written, or the writer's failure |

