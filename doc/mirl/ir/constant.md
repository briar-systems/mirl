[mirl](../README.md) / [ir](README.md) / **constant**

# mirl.ir.constant

constants: the values a module states without running it

a constant is typed and owned by its module. an aggregate holds other
constants, so an initial value can hold the addresses of globals and
functions at any depth. a specialization constant states its default, and
its value is the one its consumer sets. what two constants or a constant's
elements at any depth amount to is asked of `mirl.ir.constant.classify`.

Source: [`src/ir/constant.mach`](../../../src/ir/constant.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Bits`](#bits) | `rec` | the bits of a number, low word first |
| [`Aggregate`](#aggregate) | `rec` | a structure, array or vector of constants |
| [`Bytes`](#bytes) | `rec` | a run of bytes, an array of 8-bit integers stated whole |
| [`Address`](#address) | `rec` | the address of a function or global, plus a byte offset, less the address of another where `minus` names one |
| [`Spec`](#spec) | `rec` | a specialization constant: a value the consumer of the module may set before it runs, which holds its default until it does |
| [`ConstantData`](#constantdata) | `tag` | one constant |

| Functions | |
| :--- | :--- |
| [`named_symbols`](#named_symbols) | every symbol an address names, the one it is the address of and then the one taken from it, so a walk over what a constant names misses neither |
| [`copy`](#copy) | a copy of a constant whose words, elements or bytes are its own, taking storage from `a` |
| [`dnit`](#dnit) | give back what a constant copied by `copy` owns |

---

## Types

### Bits

```mach
pub rec Bits {
    type:  Type;
    words: Slice[u64];
}
```

the bits of a number, low word first

| Field | Type | |
| :--- | :--- | :--- |
| `type` | `Type` | an integer or float type |
| `words` | `Slice[u64]` | as many words as the type's width needs, with the bits above the width zero |

### Aggregate

```mach
pub rec Aggregate {
    type:     Type;
    elements: Slice[Constant];
}
```

a structure, array or vector of constants

| Field | Type | |
| :--- | :--- | :--- |
| `type` | `Type` | the aggregate type |
| `elements` | `Slice[Constant]` | one constant per member, element or lane, in order |

### Bytes

```mach
pub rec Bytes {
    type: Type;
    data: Slice[u8];
}
```

a run of bytes, an array of 8-bit integers stated whole

| Field | Type | |
| :--- | :--- | :--- |
| `type` | `Type` | an array of 8-bit integers, one element per byte |
| `data` | `Slice[u8]` | the bytes, the first element's first |

### Address

```mach
pub rec Address {
    type:   Type;
    symbol: Symbol;
    offset: i64;
    minus:  opt[Symbol];
}
```

the address of a function or global, plus a byte offset, less the address of another where `minus` names one

an address of an integer type is a number the link fixes, which only a global's initial value holds: the
address as an integer of the type's width, or with `minus` the distance between two symbols of one image

| Field | Type | |
| :--- | :--- | :--- |
| `type` | `Type` | a pointer type, or an integer type of 32 or 64 bits |
| `symbol` | `Symbol` | what it is the address of |
| `offset` | `i64` | bytes added to that address |
| `minus` | `opt[Symbol]` | the symbol whose address is taken away, only under an integer type |

### Spec

```mach
pub rec Spec {
    id:      u32;
    default: Bits;
}
```

a specialization constant: a value the consumer of the module may set
before it runs, which holds its default until it does

| Field | Type | |
| :--- | :--- | :--- |
| `id` | `u32` | its id among the module's specialization constants, which names it to the consumer |
| `default` | `Bits` | the value it holds until the consumer sets another, an integer or float of the constant's type |

### ConstantData

```mach
pub tag ConstantData: u8 {
    integer:     Bits;
    float:       Bits;
    zero:        Type;
    unspecified: Type;
    aggregate:   Aggregate;
    address:     Address;
    absolute:    Bits;
    spec:        Spec;
    bytes:       Bytes;
}
```

one constant

a list given to a module is copied, and one read back stays valid for the
life of the module.

| Case | Payload | |
| :--- | :--- | :--- |
| `integer` | `Bits` | an integer's bits |
| `float` | `Bits` | a float's encoding in its number format |
| `zero` | `Type` | every bit of this type zero |
| `unspecified` | `Type` | bits of this type no one states, which stands only as the value a store writes, leaving the bytes it covers holding no defined value |
| `aggregate` | `Aggregate` | an aggregate of constants |
| `address` | `Address` | an address |
| `absolute` | `Bits` | a fixed address of a pointer type, a number no link moves, as a memory-mapped register's: `Bits.type` is the pointer type and its one word the address. it stands only in a global's initial value, written as the pointer's bytes, since code forms one as `inttoptr` of an integer |
| `spec` | `Spec` | a specialization constant, whose value is known only once the consumer of the module sets it |
| `bytes` | `Bytes` | an array of bytes, each its own element |

## Functions

### named_symbols

```mach
pub fun named_symbols(a: Address) [2]opt[Symbol]
```

every symbol an address names, the one it is the address of and then the one
taken from it, so a walk over what a constant names misses neither

### copy

```mach
pub fun copy(a: *std.allocator.Allocator, data: ConstantData) res[ConstantData, std.allocator.Error]
```

a copy of a constant whose words, elements or bytes are its own, taking storage from `a`

| Parameter | |
| :--- | :--- |
| `a` | the allocator the copy takes storage from |
| `data` | the constant |
| **returns** | the copy, given back with `dnit`, or why storage was refused |

### dnit

```mach
pub fun dnit(a: *std.allocator.Allocator, c: ConstantData) err[std.allocator.Error]
```

give back what a constant copied by `copy` owns

| Parameter | |
| :--- | :--- |
| `a` | the allocator it was copied with |
| `c` | the constant |
| **returns** | nothing, or why its storage was not given back |

