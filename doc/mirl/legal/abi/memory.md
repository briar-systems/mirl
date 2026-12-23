[mirl](../../README.md) / [legal](../README.md) / [abi](README.md) / **memory**

# mirl.legal.abi.memory

moving the bytes of a value between memory and the pieces it travels in:
the reads and writes of a piece in the widest words that fit it, copies
between memories that keep each byte's secrecy, and the padding a constant
time function writes zero

Source: [`src/legal/abi/memory.mach`](../../../../src/legal/abi/memory.mach)

Uses types from [`mirl.pass.refusal`](../../pass/refusal.md).

| Functions | |
| :--- | :--- |
| [`stated_copy`](#stated_copy) | a value by reference at `from` copied into its home slot and loaded from there, each word's read stated as `held` states its bytes, so a public piece of a value secret elsewhere reads as public |
| [`read_piece`](#read_piece) | read a piece of a value of type `of` from memory into a type: an integer piece reads only the bytes the value's members hold, its bits over padding zero, so no piece reads memory a store of the value need not have written and no register carries stale padding out |
| [`write`](#write) | write a piece of a size to memory, in the widest words that fit it when no integer has its size, a float it moves as its encoding reinterpreted |
| [`write_piece`](#write_piece) | write a piece of a value of type `of` to memory, the twin of `read_piece`: an integer piece writes only the bytes the value's members hold, each run of them moved down out of the piece, and none of its padding, as a store of the value's leaves would, so memory read back at the members' own places is split and promoted out of memory |
| [`copy`](#copy) | copy bytes from one storage to another, nothing when they are one storage, as a result built in place is |
| [`ranged_copy`](#ranged_copy) | copy as `copy` does a value its declaration `held` states the secret ranges of, stated public whole where `reads` states it public, and coherent throughout where it states that: each secret range first, as the copy's own secrecy mark states it, then each public range, its reads stated public, as the type of the storage the value was loaded from states those bytes, and its writes unmarked |
| [`pad`](#pad) | the padding of a value of type `ty` at `to`, aligned to `align`, written zero and stated public |

---

## Functions

### stated_copy

```mach
pub fun stated_copy(w: *Work, bld: *Builder, from: Value, home: Value, ty: Type, align: u64, held: Secrecy) res[Value, mirl.pass.refusal.Error]
```

a value by reference at `from` copied into its home slot and loaded from there, each word's read stated as `held`
states its bytes, so a public piece of a value secret elsewhere reads as public

| Parameter | |
| :--- | :--- |
| `w` | the function's work |
| `bld` | the builder |
| `from` | its address |
| `home` | the slot |
| `ty` | its type |
| `align` | its alignment in bytes |
| `held` | what a declaration states of its secrecy |
| **returns** | the value loaded from the slot |

### read_piece

```mach
pub fun read_piece(w: *Work, bld: *Builder, base: Value, of: Type, p: Piece, align: u64, ty: Type, reads: Flags) res[Value, mirl.pass.refusal.Error]
```

read a piece of a value of type `of` from memory into a type: an integer piece reads only the bytes the value's
members hold, its bits over padding zero, so no piece reads memory a store of the value need not have written and
no register carries stale padding out. any other piece, or one with no padding, is `read`. each load states what
`reads` states, as the access the value was loaded by states its bytes

| Parameter | |
| :--- | :--- |
| `w` | the function's work |
| `bld` | the builder |
| `base` | the address of its memory |
| `of` | the type of the value the piece is cut from |
| `p` | the piece |
| `align` | its alignment in bytes |
| `ty` | the type it is read as |
| `reads` | what each load states |
| **returns** | the piece's value |

### write

```mach
pub fun write(w: *Work, bld: *Builder, base: Value, offset: u64, size: u64, align: u64, v: Value, ty: Type, stored: Flags) err[mirl.pass.refusal.Error]
```

write a piece of a size to memory, in the widest words that fit it when no
integer has its size, a float it moves as its encoding reinterpreted. an
access below its type's alignment is the unaligned legalisation's. each store
carries `stored`, the flags of the access it stands for, and the arithmetic
that forms its address and its word none, as only an access states them

| Parameter | |
| :--- | :--- |
| `w` | the function's work |
| `bld` | the builder |
| `base` | the address of the value's memory |
| `offset` | the bytes into it the piece starts at |
| `size` | the bytes it carries |
| `align` | its alignment in bytes |
| `v` | the piece's value |
| `ty` | its type |
| `stored` | what each store states |
| **returns** | nothing, or why it was refused |

### write_piece

```mach
pub fun write_piece(w: *Work, bld: *Builder, base: Value, of: Type, p: Piece, align: u64, v: Value, stored: Flags) err[mirl.pass.refusal.Error]
```

write a piece of a value of type `of` to memory, the twin of `read_piece`: an integer piece writes only the bytes
the value's members hold, each run of them moved down out of the piece, and none of its padding, as a store of the
value's leaves would, so memory read back at the members' own places is split and promoted out of memory. any other
piece, or one with no padding, is `write`

| Parameter | |
| :--- | :--- |
| `w` | the function's work |
| `bld` | the builder |
| `base` | the address of the value's memory |
| `of` | the type of the value |
| `p` | the piece |
| `align` | its alignment in bytes |
| `v` | the piece's value |
| `stored` | what each store states |
| **returns** | nothing, or why it was refused |

### copy

```mach
pub fun copy(w: *Work, bld: *Builder, from: Value, to: Value, size: u64, align: u64, reads: Flags) err[mirl.pass.refusal.Error]
```

copy bytes from one storage to another, nothing when they are one storage,
as a result built in place is. the copy is in words or one `mem.copy`, as
mirl.transform.moves decides. the storage copied to is a slot the pass makes, the
outgoing area or the result's memory the caller passes, none of which the
memory copied from can be, so the copy runs in either order. its reads
state what `reads` states, as the load the copy stands for states its bytes

| Parameter | |
| :--- | :--- |
| `w` | the function's work |
| `bld` | the builder |
| `from` | the address copied from |
| `to` | the address copied to |
| `size` | the bytes to copy |
| `align` | the alignment of both |
| `reads` | what each load states |
| **returns** | nothing, or why it was refused |

### ranged_copy

```mach
pub fun ranged_copy(w: *Work, bld: *Builder, from: Value, to: Value, size: u64, align: u64, reads: Flags, held: Secrecy) err[mirl.pass.refusal.Error]
```

copy as `copy` does a value its declaration `held` states the secret ranges of, stated public whole where `reads`
states it public, and coherent throughout where it states that: each secret range first, as the copy's own secrecy mark states it, then each public range, its reads stated
public, as the type of the storage the value was loaded from states those bytes, and its writes unmarked. so a
public byte is written by a store the walk places exactly after every store a secret range's copy makes, which may
be one it places nowhere, as a loop's is. a byte of a word that holds a secret byte is moved as secret

| Parameter | |
| :--- | :--- |
| `w` | the function's work |
| `bld` | the builder |
| `from` | the address copied from |
| `to` | the address copied to |
| `size` | the bytes to copy |
| `align` | the alignment of both |
| `reads` | what each load of a public value states |
| `held` | what a declaration states of its secrecy |
| **returns** | nothing, or why it was refused |

### pad

```mach
pub fun pad(w: *Work, bld: *Builder, to: Value, ty: Type, align: u64) err[mirl.pass.refusal.Error]
```

the padding of a value of type `ty` at `to`, aligned to `align`, written zero and stated public. a whole store the ir
states writes its value's padding zero (mirl.legal.aggregate), so where the pass writes the members alone in its
place, this writes the rest, and the slot is never read stale through its padding (`mirl.pass.analysis.slots`). only
a function that requires constant time is checked so, and only its stores and calls pay for it

| Parameter | |
| :--- | :--- |
| `w` | the function's work |
| `bld` | the builder |
| `to` | the address of the value |
| `ty` | its type |
| `align` | its alignment in bytes |
| **returns** | nothing, or why it was refused |

