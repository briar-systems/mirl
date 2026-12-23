[mirl](../README.md) / [debug](README.md) / **location**

# mirl.debug.location

where a source variable's value is: the one tag every debug producer reads

the tag is named `Where`, apart from the ir's source location
(`mirl.ir.debug.record.Location`), so no file names the two alike.

a lowering below the ir gives each variable one per range of its code. a kind is a case of the tag,
and a producer states the kinds it writes as a set, so a location of a kind
it does not state is refused by its kind, never written as another.

unavailable is no location at all: the value is gone, and every producer
writes it as optimised out, so no set needs to state it.

Source: [`src/debug/location.mach`](../../../src/debug/location.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Piece`](#piece) | `rec` | one part of a variable held in several places |
| [`Where`](#where) | `tag` | where a variable's value is |
| [`Kind`](#kind) | `def` | a kind of location, the case of the tag it is, as one bit so a set of kinds is the kinds joined |
| [`Kinds`](#kinds) | `def` | a set of kinds, the bits of its kinds joined |

| Functions | |
| :--- | :--- |
| [`kind`](#kind-1) | the kind of a location |
| [`holds`](#holds) | whether a set holds a kind, unavailable held by every set |
| [`same`](#same) | whether two locations name one place, pieces alike part by part |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `UNAVAILABLE` | `Kind` | `0x1` |  |
| `REGISTER` | `Kind` | `0x2` |  |
| `SLOT` | `Kind` | `0x4` |  |
| `LOCAL` | `Kind` | `0x8` |  |
| `GLOBAL` | `Kind` | `0x10` |  |
| `OPERAND` | `Kind` | `0x20` |  |
| `SSA` | `Kind` | `0x40` |  |
| `CONSTANT` | `Kind` | `0x80` |  |
| `PIECES` | `Kind` | `0x100` |  |

## Types

### Piece

```mach
pub rec Piece {
    location:   Where;
    bits:       u64;
    expression: Expression;
    from:       Type;
}
```

one part of a variable held in several places

| Field | Type | |
| :--- | :--- | :--- |
| `location` | `Where` | where the part is, never itself pieces |
| `bits` | `u64` | the bits of the variable it holds, the parts in order from the variable's lowest bit |
| `expression` | `Expression` | the salvage steps that give the part from what its location holds, PLAIN for that as it is |
| `from` | `Type` | the ir type of what its location holds, which the steps start from |

### Where

```mach
pub tag Where: u8 {
    unavailable;
    register: masc.core.register.Id;
    slot:     Offset;
    local:    u32;
    global:   Symbol;
    operand:  u32;
    ssa:      Value;
    constant: Constant;
    pieces:   Slice[Piece];
}
```

where a variable's value is

unavailable is the first case, so a zeroed location names nothing.

| Case | Payload | |
| :--- | :--- | :--- |
| `unavailable` |  | nowhere, since the value is gone |
| `register` | `masc.core.register.Id` | in a register, by masc's identity, which names a part of a wider register by the part's own row |
| `slot` | `Offset` | in memory at an offset from the frame base its family states: a register machine's frame base, or the variable spir-v declares for the storage |
| `local` | `u32` | in the webassembly local of this index |
| `global` | `Symbol` | in the global of the module that symbol names |
| `operand` | `u32` | on the webassembly operand stack, at this depth from the top |
| `ssa` | `Value` | the ir value of this id, which a family that keeps ssa ids names by its own |
| `constant` | `Constant` | the constant of the module of this id |
| `pieces` | `Slice[Piece]` | in parts, each at its own location, valid as long as whoever made the location keeps them |

### Kind

```mach
pub def Kind: u16
```

a kind of location, the case of the tag it is, as one bit so a set of
kinds is the kinds joined

### Kinds

```mach
pub def Kinds: u16
```

a set of kinds, the bits of its kinds joined

## Functions

### kind

```mach
pub fun kind(l: Where) Kind
```

the kind of a location

### holds

```mach
pub fun holds(set: Kinds, k: Kind) bool
```

whether a set holds a kind, unavailable held by every set

### same

```mach
pub fun same(x: Where, y: Where) bool
```

whether two locations name one place, pieces alike part by part

