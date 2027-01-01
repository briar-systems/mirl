[mirl](../README.md) / [transform](README.md) / **reduction**

# mirl.transform.reduction

the reductions a loop may regroup: an operation combining a value it carries with one other value, whose partial
results may be kept apart, each starting at the operation's identity, and combined once the loop is done

the vectoriser keeps one partial result per lane and the unroller one per copy of a trip, and both read here which
operation regroups under the build's relaxations and what value leaves another as it is

Source: [`src/transform/reduction.mach`](../../../src/transform/reduction.mach)

Uses types from [`mirl.pass.refusal`](../pass/refusal.md).

| Functions | |
| :--- | :--- |
| [`reduction_of`](#reduction_of) | the reduction of a vector's lanes by an operation partial results may be combined by: integer sums, products, the three bitwise operations, minimums and maximums, which regroup exactly, and float sums and products where the build permits float reassociation (`mirl.ir.relaxation.FLOAT_REASSOC`), none for any other |
| [`extreme_of`](#extreme_of) | the reduction a conditional update of a value a loop carries keeps, none where it is not one: `select(c, q, p)` of `p`, the value carried, and `q`, an integer, where `c` compares the two by `code`, an integer ordering, and `first_carried` says `p` is the comparison's first operand and `carried_taken` that the select gives `p` where `c` holds |
| [`combiner`](#combiner) | the scalar operation reduction `code` combines two lanes by, none for a minimum or maximum of integers, which compares and selects (`combine`) unless its lanes are combined packed (`lanewise`) |
| [`lanewise`](#lanewise) | the operation reduction `code`, a minimum or maximum of integers, combines two vectors by where a unit packs it, none for any other reduction |
| [`joiner`](#joiner) | the operation reduction `code` joins two vectors of its lanes by, lane with lane, where a unit packs it: the one it combines two lanes by (`combiner`), or the minimum or maximum that stands for a comparison and a select (`lanewise`) |
| [`extreme_by`](#extreme_by) | the reduction that combines vectors by operation `code` (`lanewise`), none where none does |
| [`turned`](#turned) | the minimum or maximum of the other signedness that `code` is of its lanes with their sign bits flipped, since flipping the sign bit maps either order onto the other, none for any other reduction |
| [`extreme`](#extreme) | whether reduction `code` is a minimum or maximum of integers |
| [`greatest`](#greatest) | whether reduction `code`, a minimum or maximum of integers, keeps the greater of two |
| [`chooser`](#chooser) | the comparison a minimum or maximum of integers keeps its first operand by, below for a minimum, which a maximum reads with its operands exchanged |
| [`combine`](#combine) | two partial results `a` and `b` combined as reduction `code` combines lanes, made where the site's builder is: a minimum or maximum of integers by a comparison and a select |
| [`identity`](#identity) | the value of type `ty`, a scalar or a vector, every lane of which reduction `code` leaves a value as it is: zero for a sum, an or and an exclusive or, one for a product, every bit for an and, the least value for a maximum and the greatest for a minimum, and for floats the format's negative zero for a sum (a positive zero would turn a sum of negative zeros positive) and one for a product |

---

## Functions

### reduction_of

```mach
pub fun reduction_of(floats: Relaxations, code: Opcode) opt[Opcode]
```

the reduction of a vector's lanes by an operation partial results may be combined by: integer sums, products, the
three bitwise operations, minimums and maximums, which regroup exactly, and float sums and products where the build
permits float reassociation (`mirl.ir.relaxation.FLOAT_REASSOC`), none for any other

### extreme_of

```mach
pub fun extreme_of(code: Opcode, first_carried: bool, carried_taken: bool) opt[Opcode]
```

the reduction a conditional update of a value a loop carries keeps, none where it is not one: `select(c, q, p)`
of `p`, the value carried, and `q`, an integer, where `c` compares the two by `code`, an integer ordering, and
`first_carried` says `p` is the comparison's first operand and `carried_taken` that the select gives `p` where `c`
holds. the select keeps the greater of the two (or the lesser) and so is a maximum (or minimum) by the comparison's
signedness, whichever operand it keeps on a tie, since two equal integers are one value

### combiner

```mach
pub fun combiner(code: Opcode) opt[Opcode]
```

the scalar operation reduction `code` combines two lanes by, none for a minimum or maximum of integers, which
compares and selects (`combine`) unless its lanes are combined packed (`lanewise`)

### lanewise

```mach
pub fun lanewise(code: Opcode) opt[Opcode]
```

the operation reduction `code`, a minimum or maximum of integers, combines two vectors by where a unit packs it, none
for any other reduction

| Parameter | |
| :--- | :--- |
| `code` | the reduction |
| **returns** | the operation, or none |

### joiner

```mach
pub fun joiner(code: Opcode) opt[Opcode]
```

the operation reduction `code` joins two vectors of its lanes by, lane with lane, where a unit packs it: the one it
combines two lanes by (`combiner`), or the minimum or maximum that stands for a comparison and a select (`lanewise`)

| Parameter | |
| :--- | :--- |
| `code` | the reduction |
| **returns** | the operation, or none for an opcode that is no reduction |

### extreme_by

```mach
pub fun extreme_by(code: Opcode) opt[Opcode]
```

the reduction that combines vectors by operation `code` (`lanewise`), none where none does

| Parameter | |
| :--- | :--- |
| `code` | the operation |
| **returns** | the reduction, or none |

### turned

```mach
pub fun turned(code: Opcode) opt[Opcode]
```

the minimum or maximum of the other signedness that `code` is of its lanes with their sign bits flipped, since
flipping the sign bit maps either order onto the other, none for any other reduction

| Parameter | |
| :--- | :--- |
| `code` | the reduction |
| **returns** | the reduction of the flipped lanes, or none |

### extreme

```mach
pub fun extreme(code: Opcode) bool
```

whether reduction `code` is a minimum or maximum of integers

### greatest

```mach
pub fun greatest(code: Opcode) bool
```

whether reduction `code`, a minimum or maximum of integers, keeps the greater of two

| Parameter | |
| :--- | :--- |
| `code` | the reduction |
| **returns** | whether it is a maximum, false for a minimum |

### chooser

```mach
pub fun chooser(code: Opcode) Opcode
```

the comparison a minimum or maximum of integers keeps its first operand by, below for a minimum, which a maximum
reads with its operands exchanged

### combine

```mach
pub fun combine(st: *Site, code: Opcode, a: Value, b: Value) Value
```

two partial results `a` and `b` combined as reduction `code` combines lanes, made where the site's builder is: a
minimum or maximum of integers by a comparison and a select. vectors are combined by `lanewise` in their place, which
only a loop that already computes it packed asks for

### identity

```mach
pub fun identity(st: *Site, code: Opcode, ty: Type) res[Value, mirl.pass.refusal.Error]
```

the value of type `ty`, a scalar or a vector, every lane of which reduction `code` leaves a value as it is: zero for
a sum, an or and an exclusive or, one for a product, every bit for an and, the least value for a maximum and the
greatest for a minimum, and for floats the format's negative zero for a sum (a positive zero would turn a sum of
negative zeros positive) and one for a product

