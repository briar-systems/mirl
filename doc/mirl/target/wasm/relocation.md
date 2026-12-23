[mirl](../../README.md) / [target](../README.md) / [wasm](README.md) / **relocation**

# mirl.target.wasm.relocation

what a relocatable object names by symbol, and the relocations of it

the object names each function, global and the stack pointer by its
symbol: every function the module holds in its order, then
every global, then the stack pointer, so a symbol's index is known before
any body is written. masc writes a symbolic operand as its site's padded
zero and records a fixup of it, its handle one past the symbol's index, as
masc reserves 0 for no symbol. a type index masc cannot place, so a
TYPE_INDEX_LEB fixup's handle is one past the type entry it names, and its
relocation names that entry. each site then holds its provisional value, so
the object is the valid module binary Linking.md states every object is: a
function's index, a global's address in the object's own layout and the
stack pointer's index, and a table index 0, as the object has no table
slots. mink's relocation rows write it, as a link would.

Source: [`src/target/wasm/relocation.mach`](../../../../src/target/wasm/relocation.mach)

Uses types from [`mirl.target.data`](../data.md).

| Functions | |
| :--- | :--- |
| [`function_symbol`](#function_symbol) | the symbol table index of a function the object holds: its place among them, so an erased function takes none |
| [`global_symbol`](#global_symbol) | the symbol table index of a global, after every function the object holds |
| [`stack_symbol`](#stack_symbol) | the symbol table index of the stack pointer, after every global |
| [`symbolic`](#symbolic) | a symbolic operand of the symbol at `index`, at `addend`, of fixup `kind`, operand.NO_FIXUP for the operand's default |
| [`function`](#function) | a function's operand of a call: its symbol |
| [`stack`](#stack) | the stack pointer's operand of a global.get or global.set: its symbol |
| [`type`](#type) | a type's operand: a fixup of its entry |
| [`settle`](#settle) | every fixup's site in `out` given its provisional value |
| [`record`](#record) | the relocation of a fixup of the section `at` of the object, whose symbols are `symbols` in the order this module gives them and whose type entries `types` lists by index: its kind the neutral row's of its site, aimed at its symbol, or at the type entry a type index names, its addend where the row records one |
| [`datum_kind`](#datum_kind) | the fixup kind of an address in an initial value: a function's table index or a global's memory address, of the address's width, none for a width no relocation writes |
| [`datum_fixup`](#datum_fixup) | the fixup of an address in an initial value whose kind is `kind`, at `offset` of its section's payload |

---

## Functions

### function_symbol

```mach
pub fun function_symbol(u: *Unit, f: Function) u32
```

the symbol table index of a function the object holds: its place among them, so an erased function takes none

### global_symbol

```mach
pub fun global_symbol(u: *Unit, g: Global) u32
```

the symbol table index of a global, after every function the object holds

### stack_symbol

```mach
pub fun stack_symbol(u: *Unit) u32
```

the symbol table index of the stack pointer, after every global

### symbolic

```mach
pub fun symbolic(index: u32, addend: i64, kind: masc.core.operand.FixupKind) masc.core.operand.Value
```

a symbolic operand of the symbol at `index`, at `addend`, of fixup `kind`,
operand.NO_FIXUP for the operand's default

### function

```mach
pub fun function(u: *Unit, f: Function) masc.core.operand.Value
```

a function's operand of a call: its symbol

### stack

```mach
pub fun stack(u: *Unit) masc.core.operand.Value
```

the stack pointer's operand of a global.get or global.set: its symbol

### type

```mach
pub fun type(index: u32) masc.core.operand.Value
```

a type's operand: a fixup of its entry

### settle

```mach
pub fun settle(u: *Unit, out: *std.collections.vector.Vector[u8], fixups: *std.collections.vector.Vector[masc.core.field.Fixup]) err[Error]
```

every fixup's site in `out` given its provisional value

### record

```mach
pub fun record(f: *masc.core.field.Fixup, at: Id[mink.model.object.Section], symbols: *std.collections.vector.Vector[Id[mink.model.object.Symbol]], types: *mink.base.table.Table[Id[mink.model.object.Entry]]) res[mink.model.object.Reloc, Error]
```

the relocation of a fixup of the section `at` of the object, whose symbols
are `symbols` in the order this module gives them and whose type entries
`types` lists by index: its kind the neutral row's of its site, aimed at its
symbol, or at the type entry a type index names, its addend where the row
records one

### datum_kind

```mach
pub fun datum_kind(d: mirl.target.data.Datum) opt[masc.core.operand.FixupKind]
```

the fixup kind of an address in an initial value: a function's table index
or a global's memory address, of the address's width, none for a width no
relocation writes

### datum_fixup

```mach
pub fun datum_fixup(u: *Unit, d: mirl.target.data.Datum, kind: masc.core.operand.FixupKind, offset: u64) masc.core.field.Fixup
```

the fixup of an address in an initial value whose kind is `kind`, at `offset` of its section's payload

