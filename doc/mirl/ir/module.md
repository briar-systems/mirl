[mirl](../README.md) / [ir](README.md) / **module**

# mirl.ir.module

modules: the functions, globals, constants and types one unit of code holds

a module names the target it was built for by the parts of its tuple, each
as its owner spells it, and the extensions its build adds over the tuple's
instruction set, and holds no layout of its own. the target's data layout
answers every size, alignment and offset.

Source: [`src/ir/module.mach`](../../../src/ir/module.mach)

Uses types from [`mirl.ir.debug.table`](debug/table.md), [`mirl.ir.function`](function.md), [`mirl.ir.global`](global.md), [`mirl.ir.opcode.check`](opcode/check.md), [`mirl.ir.type.calling`](type/calling.md), [`mirl.ir.type.table`](type/table.md).

| Type | | |
| :--- | :--- | :--- |
| [`Error`](#error) | `tag` | why a module refused a request |
| [`Tuple`](#tuple) | `rec` | the target a module is built for, each part of its tuple as its owner spells it |
| [`Module`](#module) | `rec` | one module |
| [`Scratch`](#scratch) | `rec` | the lists typing one instruction fills, emptied by each use and only valid within it |
| [`Size`](#size) | `rec` | the size of a module's code |
| [`Contents`](#contents) | `tag` | what a constant holds in memory, as its placement reads it |

| Functions | |
| :--- | :--- |
| [`tuple_stated`](#tuple_stated) | whether a tuple states every part, none of them empty |
| [`init`](#init) | create an empty module |
| [`trim_attributes`](#trim_attributes) | give back the attributes of a list past its first count, keeping the rest |
| [`attributes_dnit`](#attributes_dnit) | give back a function or global's attributes and their list |
| [`block_dnit`](#block_dnit) | give back everything a block of a function body owns |
| [`value_dnit`](#value_dnit) | give back everything a value of a function body owns |
| [`body_dnit`](#body_dnit) | give back everything a function body owns |
| [`drop_body`](#drop_body) | give back a function's body and leave it with none, a declaration of what another module defines |
| [`erase_function`](#erase_function) | erase a unit function nothing names: its body is given back, its name finds nothing, and the function stays only as an id no reference may name, which no back end emits and the text form does not write |
| [`take_back_function`](#take_back_function) | take back the function the module added last, which nothing names or calls: what it owns is given back, its name finds nothing, and the next function added takes its id, so no trace of it stays |
| [`function_dnit`](#function_dnit) | give back what a function owns: its declaration, attributes and body |
| [`global_dnit`](#global_dnit) | give back what a global owns: its section, secret ranges and attributes |
| [`dnit`](#dnit) | release everything the module holds |
| [`target`](#target) | the tuple of the target the module was built for, valid for its life |
| [`extensions`](#extensions) | the extensions the module's build adds over its tuple's instruction set, valid until they are stated again |
| [`extend`](#extend) | state the extensions the module's build adds over its tuple's instruction set in place of those it states, as a front end states the ones it opens the build's basis with, copying the names |
| [`retarget`](#retarget) | state another target for the module in place of the one it names, as a command line that names one does, copying the tuple, with no extension added over its instruction set until `extend` states one |
| [`state_language`](#state_language) | state the source language of the module's code, as its front end does |
| [`adopt_language`](#adopt_language) | state a source language the module holds a row of its own for, a copy of a name and code its caller keeps nothing of, as a reader of the text form states a language mirl has no row of |
| [`language`](#language) | the source language the module states, or none |
| [`names`](#names) | the interner the module's names are in: its own, or the one a compilation holds them in while it does |
| [`intern_name`](#intern_name) | the handle of the name `name` in the module's names, interned once, by which a function or global is declared |
| [`name_of`](#name_of) | the bytes of the name `n`, valid until the module's names grow or a compilation takes them, empty for a handle the module's names hold none of |
| [`lend`](#lend) | the module's names handed over, as a compilation hands them to the object it makes, the module holding an empty set in their place |
| [`lent_to`](#lent_to) | the module's names are read from `at`, where a compilation holds them |
| [`returned`](#returned) | the module's names given back by a refused compilation, which may hold more names than it was lent |
| [`take_back`](#take_back) | the module's names taken back from the object `o` they were lent to, which keeps an empty set in their place, as a refused compilation leaves the module naming what it declared |
| [`spent`](#spent) | the lend ended with the module's names kept by the object a compilation made, so the module names nothing |
| [`symbol_of`](#symbol_of) | the function or global the handle `n` names, or none |
| [`find`](#find) | the function or global a symbol name names, or none |
| [`unindex`](#unindex) | forget the symbol of a name, as a rollback of its declaration does |
| [`add_promise`](#add_promise) | a declaration with `p` added to the facts it states, which must be one `function.stated_promises` takes with them |
| [`narrow_relaxations`](#narrow_relaxations) | narrow the relaxations function `f` states of its own to `own`, its fact dropped where `own` is exact: an expansion into `f` of a callee whose relaxations differ takes from `f` each one an operation of the callee would then be under (`mirl.opt.inline`) |
| [`add_function`](#add_function) | declare a function, with an empty body |
| [`add_stated`](#add_stated) | state a declaration a call through a value trusts its callee to keep, as a function's declaration is: its name, a handle of the module's names, only spells it in a refusal and names no symbol, so nothing is emitted for it, and its linkage, extensions, alignment, section and loader priority state nothing |
| [`declaration`](#declaration) | the declaration `d` names, of a function of the module or stated by a call, valid until the module changes |
| [`secret_in`](#secret_in) | whether a secrecy mark binds in function `f`: the mark says secret and `f` requires constant time, which the walk of its code proves |
| [`function_data`](#function_data) | what a function is declared as |
| [`body`](#body) | the body of a function, for the body's edits |
| [`size`](#size-1) | the size of a module's code as it stands |
| [`constant_type`](#constant_type) | the type of a constant |
| [`contents`](#contents-1) | what a constant holds in memory, its elements' at any depth |
| [`constant_data`](#constant_data) | what a constant is, its lists valid for the life of the module |
| [`add_constant`](#add_constant) | add a constant |
| [`add_global`](#add_global) | add a global |
| [`describe_global`](#describe_global) | state the source variable a global is, or that none describes it |
| [`describe_function`](#describe_function) | state how the source declares a function, or that none does |
| [`global_data`](#global_data) | what a global is, its names valid for the life of the module |
| [`fixed`](#fixed) | whether global `g` is fixed: constant, defined by the module with an initial value, not thread-local, and replaced by nothing outside it, so every read of it at run time reads its initial value |
| [`initialize`](#initialize) | give a global its initial value, in place of any it had |
| [`attach`](#attach) | attach an attribute to a function or global |
| [`attributes`](#attributes) | the attributes attached to a function or global, valid until the next attach |
| [`bindings`](#bindings) | make a list of debug bindings that instructions can share |
| [`bound`](#bound) | the bindings a list holds, valid for the life of the module |
| [`publics`](#publics) | make a list of an alloca's public ranges that allocas can share |
| [`public_ranges`](#public_ranges) | the ranges a list of public ranges holds, valid for the life of the module |
| [`expression`](#expression) | make a salvage expression that records can share |
| [`steps`](#steps) | the steps an expression holds, valid for the life of the module |
| [`stepped`](#stepped) | the type a step gives from a value of a type, by its row: the one rule of what a step applies to, which an expression is typed by and a pass asks before it makes the step |
| [`salvaged`](#salvaged) | the type an expression gives from a value of a type, each step reading what the one before it gives (`stepped`) |

---

## Types

### Error

```mach
pub tag Error: u8 {
    alloc:  std.allocator.Error;
    types:  mirl.ir.type.table.Error;
    typing: mirl.ir.opcode.check.Error;
    name;
    taken:       Symbol;
    function:    Function;
    global:      Global;
    constant:    Constant;
    specialized: Constant;
    bindings:    Bindings;
    publics:     Publics;
    expression:  Expression;
    step:        u32;
    binding:     Binding;
    point:       u32;
    bound:       Value;
    block:       Block;
    value:       Value;
    instruction: Instruction;
    linkage;
    visibility;
    section;
    mismatch:  Type;
    alignment: u64;
    words;
    elements:  u32;
    element:   u32;
    payloads:  u32;
    incoming:  u32;
    parameter: u32;
    used:      Value;
    secret:    Value;
    placed:    Instruction;
    detached:  Instruction;
    erased:    Instruction;
    results:   u32;
    circular:  Value;
    edge:      u32;
    position:  u32;
    arguments: u32;
    removed:   Block;
    entry;
    reached:    Block;
    occupied:   Block;
    lowered:    Instruction;
    unkept:     Instruction;
    same:       Block;
    terminator: Instruction;
    piece:      u32;
    secrecy;
    absolute:   Constant;
    listed:     Value;
    preceded:   Block;
    convention: mirl.ir.type.calling.Calling;
    promise;
    proofs;
}
```

why a module refused a request

| Case | Payload | |
| :--- | :--- | :--- |
| `alloc` | `std.allocator.Error` | the allocator refused storage |
| `types` | `mirl.ir.type.table.Error` | the type table refused a read |
| `typing` | `mirl.ir.opcode.check.Error` | the instruction's opcode row refused it |
| `name` |  | an empty name or tuple part, or a name handle the module's names hold none of |
| `taken` | `Symbol` | a symbol name this function or global already has |
| `function` | `Function` | a function this module did not give out |
| `global` | `Global` | a global this module did not give out |
| `constant` | `Constant` | a constant this module did not give out |
| `specialized` | `Constant` | a specialization constant, whose bits are its consumer's to set, where a request reads a constant's bits |
| `bindings` | `Bindings` | a binding list this module did not give out |
| `publics` | `Publics` | a public range list this module did not give out |
| `expression` | `Expression` | a salvage expression this module did not give out |
| `step` | `u32` | a salvage step of a kind with no row, or an argument that is not what its row takes |
| `binding` | `Binding` | a binding the debug table did not give out |
| `point` | `u32` | a record position the block does not have |
| `bound` | `Value` | a value a record outside what is taken back reads |
| `block` | `Block` | a block the function's body did not give out |
| `value` | `Value` | a value the function's body did not give out |
| `instruction` | `Instruction` | an instruction the function's body did not give out |
| `linkage` |  | a linkage that is not a row of mink's symbol bindings |
| `visibility` |  | a visibility that is not a row of mink's symbol visibilities |
| `section` |  | a section kind that is not a row of mink's section kinds |
| `mismatch` | `Type` | a type that is not the type or kind the request needs |
| `alignment` | `u64` | an alignment that is not a power of two |
| `words` |  | a number whose words do not fit its type's width |
| `elements` | `u32` | an aggregate of this many elements, not what its type holds |
| `element` | `u32` | the aggregate element at this position is not of its member's type |
| `payloads` | `u32` | an aggregate of a union that states cases, whose element at this position is the second not zero |
| `incoming` | `u32` | this many incoming arguments, not one per edge into the block |
| `parameter` | `u32` | a parameter position the block does not have |
| `used` | `Value` | a value that still has uses |
| `secret` | `Value` | a secret value asked to stand where only a public one may |
| `placed` | `Instruction` | an instruction already placed in a block |
| `detached` | `Instruction` | an instruction placed in no block |
| `erased` | `Instruction` | an instruction taken out of its body |
| `results` | `u32` | an instruction of this many results, not as many as the one it replaces |
| `circular` | `Value` | a replacement that uses this result of the instruction it replaces |
| `edge` | `u32` | an edge position the instruction does not have |
| `position` | `u32` | this instruction does not stand where the edit needs it: in the block named, or after the instruction named |
| `arguments` | `u32` | this many arguments, not one per parameter of the target |
| `removed` | `Block` | a block taken out of its body |
| `entry` |  | the entry block, which stays in its body |
| `reached` | `Block` | a block that an edge still enters |
| `occupied` | `Block` | a block that still holds instructions |
| `lowered` | `Instruction` | an edit that would lower an instruction's secrecy mark |
| `unkept` | `Instruction` | an edit that would take an instruction's kept mark off it |
| `same` | `Block` | a block asked to take instructions from itself |
| `terminator` | `Instruction` | an edit that would move an instruction that ends its block |
| `piece` | `u32` | a record split into no part, or into parts that share a bit |
| `secrecy` |  | a global's secret ranges, a function's secret parameters or result, or an alloca's public ranges not stated as they may be |
| `absolute` | `Constant` | a fixed address asked for as a value of a body, where it stands only in a global's initial value |
| `listed` | `Value` | a value whose use list is out of step with the operands and arguments that name it |
| `preceded` | `Block` | a block whose predecessor list is out of step with the edges into it |
| `convention` | `mirl.ir.type.calling.Calling` | a signature's convention row, which a target's architecture has no row of that name for |
| `promise` |  | a function's promise that names no pointer of its signature's one result or of its parameters, states a fact the pointer cannot have, or names a pointer twice |
| `proofs` |  | a function's proof table with no place free, or a held result's path of more members than a proof holds |

### Tuple

```mach
pub rec Tuple {
    arch: View;
    sys:  View;
    env:  View;
    abi:  View;
    isa:  View;
}
```

the target a module is built for, each part of its tuple as its owner
spells it. every part is stated, and none is empty

| Field | Type | |
| :--- | :--- | :--- |
| `arch` | `View` | its architecture, by the name of its row in mink's catalog |
| `sys` | `View` | its system, by the name of its row in mink's catalog |
| `env` | `View` | its environment, by the name of the system's environment row in mink's catalog, or `none` for a system run under none |
| `abi` | `View` | its abi, by the name of a member of the architecture's convention axis |
| `isa` | `View` | the instruction set every machine of it has, as masc spells the selection |

### Module

```mach
pub rec Module {
    a:           *std.allocator.Allocator;
    target:      Tuple;
    ext:         Slice[View];
    language:    opt[*Language];
    adopted:     opt[*Language];
    types:       mirl.ir.type.table.Table;
    debug:       mirl.ir.debug.table.Table;
    functions:   std.collections.vector.Vector[mirl.ir.function.Node];
    stated:      std.collections.vector.Vector[FunctionData];
    globals:     std.collections.vector.Vector[mirl.ir.global.Node];
    constants:   std.collections.vector.Vector[ConstantData];
    bindings:    std.collections.vector.Vector[Slice[Binding]];
    publics:     std.collections.vector.Vector[Slice[mirl.ir.global.Range]];
    expressions: std.collections.vector.Vector[Slice[Step]];
    names:       Interner;
    lent:        opt[*Interner];
    symbols:     std.collections.vector.Vector[opt[Symbol]];
    scratch:     Scratch;
}
```

one module

| Field | Type | |
| :--- | :--- | :--- |
| `a` | `*std.allocator.Allocator` | the allocator everything the module holds is taken from |
| `target` | `Tuple` | the tuple of the target it was built for, resolved by mirl.target |
| `ext` | `Slice[View]` | the extensions its build adds over the tuple's instruction set, as masc spells each, none for a build of the instruction set alone |
| `language` | `opt[*Language]` | the source language its front end stated, or none |
| `adopted` | `opt[*Language]` | the language it holds a row of its own for, as a reader of the text form makes one, or none |
| `types` | `mirl.ir.type.table.Table` | its type table |
| `debug` | `mirl.ir.debug.table.Table` | its debug table |
| `functions` | `std.collections.vector.Vector[mirl.ir.function.Node]` | its functions, indexed by id |
| `stated` | `std.collections.vector.Vector[FunctionData]` | the declarations calls through a value state their callees keep, indexed by id, each a function's declaration that no function of the module has and no symbol names (`add_stated`) |
| `globals` | `std.collections.vector.Vector[mirl.ir.global.Node]` | its globals, indexed by id |
| `constants` | `std.collections.vector.Vector[ConstantData]` | its constants, indexed by id |
| `bindings` | `std.collections.vector.Vector[Slice[Binding]]` | its lists of debug bindings, the empty list first |
| `publics` | `std.collections.vector.Vector[Slice[mirl.ir.global.Range]]` | its lists of an alloca's public ranges, the first standing for no statement |
| `expressions` | `std.collections.vector.Vector[Slice[Step]]` | its salvage expressions, the empty one first |
| `names` | `Interner` | the names its functions and globals are declared by, interned once, which a compilation hands to the object it makes (see `lend`) |
| `lent` | `opt[*Interner]` | where its names are while a compilation holds them, none while the module holds them |
| `symbols` | `std.collections.vector.Vector[opt[Symbol]]` | per name, by its handle's index, the function or global it names |
| `scratch` | `Scratch` | the lists typing an instruction fills, kept across instructions so making one allocates none |

### Scratch

```mach
pub rec Scratch {
    types:   std.collections.vector.Vector[Type];
    secret:  std.collections.vector.Vector[bool];
    edges:   std.collections.vector.Vector[mirl.ir.opcode.check.Edge];
    results: std.collections.vector.Vector[Type];
}
```

the lists typing one instruction fills, emptied by each use and only valid
within it

| Field | Type | |
| :--- | :--- | :--- |
| `types` | `std.collections.vector.Vector[Type]` | operand types, then each edge's argument and parameter types |
| `secret` | `std.collections.vector.Vector[bool]` | whether each operand is secret |
| `edges` | `std.collections.vector.Vector[mirl.ir.opcode.check.Edge]` | each edge's argument and parameter types, as views of types |
| `results` | `std.collections.vector.Vector[Type]` | the result types the check gives |

### Size

```mach
pub rec Size {
    functions:    usize;
    instructions: usize;
}
```

the size of a module's code

| Field | Type | |
| :--- | :--- | :--- |
| `functions` | `usize` | the functions with a body |
| `instructions` | `usize` | the instructions placed in the blocks of those bodies that were not erased |

### Contents

```mach
pub tag Contents: u8 {
    zeros;
    bytes;
    addresses;
}
```

what a constant holds in memory, as its placement reads it

| Case | Payload | |
| :--- | :--- | :--- |
| `zeros` |  | every bit zero |
| `bytes` |  | bits not all zero, or bits its consumer sets, and no address |
| `addresses` |  | an address of a symbol, which a relocation fills |

## Functions

### tuple_stated

```mach
pub fun tuple_stated(t: Tuple) bool
```

whether a tuple states every part, none of them empty

### init

```mach
pub fun init(a: *std.allocator.Allocator, target: Tuple) res[Module, Error]
```

create an empty module

| Parameter | |
| :--- | :--- |
| `a` | the allocator the module takes its storage from |
| `target` | the tuple of the target it is built for, which is copied |
| **returns** | the module, or why it was refused |

### trim_attributes

```mach
pub fun trim_attributes(a: *std.allocator.Allocator, list: *std.collections.vector.Vector[Attribute], count: usize) err[std.allocator.Error]
```

give back the attributes of a list past its first count, keeping the rest

| Parameter | |
| :--- | :--- |
| `a` | the allocator of the list's module |
| `list` | the attributes of a function or global |
| `count` | how many to keep |
| **returns** | ok, or the allocator's refusal of the first release that failed |

### attributes_dnit

```mach
pub fun attributes_dnit(a: *std.allocator.Allocator, list: *std.collections.vector.Vector[Attribute]) err[std.allocator.Error]
```

give back a function or global's attributes and their list

### block_dnit

```mach
pub fun block_dnit(a: *std.allocator.Allocator, k: *BlockData) err[std.allocator.Error]
```

give back everything a block of a function body owns

| Parameter | |
| :--- | :--- |
| `a` | the allocator of the body's module |
| `k` | the block |
| **returns** | ok, or the allocator's refusal of the first release that failed |

### value_dnit

```mach
pub fun value_dnit(a: *std.allocator.Allocator, v: *ValueData) err[std.allocator.Error]
```

give back everything a value of a function body owns

| Parameter | |
| :--- | :--- |
| `a` | the allocator of the body's module |
| `v` | the value |
| **returns** | ok, or the allocator's refusal of the first release that failed |

### body_dnit

```mach
pub fun body_dnit(a: *std.allocator.Allocator, b: *mirl.ir.function.Body) err[std.allocator.Error]
```

give back everything a function body owns

| Parameter | |
| :--- | :--- |
| `a` | the allocator of the body's module |
| `b` | the body |
| **returns** | ok, or the allocator's refusal of the first release that failed |

### drop_body

```mach
pub fun drop_body(m: *Module, f: Function) err[Error]
```

give back a function's body and leave it with none, a declaration of what another module defines

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `f` | the function |
| **returns** | ok, or why it was refused: a function the module did not give out, or the allocator's refusal of the first release that failed, the body left empty either way |

### erase_function

```mach
pub fun erase_function(m: *Module, f: Function) err[Error]
```

erase a unit function nothing names: its body is given back, its name finds nothing, and the function stays only as
an id no reference may name, which no back end emits and the text form does not write

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `f` | the function, unit (`linkage.unit`) and named by nothing |
| **returns** | ok, or why it was refused: a function the module did not give out, or the allocator's refusal of the first release that failed, the function erased either way |

### take_back_function

```mach
pub fun take_back_function(m: *Module, f: Function) err[Error]
```

take back the function the module added last, which nothing names or calls: what it owns is given back, its name
finds nothing, and the next function added takes its id, so no trace of it stays

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `f` | the function, the last the module holds and named by nothing |
| **returns** | ok, or why it was refused: a function that is not the last, or the allocator's refusal of the first release that failed, the function taken back either way |

### function_dnit

```mach
pub fun function_dnit(a: *std.allocator.Allocator, n: *mirl.ir.function.Node) err[std.allocator.Error]
```

give back what a function owns: its declaration, attributes and body

### global_dnit

```mach
pub fun global_dnit(a: *std.allocator.Allocator, g: *mirl.ir.global.Node) err[std.allocator.Error]
```

give back what a global owns: its section, secret ranges and attributes

### dnit

```mach
pub fun dnit(m: *Module) err[std.allocator.Error]
```

release everything the module holds

| Parameter | |
| :--- | :--- |
| `m` | the module |
| **returns** | ok, or the allocator's refusal of the first release that failed |

### target

```mach
pub fun target(m: *Module) Tuple
```

the tuple of the target the module was built for, valid for its life

### extensions

```mach
pub fun extensions(m: *Module) Slice[View]
```

the extensions the module's build adds over its tuple's instruction set, valid until they are stated again

### extend

```mach
pub fun extend(m: *Module, names: Slice[View]) err[Error]
```

state the extensions the module's build adds over its tuple's instruction set in place of those it states, as a
front end states the ones it opens the build's basis with, copying the names

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `names` | the extension names, as masc spells each, none for the instruction set alone |
| **returns** | ok, or the allocator's refusal, leaving the module's own |

### retarget

```mach
pub fun retarget(m: *Module, t: Tuple) err[Error]
```

state another target for the module in place of the one it names, as a
command line that names one does, copying the tuple, with no extension added
over its instruction set until `extend` states one. every signature's
convention is restated by its row's name on the tuple's architecture

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `t` | the tuple, every part stated |
| **returns** | ok, or name for a tuple with a part empty, convention for a row the tuple's architecture has none of by that name, or alloc, leaving the module's own tuple |

### state_language

```mach
pub fun state_language(m: *Module, l: *Language)
```

state the source language of the module's code, as its front end does

### adopt_language

```mach
pub fun adopt_language(m: *Module, name: View, dwarf: u16) err[Error]
```

state a source language the module holds a row of its own for, a copy of
a name and code its caller keeps nothing of, as a reader of the text form
states a language mirl has no row of

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `name` | the language's name, which is copied |
| `dwarf` | its DW_LANG code |
| **returns** | ok, or the allocator's refusal |

### language

```mach
pub fun language(m: *Module) opt[*Language]
```

the source language the module states, or none

### names

```mach
pub fun names(m: *Module) *Interner
```

the interner the module's names are in: its own, or the one a compilation holds them in while it does

### intern_name

```mach
pub fun intern_name(m: *Module, name: View) res[Id[Name], Error]
```

the handle of the name `name` in the module's names, interned once, by which a function or global is declared. an
empty name is refused

### name_of

```mach
pub fun name_of(m: *Module, n: Id[Name]) View
```

the bytes of the name `n`, valid until the module's names grow or a compilation takes them, empty for a handle the
module's names hold none of

### lend

```mach
pub fun lend(m: *Module) Interner
```

the module's names handed over, as a compilation hands them to the object it makes, the module holding an empty set
in their place. the compilation states where it keeps them with `lent_to` while it runs, and ends the lend with
`returned` when it is refused or `spent` when its object keeps them, after which the module names nothing

### lent_to

```mach
pub fun lent_to(m: *Module, at: *Interner)
```

the module's names are read from `at`, where a compilation holds them

### returned

```mach
pub fun returned(m: *Module, names: Interner)
```

the module's names given back by a refused compilation, which may hold more names than it was lent

### take_back

```mach
pub fun take_back(m: *Module, o: *mink.model.object.Object)
```

the module's names taken back from the object `o` they were lent to, which keeps an empty set in their place, as a
refused compilation leaves the module naming what it declared

### spent

```mach
pub fun spent(m: *Module)
```

the lend ended with the module's names kept by the object a compilation made, so the module names nothing

### symbol_of

```mach
pub fun symbol_of(m: *Module, n: Id[Name]) opt[Symbol]
```

the function or global the handle `n` names, or none

### find

```mach
pub fun find(m: *Module, name: View) opt[Symbol]
```

the function or global a symbol name names, or none

### unindex

```mach
pub fun unindex(m: *Module, n: Id[Name])
```

forget the symbol of a name, as a rollback of its declaration does

### add_promise

```mach
pub fun add_promise(m: *Module, f: Function, p: Promise) err[Error]
```

a declaration with `p` added to the facts it states, which must be one `function.stated_promises` takes with them

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `f` | the function |
| `p` | the fact, whose path is copied |
| **returns** | nothing, or why the fact was refused: a function the module does not hold, or a fact its signature cannot state |

### narrow_relaxations

```mach
pub fun narrow_relaxations(m: *Module, f: Function, own: Relaxations) err[Error]
```

narrow the relaxations function `f` states of its own to `own`, its fact dropped where `own` is exact: an expansion
into `f` of a callee whose relaxations differ takes from `f` each one an operation of the callee would then be under
(`mirl.opt.inline`)

### add_function

```mach
pub fun add_function(m: *Module, data: FunctionData) res[Function, Error]
```

declare a function, with an empty body

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `data` | what it is declared as, by a name of the module's names, whose extensions, section, secret parameters, secret result, public pointers and promises are copied |
| **returns** | its id, or why it was refused |

### add_stated

```mach
pub fun add_stated(m: *Module, data: FunctionData) res[Stated, Error]
```

state a declaration a call through a value trusts its callee to keep, as a function's declaration is: its name, a
handle of the module's names, only spells it in a refusal and names no symbol, so nothing is emitted for it, and
its linkage, extensions, alignment, section and loader priority state nothing

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `data` | the declaration, whose signature, constant-time mode, secret parameters, secret result, public pointers, `follows` and promises are copied |
| **returns** | its id, or why it was refused |

### declaration

```mach
pub fun declaration(m: *Module, d: Declared) *FunctionData
```

the declaration `d` names, of a function of the module or stated by a call, valid until the module changes

### secret_in

```mach
pub fun secret_in(m: *Module, f: Function, marked: bool) bool
```

whether a secrecy mark binds in function `f`: the mark says secret and `f` requires constant time, which the walk of
its code proves. a mark holds of every function, so the ir's secrecy typing and every access statement stay true
wherever a value goes, but outside such a function it decides nothing a pass may do, and a pass treats the value as
any other

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `f` | the function the mark stands in |
| `marked` | the mark, of a value or an instruction |
| **returns** | whether a pass must keep what the mark says |

### function_data

```mach
pub fun function_data(m: *Module, f: Function) res[FunctionData, Error]
```

what a function is declared as

### body

```mach
pub fun body(m: *Module, f: Function) res[*mirl.ir.function.Body, Error]
```

the body of a function, for the body's edits

### size

```mach
pub fun size(m: *Module) Size
```

the size of a module's code as it stands

### constant_type

```mach
pub fun constant_type(m: *Module, c: Constant) res[Type, Error]
```

the type of a constant

### contents

```mach
pub fun contents(m: *Module, c: Constant) res[Contents, Error]
```

what a constant holds in memory, its elements' at any depth

### constant_data

```mach
pub fun constant_data(m: *Module, c: Constant) res[ConstantData, Error]
```

what a constant is, its lists valid for the life of the module

### add_constant

```mach
pub fun add_constant(m: *Module, data: ConstantData) res[Constant, Error]
```

add a constant

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `data` | the constant, whose lists are copied |
| **returns** | its id, or why it was refused |

### add_global

```mach
pub fun add_global(m: *Module, data: GlobalData) res[Global, Error]
```

add a global

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `data` | the global, by a name of the module's names, whose section and secret ranges are copied, and whose debug binding the verifier holds to an entry of the debug table |
| **returns** | its id, or why it was refused |

### describe_global

```mach
pub fun describe_global(m: *Module, g: Global, b: opt[Binding]) err[Error]
```

state the source variable a global is, or that none describes it

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `g` | the global |
| `b` | a binding of the module's debug table, which the verifier holds to one, or none |
| **returns** | ok, or why it was refused |

### describe_function

```mach
pub fun describe_function(m: *Module, f: Function, d: opt[Routine]) err[Error]
```

state how the source declares a function, or that none does

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `f` | the function |
| `d` | a description of the module's debug table, which the verifier holds to one, or none |
| **returns** | ok, or why it was refused |

### global_data

```mach
pub fun global_data(m: *Module, g: Global) res[GlobalData, Error]
```

what a global is, its names valid for the life of the module

### fixed

```mach
pub fun fixed(m: *Module, g: Global) bool
```

whether global `g` is fixed: constant, defined by the module with an initial value, not thread-local, and replaced
by nothing outside it, so every read of it at run time reads its initial value

### initialize

```mach
pub fun initialize(m: *Module, g: Global, c: Constant) err[Error]
```

give a global its initial value, in place of any it had

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `g` | the global |
| `c` | a constant of the global's type |
| **returns** | ok, or why it was refused |

### attach

```mach
pub fun attach(m: *Module, s: Symbol, at: Attribute) err[Error]
```

attach an attribute to a function or global

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `s` | the function or global |
| `at` | the attribute, whose names and lists are copied |
| **returns** | ok, or why it was refused |

### attributes

```mach
pub fun attributes(m: *Module, s: Symbol) res[Slice[Attribute], Error]
```

the attributes attached to a function or global, valid until the next attach

### bindings

```mach
pub fun bindings(m: *Module, list: Slice[Binding]) res[Bindings, Error]
```

make a list of debug bindings that instructions can share

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `list` | the bindings, which are copied |
| **returns** | the list's id, the empty list's when list is empty, or the allocator's refusal |

### bound

```mach
pub fun bound(m: *Module, b: Bindings) res[Slice[Binding], Error]
```

the bindings a list holds, valid for the life of the module

### publics

```mach
pub fun publics(m: *Module, list: Slice[mirl.ir.global.Range]) res[Publics, Error]
```

make a list of an alloca's public ranges that allocas can share

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `list` | the ranges, which are copied: ascending, none empty, overlapping or touching another, or none for a slot of a type secret in every byte |
| **returns** | the list's id, or why it was refused |

### public_ranges

```mach
pub fun public_ranges(m: *Module, p: Publics) res[Slice[mirl.ir.global.Range], Error]
```

the ranges a list of public ranges holds, valid for the life of the module

### expression

```mach
pub fun expression(m: *Module, steps: Slice[Step]) res[Expression, Error]
```

make a salvage expression that records can share

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `steps` | its steps in order, each of a kind with a row and given what its row takes, which are copied |
| **returns** | the expression's id, PLAIN when steps is empty, or why it was refused |

### steps

```mach
pub fun steps(m: *Module, e: Expression) res[Slice[Step], Error]
```

the steps an expression holds, valid for the life of the module

### stepped

```mach
pub fun stepped(m: *Module, ty: Type, s: Step) res[Type, Error]
```

the type a step gives from a value of a type, by its row: the one rule of what a step applies to, which an
expression is typed by and a pass asks before it makes the step

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `ty` | the type of the value it reads |
| `s` | the step |
| **returns** | the type it gives, or why the step does not apply, `mismatch` with the type its row does not take |

### salvaged

```mach
pub fun salvaged(m: *Module, ty: Type, e: Expression) res[Type, Error]
```

the type an expression gives from a value of a type, each step reading what
the one before it gives (`stepped`)

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `ty` | the type of the value it reads |
| `e` | the expression |
| **returns** | the type the variable is given, or why the expression does not apply |

## Forwards

| Name | Kind | From | |
| :--- | :--- | :--- | :--- |
| `copy_promises` | `fun` | [`mirl.ir.function.copy_promises`](function.md#copy_promises) | the statements of secrecy and the promises a front end builds a declaration of, copied and given back |
| `promises_dnit` | `fun` | [`mirl.ir.function.promises_dnit`](function.md#promises_dnit) | give back a list of promises `copy_promises` made |
| `copy_secrecy` | `fun` | [`mirl.ir.global.copy_secrecy`](global.md#copy_secrecy) | a copy of one statement of secrecy the caller owns, its range list included |
| `copy_secrets` | `fun` | [`mirl.ir.global.copy_secrets`](global.md#copy_secrets) | a copy of a statement of secret parameters the caller owns, the list and each range list |
| `secrecy_dnit` | `fun` | [`mirl.ir.global.secrecy_dnit`](global.md#secrecy_dnit) | give back a statement of secrecy copied by `copy_secrecy` |
| `secrets_dnit` | `fun` | [`mirl.ir.global.secrets_dnit`](global.md#secrets_dnit) | give back a statement of secret parameters copied by `copy_secrets` |

