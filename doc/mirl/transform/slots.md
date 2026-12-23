[mirl](../README.md) / [transform](README.md) / **slots**

# mirl.transform.slots

a stack slot a rewrite passes a value through

where no instruction turns one type into another, a pass stores the value to a slot as the one and loads it as the
other. the slot's address is public whatever goes through it, and each access is marked secret where the value it moves
is, so what constant time asks of the value holds of its way through memory.

Source: [`src/transform/slots.mach`](../../../src/transform/slots.mach)

Uses types from [`mirl.pass.refusal`](../pass/refusal.md).

| Type | | |
| :--- | :--- | :--- |
| [`Slot`](#slot) | `rec` | a slot and the alignment it is made at |

| Functions | |
| :--- | :--- |
| [`marking`](#marking) | mark what is made next secret or not |
| [`make`](#make) | a slot for a value of a type, made where the site builds |
| [`offset`](#offset) | the address at a byte offset from an address |
| [`store`](#store) | store a value to a slot |
| [`load`](#load) | load a value from a slot |

---

## Types

### Slot

```mach
pub rec Slot {
    at:    Value;
    align: u64;
}
```

a slot and the alignment it is made at

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `Value` | its address |
| `align` | `u64` | its alignment, which its type's is |

## Functions

### marking

```mach
pub fun marking(s: *Site, secret: bool) bool
```

mark what is made next secret or not

| Parameter | |
| :--- | :--- |
| `s` | the site |
| `secret` | whether it is secret |
| **returns** | the mark it replaces, to mark again after |

### make

```mach
pub fun make(s: *Site, t: *Target, l: *Layout, ty: Type) res[Slot, mirl.pass.refusal.Error]
```

a slot for a value of a type, made where the site builds

| Parameter | |
| :--- | :--- |
| `s` | the site |
| `t` | the target, whose stack slot address space holds it |
| `l` | its data layout |
| `ty` | the type |
| **returns** | the slot, or why the target states none |

### offset

```mach
pub fun offset(s: *Site, l: *Layout, address: Value, offset: u64) res[Value, mirl.pass.refusal.Error]
```

the address at a byte offset from an address

| Parameter | |
| :--- | :--- |
| `s` | the site |
| `l` | the target's data layout |
| `address` | the address |
| `offset` | the bytes past it |
| **returns** | the address there, or why the pointer has no width |

### store

```mach
pub fun store(s: *Site, address: Value, x: Value, align: u64, secret: bool)
```

store a value to a slot

| Parameter | |
| :--- | :--- |
| `s` | the site |
| `address` | an address in the slot |
| `x` | the value |
| `align` | the address's alignment |
| `secret` | whether what is stored is secret |

### load

```mach
pub fun load(s: *Site, address: Value, ty: Type, align: u64, secret: bool) Value
```

load a value from a slot

| Parameter | |
| :--- | :--- |
| `s` | the site |
| `address` | an address in the slot |
| `ty` | the type to load |
| `align` | the address's alignment |
| `secret` | whether what was stored there is secret |
| **returns** | the value |

