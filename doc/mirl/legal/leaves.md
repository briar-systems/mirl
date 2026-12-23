[mirl](../README.md) / [legal](README.md) / **leaves**

# mirl.legal.leaves

the scalar leaves of an aggregate, which a value of it is built from with
`insert` and taken apart into with `extract`, so it crosses a call boundary
with no memory between

a structure's leaves are its members', in member order, and an array's its
elements', each at its byte offset in the aggregate, as the aggregates
legalisation orders them. a union's leaf is its cover, the member that holds
every byte of it as one integer or pointer, so every member reads what the
cover holds. a leaf is an integer, a pointer or a float of a format the build
holds, of whole bytes. a type that holds a union with no cover, a vector, a
function, a handle or a float the build holds no unit for is not made of
such leaves, since its bytes are read as other types than its own: a vector's
lanes are the vector legalisation's and an unheld float is the half
precision legalisation's encoding everywhere but at a boundary.

Source: [`src/legal/leaves.mach`](../../../src/legal/leaves.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Leaf`](#leaf) | `rec` | one scalar leaf |

| Functions | |
| :--- | :--- |
| [`scalar`](#scalar) | the bytes of a type that is one leaf, none for any other type |
| [`cover`](#cover) | the cover of a union, the member that holds every byte of it as integers and pointers alone, by its index, none for a union with none or any other type: the first integer or pointer of all its bytes where the union is aligned to its size and at most a word, which reads its bytes as that one word, and otherwise the first structure or array of its size whose leaves are each an integer or a pointer of one of the union's words, the widest its alignment allows up to `word`, so its leaves are the words the aggregates legalisation holds the union as |
| [`scalars`](#scalars) | whether a type is a structure, an array or a union made of leaves alone, pushing them at the end of out from a byte offset when out is given |

---

## Types

### Leaf

```mach
pub rec Leaf {
    offset: u64;
    ty:     Type;
    size:   u64;
}
```

one scalar leaf

| Field | Type | |
| :--- | :--- | :--- |
| `offset` | `u64` | its byte offset in the aggregate |
| `ty` | `Type` | its type |
| `size` | `u64` | its bytes |

## Functions

### scalar

```mach
pub fun scalar(l: *Layout, b: opt[*Basis], ty: Type) opt[u64]
```

the bytes of a type that is one leaf, none for any other type

| Parameter | |
| :--- | :--- |
| `l` | the layout |
| `b` | the build's selection, which says which float formats it holds |
| `ty` | the type |

### cover

```mach
pub fun cover(l: *Layout, b: opt[*Basis], ty: Type, word: u64) opt[u32]
```

the cover of a union, the member that holds every byte of it as integers
and pointers alone, by its index, none for a union with none or any other
type: the first integer or pointer of all its bytes where the union is
aligned to its size and at most a word, which reads its bytes as that one
word, and otherwise the first structure or array of its size whose leaves
are each an integer or a pointer of one of the union's words, the widest its
alignment allows up to `word`, so its leaves are the words the aggregates
legalisation holds the union as. every other member reads what the cover
holds

### scalars

```mach
pub fun scalars(l: *Layout, b: opt[*Basis], ty: Type, base: u64, word: u64, out: *Vector[Leaf]) res[bool, std.allocator.Error]
```

whether a type is a structure, an array or a union made of leaves alone, pushing
them at the end of out from a byte offset when out is given. a member of no
bytes has no leaves

| Parameter | |
| :--- | :--- |
| `l` | the layout |
| `b` | the build's selection |
| `ty` | the type |
| `base` | the offset of its first byte |
| `word` | the widest word in bytes, which a union's cover is at most |
| `out` | where its leaves go, nil to ask alone |

