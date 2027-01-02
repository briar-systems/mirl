[mirl](../README.md) / [ir](README.md) / **function**

# mirl.ir.function

functions: a signature, attributes and a body of blocks

a function with no blocks is declared here and defined by another module.
its first block is its entry, whose parameters are its parameters.

what a declaration owns is copied by `copy_declaration` and given back by
`declaration_dnit`, and what it may promise is `stated_promises`' to say.

Source: [`src/ir/function.mach`](../../../src/ir/function.mach)

Uses types from [`mirl.ir.type.table`](type/table.md).

| Type | | |
| :--- | :--- | :--- |
| [`FunctionData`](#functiondata) | `rec` | what a function is declared as |
| [`Inlining`](#inlining) | `tag` | what a function's declaration states of expanding a call of it in place (`mirl.opt.inline`) |
| [`Vectorising`](#vectorising) | `tag` | what a function's declaration states of vectorising its loops (`mirl.opt.vectorise`) |
| [`Reach`](#reach) | `tag` | how far a function's reads or writes reach, ordered from the least |
| [`Summary`](#summary) | `rec` | what a call of a function may do beyond its own frame, from its body and what it calls |
| [`Effects`](#effects) | `tag` | what a function's declaration states of its effects |
| [`Fact`](#fact) | `tag` | a fact a function's declaration states: of a pointer its result or a parameter holds, of its calls, or of its own code |
| [`Subject`](#subject) | `tag` | what a fact is of |
| [`Promise`](#promise) | `rec` | a fact a function's declaration states, of one subject |
| [`Pointee`](#pointee) | `rec` | the bytes a parameter's promise lets every point of a call reach |
| [`ConstantTime`](#constanttime) | `tag` | how a function's running time is held independent of its secrets |
| [`Entry`](#entry) | `tag` | how a function's entry parameters arrive |
| [`Body`](#body) | `rec` | the blocks, values and instructions of a function, indexed by their ids |
| [`Proof`](#proof) | `rec` | what a versioning guard proved, for the blocks its entry dominates, or what the declaration promises of a parameter for the call (doc/analysis/proofs.md) |
| [`Root`](#root) | `tag` | what a proof is rooted at |
| [`Held`](#held) | `rec` | a value a callee's result became, which holds a fresh pointer at its members |
| [`Marks`](#marks) | `rec` | marks an edit of a body sets on blocks, instructions and values, each set when it holds the edit's epoch, so one edit starts with none set at no cost |
| [`Node`](#node) | `rec` | a function as its module holds it |

| Functions | |
| :--- | :--- |
| [`same_effects`](#same_effects) | whether two statements of effects are the same |
| [`same_kind`](#same_kind) | whether two facts are of one kind, whatever they carry |
| [`same_subject`](#same_subject) | whether two subjects are the same |
| [`same_members`](#same_members) | whether two paths go down the same members |
| [`stated`](#stated) | the fact of the kind of `kind` a declaration states of `of`, the one query every reader of a fact asks, none where it states none |
| [`promised`](#promised) | the path of the first promise of fact `f` a declaration makes of its result, none where it makes none |
| [`promised_at`](#promised_at) | the path of promise `n`, from 0 in the order they stand, of fact `f` a declaration makes of its result, none past the last: a result that holds several pointers has a promise of each |
| [`promised_apart`](#promised_apart) | whether a declaration promises parameter `k` apart, as a mut or ref parameter is |
| [`promised_ref`](#promised_ref) | whether a declaration promises parameter `k` ref |
| [`promises_apart`](#promises_apart) | whether a declaration promises any parameter apart |
| [`pointee`](#pointee-1) | the bytes from parameter `k` a declaration promises may be read at any point of the call, and whether they may be written too, none where it promises no such bytes: a mut parameter's may be both, a ref parameter's only read |
| [`pure`](#pure) | whether a declaration states its function pure |
| [`relaxations`](#relaxations) | the float relaxations a function's own operations may take in a build that permits `build`: the build's joined with the function's own |
| [`own_relaxations`](#own_relaxations) | the relaxations a declaration states of its own, exact where it states none |
| [`call_effects`](#call_effects) | what a call of a function declared as `d` may do beyond its own frame: what its effects state, with no read and no write where it is pure, and anything where nothing states its effects and it is not pure |
| [`in_constant_time`](#in_constant_time) | whether a function of mode `c` requires constant time at all |
| [`parameter_secrecy`](#parameter_secrecy) | how much of parameter `k` of a function declared as `d` is secret |
| [`held_path`](#held_path) | the members a held result's path goes down |
| [`location`](#location) | the source location instruction `i` of body `b` was built for, none for none or for an id the body did not give out |
| [`copy_declaration`](#copy_declaration) | a copy of a declaration, its secret parameters, secret result, public pointers, promises, extensions and section its own, taking storage from `a` |
| [`declaration_dnit`](#declaration_dnit) | give back what a declaration copied by `copy_declaration` owns: its secret parameters, secret result, public pointers, promises, extensions and section |
| [`copy_promises`](#copy_promises) | a copy of a list of promises, each path its own, taking storage from `a` |
| [`promises_dnit`](#promises_dnit) | give back a list of promises `copy_promises` made |
| [`stated_pointers`](#stated_pointers) | whether `list` is a statement of the public pointers a signature of `params` parameters may take: positions below `params`, ascending |
| [`stated_promises`](#stated_promises) | whether `list` is a statement of the facts a signature of `params` and `results` may state: each of the result is fresh and names a pointer of its one result through the members its path goes down, each of a parameter is apart, mut or ref, the latter two of at least one byte, and names a pointer parameter of the signature with no path, each of the function is pure or a relaxation set with no path, no pointer of the result, which `one_pointer` tells apart, and no other subject has two facts of one kind, and no parameter two of apart, mut and ref |
| [`promised_type`](#promised_type) | the type a promise's path reaches down from a result of type `ty`, through the members of structures and unions and the elements of arrays, none where it names no member |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NO_PROMISES` | `Slice[Promise]` | `Slice[Promise]{...}` | no promise |
| `NO_EXTENSIONS` | `Slice[View]` | `Slice[View]{...}` | no extensions past the build's |
| `NO_SECRETS` | `Slice[Secrecy]` | `Slice[Secrecy]{...}` | no secret parameter |
| `MOST_HELD` | `u32` | `4` | the most members a held result's path goes down |
| `NO_PROOF_ENTRY` | `u32` | `0xffffffff` | a proof whose entry is gone, which no access is held apart by |
| `MOST_PROOFS` | `u32` | `32` | the most proofs a function holds: two sides each, as bits of `metadata.Metadata.proved` |

## Types

### FunctionData

```mach
pub rec FunctionData {
    name:          Id[Name];
    signature:     Type;
    linkage:       Linkage;
    constant_time: ConstantTime;
    extensions:    Slice[View];
    alignment:     opt[u64];
    section:       opt[Section];
    init:          opt[u32];
    secrets:       Slice[Secrecy];
    result:        Secrecy;
    pointers:      Slice[u32];
    follows:       bool;
    effects:       Effects;
    promises:      Slice[Promise];
    inlining:      Inlining;
    vectorising:   Vectorising;
    uneven:        bool;
    branching:     bool;
    cold:          bool;
    available:     bool;
    debug:         opt[Routine];
}
```

what a function is declared as

its symbol name is a handle of the module's names (`module.intern_name`),
and extensions and a section given to a module are copied.

| Field | Type | |
| :--- | :--- | :--- |
| `name` | `Id[Name]` | its symbol name, a handle of the module's names |
| `signature` | `Type` | its function type |
| `linkage` | `Linkage` | how far it is seen |
| `constant_time` | `ConstantTime` | whether and how it must run in time independent of its secret values (`ConstantTime`). no pass that can break that requirement rewrites a function that has one |
| `extensions` | `Slice[View]` | the extensions its code may use past the build's, and the state values it runs under past the build's, as the nep=off a constant-time function switches to (`mirl.legal.timing`), by the names the target's instruction set gives them, none for the build's alone. selection admits the rows of the build's selection widened by them, and the function's code is checked under the state they state, for this function only |
| `alignment` | `opt[u64]` | the alignment of its entry in bytes, a power of two, or none for the target's function alignment alone |
| `section` | `opt[Section]` | the section its code is placed in, of a kind that executes, or none for the one the build picks |
| `init` | `opt[u32]` | the priority the image's loader runs it at when it loads the image, a lower one first and before every function of none, none for a function the loader does not run |
| `secrets` | `Slice[Secrecy]` | how much of each parameter of its signature is secret, one per parameter in order, as its declaration states it from the parameter's type: where a caller may pass a secret and where its definition's walk seeds one (`mirl.ct.contract`). none for a signature with no secret parameter |
| `result` | `Secrecy` | how much of its result is secret, as its declaration states it from the result's type: where a caller takes a secret after a call it trusts and where its definition may leave one at a return. public for a signature with no result |
| `pointers` | `Slice[u32]` | the positions of the parameters that are pointers to storage holding no secret, ascending, as its declaration states them from the parameters' types: what its definition reads through them it reads as public, so a caller passes none of them to bytes it holds a secret in. none for a signature with no such parameter |
| `follows` | `bool` | its result holds a secret only where an argument does: its text computes the result from its arguments alone, reading no memory and calling nothing, so a caller that trusts it takes the result public where nothing it passes the arguments in holds a secret, and as `result` states where something does (`mirl.ct.contract.follows`). false where its declaration does not state it |
| `effects` | `Effects` | what a call of it may do beyond its own frame (`Effects`), unstated where nothing states it, so a call of it may do anything |
| `promises` | `Slice[Promise]` | the facts its declaration states of the pointers its result and parameters hold, of its calls and of its own code (`Promise`), the one record every reader asks through `stated`, none where it states nothing |
| `inlining` | `Inlining` | whether a call of it is expanded in place (`Inlining`), unstated where the inliner's own rule decides |
| `vectorising` | `Vectorising` | what it states of vectorising its loops (`Vectorising`), unstated where the vectoriser's own rules decide |
| `uneven` | `bool` | the outer trips of its nests may run in lanes (`mirl.opt.vectorise.nest`), also where their inner loops run different counts of trips, which may make them slower (doc/ir.md 6.8). it stands beside `required` and not beside `never` (`verify`), and keeps every call of it a call, as either does |
| `branching` | `bool` | its branches are never if-converted (`mirl.opt.ifconvert`), and the inliner expands no call of it, so the statement cannot be lost by a body moving. a callee expanded into it keeps its branches too. false where nothing states it |
| `cold` | `bool` | a call of it is rare: a block that leads only to such a call is laid out after the hot code (`mirl.machine.cold`), its own code is emitted after the module's other functions, and the inliner expands no call of it unless it states `always`. it changes nothing a program computes, so a declaration bodiless or not may state it. false where nothing states it |
| `available` | `bool` | its body is a copy of the one definition another module holds, which the inliner alone reads: the module defines nothing by it, and the `available` legalisation drops the body before any later pass, so no back end receives it. false for a declaration and for a definition of this module |
| `debug` | `opt[Routine]` | how its source declares it, a description of the module's debug table, none for one no source declares |

### Inlining

```mach
pub tag Inlining: u8 {
    unstated;
    always;
    never;
}
```

what a function's declaration states of expanding a call of it in place (`mirl.opt.inline`)

| Case | Payload | |
| :--- | :--- | :--- |
| `unstated` |  | nothing, so the inliner's rule decides |
| `always` |  | every direct call the inliner may expand is expanded, whatever the size |
| `never` |  | no call is expanded |

### Vectorising

```mach
pub tag Vectorising: u8 {
    unstated;
    never;
    required;
}
```

what a function's declaration states of vectorising its loops (`mirl.opt.vectorise`). either statement keeps every
call of it a call, so the statement cannot be lost by a body moving into a caller that lacks it

| Case | Payload | |
| :--- | :--- | :--- |
| `unstated` |  | nothing, so the vectoriser's own rules decide |
| `never` |  | no loop of it is vectorised, and the inliner expands no call into it, so a callee's loops never become scalar by moving in |
| `required` |  | every innermost loop its compiled body holds, a callee's expanded into it included, runs in vector form, as one does too in a nest whose outer trips run in lanes (`FunctionData.uneven`), and a run that leaves one scalar is refused with the vectoriser's remark on it (`mirl.target.remark`) |

### Reach

```mach
pub tag Reach: u8 {
    none;
    anywhere;
}
```

how far a function's reads or writes reach, ordered from the least

| Case | Payload | |
| :--- | :--- | :--- |
| `none` |  | it touches no memory outside its own frame that way |
| `anywhere` |  | it may touch any byte a caller can name that way |

### Summary

```mach
pub rec Summary {
    reads:  Reach;
    writes: Reach;
    traps:  bool;
    ends:   bool;
}
```

what a call of a function may do beyond its own frame, from its body and what it calls

| Field | Type | |
| :--- | :--- | :--- |
| `reads` | `Reach` | how far it reads |
| `writes` | `Reach` | how far it writes |
| `traps` | `bool` | it may trap |
| `ends` | `bool` | it may never return |

### Effects

```mach
pub tag Effects: u8 {
    unstated;
    stated: Summary;
}
```

what a function's declaration states of its effects

| Case | Payload | |
| :--- | :--- | :--- |
| `unstated` |  | nothing, so a call of it may read and write anything, trap and never return |
| `stated` | `Summary` | what a call of it may do, true of the body as it stands until a pass adds what the statement leaves out |

### Fact

```mach
pub tag Fact: u8 {
    fresh;
    apart;
    mut: u64;
    ref: u64;
    pure;
    relaxed: Relaxations;
}
```

a fact a function's declaration states: of a pointer its result or a parameter holds, of its calls, or of its own
code. nothing but a build's run-time checks checks a fact of a pointer, every pass trusts every fact, and a pure
function's body is checked against what the effects inference finds of it (`mirl.pure`)

| Case | Payload | |
| :--- | :--- | :--- |
| `fresh` |  | of the result: the pointer is nil or addresses an object that no pointer existing when the call returns reaches, so until the caller lets it out nothing but the pointer and what is formed from it reaches the object |
| `apart` |  | of a parameter, for each call: the span from the lowest to the highest byte accessed through the pointer or an address formed from it (`ptr.add`, a member or an element address) during the call is written by no other pointer during the call, and no byte another pointer accesses during the call is written through it. a pointer loaded from memory is another pointer, and the body's proofs hold it until the pointer is let out (doc/analysis/proofs.md) |
| `mut` | `u64` | of a parameter: it is apart, it is not nil, and the bytes from it up to the count given may be read and written at any point of the call, also where the body reaches none of them |
| `ref` | `u64` | of a parameter: it is apart, it is not nil, and the bytes from it up to the count given may be read at any point of the call and are written during it by no one, the function, a callee or another thread. a byte past the count is held apart alone, so it may be written through the parameter |
| `pure` |  | of the function: a call of it reads and writes no memory outside its own frame, so its result depends on its arguments alone and two calls with equal arguments give equal results. it may trap or never return, and then does so for those arguments on every call |
| `relaxed` | `Relaxations` | of the function: the float relaxations its own operations may take past the build's (`relaxation`) |

### Subject

```mach
pub tag Subject: u8 {
    result;
    param: u32;
    function;
}
```

what a fact is of

| Case | Payload | |
| :--- | :--- | :--- |
| `result` |  | a pointer its result holds, at the promise's path |
| `param` | `u32` | the parameter of this position, itself a pointer |
| `function` |  | the function itself, its calls and its own code |

### Promise

```mach
pub rec Promise {
    fact: Fact;
    at:   Slice[u32];
    of:   Subject;
}
```

a fact a function's declaration states, of one subject

| Field | Type | |
| :--- | :--- | :--- |
| `fact` | `Fact` | what it states |
| `at` | `Slice[u32]` | for a fact of the result, the members from the result down to the pointer, outermost first, through structures, unions and arrays, empty for a result that is the pointer itself. a union's member is the pointer where the result holds that member, as the success case of a tag returned whole holds its payload, and the fact says nothing of the bytes otherwise. empty for any other subject |
| `of` | `Subject` | what it is of |

### Pointee

```mach
pub rec Pointee {
    bytes:    u64;
    writable: bool;
}
```

the bytes a parameter's promise lets every point of a call reach

| Field | Type | |
| :--- | :--- | :--- |
| `bytes` | `u64` | how many, from the pointer up |
| `writable` | `bool` | they may be written as well as read |

### ConstantTime

```mach
pub tag ConstantTime: u8 {
    none;
    soft;
    hard;
}
```

how a function's running time is held independent of its secrets

| Case | Payload | |
| :--- | :--- | :--- |
| `none` |  | it is not, and its code may take any time |
| `soft` |  | it is held by the code-level rules, and its code runs under every timing mode the processor offers, switched on around it where the build does not guarantee the processor has the mode and std's availability byte says it has, so without the mode it runs anyway |
| `hard` |  | it is held by the code-level rules, and the build's target must guarantee every timing mode its code needs, or the build is refused naming the missing feature |

### Entry

```mach
pub tag Entry: u8 {
    unplaced;
    placed: std.collections.vector.Vector[Placed];
}
```

how a function's entry parameters arrive

| Case | Payload | |
| :--- | :--- | :--- |
| `unplaced` |  | as its signature's parameters, before the abi legalisation |
| `placed` | `std.collections.vector.Vector[Placed]` | one piece per entry parameter, in order, each at its place |

### Body

```mach
pub rec Body {
    blocks:       std.collections.vector.Vector[BlockData];
    values:       std.collections.vector.Vector[ValueData];
    instructions: std.collections.vector.Vector[InstructionData];
    constants:    std.collections.map.Map[u32, Value];
    points:       std.collections.vector.Vector[Point];
    pieces:       usize;
    entry:        Entry;
    lists:        Pool[Value];
    uses:         Pool[Use];
    immediates:   Pool[Immediate];
    edges:        Pool[Edge];
    contents:     Contents;
    marks:        Marks;
    proofs:       std.collections.vector.Vector[Proof];
    journal:      Journal;
}
```

the blocks, values and instructions of a function, indexed by their ids

| Field | Type | |
| :--- | :--- | :--- |
| `blocks` | `std.collections.vector.Vector[BlockData]` | its blocks, the entry first |
| `values` | `std.collections.vector.Vector[ValueData]` | its values |
| `instructions` | `std.collections.vector.Vector[InstructionData]` | its instructions, placed or detached |
| `constants` | `std.collections.map.Map[u32, Value]` | the one value that stands for each constant it uses, keyed by the constant's index |
| `points` | `std.collections.vector.Vector[Point]` | its value binding records, each in the run of the point it stands at |
| `pieces` | `usize` | how many of the records give part of a variable, which bounds the records joins of runs make |
| `entry` | `Entry` | how its entry parameters arrive |
| `lists` | `Pool[Value]` | the runs its instructions' operands, results and edge arguments and their use entry positions are |
| `uses` | `Pool[Use]` | the runs its values' use lists are |
| `immediates` | `Pool[Immediate]` | the runs its instructions' immediates are |
| `edges` | `Pool[Edge]` | the runs its instructions' edges are |
| `contents` | `Contents` | every opcode and type it was given |
| `marks` | `Marks` | the marks one edit sets on its blocks, instructions and values |
| `proofs` | `std.collections.vector.Vector[Proof]` | what its versioning guards proved, which accesses name by side in their metadata, and what its declaration promises of its parameters, which accesses stand on by their addresses' roots (`Proof`) |
| `journal` | `Journal` | what each edit changed, in order, and the revision it stands at (`mirl.ir.journal`), which an analysis holding facts of the body between queries reads from the revision it found them at |

### Proof

```mach
pub rec Proof {
    entry: u32;
    root:  Root;
    at:    opt[u32];
}
```

what a versioning guard proved, for the blocks its entry dominates, or what the declaration promises of a parameter
for the call (doc/analysis/proofs.md)

a guard's proof names its sides by tags: an access names a side in its metadata (`metadata.Metadata.proved`). where
the proof's entry dominates the blocks of two accesses of its two sides, the accesses touch no byte in common. the
writer emits a side only on accesses whose bytes the guard's runs cover on every trip of every loop that holds both
the entry and the access, so a reader trusts every side it sees and no pass that copies, moves or erases an access
maintains anything

a promise's proof names its sides by a root: the parameter the declaration promises apart (`Fact.apart`). its first
side is every access through an address formed from the parameter, its second every access through an address the
memory analysis holds the parameter's walk apart from (`mirl.pass.analysis.fresh`), and its entry is the function's
entry block, so it holds for the whole call. no access carries a tag of it

a held result's proof is what a callee's declaration promises of its result (`Fact.fresh`), carried onto the value
the result became where the call was expanded: the pointer the value holds at the promise's members reaches an
object nothing else reaches. it is a fresh object to the memory analysis, as a promising call's result is, held
apart only from the values its definition dominates and the function's entry parameters, since the copied body's
own values, defined ahead of it, may point into the object. its entry is the entry block. no access carries a tag of
it

| Field | Type | |
| :--- | :--- | :--- |
| `entry` | `u32` | the block the guard's taken edge enters, the entry block for a promise's or a held result's, NO_PROOF_ENTRY once a pass erased it, which ends the proof |
| `root` | `Root` | what the proof is rooted at, nothing for a guard's |
| `at` | `opt[u32]` | for a promise's, which of the entry block's parameters is the one the promise is of: the same position until the abi legalisation makes the entry's parameters their pieces (`Entry.placed`), and from then on the position of the piece it travels whole in, none where no piece holds it whole. a reader of the body goes by it, and by `root` to ask the declaration |

### Root

```mach
pub tag Root: u8 {
    guard;
    param:  u32;
    result: Held;
}
```

what a proof is rooted at

| Case | Payload | |
| :--- | :--- | :--- |
| `guard` |  | nothing: its sides are tags on accesses |
| `param` | `u32` | the position in the signature of the parameter a promise is of |
| `result` | `Held` | the value a callee's result became and the members down to its fresh pointer |

### Held

```mach
pub rec Held {
    value: Value;
    at:    [MOST_HELD]u32;
    depth: u32;
}
```

a value a callee's result became, which holds a fresh pointer at its members

| Field | Type | |
| :--- | :--- | :--- |
| `value` | `Value` | the value, which a replacement of it by another moves the proof to |
| `at` | `[MOST_HELD]u32` | the members from the value down to the pointer, outermost first, `depth` of them |
| `depth` | `u32` | how many members `at` holds |

### Marks

```mach
pub rec Marks {
    epoch:        u32;
    blocks:       std.collections.vector.Vector[u32];
    instructions: std.collections.vector.Vector[u32];
    values:       std.collections.vector.Vector[u32];
}
```

marks an edit of a body sets on blocks, instructions and values, each set
when it holds the edit's epoch, so one edit starts with none set at no cost

| Field | Type | |
| :--- | :--- | :--- |
| `epoch` | `u32` | the edit marking now, never 0 |
| `blocks` | `std.collections.vector.Vector[u32]` | by block, the epoch that last marked it |
| `instructions` | `std.collections.vector.Vector[u32]` | by instruction, the epoch that last marked it |
| `values` | `std.collections.vector.Vector[u32]` | by value, the epoch that last marked it |

### Node

```mach
pub rec Node {
    data:       FunctionData;
    attributes: std.collections.vector.Vector[Attribute];
    body:       Body;
    erased:     bool;
}
```

a function as its module holds it

| Field | Type | |
| :--- | :--- | :--- |
| `data` | `FunctionData` | what it is declared as |
| `attributes` | `std.collections.vector.Vector[Attribute]` | the attributes attached to it |
| `body` | `Body` | its body |
| `erased` | `bool` | it is gone from the module (`module.erase_function`): a unit function nothing named any more, which no name finds, no reference may name, no back end emits and the text form does not write |

## Functions

### same_effects

```mach
pub fun same_effects(a: Effects, b: Effects) bool
```

whether two statements of effects are the same

### same_kind

```mach
pub fun same_kind(a: Fact, b: Fact) bool
```

whether two facts are of one kind, whatever they carry

### same_subject

```mach
pub fun same_subject(a: Subject, b: Subject) bool
```

whether two subjects are the same

### same_members

```mach
pub fun same_members(a: Slice[u32], b: Slice[u32]) bool
```

whether two paths go down the same members

### stated

```mach
pub fun stated(d: *FunctionData, of: Subject, kind: Fact) opt[Fact]
```

the fact of the kind of `kind` a declaration states of `of`, the one query every reader of a fact asks, none where
it states none. a fact that states another states it too, so asked for apart it answers a mut or ref parameter's
fact, which a reader tells by its kind

### promised

```mach
pub fun promised(d: *FunctionData, f: Fact) opt[Slice[u32]]
```

the path of the first promise of fact `f` a declaration makes of its result, none where it makes none

### promised_at

```mach
pub fun promised_at(d: *FunctionData, f: Fact, n: usize) opt[Slice[u32]]
```

the path of promise `n`, from 0 in the order they stand, of fact `f` a declaration makes of its result, none past the
last: a result that holds several pointers has a promise of each

### promised_apart

```mach
pub fun promised_apart(d: *FunctionData, k: u32) bool
```

whether a declaration promises parameter `k` apart, as a mut or ref parameter is

### promised_ref

```mach
pub fun promised_ref(d: *FunctionData, k: u32) bool
```

whether a declaration promises parameter `k` ref

### promises_apart

```mach
pub fun promises_apart(d: *FunctionData) bool
```

whether a declaration promises any parameter apart

### pointee

```mach
pub fun pointee(d: *FunctionData, k: u32) opt[Pointee]
```

the bytes from parameter `k` a declaration promises may be read at any point of the call, and whether they may be
written too, none where it promises no such bytes: a mut parameter's may be both, a ref parameter's only read

### pure

```mach
pub fun pure(d: *FunctionData) bool
```

whether a declaration states its function pure

### relaxations

```mach
pub fun relaxations(d: *FunctionData, build: Relaxations) Relaxations
```

the float relaxations a function's own operations may take in a build that permits `build`: the build's joined with
the function's own. a pass that takes a liberty with an operation reads the set of the function the operation is in

### own_relaxations

```mach
pub fun own_relaxations(d: *FunctionData) Relaxations
```

the relaxations a declaration states of its own, exact where it states none

### call_effects

```mach
pub fun call_effects(d: *FunctionData) Effects
```

what a call of a function declared as `d` may do beyond its own frame: what its effects state, with no read and no
write where it is pure, and anything where nothing states its effects and it is not pure. every reader of a call's
effects asks here

### in_constant_time

```mach
pub fun in_constant_time(c: ConstantTime) bool
```

whether a function of mode `c` requires constant time at all

### parameter_secrecy

```mach
pub fun parameter_secrecy(d: *FunctionData, k: usize) Secrecy
```

how much of parameter `k` of a function declared as `d` is secret

### held_path

```mach
pub fun held_path(h: *Held) Slice[u32]
```

the members a held result's path goes down

### location

```mach
pub fun location(b: *Body, i: Instruction) opt[Location]
```

the source location instruction `i` of body `b` was built for, none for none
or for an id the body did not give out

### copy_declaration

```mach
pub fun copy_declaration(a: *std.allocator.Allocator, data: FunctionData) res[FunctionData, std.allocator.Error]
```

a copy of a declaration, its secret parameters, secret result, public pointers, promises, extensions and section its
own, taking storage from `a`

| Parameter | |
| :--- | :--- |
| `a` | the allocator the copy takes storage from |
| `data` | the declaration |
| **returns** | the copy, given back with `declaration_dnit`, or why storage was refused |

### declaration_dnit

```mach
pub fun declaration_dnit(a: *std.allocator.Allocator, data: FunctionData) err[std.allocator.Error]
```

give back what a declaration copied by `copy_declaration` owns: its secret parameters, secret result, public pointers,
promises, extensions and section

| Parameter | |
| :--- | :--- |
| `a` | the allocator it was copied with |
| `data` | the declaration |
| **returns** | nothing, or the first storage not given back |

### copy_promises

```mach
pub fun copy_promises(a: *std.allocator.Allocator, list: Slice[Promise]) res[Slice[Promise], std.allocator.Error]
```

a copy of a list of promises, each path its own, taking storage from `a`

| Parameter | |
| :--- | :--- |
| `a` | the allocator the copy takes storage from |
| `list` | the promises |
| **returns** | the copy, given back with `promises_dnit`, or why storage was refused |

### promises_dnit

```mach
pub fun promises_dnit(a: *std.allocator.Allocator, list: Slice[Promise]) err[std.allocator.Error]
```

give back a list of promises `copy_promises` made

| Parameter | |
| :--- | :--- |
| `a` | the allocator it was copied with |
| `list` | the promises |
| **returns** | nothing, or the first storage not given back |

### stated_pointers

```mach
pub fun stated_pointers(list: Slice[u32], params: usize) bool
```

whether `list` is a statement of the public pointers a signature of `params` parameters may take: positions below
`params`, ascending

| Parameter | |
| :--- | :--- |
| `list` | the positions |
| `params` | how many parameters the signature has |
| **returns** | whether it is such a statement |

### stated_promises

```mach
pub fun stated_promises(t: *mirl.ir.type.table.Table, list: Slice[Promise], params: Slice[Type], results: Slice[Type]) bool
```

whether `list` is a statement of the facts a signature of `params` and `results` may state: each of the result is
fresh and names a pointer of its one result through the members its path goes down, each of a parameter is apart,
mut or ref, the latter two of at least one byte, and names a pointer parameter of the signature with no path, each
of the function is pure or a relaxation set with no path, no pointer of the result, which `one_pointer` tells
apart, and no other subject has two facts of one kind, and no parameter two of apart, mut and ref

| Parameter | |
| :--- | :--- |
| `t` | the module's types |
| `list` | the facts |
| `params` | the signature's parameter types |
| `results` | its result types |
| **returns** | whether it is such a statement |

### promised_type

```mach
pub fun promised_type(t: *mirl.ir.type.table.Table, ty: Type, at: Slice[u32]) opt[Type]
```

the type a promise's path reaches down from a result of type `ty`, through the members of structures and unions and
the elements of arrays, none where it names no member

| Parameter | |
| :--- | :--- |
| `t` | the module's types |
| `ty` | the result's type |
| `at` | the member at each step down |
| **returns** | the type reached, or none |

