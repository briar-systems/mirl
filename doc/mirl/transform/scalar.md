[mirl](../README.md) / [transform](README.md) / **scalar**

# mirl.transform.scalar

a scalar taken as another scalar of the same bits: which types are, and the
conversion between two

Source: [`src/transform/scalar.mach`](../../../src/transform/scalar.mach)

Uses types from [`mirl.ir.type.table`](../ir/type/table.md), [`mirl.pass.refusal`](../pass/refusal.md).

| Functions | |
| :--- | :--- |
| [`bits_of`](#bits_of) | the bits a scalar type is reinterpreted at, as an integer of as many or as any other scalar of as many |
| [`fills`](#fills) | whether a value of a type that is no aggregate takes `size` bytes in memory and holds every bit of them, so a store of it writes as many bytes as a copy of them does, and each as the value was loaded or stored: an integer of whole bytes, a float whose format fills them, an address, or a vector of lanes of one of these that lie side by side |
| [`convert`](#convert) | a scalar as another scalar: an integer cut or extended with zeros to another, an integer and a pointer by their conversion, and any other pair, of one size, by its bits |

---

## Functions

### bits_of

```mach
pub fun bits_of(c: *Context, ty: Type) opt[u32]
```

the bits a scalar type is reinterpreted at, as an integer of as many or as
any other scalar of as many

a pointer is its address, so only one the build holds in memory as a number
has bits, and none does where the target addresses memory logically

| Parameter | |
| :--- | :--- |
| `c` | the run, whose selection says which float formats and addresses it holds |
| `ty` | the type |
| **returns** | the bits of an integer of whole bytes, of a float of a format the build holds a unit for or of an address, none for any other type |

### fills

```mach
pub fun fills(types: *mirl.ir.type.table.Table, l: *Layout, ty: Type, space: u32, size: u64) bool
```

whether a value of a type that is no aggregate takes `size` bytes in memory and holds every bit of them, so a store of
it writes as many bytes as a copy of them does, and each as the value was loaded or stored: an integer of whole
bytes, a float whose format fills them, an address, or a vector of lanes of one of these that lie side by side

| Parameter | |
| :--- | :--- |
| `types` | the module's types |
| `l` | the target's layout |
| `ty` | the type |
| `space` | the address space the bytes are in |
| `size` | how many bytes |
| **returns** | whether it does, false for an aggregate and for a type the layout gives no size |

### convert

```mach
pub fun convert(bld: *Builder, v: Value, from: Type, to: Type) res[Value, mirl.pass.refusal.Error]
```

a scalar as another scalar: an integer cut or extended with zeros to another,
an integer and a pointer by their conversion, and any other pair, of one
size, by its bits

a pointer becomes a float, or a pointer of another type, through the integer
of its bits, which the caller makes

| Parameter | |
| :--- | :--- |
| `bld` | the builder, whose refusals `builder.done` reports |
| `v` | the scalar |
| `from` | its type |
| `to` | the type wanted |
| **returns** | the value as the other type |

