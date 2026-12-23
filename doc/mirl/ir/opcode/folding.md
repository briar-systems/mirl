[mirl](../../README.md) / [ir](../README.md) / [opcode](README.md) / **folding**

# mirl.ir.opcode.folding

how a row evaluates on constants, the entry a row states and the types of the
operations it names. `mirl.fold.table` answers for an opcode, and
`mirl.fold.eval` evaluates

Source: [`src/ir/opcode/folding.mach`](../../../../src/ir/opcode/folding.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Unary`](#unary) | `def` | an integer operation of one operand at a width |
| [`Binary`](#binary) | `def` | an integer operation of two operands at a width |
| [`Shift`](#shift) | `def` | a shift at a width by a count below it |
| [`Overflow`](#overflow) | `def` | an integer operation of two operands at a width that flags an overflow |
| [`Resize`](#resize) | `def` | an integer conversion from one width to another |
| [`Long`](#long) | `def` | an unsigned division of a two-word dividend, its high word and its low word, by a word divisor at a width, giving the quotient and writing the remainder |
| [`FloatUnary`](#floatunary) | `def` | a float operation of one operand in a format |
| [`FloatBinary`](#floatbinary) | `def` | a float operation of two operands in a format |
| [`FloatTernary`](#floatternary) | `def` | a float operation of three operands in a format |
| [`Relation`](#relation) | `rec` | the orderings a comparison is true for |
| [`Comparison`](#comparison) | `rec` | an integer comparison |
| [`Entry`](#entry) | `tag` | how a row evaluates on constants |
| [`Half`](#half) | `rec` | an integer conversion of one half of a vector's lanes |

---

## Types

### Unary

```mach
pub def Unary: fun(Wide, u32) Wide
```

an integer operation of one operand at a width

### Binary

```mach
pub def Binary: fun(Wide, Wide, u32) Wide
```

an integer operation of two operands at a width

### Shift

```mach
pub def Shift: fun(Wide, u32, u32) Wide
```

a shift at a width by a count below it

### Overflow

```mach
pub def Overflow: fun(Wide, Wide, u32, *bool) Wide
```

an integer operation of two operands at a width that flags an overflow

### Resize

```mach
pub def Resize: fun(Wide, u32, u32) Wide
```

an integer conversion from one width to another

### Long

```mach
pub def Long: fun(Wide, Wide, Wide, u32, *Wide) Wide
```

an unsigned division of a two-word dividend, its high word and its low word,
by a word divisor at a width, giving the quotient and writing the remainder

### FloatUnary

```mach
pub def FloatUnary: fun(*Spec, Wide) Wide
```

a float operation of one operand in a format

### FloatBinary

```mach
pub def FloatBinary: fun(*Spec, Wide, Wide) Wide
```

a float operation of two operands in a format

### FloatTernary

```mach
pub def FloatTernary: fun(*Spec, Wide, Wide, Wide) Wide
```

a float operation of three operands in a format

### Relation

```mach
pub rec Relation {
    less:    bool;
    equal:   bool;
    greater: bool;
}
```

the orderings a comparison is true for

### Comparison

```mach
pub rec Comparison {
    relation: Relation;
    signed:   bool;
}
```

an integer comparison

| Field | Type | |
| :--- | :--- | :--- |
| `relation` | `Relation` | the orderings it is true for |
| `signed` | `bool` | it reads its operands as signed |

### Entry

```mach
pub tag Entry: u8 {
    unstated;
    unfoldable;
    unary:         Unary;
    binary:        Binary;
    shift:         Shift;
    overflow:      Overflow;
    long:          Long;
    compare:       Comparison;
    reduce:        Binary;
    resize:        Resize;
    float_unary:   FloatUnary;
    float_binary:  FloatBinary;
    float_ternary: FloatTernary;
    sign_unary:    FloatUnary;
    sign_binary:   FloatBinary;
    float_compare: Relation;
    float_reduce:  FloatBinary;
    to_float:      bool;
    to_integer:    bool;
    reformat;
    bitcast;
    select;
    identity;
    splat;
    build;
    shuffle;
    extract;
    insert;
    sum:          Resize;
    product:      Resize;
    half_product: Half;
    product_sum:  Resize;
    logic;
}
```

how a row evaluates on constants

a lanewise entry applies to each lane, an across entry combines the lanes of
its one vector in lane order, and the rest are the vector operations by
their lanes. traps, shifts past the width, nan comparisons, secrecy and
result types are read from the row, never stated here.

| Case | Payload | |
| :--- | :--- | :--- |
| `unstated` |  | the opcode names no row of the table |
| `unfoldable` |  | the row is not evaluated on constants |
| `unary` | `Unary` | an integer operation of one operand |
| `binary` | `Binary` | an integer operation of two operands |
| `shift` | `Shift` | a shift, whose count at or past the width the row's overshift decides |
| `overflow` | `Overflow` | an integer operation giving its value and an overflow flag |
| `long` | `Long` | a division of a two-word dividend giving the quotient and the remainder |
| `compare` | `Comparison` | an integer comparison giving i1 |
| `reduce` | `Binary` | the lanes of an integer vector combined by the operation |
| `resize` | `Resize` | an integer conversion to the stated integer type |
| `float_unary` | `FloatUnary` | a float operation of one operand |
| `float_binary` | `FloatBinary` | a float operation of two operands |
| `float_ternary` | `FloatTernary` | a float operation of three operands |
| `sign_unary` | `FloatUnary` | a float operation of one operand on its sign bit alone, which keeps every other bit, a nan's included |
| `sign_binary` | `FloatBinary` | a float operation of two operands on the sign bit alone |
| `float_compare` | `Relation` | a float comparison giving i1, whose answer for a nan the row's order decides |
| `float_reduce` | `FloatBinary` | the lanes of a float vector combined by the operation |
| `to_float` | `bool` | an integer to the stated float type, signed when true |
| `to_integer` | `bool` | a float to the stated integer type, signed when true |
| `reformat` |  | a float to the stated float type |
| `bitcast` |  | the same bits as the stated type |
| `select` |  | the second operand where the condition is 1, else the third |
| `identity` |  | the operand itself |
| `splat` |  | every lane of the stated vector type the scalar |
| `build` |  | the stated vector type from one scalar per lane |
| `shuffle` |  | the lanes the lane list picks from the two vectors joined |
| `extract` |  | the lane the immediate names |
| `insert` |  | the vector with the lane the immediate names replaced |
| `sum` | `Resize` | the sums of runs of an integer vector's adjacent lanes, each converted to the stated vector type's lane, one run to each |
| `product` | `Resize` | the products of two integer vectors' lanes, each converted to the stated vector type's lane |
| `half_product` | `Half` | the products of the low or high halves of two integer vectors' lanes, each converted to the stated vector type's lane |
| `product_sum` | `Resize` | the sums of runs of the products of two integer vectors' adjacent lanes, each converted to the stated vector type's lane, one run to each |
| `logic` |  | a function of three bits at each bit of three integers, its truth table the immediate |

### Half

```mach
pub rec Half {
    resize: Resize;
    high:   bool;
}
```

an integer conversion of one half of a vector's lanes

| Field | Type | |
| :--- | :--- | :--- |
| `resize` | `Resize` | the conversion of each lane |
| `high` | `bool` | the high half, else the low |

