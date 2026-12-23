[mirl](../../../README.md) / [machine](../../README.md) / [select](../README.md) / [engine](README.md) / **inputs**

# mirl.machine.select.engine.inputs

reading what a rule's references name in its match: a value, the bits of a constant, a width, or an address and the
offset left to add to it

Source: [`src/machine/select/engine/inputs.mach`](../../../../../src/machine/select/engine/inputs.mach)

Uses types from [`mirl.ir.id`](../../../ir/id.md), [`mirl.machine.select.match`](../match.md), [`mirl.machine.select.rule`](../rule.md).

| Functions | |
| :--- | :--- |
| [`ref_at`](#ref_at) | the value a reference names in a match, none where the match has none there |
| [`refused`](#refused) | the error a refused read of a match is |
| [`ref_bits`](#ref_bits) | the bits of the constant a reference names |
| [`held_bits`](#held_bits) | the bits of the constant a reference names as an immediate standing for it in a register: a condition's as 0 or 1, the form a condition stands in a register in, as every family's constant rule makes one, and any other number's as `ref_bits` gives them |
| [`width_at`](#width_at) | the bits of the integer type of the value a reference names, none for a value of another type |
| [`register_bits`](#register_bits) | the bits of the target's general register, none where it states none |
| [`immediate`](#immediate) | the bits a reference names, which the guard admitted |
| [`address`](#address) | the link-time address a reference names, which the guard admitted |
| [`symbol_stands`](#symbol_stands) | whether a symbol source stands: its reference names a symbol's address the instruction reaches, as the source states |
| [`addend_of`](#addend_of) | the addend a symbol operand of a relocation kind takes for an address: the address's offset past its symbol where the kind carries one, and none where the offset is added after |
| [`left`](#left) | the offset a rule's expansion leaves to add: how far the address of its symbol source of a relocation kind that carries no offset lies past the symbol, 0 for an expansion with none |
| [`offset_of`](#offset_of) | how far the address a materialisation rule builds lies past its symbol, none for any other rule or a value that is no address |
| [`constants_of`](#constants_of) | which of an instruction's first 32 operands are constants, one bit each, for every rule tried on it to read |

---

## Functions

### ref_at

```mach
pub fun ref_at(mt: *Match, r: Ref) opt[mirl.ir.id.Value]
```

the value a reference names in a match, none where the match has none there

### refused

```mach
pub fun refused(r: mirl.machine.select.match.Error) Error
```

the error a refused read of a match is

### ref_bits

```mach
pub fun ref_bits(st: *State, mt: *Match, r: Ref) res[opt[i64], *Error]
```

the bits of the constant a reference names

### held_bits

```mach
pub fun held_bits(st: *State, mt: *Match, r: Ref) res[opt[i64], *Error]
```

the bits of the constant a reference names as an immediate standing for it in a register: a condition's as 0 or 1,
the form a condition stands in a register in, as every family's constant rule makes one, and any other number's as
`ref_bits` gives them

### width_at

```mach
pub fun width_at(st: *State, mt: *Match, r: Ref) res[opt[i64], *Error]
```

the bits of the integer type of the value a reference names, none for a
value of another type

### register_bits

```mach
pub fun register_bits(mt: *Match) opt[i64]
```

the bits of the target's general register, none where it states none

### immediate

```mach
pub fun immediate(st: *State, mt: *Match, r: Ref) res[i64, *Error]
```

the bits a reference names, which the guard admitted

### address

```mach
pub fun address(st: *State, mt: *Match, r: Ref) res[Located, *Error]
```

the link-time address a reference names, which the guard admitted

### symbol_stands

```mach
pub fun symbol_stands(st: *State, mt: *Match, s: mirl.machine.select.rule.Symbolic) res[bool, *Error]
```

whether a symbol source stands: its reference names a symbol's address the
instruction reaches, as the source states

### addend_of

```mach
pub fun addend_of(c: Located, kind: *mink.model.reloc.Kind) i64
```

the addend a symbol operand of a relocation kind takes for an address: the
address's offset past its symbol where the kind carries one, and none where
the offset is added after

### left

```mach
pub fun left(st: *State, mt: *Match, r: *Rule) res[i64, *Error]
```

the offset a rule's expansion leaves to add: how far the address of its
symbol source of a relocation kind that carries no offset lies past the
symbol, 0 for an expansion with none

### offset_of

```mach
pub fun offset_of(st: *State, mt: *Match) res[opt[i64], *Error]
```

how far the address a materialisation rule builds lies past its symbol,
none for any other rule or a value that is no address

### constants_of

```mach
pub fun constants_of(st: *State, d: *InstructionData) u32
```

which of an instruction's first 32 operands are constants, one bit each,
for every rule tried on it to read

