[mirl](../../README.md) / [target](../README.md) / [abi](README.md) / **describe**

# mirl.target.abi.describe

describe an ir type as the type view, asking the target's data layout for
every size, alignment and offset

a handle and a pointer into a logical space are described with no memory
form, so a convention that passes such values whole can place them. any
other type layout refuses is refused here as layout refused it.

Source: [`src/target/abi/describe.mach`](../../../../src/target/abi/describe.mach)

Uses types from [`mirl.target.record`](../record.md).

| Type | | |
| :--- | :--- | :--- |
| [`Error`](#error) | `tag` | why a type was not described |

| Functions | |
| :--- | :--- |
| [`describe`](#describe) | describe a type into a view |

---

## Types

### Error

```mach
pub tag Error: u8 {
    alloc:  std.allocator.Error;
    layout: mirl.target.record.Error;
}
```

why a type was not described

| Case | Payload | |
| :--- | :--- | :--- |
| `alloc` | `std.allocator.Error` | the allocator refused storage for the nodes |
| `layout` | `mirl.target.record.Error` | the data layout refused the type, or it is a function type, which is no value |

## Functions

### describe

```mach
pub fun describe(l: *Layout, v: *View, ty: Type) res[u32, Error]
```

describe a type into a view

| Parameter | |
| :--- | :--- |
| `l` | the layout of the module the type is in |
| `v` | the view the nodes are added to |
| `ty` | the type |
| **returns** | the index of its node, or why it was not described, the view then holding some of its nodes |

