[mirl](../../README.md) / [machine](../README.md) / [alloc](README.md) / **allowed**

# mirl.machine.alloc.allowed

the locations a target lets the allocator assign

masc models no reserved or allocatable set, since which registers a
function may take is a calling convention's fact, so the target states the
set. every location in it must be one the locations number, never a
register masc gives a fixed architectural role (a stack pointer, a zero
register or a program counter), and stated once. the set is grouped by the
class each location is a member of, so the candidates of a class are found
in O(1), each group in the order allocation tries it: the registers its
instruction set prefers, then the rest ascending by location number.

Source: [`src/machine/alloc/allowed.mach`](../../../../src/machine/alloc/allowed.mach)

Uses types from [`mirl.machine.alloc.location`](location.md).

| Type | | |
| :--- | :--- | :--- |
| [`Error`](#error) | `tag` | why a set of locations was refused, or a machine's allowed locations were not listed |
| [`Allowed`](#allowed) | `rec` | the locations a target lets the allocator assign |
| [`Given`](#given) | `rec` | the locations one kind of function may be given, built once per build: listed as the steps after allocation read them and as the allocator's set |

| Functions | |
| :--- | :--- |
| [`init`](#init) | the set a target states, checked against the locations |
| [`dnit`](#dnit) | give back the set's storage |
| [`unset`](#unset) | the locations of the set that hold no value at a function's entry, every one sharing no storage with a register the entry hands a value in: a parameter's, as the abi legalisation placed them, the link's and the indirect result carrier's |
| [`given`](#given-1) | the locations a build lets the allocator assign, as `of_build` lists them, with their set |
| [`none_given`](#none_given) | no locations, as a row with no registers gives |
| [`given_dnit`](#given_dnit) | give back what `given` or `none_given` made |
| [`admits`](#admits) | whether a location, which must be below the locations' count, is in the set |
| [`preserved`](#preserved) | whether a location, which must be below the locations' count, is a register the convention preserves wholly or in part |
| [`candidates`](#candidates) | the locations of the set that are members of the class with a key, in the order allocation tries them |
| [`of_build`](#of_build) | the locations a build lets the allocator assign: every register row it finds assignable, and every cell of the memory classes the locations number |

---

## Types

### Error

```mach
pub tag Error: u8 {
    alloc:     std.allocator.Error;
    unlocated: mirl.machine.alloc.location.Unlocated;
    role:      Physical;
    twice:     Physical;
    foreign;
}
```

why a set of locations was refused, or a machine's allowed locations were
not listed

| Case | Payload | |
| :--- | :--- | :--- |
| `alloc` | `std.allocator.Error` | the allocator refused storage |
| `unlocated` | `mirl.machine.alloc.location.Unlocated` | a location the locations refused, and why |
| `role` | `Physical` | a register masc gives a fixed architectural role, or a tuple holding one |
| `twice` | `Physical` | a location stated more than once |
| `foreign` |  | the locations are of another register file than the context's |

### Allowed

```mach
pub rec Allowed {
    member:    std.collections.vector.Vector[u64];
    sorted:    std.collections.vector.Vector[u32];
    groups:    Lists[u32];
    preserved: std.collections.vector.Vector[u64];
}
```

the locations a target lets the allocator assign

| Field | Type | |
| :--- | :--- | :--- |
| `member` | `std.collections.vector.Vector[u64]` | one bit per location, set when the location is in the set |
| `sorted` | `std.collections.vector.Vector[u32]` | the set, ascending by location number |
| `groups` | `Lists[u32]` | the set grouped by class key, each group in the order allocation tries it |
| `preserved` | `std.collections.vector.Vector[u64]` | one bit per location, set for a register the function's convention preserves wholly or in part, which the frame saves once anything sharing its storage is written. none set for a set no convention made |

### Given

```mach
pub rec Given {
    listed: std.collections.vector.Vector[Physical];
    set:    Allowed;
    pool:   std.collections.vector.Vector[masc.core.register.Id];
}
```

the locations one kind of function may be given, built once per build:
listed as the steps after allocation read them and as the allocator's set

| Field | Type | |
| :--- | :--- | :--- |
| `listed` | `std.collections.vector.Vector[Physical]` | the locations, in register then cell order |
| `set` | `Allowed` | the same locations, as the allocator reads them |
| `pool` | `std.collections.vector.Vector[masc.core.register.Id]` | the registers among them of a class holding the stack pointer's values (`class.addresses`), in their order, which the frame code scavenges and a move between memory borrows |

## Functions

### init

```mach
pub fun init(a: *std.allocator.Allocator, at: *Locations, given: Slice[Physical], preferred: Slice[masc.core.register.Id]) res[Allowed, Error]
```

the set a target states, checked against the locations

| Parameter | |
| :--- | :--- |
| `a` | the allocator the set takes |
| `at` | the locations of the target |
| `given` | the locations, in any order |
| `preferred` | the registers each class tries first, in that order, any the set lacks passed over |
| **returns** | the set, or why it was refused |

### dnit

```mach
pub fun dnit(x: *Allowed) err[std.allocator.Error]
```

give back the set's storage

### unset

```mach
pub fun unset(x: *Allowed, at: *Locations, convention: *Registers, entry: opt[Slice[Placed]], out: *std.collections.vector.Vector[u32]) err[std.allocator.Error]
```

the locations of the set that hold no value at a function's entry, every
one sharing no storage with a register the entry hands a value in: a
parameter's, as the abi legalisation placed them, the link's and the
indirect result carrier's. a preserved register holds its caller's value,
which the frame keeps and no instruction before it reads, so it is one of
them. ascending, in place of what `out` held

| Parameter | |
| :--- | :--- |
| `x` | the set |
| `at` | the locations |
| `convention` | the registers of the function's row |
| `entry` | where the function's parameters arrive, none for an entry never placed |
| `out` | the locations |
| **returns** | ok, or the allocator's refusal |

### given

```mach
pub fun given(a: *std.allocator.Allocator, at: *Locations, keeps: bool, based: bool, ctx: *masc.core.state.Context, convention: *Registers, unsaved: Slice[masc.core.register.Id], preferred: Slice[masc.core.register.Id]) res[Given, Error]
```

the locations a build lets the allocator assign, as `of_build` lists them,
with their set

### none_given

```mach
pub fun none_given(a: *std.allocator.Allocator) Given
```

no locations, as a row with no registers gives

### given_dnit

```mach
pub fun given_dnit(x: *Given) err[std.allocator.Error]
```

give back what `given` or `none_given` made

### admits

```mach
pub fun admits(x: *Allowed, at: u32) bool
```

whether a location, which must be below the locations' count, is in the set

### preserved

```mach
pub fun preserved(x: *Allowed, at: u32) bool
```

whether a location, which must be below the locations' count, is a register
the convention preserves wholly or in part

### candidates

```mach
pub fun candidates(x: *Allowed, key: u32) Slice[u32]
```

the locations of the set that are members of the class with a key, in the order allocation tries them

### of_build

```mach
pub fun of_build(a: *std.allocator.Allocator, at: *Locations, keeps: bool, based: bool, ctx: *masc.core.state.Context, convention: *Registers, unsaved: Slice[masc.core.register.Id]) res[std.collections.vector.Vector[Physical], Error]
```

the locations a build lets the allocator assign: every register row it
finds assignable, and every cell of the memory classes the locations number

| Parameter | |
| :--- | :--- |
| `a` | the allocator the list takes |
| `at` | the locations of its target |
| `keeps` | whether the frame keeps its pointer, as `keeps_pointer` answers |
| `based` | whether it keeps its base register, as `keeps_base` answers |
| `ctx` | the context the function is made under, the build's or one its extensions past the build's widen it to, whose view admits registers |
| `convention` | the registers of the row the function is under, whose reserved registers it never assigns, nor any that shares storage with one |
| `unsaved` | the registers the function may not take, as a constant-time function takes no preserved register whose save the target cannot run in constant time. empty for none |
| **returns** | the locations, in register then cell order, or why they were not listed |

