[mirl](../../README.md) / [target](../README.md) / [spirv](README.md) / **parameter**

# mirl.target.spirv.parameter

what the pointer parameters of a module's functions point to

spir-v types a pointer by its pointee and by the layout that holds it, and
the ir's pointers name neither, so both are read from the code: what a
function reads through its parameter, what it passes the parameter on to and
what its callers pass. an answer may pass through any number of calls, so
each is found once for each parameter, over the module's calls taken in the
order of the call graph, and kept.

the call graph an entry point reaches holds no cycle
(mirl.target.spirv.reach), so one walk of the calls in order settles what
each states. functions no entry point reaches may call one another round a
cycle, so a walk is made again for as long as the last one learnt something.

Source: [`src/target/spirv/parameter.mach`](../../../../src/target/spirv/parameter.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Pointee`](#pointee) | `rec` | what a pointer parameter points to |
| [`Parameters`](#parameters) | `rec` | what each parameter of each function points to |

| Functions | |
| :--- | :--- |
| [`init`](#init) | find what every pointer parameter of the module points to and is held by |
| [`dnit`](#dnit) | give back what `init` made |
| [`pointee`](#pointee-1) | what pointer parameter `k` of function `f` points to |
| [`mixed`](#mixed) | the first call that passes pointer parameter `k` of function `f` another layout key than the calls before it do, none where every call agrees |
| [`space_of`](#space_of) | the storage class of a pointer type, 0 for any other type |

---

## Types

### Pointee

```mach
pub rec Pointee {
    type: Type;
    key:  u32;
}
```

what a pointer parameter points to

| Field | Type | |
| :--- | :--- | :--- |
| `type` | `Type` | the type |
| `key` | `u32` | the key of the layout that holds it (mirl.target.spirv.types) |

### Parameters

```mach
pub rec Parameters {
    calls:    std.collections.vector.Vector[Call];
    made:     std.collections.vector.Vector[usize];
    received: std.collections.vector.Vector[usize];
    taken:    std.collections.vector.Vector[usize];
    order:    std.collections.vector.Vector[Function];
    starts:   std.collections.vector.Vector[usize];
    given:    std.collections.vector.Vector[opt[Type]];
    read:     std.collections.vector.Vector[opt[Type]];
    keys:     std.collections.vector.Vector[opt[u32]];
}
```

what each parameter of each function points to

a parameter is held at its function's start and its own position, and one
that is no pointer states nothing.

| Field | Type | |
| :--- | :--- | :--- |
| `calls` | `std.collections.vector.Vector[Call]` | the calls of the functions the module carries, by caller and then by instruction |
| `made` | `std.collections.vector.Vector[usize]` | where the calls of each caller begin among `calls`, and the end |
| `received` | `std.collections.vector.Vector[usize]` | the calls among `calls` by callee, each callee's in their order |
| `taken` | `std.collections.vector.Vector[usize]` | where the calls of each callee begin among `received`, and the end |
| `order` | `std.collections.vector.Vector[Function]` | every function, each before those it calls but round a cycle |
| `starts` | `std.collections.vector.Vector[usize]` | where the parameters of each function begin, and the end |
| `given` | `std.collections.vector.Vector[opt[Type]]` | what a parameter points to as its function's code reads it, else as a call passes it |
| `read` | `std.collections.vector.Vector[opt[Type]]` | what a parameter points to, what the functions it is passed on to read coming before what a call passes |
| `keys` | `std.collections.vector.Vector[opt[u32]]` | the layout key a parameter's pointee is held by |

## Functions

### init

```mach
pub fun init(u: *Unit, r: *Reach) Parameters
```

find what every pointer parameter of the module points to and is held by.
where the unit is refused by the time it returns, the lists are not whole
and only `dnit` may take them

| Parameter | |
| :--- | :--- |
| `u` | the unit, its globals' layout keys made |
| `r` | what the module's entry points reach |
| **returns** | the parameters, which the caller gives back with `dnit` |

### dnit

```mach
pub fun dnit(p: *Parameters)
```

give back what `init` made

| Parameter | |
| :--- | :--- |
| `p` | the parameters |

### pointee

```mach
pub fun pointee(p: *Parameters, f: Function, k: usize) opt[Pointee]
```

what pointer parameter `k` of function `f` points to

its type is the aggregate the function's code reaches a member or element in
first, else the value an access moves, else what the parameter of a function
it is passed on to points to, else what its callers pass, and an i32 for one
nothing uses and no call states. its layout key is the one its calls pass, a
whole block variable's with the block's layout and a member's or an element's
without it, else where no call states one a block's where the pointee is a
structure in a class that holds blocks and its class's otherwise.

| Parameter | |
| :--- | :--- |
| `p` | the parameters |
| `f` | the function |
| `k` | the parameter's position |
| **returns** | what it points to, none where nothing states it, as of a function the module only declares |

### mixed

```mach
pub fun mixed(u: *Unit, p: *Parameters, f: Function, k: usize) opt[Mixed]
```

the first call that passes pointer parameter `k` of function `f` another
layout key than the calls before it do, none where every call agrees

| Parameter | |
| :--- | :--- |
| `u` | the unit |
| `p` | the parameters |
| `f` | the function |
| `k` | the parameter's position |
| **returns** | the call, none where every call agrees |

### space_of

```mach
pub fun space_of(u: *Unit, ty: Type) u32
```

the storage class of a pointer type, 0 for any other type

| Parameter | |
| :--- | :--- |
| `u` | the unit |
| `ty` | the type |
| **returns** | the storage class |

