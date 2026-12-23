[mirl](../../README.md) / [target](../README.md) / [spirv](README.md) / **schema**

# mirl.target.spirv.schema

the attribute schema of the spir-v family

an entry point is a function with a `stage`, its execution model by the
value spir-v gives it, and states its `entry` name when that is not its
symbol's, the argument-less execution `modes` it runs under and, on a
compute stage, its `workgroup` size and the dimensions of it
`workgroup_spec` names by a specialization constant, pairs of a dimension
and the constant's id. a global states the storage class it
lives in by `storage`, Private when it states none, and as the interface
its class takes: a resource its descriptor `set` and `binding`, a stage
input or output its `location` and `component` or the `builtin` it is, a
subpass input the input `attachment` index it reads,
and any argument-less `decorate` values, as Flat, NoPerspective or
NonWritable. every value is checked against masc's enumerations of the
spir-v grammar, so the schema states no list of its own, and a front end
spells a value through the schema's `spelled`, never through masc's tables.

Source: [`src/target/spirv/schema.mach`](../../../../src/target/spirv/schema.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Enumeration`](#enumeration) | `tag` | an enumeration of spir-v's grammar the schema reads, the one place a front end looks a spelling up, as mach's shader lowering does |

| Functions | |
| :--- | :--- |
| [`find`](#find) | the spir-v attribute of a name among a symbol's, none when it states none |
| [`integer`](#integer) | the number a symbol's attribute of a name states, none when it states none |
| [`integers`](#integers) | the numbers a symbol's attribute of a name states, empty when it states none |
| [`text`](#text) | the name a symbol's attribute of a name states, none when it states none |
| [`storage`](#storage) | the storage class a global lives in, Private where it states none |
| [`class_name`](#class_name) | the name spir-v gives a storage class |
| [`resource`](#resource) | whether a storage class holds resources a descriptor names |
| [`bound`](#bound) | whether a global states both its descriptor set and its binding, which a variable of a resource class needs (vulkan, VUID-StandaloneSpirv-UniformConstant-06677) |
| [`interface`](#interface) | whether a storage class holds a stage's inputs or outputs |
| [`members`](#members) | the members of an enumeration |
| [`member`](#member) | the member of an enumeration of a value, nil when it has none |
| [`spelled`](#spelled) | the value of the member of an enumeration spelled `name`, none for a spelling the grammar has no member of |
| [`outputs`](#outputs) | whether an execution model has Output variables |
| [`computes`](#computes) | whether an execution model takes a workgroup size |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `FAMILY` | `str` | `"spirv"` | the family word every spir-v attribute is spelled with |
| `UNIFORM_CONSTANT` | `u64` | `0` | the UniformConstant storage class |
| `INPUT` | `u64` | `1` | the Input storage class |
| `UNIFORM` | `u64` | `2` | the Uniform storage class |
| `OUTPUT` | `u64` | `3` | the Output storage class |
| `WORKGROUP` | `u64` | `4` | the Workgroup storage class |
| `PRIVATE` | `u64` | `6` | the Private storage class |
| `FUNCTION` | `u64` | `7` | the Function storage class |
| `PUSH_CONSTANT` | `u64` | `9` | the PushConstant storage class |
| `ATOMIC_COUNTER` | `u64` | `10` | the AtomicCounter storage class |
| `IMAGE` | `u64` | `11` | the Image storage class |
| `STORAGE_BUFFER` | `u64` | `12` | the StorageBuffer storage class |
| `PHYSICAL_STORAGE_BUFFER` | `u64` | `5349` | the PhysicalStorageBuffer storage class |
| `UNKNOWN_STAGE` | `Violation` | `Violation{...}` | a stage spir-v has no model of |
| `NO_STAGE` | `Violation` | `Violation{...}` | an entry fact with no stage |
| `UNKNOWN_MODE` | `Violation` | `Violation{...}` | a mode spir-v has none of |
| `WORKGROUP_SIZE` | `Violation` | `Violation{...}` | a malformed workgroup size |
| `NOT_COMPUTE` | `Violation` | `Violation{...}` | a workgroup size on a stage with none |
| `WORKGROUP_SPEC` | `Violation` | `Violation{...}` | a malformed specialized workgroup dimension |
| `UNKNOWN_STORAGE` | `Violation` | `Violation{...}` | a storage class the target lacks |
| `NOT_RESOURCE` | `Violation` | `Violation{...}` | a set or binding out of place |
| `NOT_INTERFACE` | `Violation` | `Violation{...}` | an interface fact out of place |
| `UNKNOWN_BUILTIN` | `Violation` | `Violation{...}` | a built-in spir-v has none of |
| `LOCATED_BUILTIN` | `Violation` | `Violation{...}` | a location on a built-in, or a component without one |
| `UNKNOWN_DECORATION` | `Violation` | `Violation{...}` | a decoration spir-v has none of |
| `NOT_ATTACHMENT` | `Violation` | `Violation{...}` | an attachment index out of place |
| `SCHEMA` | `Schema` | `Schema{...}` | the spir-v family's schema |

## Types

### Enumeration

```mach
pub tag Enumeration: u8 {
    storage;
    builtin;
    decoration;
    model;
    mode;
}
```

an enumeration of spir-v's grammar the schema reads, the one place a
front end looks a spelling up, as mach's shader lowering does

| Case | Payload | |
| :--- | :--- | :--- |
| `storage` |  | StorageClass |
| `builtin` |  | BuiltIn |
| `decoration` |  | Decoration |
| `model` |  | ExecutionModel |
| `mode` |  | ExecutionMode |

## Functions

### find

```mach
pub fun find(list: Slice[Attribute], name: str) opt[*Attribute]
```

the spir-v attribute of a name among a symbol's, none when it states none

| Parameter | |
| :--- | :--- |
| `list` | the symbol's attributes |
| `name` | the attribute's name |
| **returns** | the attribute, none where it states none |

### integer

```mach
pub fun integer(list: Slice[Attribute], name: str) opt[u64]
```

the number a symbol's attribute of a name states, none when it states none

| Parameter | |
| :--- | :--- |
| `list` | the symbol's attributes |
| `name` | the attribute's name |
| **returns** | the number, none where it states none |

### integers

```mach
pub fun integers(list: Slice[Attribute], name: str) Slice[u64]
```

the numbers a symbol's attribute of a name states, empty when it states none

| Parameter | |
| :--- | :--- |
| `list` | the symbol's attributes |
| `name` | the attribute's name |
| **returns** | the numbers, empty where it states none |

### text

```mach
pub fun text(list: Slice[Attribute], name: str) opt[View]
```

the name a symbol's attribute of a name states, none when it states none

| Parameter | |
| :--- | :--- |
| `list` | the symbol's attributes |
| `name` | the attribute's name |
| **returns** | the name, none where it states none |

### storage

```mach
pub fun storage(list: Slice[Attribute]) u64
```

the storage class a global lives in, Private where it states none

| Parameter | |
| :--- | :--- |
| `list` | the symbol's attributes |
| **returns** | the storage class |

### class_name

```mach
pub fun class_name(class: u32) str
```

the name spir-v gives a storage class

| Parameter | |
| :--- | :--- |
| `class` | the storage class |
| **returns** | its name, "?" for a value that names none |

### resource

```mach
pub fun resource(class: u64) bool
```

whether a storage class holds resources a descriptor names

| Parameter | |
| :--- | :--- |
| `class` | the storage class |
| **returns** | true for a resource class |

### bound

```mach
pub fun bound(list: Slice[Attribute]) bool
```

whether a global states both its descriptor set and its binding, which a
variable of a resource class needs (vulkan, VUID-StandaloneSpirv-UniformConstant-06677)

| Parameter | |
| :--- | :--- |
| `list` | the symbol's attributes |
| **returns** | true where it states both |

### interface

```mach
pub fun interface(class: u64) bool
```

whether a storage class holds a stage's inputs or outputs

| Parameter | |
| :--- | :--- |
| `class` | the storage class |
| **returns** | true for Input and Output |

### members

```mach
pub fun members(e: Enumeration) Slice[masc.core.operand.Enumerant]
```

the members of an enumeration

| Parameter | |
| :--- | :--- |
| `e` | the enumeration |
| **returns** | its members |

### member

```mach
pub fun member(e: Enumeration, value: u64) *masc.core.operand.Enumerant
```

the member of an enumeration of a value, nil when it has none

| Parameter | |
| :--- | :--- |
| `e` | the enumeration |
| `value` | the value |
| **returns** | the member, nil where there is none |

### spelled

```mach
pub fun spelled(e: Enumeration, name: str) opt[u64]
```

the value of the member of an enumeration spelled `name`, none for a
spelling the grammar has no member of

| Parameter | |
| :--- | :--- |
| `e` | the enumeration |
| `name` | the spelling |
| **returns** | the value, none where there is none |

### outputs

```mach
pub fun outputs(model: u64) bool
```

whether an execution model has Output variables

| Parameter | |
| :--- | :--- |
| `model` | the execution model |
| **returns** | true where it has them |

### computes

```mach
pub fun computes(model: u64) bool
```

whether an execution model takes a workgroup size

| Parameter | |
| :--- | :--- |
| `model` | the execution model |
| **returns** | true where it takes one |

