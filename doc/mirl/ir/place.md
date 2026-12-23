[mirl](../README.md) / [ir](README.md) / **place**

# mirl.ir.place

where a call's pieces travel, as the calling convention places them

the abi legalisation rewrites every call, entry and return into pieces,
each travelling at one place, and on a target whose register width is in
bits each a scalar of at most a register's width. a
piece's place, how its size scales and how its place is filled past it are
the facts the convention stated when it classified the call, kept with the
piece so nothing after the legalisation classifies again.

Source: [`src/ir/place.mach`](../../../src/ir/place.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Named`](#named) | `tag` | how many of a call's arguments are named |
| [`Stacked`](#stacked) | `rec` | a place in the argument area |
| [`Place`](#place) | `tag` | where a piece travels |
| [`Fill`](#fill) | `tag` | how a place is filled past the piece it holds |
| [`Scale`](#scale) | `tag` | how a piece's offset and size scale |
| [`Placed`](#placed) | `rec` | one piece of a call, an entry or a return as it travels |

| Functions | |
| :--- | :--- |
| [`stacked`](#stacked-1) | a place in the argument area at a fixed byte offset |
| [`same`](#same) | whether two placings are the same |

---

## Types

### Named

```mach
pub tag Named: u8 {
    unstated;
    all;
    first: u32;
}
```

how many of a call's arguments are named

| Case | Payload | |
| :--- | :--- | :--- |
| `unstated` |  | not given, which the `named` rule refuses |
| `all` |  | every one, the call is not variadic |
| `first` | `u32` | this many, the rest being unnamed |

### Stacked

```mach
pub rec Stacked {
    offset: u64;
    scale:  Scale;
}
```

a place in the argument area

| Field | Type | |
| :--- | :--- | :--- |
| `offset` | `u64` | its offset from the stack pointer at the call |
| `scale` | `Scale` | how the offset scales, bytes for a fixed one and bytes per unit of a scale's multiplier for one past arguments of scaled size |

### Place

```mach
pub tag Place: u8 {
    register: masc.core.register.Id;
    stack:    Stacked;
    operand:  u32;
}
```

where a piece travels

| Case | Payload | |
| :--- | :--- | :--- |
| `register` | `masc.core.register.Id` | in a register, by masc's identity, which holds its class |
| `stack` | `Stacked` | at this place in the argument area |
| `operand` | `u32` | as this operand of the target's own call form, where there are no registers or memory stack to place it in. under typed values or logical addressing an aggregate travels whole as one operand, as spir-v's OpFunctionCall takes it, and under stack evaluation each value of the machine's own types is one operand, as wasm's call takes its arguments. only where the target's register width is in bits is every piece a scalar of at most a register |

### Fill

```mach
pub tag Fill: u8 {
    exact;
    undefined;
    sign: u32;
    zero: u32;
    boxed;
    declared: u32;
}
```

how a place is filled past the piece it holds

| Case | Payload | |
| :--- | :--- | :--- |
| `exact` |  | the piece fills it |
| `undefined` |  | the bits past the piece hold anything |
| `sign` | `u32` | sign extended from this many bits |
| `zero` | `u32` | zero extended from this many bits |
| `boxed` |  | all ones above, as a narrower float is nan boxed |
| `declared` | `u32` | extended from this many bits as the value's signedness gives, which a convention row leaves to the signature's extension and `classify` turns into sign or zero, so no assignment holds it |

### Scale

```mach
pub tag Scale: u8 {
    fixed;
    scaled: u8;
}
```

how a piece's offset and size scale

| Case | Payload | |
| :--- | :--- | :--- |
| `fixed` |  | they are bytes |
| `scaled` | `u8` | they are bytes per unit of the multiplier of this scale of the convention's register file, as an sve register's size follows the vector length |

### Placed

```mach
pub rec Placed {
    place: Place;
    scale: Scale;
    fill:  Fill;
}
```

one piece of a call, an entry or a return as it travels

| Field | Type | |
| :--- | :--- | :--- |
| `place` | `Place` | where it travels |
| `scale` | `Scale` | how its size scales |
| `fill` | `Fill` | how its place is filled past it |

## Functions

### stacked

```mach
pub fun stacked(offset: u64) Place
```

a place in the argument area at a fixed byte offset

### same

```mach
pub fun same(a: Placed, b: Placed) bool
```

whether two placings are the same

