[mirl](../../README.md) / [ir](../README.md) / [text](README.md) / **implied**

# mirl.ir.text.implied

the type a literal takes from where it stands, so the text leaves it unwritten

a literal operand needs no type of its own where its instruction's row ties
it to the type of a subject already known: an operand an `agree` rule pairs
it with, an immediate holding a type, the parameters of the signature a call
states, the results of the function a return is in, the lanes of a vector,
the member a `fits` rule names and the other words of a `words` rule. the
printer and the parser both type an instruction's literals by `settle`, so a
literal the printer leaves untyped is one the parser types the same way.

the immediates the text leaves out are decided here too: an alignment equal
to the size of the scalar accessed, every argument named, the signature a
direct callee states, and the case list its targets write.

Source: [`src/ir/text/implied.mach`](../../../../src/ir/text/implied.mach)

Uses types from [`mirl.ir.opcode.row`](../opcode/row.md).

| Type | | |
| :--- | :--- | :--- |
| [`Known`](#known) | `rec` | what is known of an instruction while its literals are typed |

| Functions | |
| :--- | :--- |
| [`operand`](#operand) | the type the operand at a position takes from its instruction, none where nothing known gives it one |
| [`settle`](#settle) | type every literal the instruction's rows give a type to, over and over until no more can be typed, as the printer and the parser both do |
| [`member_aggregate`](#member_aggregate) | the aggregate a member immediate at a slot indexes, by the row's member rule |
| [`bare`](#bare) | whether a slot prints bare: the first, when it holds a type, a function, an assembly block or a target op |
| [`natural`](#natural) | the byte size of a type the text leaves an alignment out for: an integer, a float or a vector of either whose size is a power of two |
| [`accessed`](#accessed) | the type an instruction accesses, whose size an alignment leaves out: the type of its first type slot, or of its stored operand when it has none |
| [`signature_slot`](#signature_slot) | whether a slot holds the signature a `parameters` rule reads the arguments by |

---

## Types

### Known

```mach
pub rec Known {
    m:          *Module;
    row:        *Row;
    operands:   Slice[opt[Type]];
    immediates: Slice[Immediate];
    returns:    Slice[Type];
    results:    Slice[Type];
}
```

what is known of an instruction while its literals are typed

| Field | Type | |
| :--- | :--- | :--- |
| `m` | `*Module` | the module |
| `row` | `*Row` | its opcode's row |
| `operands` | `Slice[opt[Type]]` | the type of each operand in order, fixed then tail, none for a literal not yet typed |
| `immediates` | `Slice[Immediate]` | its immediates, one per slot |
| `returns` | `Slice[Type]` | the results of the function it is in |
| `results` | `Slice[Type]` | the type of each of its results, which the text states |

## Functions

### operand

```mach
pub fun operand(k: *Known, at: u32) opt[Type]
```

the type the operand at a position takes from its instruction, none where
nothing known gives it one

### settle

```mach
pub fun settle(k: *Known, actual: Slice[opt[Type]], settled: *bool)
```

type every literal the instruction's rows give a type to, over and over until
no more can be typed, as the printer and the parser both do

| Parameter | |
| :--- | :--- |
| `k` | what is known, its untyped literals typed in place as they settle |
| `actual` | the type each literal has, which a literal must be given to settle, or none to take whatever type is given, as the parser does |
| `settled` | set true for each literal typed here |

### member_aggregate

```mach
pub fun member_aggregate(k: *Known, slot: u32) opt[Type]
```

the aggregate a member immediate at a slot indexes, by the row's member rule

### bare

```mach
pub fun bare(h: mirl.ir.opcode.row.Holds, slot: u32) bool
```

whether a slot prints bare: the first, when it holds a type, a function, an
assembly block or a target op

### natural

```mach
pub fun natural(m: *Module, t: Type) opt[u64]
```

the byte size of a type the text leaves an alignment out for: an integer, a
float or a vector of either whose size is a power of two

### accessed

```mach
pub fun accessed(row: *mirl.ir.opcode.row.Row, immediates: Slice[Immediate], operands: Slice[opt[Type]]) opt[Type]
```

the type an instruction accesses, whose size an alignment leaves out: the
type of its first type slot, or of its stored operand when it has none

### signature_slot

```mach
pub fun signature_slot(row: *mirl.ir.opcode.row.Row, slot: u32) bool
```

whether a slot holds the signature a `parameters` rule reads the arguments by

