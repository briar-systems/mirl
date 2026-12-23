[mirl](../../README.md) / [target](../README.md) / [capability](README.md) / **opset**

# mirl.target.capability.opset

the instruction sets a target op may name: a target's catalog of them as rows
of masc's set, what the ir knows an op as, what a target op of a row declares
of memory, and what a target must state of them

Source: [`src/target/capability/opset.mach`](../../../../src/target/capability/opset.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Over`](#over) | `def` | the values an ir form of an op is over, which tells apart two ops one form writes, as `and` over integers is OpBitwiseAnd and over truth values OpLogicalAnd |
| [`Structure`](#structure) | `def` | what part of a module's structure an op is, being no instruction of a body |
| [`Formed`](#formed) | `rec` | the ir forms an op is the instruction of: the target writes each of them, over the values `over` names, as the op |
| [`Standing`](#standing) | `tag` | what an op of an own set is to the ir |
| [`Known`](#known) | `rec` | an op of an own set the ir knows: one its forms write or one that is structure |
| [`Kinded`](#kinded) | `tag` | what a value is that masc's rows of a set number a kind of id for |
| [`Handled`](#handled) | `rec` | a kind of id masc's rows of a set number |
| [`OpMemory`](#opmemory) | `tag` | whether masc's rows of a set state the memory its ops touch |
| [`Own`](#own) | `rec` | a set whose ops are instructions of their own, as spir-v's core |
| [`OpForm`](#opform) | `tag` | how an op of a set is an instruction of the target's |
| [`OpSet`](#opset) | `rec` | one instruction set of a target's catalog, whose ops are rows of masc's set for the target's architecture |
| [`Catalog`](#catalog) | `rec` | the instruction sets a target's catalog holds, each a run of masc's rows |
| [`Ops`](#ops) | `tag` | the instruction sets a target op may name on a target |
| [`Declared`](#declared) | `rec` | the memory a target op of a row declares |
| [`Declaration`](#declaration) | `tag` | what a front end declares of a target op of a row, so the passes keep all the row does |

| Functions | |
| :--- | :--- |
| [`structure_words`](#structure_words) | what a part of a module's structure is, in the ir's words, which a refusal of a target op naming it quotes |
| [`op_set`](#op_set) | the instruction set of a catalog with a name, none when it holds none |
| [`op_row`](#op_row) | the row of masc's set an op of an instruction set is, none when the set has no such op |
| [`row_reads`](#row_reads) | whether an op's row reads memory, as its effect's accesses state, the fact a target op of the row declares as its op's reads |
| [`row_writes`](#row_writes) | whether an op's row writes memory, as its effect's accesses state, the fact a target op of the row declares as its op's writes |
| [`row_value`](#row_value) | whether an op's row may stand as a `target.op`, a target op of no memory that the passes move, merge and remove as any pure operation: its set states it a value (masc's `effect.Purity`), a function of its operands' values alone that does nothing else |
| [`row_declaration`](#row_declaration) | what a front end declares of a target op of an op's row |
| [`supplies`](#supplies) | how many leading operands of an op's row the target supplies itself: the extended form's count, or the operands the row's values name for an own one |
| [`known`](#known-1) | what the ir knows an op of a set as, none where it has no form for it and it is no structure, or the set is not an own set |
| [`handle_of`](#handle_of) | what a value is that a byte of a set's rows numbers, none where the set names none for it |
| [`ops_stated`](#ops_stated) | whether a target's op sets are stated: none, or a catalog whose rows are all keyed, its sets named and sorted, each with its form stated |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `OVER_ANY` | `Over` | `1` | any values |
| `OVER_INTEGER` | `Over` | `2` | integers |
| `OVER_TRUTH` | `Over` | `3` | truth values |
| `OVER_FLOAT` | `Over` | `4` | floats |
| `OVER_LOGICAL` | `Over` | `5` | pointers of logical addressing |
| `OVER_PHYSICAL` | `Over` | `6` | pointers that are addresses |
| `STRUCTURE_TYPE` | `Structure` | `1` | a type |
| `STRUCTURE_CONSTANT` | `Structure` | `2` | a constant |
| `STRUCTURE_SPECIALIZATION` | `Structure` | `3` | a specialization constant |
| `STRUCTURE_DECORATION` | `Structure` | `4` | a decoration |
| `STRUCTURE_DEBUG` | `Structure` | `5` | debug information |
| `STRUCTURE_FUNCTION` | `Structure` | `6` | a function |
| `STRUCTURE_ENTRY` | `Structure` | `7` | an entry point or its mode |
| `STRUCTURE_DECLARATION` | `Structure` | `8` | a declaration of the module |
| `STRUCTURE_CONTROL` | `Structure` | `9` | control flow |
| `STRUCTURE_VARIABLE` | `Structure` | `10` | a variable |

## Types

### Over

```mach
pub def Over: u8
```

the values an ir form of an op is over, which tells apart two ops one form
writes, as `and` over integers is OpBitwiseAnd and over truth values OpLogicalAnd

### Structure

```mach
pub def Structure: u8
```

what part of a module's structure an op is, being no instruction of a body

### Formed

```mach
pub rec Formed {
    forms: [3]Opcode;
    count: u8;
    over:  Over;
}
```

the ir forms an op is the instruction of: the target writes each of them,
over the values `over` names, as the op

| Field | Type | |
| :--- | :--- | :--- |
| `forms` | `[3]Opcode` | the forms, the first `count` of them |
| `count` | `u8` | how many, one to three |
| `over` | `Over` | the values they are over |

### Standing

```mach
pub tag Standing: u8 {
    unstated;
    formed:    Formed;
    structure: Structure;
}
```

what an op of an own set is to the ir

| Case | Payload | |
| :--- | :--- | :--- |
| `formed` | `Formed` | an instruction the ir has a form of its own for |
| `structure` | `Structure` | no instruction of a body but a part of the module's structure, as a type, a constant or a function, which the module states itself |

### Known

```mach
pub rec Known {
    op:       str;
    standing: Standing;
}
```

an op of an own set the ir knows: one its forms write or one that is
structure. a front end decides from it which ops its language spells
otherwise, and the verifier refuses a target op naming structure

| Field | Type | |
| :--- | :--- | :--- |
| `op` | `str` | the op, as the set names it |
| `standing` | `Standing` | what it is to the ir |

### Kinded

```mach
pub tag Kinded: u8 {
    unstated;
    handle: str;
    pointer;
}
```

what a value is that masc's rows of a set number a kind of id for

| Case | Payload | |
| :--- | :--- | :--- |
| `handle` | `str` | a handle of the named kind, as `spirv.image` |
| `pointer` |  | a pointer, whose pointee the ir's opaque pointers do not carry, so it is not checked |

### Handled

```mach
pub rec Handled {
    byte: u8;
    kind: Kinded;
}
```

a kind of id masc's rows of a set number

| Field | Type | |
| :--- | :--- | :--- |
| `byte` | `u8` | the kind as the set's rows state it, as an id operand's `Typed.handle`, never the byte of no kind |
| `kind` | `Kinded` | what a value of that kind is |

### OpMemory

```mach
pub tag OpMemory: u8 {
    unstated;
    rows;
}
```

whether masc's rows of a set state the memory its ops touch

| Case | Payload | |
| :--- | :--- | :--- |
| `rows` |  | they do, and an op's memory is what its row's accesses state, so a row with no access touches none |

### Own

```mach
pub rec Own {
    known:   Slice[Known];
    handles: Slice[Handled];
    memory:  OpMemory;
}
```

a set whose ops are instructions of their own, as spir-v's core

| Field | Type | |
| :--- | :--- | :--- |
| `known` | `Slice[Known]` | the ops the ir has a form for or that are structure, sorted by op with no op twice |
| `handles` | `Slice[Handled]` | the name of each handle kind masc's rows state, sorted by byte with none twice |
| `memory` | `OpMemory` | whether masc's rows state the ops' memory |

### OpForm

```mach
pub tag OpForm: u8 {
    unstated;
    extended: u32;
    own:      Own;
}
```

how an op of a set is an instruction of the target's

| Case | Payload | |
| :--- | :--- | :--- |
| `extended` | `u32` | an instruction of the set's import, as spir-v's OpExtInst, whose leading operands of an op's row this many the target supplies itself, as spir-v's result type, result and set import |
| `own` | `Own` | its row is the instruction itself, and the target supplies the operands its row's values name, its result type and result |

### OpSet

```mach
pub rec OpSet {
    name:   str;
    prefix: str;
    form:   OpForm;
}
```

one instruction set of a target's catalog, whose ops are rows of masc's set
for the target's architecture

| Field | Type | |
| :--- | :--- | :--- |
| `name` | `str` | its name, as a target op names it, such as `GLSL.std.450` |
| `prefix` | `str` | what the key of each of its ops' rows begins with in masc's index of the set's rows, the op's name following it, as `OpExtInst.GLSL.std.450.`, empty where an op's name is its key. an op's name is one component of a key and holds no `.` |
| `form` | `OpForm` | how an op of it is an instruction of the target's |

### Catalog

```mach
pub rec Catalog {
    rows: masc.core.row.Rows;
    keys: masc.core.index.Index;
    sets: Slice[OpSet];
}
```

the instruction sets a target's catalog holds, each a run of masc's rows

| Field | Type | |
| :--- | :--- | :--- |
| `rows` | `masc.core.row.Rows` | the rows of masc's set for the target's architecture |
| `keys` | `masc.core.index.Index` | those rows by key, masc's sorted index of them |
| `sets` | `Slice[OpSet]` | the instruction sets, sorted by name with no name twice |

### Ops

```mach
pub tag Ops: u8 {
    unstated;
    none;
    catalog: *Catalog;
}
```

the instruction sets a target op may name on a target

| Case | Payload | |
| :--- | :--- | :--- |
| `none` |  | it holds none, so every target op is refused by declaration |
| `catalog` | `*Catalog` | those its catalog holds |

### Declared

```mach
pub rec Declared {
    reads:  bool;
    writes: bool;
}
```

the memory a target op of a row declares

| Field | Type | |
| :--- | :--- | :--- |
| `reads` | `bool` | it reads memory |
| `writes` | `bool` | it writes memory |

### Declaration

```mach
pub tag Declaration: u8 {
    opaque;
    value;
    memory: Declared;
}
```

what a front end declares of a target op of a row, so the passes keep all the row does. a `target.op.memory` is
never removed, merged or moved by its row, whatever it declares, and what it declares only orders the other accesses
around it: one that reads passes no write, and one that writes passes no access. its first case answers where no
other may, so the zero value keeps everything

| Case | Payload | |
| :--- | :--- | :--- |
| `opaque` |  | a `target.op.memory` that reads and writes, held against every access both ways: the row orders accesses or transfers control, its set states nothing of it, or it is no value and accesses no memory, so its accesses are not all it does |
| `value` |  | a `target.op`, declaring no memory, for a row that `row_value` answers may stand as one |
| `memory` | `Declared` | a `target.op.memory` declaring what the row accesses: it is no value, accesses memory, orders nothing and transfers no control, so its set's statement of it holds its accesses as all it does to memory |

## Functions

### structure_words

```mach
pub fun structure_words(k: Structure) str
```

what a part of a module's structure is, in the ir's words, which a refusal of a
target op naming it quotes

### op_set

```mach
pub fun op_set(c: *Catalog, name: View) opt[*OpSet]
```

the instruction set of a catalog with a name, none when it holds none

### op_row

```mach
pub fun op_row(c: *Catalog, s: *OpSet, name: View) opt[*masc.core.row.Row]
```

the row of masc's set an op of an instruction set is, none when the set has no such op

### row_reads

```mach
pub fun row_reads(r: *masc.core.row.Row) bool
```

whether an op's row reads memory, as its effect's accesses state, the fact
a target op of the row declares as its op's reads. an op's row is the one
`op_row` finds

### row_writes

```mach
pub fun row_writes(r: *masc.core.row.Row) bool
```

whether an op's row writes memory, as its effect's accesses state, the fact
a target op of the row declares as its op's writes

### row_value

```mach
pub fun row_value(r: *masc.core.row.Row) bool
```

whether an op's row may stand as a `target.op`, a target op of no memory that the passes move, merge and remove as
any pure operation: its set states it a value (masc's `effect.Purity`), a function of its operands' values alone
that does nothing else. a row its set states nothing of is no value

### row_declaration

```mach
pub fun row_declaration(r: *masc.core.row.Row) Declaration
```

what a front end declares of a target op of an op's row

### supplies

```mach
pub fun supplies(s: *OpSet, r: *masc.core.row.Row) u32
```

how many leading operands of an op's row the target supplies itself: the
extended form's count, or the operands the row's values name for an own one

### known

```mach
pub fun known(s: *OpSet, name: View) opt[*Known]
```

what the ir knows an op of a set as, none where it has no form for it and it
is no structure, or the set is not an own set

### handle_of

```mach
pub fun handle_of(s: *OpSet, byte: u8) opt[Kinded]
```

what a value is that a byte of a set's rows numbers, none where the set
names none for it

### ops_stated

```mach
pub fun ops_stated(o: Ops) bool
```

whether a target's op sets are stated: none, or a catalog whose rows are all
keyed, its sets named and sorted, each with its form stated

