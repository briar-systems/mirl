[mirl](../../README.md) / [target](../README.md) / [spirv](README.md) / **access**

# mirl.target.spirv.access

memory through logical and physical pointers

a logical pointer is a variable or an access chain into one, and what it points to
is the type its variable holds or the member a chain reaches. an access at
the type a pointer points to reads or writes it whole. one at a type the
pointer's pointee starts with descends to it through the pointee's first
members, a union being its largest member, and one at a scalar of the
width of the scalar the pointee starts with reads or writes that scalar
and casts its bits, so a union's member of another type is reached with no
reinterpretation of memory. an i1 is held as a byte holding 0 or 1, read as
whether that byte is non-zero and written as 0 or 1 of it, at the integer
type the byte is held as. any other access reinterprets memory, which
logical addressing cannot, and is refused. a value moved between a layout
its storage class fixes and the plain one is rebuilt member by member.

a union that states cases holds the payloads of a tag. where the storage
class fixes no layout it is a structure of them, and a step to one is an
access chain as to a structure's member. in memory the host shares it is
integers (mirl.target.spirv.overlaid), and a pointer to a payload, or to a
part of one, is the pointer to them with the type and the byte it stands
for, so an access reads or writes the integers of what it moves alone.

a physical pointer is its address, two 32-bit words, and each access, chain
or intrinsic operand through it bitcasts the address to a pointer into
PhysicalStorageBuffer of the type it reaches, laid out as a storage block.
a member or element step through one gives a pointer, which the accesses and
steps through it read with no conversion where it points to the type they
reach, and which is made its address only where a use reads it as a value:
stored, compared, passed, or carried through a phi or a select.
under GLSL450 a coherent access bitcasts it to a structure of one member of
that type decorated Coherent and reaches the type through the member.
a `mem.fill` through one is refused as a reinterpretation, and mach's
zeroing reaches one only as whole stores.

an f16 or a vector of them in memory a host shares, where the build holds
no Float16, is read and written as the encoding the function keeps it as
(mirl.legal.half), and the 16-bit storage capabilities reach it through a
width-only conversion alone, never a reinterpretation (spir-v 2.16.1, "data
rules"): a load converts it to binary32 and takes each lane's encoding with
PackHalf2x16, and a store makes binary32 of each lane's encoding with
UnpackHalf2x16 and converts it. both are exact, since binary32 holds every
binary16 value.

Source: [`src/target/spirv/access.mach`](../../../../src/target/spirv/access.mach)

Uses types from [`mirl.ir.form`](../../ir/form.md).

| Type | | |
| :--- | :--- | :--- |
| [`Shared`](#shared) | `rec` | how an access of memory other invocations share is seen by them |

| Functions | |
| :--- | :--- |
| [`pointer_of`](#pointer_of) | the pointer a value is, refused where it is chosen at run time or points to a part of a payload of a tag its memory holds as integers and as no one of them |
| [`pointer_type`](#pointer_type) | a pointer's type |
| [`typed`](#typed) | a physical pointer as a pointer to a type, which every type the address holds is reached as, since the memory a physical pointer reaches is addressed and no variable's: the pointer a step formed where it points to that type, else one bitcast of the address or of the formed pointer |
| [`reach`](#reach) | a pointer to a type at the start of what a pointer points to, none where none starts there |
| [`coerce`](#coerce) | a value of a type held in one layout as the same value in another, rebuilt member by member where the layouts differ, into an id or a fresh one |
| [`shared`](#shared-1) | how an access through a pointer is shared, none for one that is private: under the vulkan memory model, where an access is private unless it says otherwise, one through a pointer that holds a scope is made available by a store or visible to a load at that scope, a Workgroup variable's at the Workgroup scope and a coherent buffer's at the QueueFamily scope |
| [`load`](#load) | a load: the value whole where the pointer points to its type, else the scalar of its width the pointee starts with, its bits cast |
| [`store`](#store) | a store, as a load reaches what it writes |
| [`copy`](#copy) | a copy of a constant length, which logical addressing makes of whole objects only: the object its destination points to, or starts with, whose plain extent is the length, loaded whole from the source where the source reaches its type too and stored, rebuilt member by member where the two layouts differ |
| [`fill`](#fill) | a fill of a constant length with zero, which logical addressing makes of whole objects only: a store of the null of the type its destination points to, or starts with, whose plain extent is the length |
| [`member`](#member) | a pointer to a member of a structure or an element of an array, by an access chain from a pointer to the aggregate |
| [`index`](#index) | a pointer to an element of an array by a run-time index |
| [`address`](#address) | an address read as an integer, an integer as an address, or an address a byte offset past another, of a physical pointer: its words as the u64 they are, which needs Int64 as any u64 does (types.md, "pointers on spir-v") |
| [`atomic`](#atomic) | whether an opcode is an atomic access |
| [`subtracted`](#subtracted) | the atomic.sub an instruction computes (`mirl.ir.form`): an atomic add of a neg it alone reads, which it reads as OpAtomicISub of the negated value, none for any other |
| [`interior`](#interior) | whether an instruction is the interior of a form its one reader computes, which spir-v then emits nothing for |
| [`atomically`](#atomically) | an atomic access at the device scope, of the integer a pointer points to |
| [`fence`](#fence) | a fence, a barrier of the device's memory |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `VOLATILE` | `u32` | `0x1` | the memory access operand of a volatile access |
| `NON_PRIVATE` | `u32` | `0x20` |  |

## Types

### Shared

```mach
pub rec Shared {
    make:  u32;
    scope: u32;
}
```

how an access of memory other invocations share is seen by them

| Field | Type | |
| :--- | :--- | :--- |
| `make` | `u32` | the bit that makes a store available or a load visible, which takes the scope as its param |
| `scope` | `u32` | the id of the scope it is made at |

## Functions

### pointer_of

```mach
pub fun pointer_of(e: *Emitter, v: Value, i: Instruction) opt[Pointer]
```

the pointer a value is, refused where it is chosen at run time or points to a part of a payload of a tag its memory
holds as integers and as no one of them. a physical pointer is the pointer a step formed it as, or else its address

### pointer_type

```mach
pub fun pointer_type(e: *Emitter, p: Pointer) u32
```

a pointer's type

### typed

```mach
pub fun typed(e: *Emitter, p: Pointer, want: Type, i: Instruction) opt[Pointer]
```

a physical pointer as a pointer to a type, which every type the address holds is reached as,
since the memory a physical pointer reaches is addressed and no variable's: the pointer a step
formed where it points to that type, else one bitcast of the address or of the formed pointer

### reach

```mach
pub fun reach(e: *Emitter, p: Pointer, want: Type, i: Instruction) opt[Pointer]
```

a pointer to a type at the start of what a pointer points to, none where
none starts there

### coerce

```mach
pub fun coerce(e: *Emitter, id: u32, ty: Type, from: u32, to: u32, into: u32) u32
```

a value of a type held in one layout as the same value in another,
rebuilt member by member where the layouts differ, into an id or a fresh one

### shared

```mach
pub fun shared(e: *Emitter, p: Pointer, d: *InstructionData, stored: bool) opt[Shared]
```

how an access through a pointer is shared, none for one that is private: under
the vulkan memory model, where an access is private unless it says otherwise,
one through a pointer that holds a scope is made available by a store or
visible to a load at that scope, a Workgroup variable's at the Workgroup scope
and a coherent buffer's at the QueueFamily scope. a coherent access takes the
scope of a coherent buffer's in its class, whatever the pointer holds
(`coherent_scope`). it is a NonPrivatePointer one either way

### load

```mach
pub fun load(e: *Emitter, i: Instruction, d: *InstructionData)
```

a load: the value whole where the pointer points to its type, else the
scalar of its width the pointee starts with, its bits cast

### store

```mach
pub fun store(e: *Emitter, i: Instruction, d: *InstructionData)
```

a store, as a load reaches what it writes

### copy

```mach
pub fun copy(e: *Emitter, i: Instruction, d: *InstructionData)
```

a copy of a constant length, which logical addressing makes of whole
objects only: the object its destination points to, or starts with, whose
plain extent is the length, loaded whole from the source where the source
reaches its type too and stored, rebuilt member by member where the two
layouts differ. a tag's payloads are at other bytes in memory the host
shares than in any other, so a copy between the two of a type that holds one
moves no payload whole and is refused (`Error.relaid`). any other copy
reinterprets memory and is refused

### fill

```mach
pub fun fill(e: *Emitter, i: Instruction, d: *InstructionData)
```

a fill of a constant length with zero, which logical addressing makes of
whole objects only: a store of the null of the type its destination points
to, or starts with, whose plain extent is the length. a fill of another
byte, or of another length, reinterprets memory and is refused

### member

```mach
pub fun member(e: *Emitter, i: Instruction, d: *InstructionData)
```

a pointer to a member of a structure or an element of an array, by an
access chain from a pointer to the aggregate

### index

```mach
pub fun index(e: *Emitter, i: Instruction, d: *InstructionData)
```

a pointer to an element of an array by a run-time index

### address

```mach
pub fun address(e: *Emitter, i: Instruction, d: *InstructionData)
```

an address read as an integer, an integer as an address, or an address a byte offset past
another, of a physical pointer: its words as the u64 they are, which needs Int64 as any u64
does (types.md, "pointers on spir-v"). a logical pointer has no address, which mirl's verifier
refuses before the module is emitted

### atomic

```mach
pub fun atomic(code: u32) bool
```

whether an opcode is an atomic access

### subtracted

```mach
pub fun subtracted(e: *Emitter, d: *InstructionData) opt[mirl.ir.form.Matched]
```

the atomic.sub an instruction computes (`mirl.ir.form`): an atomic add of a neg it alone reads, which it reads
as OpAtomicISub of the negated value, none for any other

### interior

```mach
pub fun interior(e: *Emitter, i: Instruction) bool
```

whether an instruction is the interior of a form its one reader computes, which spir-v then emits nothing for

### atomically

```mach
pub fun atomically(e: *Emitter, i: Instruction, d: *InstructionData)
```

an atomic access at the device scope, of the integer a pointer points to

### fence

```mach
pub fun fence(e: *Emitter, d: *InstructionData)
```

a fence, a barrier of the device's memory

