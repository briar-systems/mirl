[mirl](../README.md) / [ir](README.md) / **metadata**

# mirl.ir.metadata

the one metadata record every instruction carries

every field is a value or an id, so copying an instruction copies the record
whole and no side table can be left behind. a zeroed record is an
instruction with no location, no scope, no flags, no secrecy and no bindings.

Source: [`src/ir/metadata.mach`](../../../src/ir/metadata.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Flags`](#flags) | `rec` | the flags an instruction carries |
| [`Bindings`](#bindings) | `def` | a list of debug bindings, as an id into its module's binding lists |
| [`Publics`](#publics) | `def` | the byte ranges of the slot an alloca makes that the type of what it keeps there lays out as public, as an id into its module's lists of them (`module.publics`), every other byte of the slot being of a secret type |
| [`Extent`](#extent) | `rec` | a load's or store's statement that the bytes it reaches lie within a range of one frame slot, as each access of a loop the bulk legalisation makes of a copy or fill states the range the copy or fill moved (`mirl.legal.bulk`) |
| [`Metadata`](#metadata) | `rec` | what an instruction carries beside its operands |

| Functions | |
| :--- | :--- |
| [`same_flags`](#same_flags) | whether two instructions carry the same flags |
| [`states_extent`](#states_extent) | whether an instruction states an extent |
| [`side_bit`](#side_bit) | the bit of side `side` (0 or 1) of proof `p` in `Metadata.proved` |
| [`opposed`](#opposed) | the bits of the sides two accesses stand on that hold them apart: a proof one stands on one side of and the other on the other |
| [`same`](#same) | whether two records of one module are the same, entry by entry |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NO_FLAGS` | `Flags` | `Flags{...}` | no flags at all |
| `UNBOUND` | `Bindings` | `0` | the empty list of debug bindings |
| `NO_PUBLICS` | `Publics` | `0` | no statement of a slot's public bytes |
| `NO_SLOT` | `u32` | `0xffffffff` | the slot of an extent in the ir, which names it by the access's address |
| `NO_EXTENT` | `Extent` | `Extent{...}` | no extent stated, as a zeroed record states none |

## Types

### Flags

```mach
pub rec Flags {
    volatile:   bool;
    coherent:   bool;
    kept:       bool;
    bounded:    bool;
    checked:    bool;
    public:     bool;
    ascending:  bool;
    descending: bool;
    tail:       bool;
}
```

the flags an instruction carries

| Field | Type | |
| :--- | :--- | :--- |
| `volatile` | `bool` | the memory access is observable and is never merged, moved or removed |
| `coherent` | `bool` | the memory access is not private to the agent that makes it: a write is made available to, and a read sees what was made available by, every agent that shares the memory. it orders nothing and keeps nothing, so a pass treats the access as it treats any other, and one that makes accesses of it gives each the flag. a target whose every access is so needs nothing of it |
| `kept` | `bool` | the write is a fixed fact, never removed, narrowed, merged or forwarded away, and kept writes keep their order. only a row whose effects are keepable takes it |
| `bounded` | `bool` | the shift's count is below its operand's width, so a machine shift that takes the count modulo the width gives the result the ir states. only a row with an overshift rule takes it, and the shift bounding pass recomputes it on every run |
| `checked` | `bool` | the division's zero divisor and signed overflow are tested before it, so it never meets them and a machine division that gives a result for them may run it as it stands. only a row with a zero or overflow trap takes it, and the helpers legalisation sets it |
| `public` | `bool` | the access reads or writes no secret, as the front end's types state the pointee of the pointer it goes through. only a row that states its access (`opcode.states_access`), the memory it writes (`opcode.states_write`) or the bytes it copies, read and written (`opcode.states_copy`), takes it, never with its secret mark, and an access that states neither is unstated. a slot's public bytes are its alloca's `publics`, not this flag |
| `ascending` | `bool` | copying from the lowest byte up gives the destination the bytes the source held before, as it does where the ranges do not overlap or the destination starts at or below the source. only a row whose effects are orientable takes it |
| `descending` | `bool` | copying from the highest byte down gives the destination the bytes the source held before, as it does where the ranges do not overlap or the destination starts at or above the source. only a row whose effects are orientable takes it |
| `tail` | `bool` | the call may leave its function as a jump, where its function returns what it leaves as it leaves it: the callee's convention row admits its assignment as a tail call and keeps every register the row of the function it is in trusts a callee to keep (`mirl.target.abi.call.tail_admits`). only a placed call takes it, and abi legalisation sets it |

### Bindings

```mach
pub def Bindings: u32
```

a list of debug bindings, as an id into its module's binding lists

an instruction's list binds the variables whose storage its result
addresses. a variable's value is bound by records at program points.

a list never changes once made, so instructions that share an id share the
same bindings. index 0 is the empty list.

### Publics

```mach
pub def Publics: u32
```

the byte ranges of the slot an alloca makes that the type of what it keeps there lays out as public, as an id into
its module's lists of them (`module.publics`), every other byte of the slot being of a secret type. a list never
changes once made, so allocas that share an id share the ranges, each `[offset, length]` from the slot's first byte,
ascending, none empty, overlapping or touching another. a list may be empty, for a slot whose type holds a secret in
every byte. index 0 states nothing, for a slot whose front end cannot tell

### Extent

```mach
pub rec Extent {
    slot:   u32;
    offset: u64;
    length: u64;
}
```

a load's or store's statement that the bytes it reaches lie within a range of one frame slot, as each access of a
loop the bulk legalisation makes of a copy or fill states the range the copy or fill moved (`mirl.legal.bulk`). in
the ir the slot is the alloca the access's address is formed from through `ptr.add`, `ptr.member` and `ptr.index`,
and `slot` is NO_SLOT. in the machine form it is the frame slot selection made for that alloca. for a store it also
states that the loop it stands in writes every byte of the range before it leaves, the bytes the copy or fill wrote

| Field | Type | |
| :--- | :--- | :--- |
| `slot` | `u32` | the frame slot in the machine form, NO_SLOT in the ir |
| `offset` | `u64` | the range's first byte, from the slot's first |
| `length` | `u64` | the bytes of the range, 0 for no statement |

### Metadata

```mach
pub rec Metadata {
    location: opt[Location];
    scope:    opt[Scope];
    flags:    Flags;
    secret:   bool;
    bindings: Bindings;
    piece:    Bits;
    publics:  Publics;
    extent:   Extent;
    stated:   opt[Stated];
    proved:   u64;
}
```

what an instruction carries beside its operands

| Field | Type | |
| :--- | :--- | :--- |
| `location` | `opt[Location]` | the source location it was built for |
| `scope` | `opt[Scope]` | the innermost scope it stands in, none for the function's own body |
| `flags` | `Flags` | its flags |
| `secret` | `bool` | its results are secret |
| `bindings` | `Bindings` | the debug bindings whose variable's storage its result addresses |
| `piece` | `Bits` | the bits of each variable it binds that the storage holds, counted from the variable's lowest bit as a record's piece is, the whole variable when zeroed |
| `publics` | `Publics` | on an alloca, the bytes of its slot stated public, NO_PUBLICS for no statement and on every other instruction |
| `extent` | `Extent` | the frame range its access reaches, length 0 for none |
| `stated` | `opt[Stated]` | on a call that reaches its callee through a value, the declaration the front end states that callee keeps (`module.add_stated`), which the call trusts as it trusts a function's it names. none on every other instruction, and never carried to another instruction but by a copy of this one |
| `proved` | `u64` | the sides of its body's proofs its access stands on, bit 2p for the first side of proof p and 2p + 1 for the second (`function.Proof`). only a guarding pass sets it, on accesses its proof covers, and a copy of the instruction carries it. a pass that makes a new access, or widens, splits or merges one, gives it none |

## Functions

### same_flags

```mach
pub fun same_flags(x: Flags, y: Flags) bool
```

whether two instructions carry the same flags

### states_extent

```mach
pub fun states_extent(m: *Metadata) bool
```

whether an instruction states an extent

### side_bit

```mach
pub fun side_bit(p: u32, side: u32) u64
```

the bit of side `side` (0 or 1) of proof `p` in `Metadata.proved`

### opposed

```mach
pub fun opposed(a: u64, b: u64) u64
```

the bits of the sides two accesses stand on that hold them apart: a proof one stands on one side of and the other
on the other

### same

```mach
pub fun same(x: Metadata, y: Metadata) bool
```

whether two records of one module are the same, entry by entry

