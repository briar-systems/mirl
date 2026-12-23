[mirl](../../README.md) / [target](../README.md) / [spirv](README.md) / **holding**

# mirl.target.spirv.holding

whether a module holds a value of a type in a shader's own memory, asked of the type before anything is built of it

a front end asks it of what its program declares, which it names as the source does, where a refusal of the back end's
names a type of the module. an integer of 8 or 16 bits, and a float held as the integer of its bits, is held in
32 bits without its capability, so it needs none here.

Source: [`src/target/spirv/holding.mach`](../../../../src/target/spirv/holding.mach)

Uses types from [`mirl.ir.type.table`](../../ir/type/table.md).

| Type | | |
| :--- | :--- | :--- |
| [`Unheld`](#unheld) | `tag` | why a module holds no value of a type |

| Functions | |
| :--- | :--- |
| [`lanes`](#lanes) | whether a vector of a lane count is one core spir-v has |
| [`unheld`](#unheld-1) | why a module of a selection holds no value of a type |

---

## Types

### Unheld

```mach
pub tag Unheld: u8 {
    form;
    atom: masc.core.requirement.Id;
}
```

why a module holds no value of a type

| Case | Payload | |
| :--- | :--- | :--- |
| `form` |  | spir-v has no form of it |
| `atom` | `masc.core.requirement.Id` | it needs a capability the selection does not hold |

## Functions

### lanes

```mach
pub fun lanes(n: u32) bool
```

whether a vector of a lane count is one core spir-v has

### unheld

```mach
pub fun unheld(t: *mirl.ir.type.table.Table, ctx: *masc.core.state.Context, ty: Type) opt[Unheld]
```

why a module of a selection holds no value of a type

| Parameter | |
| :--- | :--- |
| `t` | the type table |
| `ctx` | the context of the selection |
| `ty` | the type |
| **returns** | why, none where it holds one. a structure, a union and a handle are answered none, and an array for its count alone, as what they are made of is asked of each part |

