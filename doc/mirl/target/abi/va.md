[mirl](../../README.md) / [target](../README.md) / [abi](README.md) / **va**

# mirl.target.abi.va

the va_list a front end hands on, read from the convention it calls under

no function with a body is variadic, so nothing mirl compiles reads a
va_list. a c function may still take one as a fixed parameter, as a logging
callback does, and a front end hands it on as an opaque token, so it needs
the size and alignment the convention's row states in its variadic model's
`list`. a new convention states its `list` and needs nothing here.

Source: [`src/target/abi/va.mach`](../../../../src/target/abi/va.mach)

Uses types from [`mirl.target.abi.call`](call.md), [`mirl.target.record`](../record.md).

| Type | | |
| :--- | :--- | :--- |
| [`Listed`](#listed) | `rec` | a convention's va_list as a module declares it |
| [`Error`](#error) | `tag` | why a va_list was not answered |

| Functions | |
| :--- | :--- |
| [`va_list`](#va_list) | the va_list of the convention a function type names on a module's target |

---

## Types

### Listed

```mach
pub rec Listed {
    size:  u64;
    align: u64;
}
```

a convention's va_list as a module declares it

| Field | Type | |
| :--- | :--- | :--- |
| `size` | `u64` | its bytes under the target's data layout |
| `align` | `u64` | its alignment under the target's data layout |

### Error

```mach
pub tag Error: u8 {
    alloc:       std.allocator.Error;
    conventions: mirl.target.abi.call.Error;
    named;
    unstated;
    layout: mirl.target.record.Error;
}
```

why a va_list was not answered

| Case | Payload | |
| :--- | :--- | :--- |
| `alloc` | `std.allocator.Error` | the allocator refused storage |
| `conventions` | `mirl.target.abi.call.Error` | the target states no convention mirl carries |
| `named` |  | the name picks no row of the target's |
| `unstated` |  | the row leaves its va_list unstated |
| `layout` | `mirl.target.record.Error` | the target does not lay the type out |

## Functions

### va_list

```mach
pub fun va_list(l: *Layout, name: opt[Calling]) res[opt[Listed], Error]
```

the va_list of the convention a function type names on a module's target

| Parameter | |
| :--- | :--- |
| `l` | the module's types laid out for its target |
| `name` | the convention a function type names, none for the target's default row |
| **returns** | the va_list, none where the convention has none, or why it was not answered |

