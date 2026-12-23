[mirl](../../README.md) / [target](../README.md) / [spirv](README.md) / **reach**

# mirl.target.spirv.reach

what each entry point of a module reaches

the call graph is every function a function calls or takes the address of,
and an entry point reaches each function of its call tree and each global
those functions name, and holds no cycle.

an access is judged by the root of its pointer: the global an address
constant names, or a parameter of a block of the function it is made in,
through any member or element chain into either. an operation writes and
reads through each address it takes as its row states
(mirl.ir.opcode.row.through), so a store writes its root, a load reads it,
and a copy writes one and reads the other. a call passes what the callee does
to its parameter on to the root of the argument, and an edge what is done to
the block parameter it fills, so an access is followed through every call to
a function of the module and every merge of paths.

the globals the entry points hold are those their call trees name and those
the initial value of a held one names, by address.

a target op reads and writes through each operand as its row's effect states,
and an image passed to one is accessed in the variable it is loaded from,
while loading the image reads no memory and an op that reads none of its
texels, as a query, does nothing to it. an image passed to a function of the
module or to a block is followed into it as a pointer is. a texel pointer,
made by a target op from a pointer to an image, has the root of that pointer,
so an atomic through it accesses the image, and making it accesses nothing.

a pointer or an image that flows anywhere else, into memory, a select, a
function's result, a call the module only declares or an operand of a target
op its row states no access of, escapes: what it is used for is not followed,
so it counts as a write and as a read, and is never the site of a refusal. a
pointer loaded from memory or made from an integer has no root, so an access
through it is no access of the binding it was read from.

Source: [`src/target/spirv/reach.mach`](../../../../src/target/spirv/reach.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Root`](#root) | `tag` | what an access reaches through its pointer |
| [`Done`](#done) | `rec` | what is done to a global or a parameter: the first followed store and load that reach it, by place, and whether its address escapes |
| [`Reach`](#reach) | `rec` | the call graph of a module and what each entry point reaches |

| Functions | |
| :--- | :--- |
| [`function_named`](#function_named) | the function an address constant names, none for any other value |
| [`reached_by_any`](#reached_by_any) | whether any entry point reaches function `f` |
| [`declared`](#declared) | whether the module only declares function `f` |
| [`absent`](#absent) | whether an object holds nothing of function `f`: an erased one, where it holds only what its entry points reach one none reaches, else one it only declares and no function of it refers to |
| [`init`](#init) | the call graph of `m` and what each of its entry points reaches, where an entry point is a function `staged` says has a stage |
| [`dnit`](#dnit) | give back the lists a reach holds, which leaves the module and the catalog it reads untouched |
| [`entry_of`](#entry_of) | the position of function `f` among the entry points, none for a function with no stage |
| [`reaches`](#reaches) | whether entry point `e` reaches function `f` |
| [`referenced`](#referenced) | whether a function of the module calls function `f` or takes its address |
| [`uses`](#uses) | whether entry point `e` reaches global `g`: a function of its call tree names it |
| [`holds`](#holds) | whether an entry point holds global `g`: a function of its call tree names it, or the initial value of a global one holds names it |
| [`done`](#done-1) | what the module's functions do to global `g` |

---

## Types

### Root

```mach
pub tag Root: u8 {
    none;
    global: Global;
    param:  u32;
}
```

what an access reaches through its pointer

| Case | Payload | |
| :--- | :--- | :--- |
| `none` |  | nothing the module names, as a pointer loaded from memory |
| `global` | `Global` | a global |
| `param` | `u32` | a parameter of a block of the function the access is made in, by its position among the function's, each block's after those of the blocks before it, so the entry's, the function's own, are the first |

### Done

```mach
pub rec Done {
    stored:  opt[At];
    loaded:  opt[At];
    escaped: bool;
}
```

what is done to a global or a parameter: the first followed store and load
that reach it, by place, and whether its address escapes

### Reach

```mach
pub rec Reach {
    a:          *std.allocator.Allocator;
    m:          *Module;
    entries:    std.collections.vector.Vector[Function];
    reached:    std.collections.vector.Vector[bool];
    named:      std.collections.vector.Vector[bool];
    referenced: std.collections.vector.Vector[bool];
    globals:    std.collections.vector.Vector[Done];
    held:       std.collections.vector.Vector[bool];
    blocks:     std.collections.vector.Vector[u32];
    starts:     std.collections.vector.Vector[u32];
    params:     std.collections.vector.Vector[Done];
    cycle:      opt[At];
    ops:        Ops;
}
```

the call graph of a module and what each entry point reaches

| Field | Type | |
| :--- | :--- | :--- |
| `a` | `*std.allocator.Allocator` | the allocator its lists take |
| `m` | `*Module` | the module |
| `entries` | `std.collections.vector.Vector[Function]` | each entry point, a function with a stage |
| `reached` | `std.collections.vector.Vector[bool]` | whether an entry reaches a function, at entry * functions + function |
| `named` | `std.collections.vector.Vector[bool]` | whether a function names a global, at function * globals + global |
| `referenced` | `std.collections.vector.Vector[bool]` | whether a function of the module calls or takes the address of a function |
| `globals` | `std.collections.vector.Vector[Done]` | what is done to each global |
| `held` | `std.collections.vector.Vector[bool]` | whether an entry point holds a global |
| `blocks` | `std.collections.vector.Vector[u32]` | where each function's blocks begin among `starts`, and the end |
| `starts` | `std.collections.vector.Vector[u32]` | where each block's parameters begin among `params`, and the end |
| `params` | `std.collections.vector.Vector[Done]` | what is done to each parameter of each block of each function |
| `cycle` | `opt[At]` | a call an entry point's call tree holds back to the function that makes it, none where its call graph holds no cycle |
| `ops` | `Ops` | the instruction sets the target's catalog holds, whose rows state the memory a target op reads and writes through each operand |

## Functions

### function_named

```mach
pub fun function_named(m: *Module, b: *Body, v: Value) opt[Function]
```

the function an address constant names, none for any other value

### reached_by_any

```mach
pub fun reached_by_any(r: *Reach, f: Function) bool
```

whether any entry point reaches function `f`

### declared

```mach
pub fun declared(m: *Module, f: Function) bool
```

whether the module only declares function `f`

### absent

```mach
pub fun absent(r: *Reach, f: Function, closed: bool) bool
```

whether an object holds nothing of function `f`: an erased one, where it
holds only what its entry points reach one none reaches, else one it only
declares and no function of it refers to

| Parameter | |
| :--- | :--- |
| `r` | what the module's entry points reach |
| `f` | the function |
| `closed` | the object holds only what its entry points reach |
| **returns** | whether it holds nothing of `f` |

### init

```mach
pub fun init(a: *std.allocator.Allocator, m: *Module, staged: fun(*Module, Function) bool, ops: Ops) res[Reach, std.allocator.Error]
```

the call graph of `m` and what each of its entry points reaches, where an
entry point is a function `staged` says has a stage

### dnit

```mach
pub fun dnit(r: *Reach)
```

give back the lists a reach holds, which leaves the module and the
catalog it reads untouched

| Parameter | |
| :--- | :--- |
| `r` | the reach |

### entry_of

```mach
pub fun entry_of(r: *Reach, f: Function) opt[usize]
```

the position of function `f` among the entry points, none for a function
with no stage

### reaches

```mach
pub fun reaches(r: *Reach, e: usize, f: Function) bool
```

whether entry point `e` reaches function `f`

### referenced

```mach
pub fun referenced(r: *Reach, f: Function) bool
```

whether a function of the module calls function `f` or takes its address

### uses

```mach
pub fun uses(r: *Reach, e: usize, g: Global) bool
```

whether entry point `e` reaches global `g`: a function of its call tree
names it

### holds

```mach
pub fun holds(r: *Reach, g: Global) bool
```

whether an entry point holds global `g`: a function of its call tree names
it, or the initial value of a global one holds names it

### done

```mach
pub fun done(r: *Reach, g: Global) Done
```

what the module's functions do to global `g`

