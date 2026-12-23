[mirl](../README.md) / [ir](README.md) / **attribute**

# mirl.ir.attribute

attribute records: facts one target family needs about a function or global

a fact only one family reads, such as a spir-v entry point's stage or a
shader variable's binding, is an attribute the family defines and never a
field of a core record.

Source: [`src/ir/attribute.mach`](../../../src/ir/attribute.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Datum`](#datum) | `tag` | what an attribute states |
| [`Attribute`](#attribute) | `rec` | one attribute |
| [`Kind`](#kind) | `tag` | the kind of datum an attribute states, one per case of Datum |

| Functions | |
| :--- | :--- |
| [`of_kind`](#of_kind) | whether a datum is of a kind |

---

## Types

### Datum

```mach
pub tag Datum: u8 {
    integer:  u64;
    integers: Slice[u64];
    text:     View;
}
```

what an attribute states

| Case | Payload | |
| :--- | :--- | :--- |
| `integer` | `u64` | one number |
| `integers` | `Slice[u64]` | an ordered list of numbers, such as a workgroup size |
| `text` | `View` | a name |

### Attribute

```mach
pub rec Attribute {
    family: View;
    name:   View;
    datum:  Datum;
}
```

one attribute

a name or list given to a module is copied, and one read back stays valid
for the life of the module.

| Field | Type | |
| :--- | :--- | :--- |
| `family` | `View` | the target family that defines it, such as `spirv` |
| `name` | `View` | its name within that family, such as `stage` |
| `datum` | `Datum` | what it states |

### Kind

```mach
pub tag Kind: u8 {
    integer;
    integers;
    text;
}
```

the kind of datum an attribute states, one per case of Datum

## Functions

### of_kind

```mach
pub fun of_kind(d: Datum, k: Kind) bool
```

whether a datum is of a kind

