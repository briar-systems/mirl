[mirl](../README.md) / [fold](README.md) / **table**

# mirl.fold.table

the evaluation entry of an opcode, as its row states it (`mirl.ir.opcode.folding`),
and what the comparisons among them say of one another

Source: [`src/fold/table.mach`](../../../src/fold/table.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Complement`](#complement) | `rec` | a comparison that answers the opposite of another for every two operands |

| Functions | |
| :--- | :--- |
| [`entry`](#entry) | the entry of an opcode's row, unstated when the opcode names no row |
| [`comparison`](#comparison) | the comparison an opcode is, none when it is not an integer comparison |
| [`converse`](#converse) | the comparison that gives the same answer with its operands exchanged: the relation mirrored, the same reading of the operands as signed, and for a float comparison the same answer for a nan, which its row's order states |
| [`complement`](#complement-1) | the comparison that answers the opposite of `op` for every two operands: the relation's complement, the same reading of the operands as signed, and for a float comparison the opposite answer for a nan, which its row's order states, as an opcode of its own or, where none is, the mirror of one with the operands exchanged |

---

## Types

### Complement

```mach
pub rec Complement {
    opcode:    Opcode;
    exchanged: bool;
}
```

a comparison that answers the opposite of another for every two operands

| Field | Type | |
| :--- | :--- | :--- |
| `opcode` | `Opcode` | its opcode |
| `exchanged` | `bool` | it reads the other's operands exchanged |

## Functions

### entry

```mach
pub fun entry(op: Opcode) Entry
```

the entry of an opcode's row, unstated when the opcode names no row

### comparison

```mach
pub fun comparison(op: Opcode) opt[Comparison]
```

the comparison an opcode is, none when it is not an integer comparison

### converse

```mach
pub fun converse(op: Opcode) opt[Opcode]
```

the comparison that gives the same answer with its operands exchanged: the relation mirrored, the same reading
of the operands as signed, and for a float comparison the same answer for a nan, which its row's order states.
none for an opcode that is no comparison and for an ordering, whose mirror has no opcode: only an equality is
exchanged

### complement

```mach
pub fun complement(op: Opcode) opt[Complement]
```

the comparison that answers the opposite of `op` for every two operands: the relation's complement, the same reading
of the operands as signed, and for a float comparison the opposite answer for a nan, which its row's order states,
as an opcode of its own or, where none is, the mirror of one with the operands exchanged. none for an opcode that is
no comparison and for one neither form of whose complement has an opcode, as an ordered float ordering

