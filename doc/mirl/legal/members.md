[mirl](../README.md) / [legal](README.md) / **members**

# mirl.legal.members

the members of an aggregate and the bytes they hold, the one statement of
what a value's padding is, for every legalisation that takes a value through
memory or through registers

a structure holds its members' bytes and an array its elements'. a union is
the one type that answers in two ways, as `Unions` states: a member holds the
bytes it holds, so a byte no member holds is padding nothing reads, while a
union stored whole writes every byte of it, since what carries it is its
cover (mirl.legal.leaves)

Source: [`src/legal/members.mach`](../../../src/legal/members.mach)

Uses types from [`mirl.ir.type.table`](../ir/type/table.md), [`mirl.pass.refusal`](../pass/refusal.md), [`mirl.target.record`](../target/record.md).

| Type | | |
| :--- | :--- | :--- |
| [`Unions`](#unions) | `tag` | which bytes of a union are no hole |

| Functions | |
| :--- | :--- |
| [`count`](#count) | how many members a structure or elements an array has, zero for any other |
| [`type_at`](#type_at) | the type of member i of a structure or element i of an array |
| [`offset`](#offset) | the byte offset of member i of a structure or element i of an array |
| [`held_bytes`](#held_bytes) | the bytes of `[lo, lo + n)` of a value's memory image that a member of type `ty` laid at `at` holds |
| [`holes`](#holes) | the runs of bytes of a value of type `ty` that are padding, in order and with no two adjacent, pushed at the end of an empty list |

---

## Types

### Unions

```mach
pub tag Unions: u8 {
    held;
    whole;
}
```

which bytes of a union are no hole

| Case | Payload | |
| :--- | :--- | :--- |
| `held` |  | those some member holds, the rest being padding |
| `whole` |  | every one, as a whole store of the union writes them |

## Functions

### count

```mach
pub fun count(s: *mirl.ir.type.table.Shape) usize
```

how many members a structure or elements an array has, zero for any other

| Parameter | |
| :--- | :--- |
| `s` | the shape |
| **returns** | the count |

### type_at

```mach
pub fun type_at(s: *mirl.ir.type.table.Shape, i: usize) Type
```

the type of member i of a structure or element i of an array

| Parameter | |
| :--- | :--- |
| `s` | the shape |
| `i` | the member or element |
| **returns** | its type, 0 for any other shape |

### offset

```mach
pub fun offset(l: *Layout, ty: Type, s: *mirl.ir.type.table.Shape, i: usize) res[u64, mirl.target.record.Error]
```

the byte offset of member i of a structure or element i of an array

| Parameter | |
| :--- | :--- |
| `l` | the layout |
| `ty` | the structure or array type |
| `s` | its shape |
| `i` | the member or element |
| **returns** | its offset in the value, or why the layout states none |

### held_bytes

```mach
pub fun held_bytes(l: *Layout, ty: Type, at: u64, lo: u64, n: u64) opt[u64]
```

the bytes of `[lo, lo + n)` of a value's memory image that a member of type
`ty` laid at `at` holds

| Parameter | |
| :--- | :--- |
| `l` | the layout |
| `ty` | the type |
| `at` | the offset of its first byte in the image |
| `lo` | the first byte asked about |
| `n` | how many are asked about, at most 64 |
| **returns** | one bit for each held byte from bit 0 for `lo`, none where the layout states no size or place |

### holes

```mach
pub fun holes(l: *Layout, ty: Type, unions: Unions, out: *Vector[Range]) err[mirl.pass.refusal.Error]
```

the runs of bytes of a value of type `ty` that are padding, in order and with
no two adjacent, pushed at the end of an empty list

| Parameter | |
| :--- | :--- |
| `l` | the layout |
| `ty` | the type |
| `unions` | which bytes of a union in it count as padding |
| `out` | where the runs go |
| **returns** | ok, or why the layout states no runs |

