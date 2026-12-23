[mirl](../../README.md) / [target](../README.md) / [abi](README.md) / **piece**

# mirl.target.abi.piece

the pieces a classifier returns, and the assignment of one call site

a call site is classified once. its assignment states, for each argument
and result, whether it travels by value or by reference and the pieces it
travels in, and everything after classification reads those pieces.

Source: [`src/target/abi/piece.mach`](../../../../src/target/abi/piece.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Piece`](#piece) | `rec` | one piece of a value |
| [`Copy`](#copy) | `rec` | the copy a caller makes of a value it passes by reference, and owns |
| [`Passing`](#passing) | `tag` | how a value travels |
| [`Passed`](#passed) | `rec` | how one argument or result travels |
| [`Assignment`](#assignment) | `rec` | the classification of one call site |
| [`Error`](#error) | `tag` | why a convention refused to classify a call |
| [`Side`](#side) | `tag` | a value of a call, an entry or a return, by its position |
| [`Uncarried`](#uncarried) | `tag` | why an assignment is not carried in pieces of the ir |

| Functions | |
| :--- | :--- |
| [`init`](#init) | an empty assignment |
| [`dnit`](#dnit) | give back an assignment's storage |
| [`begin`](#begin) | begin a value's pieces |
| [`add`](#add) | add a piece to the value begun last |
| [`add_laid`](#add_laid) | add a value laid whole in the argument area at a fixed offset to the value begun last, as pieces of a word each at the place its bytes lie, the last of what remains, so no piece is wider than a register |
| [`end`](#end) | close a value begun at `first` as an argument or, when `result`, a result |
| [`piece`](#piece-1) | the piece at an index |

---

## Types

### Piece

```mach
pub rec Piece {
    place:  Place;
    offset: u64;
    size:   u64;
    scale:  Scale;
    fill:   Fill;
}
```

one piece of a value

| Field | Type | |
| :--- | :--- | :--- |
| `place` | `Place` | where it travels |
| `offset` | `u64` | where in the value's memory image it starts |
| `size` | `u64` | how many bytes of the value it carries |
| `scale` | `Scale` | how offset and size scale |
| `fill` | `Fill` | how its place is filled past it |

### Copy

```mach
pub rec Copy {
    size:  u64;
    align: u64;
}
```

the copy a caller makes of a value it passes by reference, and owns

| Field | Type | |
| :--- | :--- | :--- |
| `size` | `u64` | its bytes |
| `align` | `u64` | the alignment it is made at |

### Passing

```mach
pub tag Passing: u8 {
    value;
    reference: Copy;
}
```

how a value travels

| Case | Payload | |
| :--- | :--- | :--- |
| `value` |  | its pieces carry its own bytes, none for a value of no bytes |
| `reference` | `Copy` | its pieces carry the address of a copy the caller makes and owns |

### Passed

```mach
pub rec Passed {
    passing: Passing;
    first:   u32;
    count:   u32;
    align:   u64;
}
```

how one argument or result travels

| Field | Type | |
| :--- | :--- | :--- |
| `passing` | `Passing` | by value or by reference |
| `first` | `u32` | its first piece in the assignment |
| `count` | `u32` | how many pieces it has |
| `align` | `u64` | the alignment an argument laid whole in the argument area is kept at there, where that is past its type's, 0 for its type's |

### Assignment

```mach
pub rec Assignment {
    arguments: Vector[Passed];
    results:   Vector[Passed];
    address:   opt[Piece];
    pieces:    Vector[Piece];
    stack:     u64;
}
```

the classification of one call site

| Field | Type | |
| :--- | :--- | :--- |
| `arguments` | `Vector[Passed]` | one per argument, in order |
| `results` | `Vector[Passed]` | one per result, in order. a result by reference has no pieces: the caller passes its copy's address, which travels as `address` |
| `address` | `opt[Piece]` | the piece the address of a result by reference travels in, none when no result travels by reference |
| `pieces` | `Vector[Piece]` | every piece, each value's stored together |
| `stack` | `u64` | the bytes of the outgoing argument area the arguments take |

### Error

```mach
pub tag Error: u8 {
    alloc:    std.allocator.Error;
    results:  u32;
    unsized:  u32;
    room:     u32;
    unstated: u32;
}
```

why a convention refused to classify a call

| Case | Payload | |
| :--- | :--- | :--- |
| `alloc` | `std.allocator.Error` | the allocator refused storage for the pieces |
| `results` | `u32` | the call has more results than the convention returns |
| `unsized` | `u32` | a value with no memory form that the convention cannot pass, by its node in the call's view |
| `room` | `u32` | a value that may not go on the stack finds too few registers, as a result the row gives too few result registers for, by its node in the call's view |
| `unstated` | `u32` | a value the convention's specification states no passing for and whose row's `defined` passing its classifier does not carry, by its node in the call's view |

### Side

```mach
pub tag Side: u8 {
    argument: u32;
    result:   u32;
}
```

a value of a call, an entry or a return, by its position

| Case | Payload | |
| :--- | :--- | :--- |
| `argument` | `u32` | the argument or parameter at this position |
| `result` | `u32` | the result at this position |

### Uncarried

```mach
pub tag Uncarried: u8 {
    partial: Side;
    kind:    Side;
    size:    Side;
}
```

why an assignment is not carried in pieces of the ir

| Case | Payload | |
| :--- | :--- | :--- |
| `partial` | `Side` | a scalar carried in part by a piece, which needs the scalar split across the signature |
| `kind` | `Side` | a piece in a register of a kind no piece type is made for |
| `size` | `Side` | a float piece of a size no number format has |

## Functions

### init

```mach
pub fun init(a: *std.allocator.Allocator) Assignment
```

an empty assignment

### dnit

```mach
pub fun dnit(asg: *Assignment) err[std.allocator.Error]
```

give back an assignment's storage

### begin

```mach
pub fun begin(asg: *Assignment) u32
```

begin a value's pieces

### add

```mach
pub fun add(asg: *Assignment, p: Piece) err[Error]
```

add a piece to the value begun last

### add_laid

```mach
pub fun add_laid(asg: *Assignment, offset: u64, size: u64, word: u64, fill: Fill) err[Error]
```

add a value laid whole in the argument area at a fixed offset to the value
begun last, as pieces of a word each at the place its bytes lie, the last
of what remains, so no piece is wider than a register. every piece fills its
place but the last, which `fill` says how its place is filled past

| Parameter | |
| :--- | :--- |
| `offset` | the value's offset in the argument area |
| `size` | its bytes |
| `word` | the bytes of the convention's general register |
| `fill` | how the last piece's place is filled past it |

### end

```mach
pub fun end(asg: *Assignment, result: bool, passing: Passing, first: u32) err[Error]
```

close a value begun at `first` as an argument or, when `result`, a result

### piece

```mach
pub fun piece(asg: *Assignment, at: u32) Piece
```

the piece at an index

