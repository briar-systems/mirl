[mirl](../../README.md) / [ir](../README.md) / [opcode](README.md) / **algebra**

# mirl.ir.opcode.algebra

what an integer operation is algebraically, the fact a row states so a pass
that bounds, reassociates, strength-reduces or vectorises reads it and states
no list of opcodes of its own. `mirl.fold.algebra` answers for an opcode

Source: [`src/ir/opcode/algebra.mach`](../../../../src/ir/opcode/algebra.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Op`](#op) | `tag` | what an operation is |
| [`Reading`](#reading) | `rec` | how a high product reads its operands |
| [`Element`](#element) | `tag` | a value an operation's operand can be, in every lane and at every width |
| [`Side`](#side) | `tag` | which operand of an operation a fact is about |
| [`Fact`](#fact) | `rec` | an element and the operand it stands as |
| [`Same`](#same) | `tag` | what an operation of two operands gives on two equal operands |
| [`Twice`](#twice) | `tag` | what an operation of one operand gives itself applied twice |
| [`Facts`](#facts) | `rec` | the identities of an operation, each exact for every value of every width and, for the float operations that state any, for every bit pattern: a sign flip and a magnitude taken twice, and the ordered less-than of a value with itself, false whether or not it is a not-a-number |
| [`Algebra`](#algebra) | `rec` | an operation and how its operands combine |

---

## Types

### Op

```mach
pub tag Op: u8 {
    unstated;
    opaque;
    sum;
    difference;
    product;
    shift_left;
    shift_right_u;
    shift_right_s;
    rotate_left;
    rotate_right;
    quotient_s;
    quotient_u;
    remainder_s;
    remainder_u;
    both;
    either;
    differ;
    extend_u;
    extend_s;
    truncate;
    select;
    population;
    leading_zeros;
    trailing_zeros;
    swap;
    negate;
    complement;
    compare;
    flip;
    magnitude;
    checked_sum:        bool;
    checked_difference: bool;
    checked_product:    bool;
    high:               Reading;
}
```

what an operation is

| Case | Payload | |
| :--- | :--- | :--- |
| `unstated` |  | the opcode names no row |
| `opaque` |  | no operation is stated for the row, and its identities are only those its facts state, as `ptr.add` of the zero offset is its address |
| `sum` |  | the first operand plus the second |
| `difference` |  | the first operand minus the second |
| `product` |  | the first operand times the second |
| `shift_left` |  | the first operand shifted left by the second |
| `shift_right_u` |  | the first operand shifted right, filling with zeros |
| `shift_right_s` |  | the first operand shifted right, filling with its sign bit |
| `rotate_left` |  | the first operand rotated left by the second modulo the width |
| `rotate_right` |  | the first operand rotated right by the second modulo the width |
| `quotient_s` |  | the signed quotient of the first operand by the second |
| `quotient_u` |  | the unsigned quotient of the first operand by the second |
| `remainder_s` |  | the signed remainder |
| `remainder_u` |  | the unsigned remainder |
| `both` |  | the bitwise and |
| `either` |  | the bitwise or |
| `differ` |  | the bitwise exclusive or |
| `extend_u` |  | the operand widened with zeros |
| `extend_s` |  | the operand widened with copies of its sign bit |
| `truncate` |  | the low bits of the operand |
| `select` |  | the second operand where the condition is 1, else the third |
| `population` |  | the number of one bits of the operand |
| `leading_zeros` |  | the number of zero bits above the operand's highest one bit, its width when it is zero |
| `trailing_zeros` |  | the number of zero bits below the operand's lowest one bit, its width when it is zero |
| `swap` |  | the operand with its bytes in reverse order |
| `negate` |  | the two's complement negation of the operand |
| `complement` |  | the bitwise complement of the operand |
| `compare` |  | an integer comparison, a condition of the two operands |
| `flip` |  | the operand with its sign bit inverted and no other bit changed |
| `magnitude` |  | the operand with its sign bit cleared and no other bit changed |
| `checked_sum` | `bool` | the sum and whether it overflows, the operands read as signed when true and as unsigned when false |
| `checked_difference` | `bool` | the difference and whether it overflows, read as checked_sum reads them |
| `checked_product` | `bool` | the product and whether it overflows, read as checked_sum reads them |
| `high` | `Reading` | the high half of the exact product of the two operands, the bits from the width up, each operand read as its reading says |

### Reading

```mach
pub rec Reading {
    lhs: bool;
    rhs: bool;
}
```

how a high product reads its operands

| Field | Type | |
| :--- | :--- | :--- |
| `lhs` | `bool` | the first operand is read as signed, else as unsigned |
| `rhs` | `bool` | the second operand is read as signed, else as unsigned |

### Element

```mach
pub tag Element: u8 {
    none;
    zero;
    one;
    ones;
}
```

a value an operation's operand can be, in every lane and at every width

| Case | Payload | |
| :--- | :--- | :--- |
| `none` |  | no value is stated |
| `zero` |  | every bit zero |
| `one` |  | the integer one |
| `ones` |  | every bit one |

### Side

```mach
pub tag Side: u8 {
    right;
    left;
}
```

which operand of an operation a fact is about

| Case | Payload | |
| :--- | :--- | :--- |
| `right` |  | the second operand is the element. an operation that is commutative states its facts here and they hold for either operand |
| `left` |  | the first operand is the element, for an operation that is not commutative |

### Fact

```mach
pub rec Fact {
    element: Element;
    side:    Side;
}
```

an element and the operand it stands as

| Field | Type | |
| :--- | :--- | :--- |
| `element` | `Element` | the value |
| `side` | `Side` | the operand |

### Same

```mach
pub tag Same: u8 {
    unknown;
    operand;
    zero;
    settled;
}
```

what an operation of two operands gives on two equal operands

| Case | Payload | |
| :--- | :--- | :--- |
| `unknown` |  | nothing is stated |
| `operand` |  | the value itself |
| `zero` |  | zero |
| `settled` |  | one constant for every value, that the operation gives on any pair of equal operands, found by the folder |

### Twice

```mach
pub tag Twice: u8 {
    unknown;
    undo;
    same;
}
```

what an operation of one operand gives itself applied twice

| Case | Payload | |
| :--- | :--- | :--- |
| `unknown` |  | nothing is stated |
| `undo` |  | the original operand |
| `same` |  | what one application gives |

### Facts

```mach
pub rec Facts {
    neutral:   Fact;
    absorbing: Fact;
    vanishing: Fact;
    same:      Same;
    twice:     Twice;
}
```

the identities of an operation, each exact for every value of every width
and, for the float operations that state any, for every bit pattern: a sign
flip and a magnitude taken twice, and the ordered less-than of a value with
itself, false whether or not it is a not-a-number. the ordered equality and
ordering of a value with itself state nothing, since a not-a-number is not
equal to itself, so no constant settles them

| Field | Type | |
| :--- | :--- | :--- |
| `neutral` | `Fact` | the element e where the operation with e as the operand its side names gives the other operand |
| `absorbing` | `Fact` | the element e where the operation with e as the operand its side names gives e, at every value of the other operand, a shift past the width included |
| `vanishing` | `Fact` | the element e where the operation with e as the operand its side names gives zero |
| `same` | `Same` | the operation of x and x, for an operation of two operands |
| `twice` | `Twice` | the operation of the operation of x, for an operation of one |

### Algebra

```mach
pub rec Algebra {
    op:          Op;
    associative: bool;
    commutative: bool;
    facts:       Facts;
}
```

an operation and how its operands combine

| Field | Type | |
| :--- | :--- | :--- |
| `op` | `Op` | what it is |
| `associative` | `bool` | grouping its operands differently gives the same result, which no float operation does |
| `commutative` | `bool` | swapping its first two operands gives the same result |
| `facts` | `Facts` | its identities |

