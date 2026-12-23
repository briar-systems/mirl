[mirl](../../README.md) / [ir](../README.md) / [opcode](README.md) / **check**

# mirl.ir.opcode.check

the one checker: types an instance of a row by interpreting the row's rules

no opcode is named here. a row states its typing and this reads it, so the
verifier, the parser and every pass that builds an instruction type it the
same way.

Source: [`src/ir/opcode/check.mach`](../../../../src/ir/opcode/check.mach)

Uses types from [`mirl.ir.type.table`](../type/table.md).

| Type | | |
| :--- | :--- | :--- |
| [`Edge`](#edge) | `rec` | one edge of an instance: the arguments it passes and the parameters of its target |
| [`Instance`](#instance) | `rec` | what the checker reads of one instruction |
| [`Error`](#error) | `tag` | why the checker refused an instance |

| Functions | |
| :--- | :--- |
| [`sort`](#sort) | what a class reads of a type |
| [`within`](#within) | whether a type, tested whole, is in a class |
| [`check`](#check) | type an instance of an opcode |
| [`takes_returns`](#takes_returns) | whether a row reads the result types of the function its instance is in, which an instance of any other row may leave empty |
| [`check_row`](#check_row) | type an instance of a row already looked up, as `check` |

---

## Types

### Edge

```mach
pub rec Edge {
    arguments:  Slice[Type];
    parameters: Slice[Type];
}
```

one edge of an instance: the arguments it passes and the parameters of its target

### Instance

```mach
pub rec Instance {
    operands:   Slice[Type];
    secret:     Slice[bool];
    declared:   bool;
    kept:       bool;
    bounded:    bool;
    checked:    bool;
    oriented:   bool;
    tail:       bool;
    immediates: Slice[Immediate];
    edges:      Slice[Edge];
    returns:    Slice[Type];
}
```

what the checker reads of one instruction

| Field | Type | |
| :--- | :--- | :--- |
| `operands` | `Slice[Type]` | the operand types, the fixed operands then the tail |
| `secret` | `Slice[bool]` | whether each operand is secret, one per operand |
| `declared` | `bool` | the instruction's own secrecy mark |
| `kept` | `bool` | the instruction's kept mark |
| `bounded` | `bool` | the instruction's count-bounded mark |
| `checked` | `bool` | the instruction's checked mark |
| `oriented` | `bool` | whether the instruction carries an ascending or descending mark |
| `tail` | `bool` | the instruction's tail mark |
| `immediates` | `Slice[Immediate]` | the immediates, one per slot of the row |
| `edges` | `Slice[Edge]` | the edges to its targets, in order |
| `returns` | `Slice[Type]` | the result types of the function it is in |

### Error

```mach
pub tag Error: u8 {
    alloc:      std.allocator.Error;
    types:      mirl.ir.type.table.Error;
    opcode:     Opcode;
    operands:   u32;
    secrecy:    u32;
    immediates: u32;
    immediate:  u32;
    alignment:  u64;
    targets:    u32;
    arguments:  u32;
    subject:    Subject;
    class:      Bound;
    agree:      Pair;
    parameters;
    returns;
    unsized: Subject;
    conform: Pair;
    element: Pair;
    wider:   Pair;
    bits:    Pair;
    halved:  Pair;
    summed:  Pair;
    widened: Pair;
    lane:    u32;
    count:   u32;
    lanes_of;
    ordering: u32;
    named:    u32;
    places:   u32;
    member:   u32;
    fits:     Subject;
    cases:    u32;
    kept;
    bounded;
    checked;
    oriented;
    tail;
    assembly: u32;
    op:       u32;
    words;
    split:      Pair;
    lane_words: Subject;
}
```

why the checker refused an instance

| Case | Payload | |
| :--- | :--- | :--- |
| `alloc` | `std.allocator.Error` | the allocator refused storage for a result |
| `types` | `mirl.ir.type.table.Error` | the type table refused a read or an intern |
| `opcode` | `Opcode` | an opcode that names no row |
| `operands` | `u32` | this many operands, not what the row takes |
| `secrecy` | `u32` | this many secrecy marks, not one per operand |
| `immediates` | `u32` | this many immediates, not what the row takes |
| `immediate` | `u32` | the immediate at this position holds the wrong kind |
| `alignment` | `u64` | an alignment that is not a power of two |
| `targets` | `u32` | this many targets, not what the row takes |
| `arguments` | `u32` | the edge at this position passes arguments that are not its target's parameters |
| `subject` | `Subject` | a rule names a subject that is not a type of the instance |
| `class` | `Bound` | the subject is not in the class |
| `agree` | `Pair` | the two subjects are different types |
| `parameters` |  | the tail operands are not the parameters of the signature |
| `returns` |  | the tail operands are not the function's results |
| `unsized` | `Subject` | a subject compared by bits has no stated bit width |
| `conform` | `Pair` | one subject is a vector and the other is not, or their lane counts differ |
| `element` | `Pair` | the lane types of the two subjects differ |
| `wider` | `Pair` | the left subject does not have more bits than the right |
| `bits` | `Pair` | the two subjects have different numbers of bits |
| `halved` | `Pair` | a subject is no vector of integer lanes, or the left does not hold half the lanes of the right each twice as wide |
| `summed` | `Pair` | a subject is no vector of integer lanes, or the left does not hold fewer, wider lanes of the right's bits in all, a whole number of the right's lanes to each |
| `widened` | `Pair` | a subject is no vector of integer lanes, or the left does not hold as many lanes as the right, each wider |
| `lane` | `u32` | the lane immediate at this position indexes past the vectors |
| `count` | `u32` | the lane list at this position is not one index per lane |
| `lanes_of` |  | the tail operands are not the lanes of the vector |
| `ordering` | `u32` | the ordering immediate at this position is not one allowed |
| `named` | `u32` | the named count at this position is unstated or names more arguments than the signature has |
| `places` | `u32` | the place list at this position is not one place per piece |
| `member` | `u32` | the member index at this position names no member of the aggregate |
| `fits` | `Subject` | the subject is not the type of the member |
| `cases` | `u32` | the case list at this position is not one value per target after the first, in strictly increasing order and each within the selector's width, or the selector is wider than 64 bits |
| `kept` |  | a kept mark on a row whose effects are not keepable |
| `bounded` |  | a count-bounded mark on a row with no shift count |
| `checked` |  | a checked mark on a row with no zero, overflow or exceeds trap |
| `oriented` |  | an ascending or descending mark on a row whose effects are not orientable |
| `tail` |  | a tail mark on a row other than the placed call's |
| `assembly` | `u32` | the block at this position is malformed, an operand of no name or of a name another has, a role its constraint takes no part in, a type its constraint holds no value of, or more operands than one block binds, or the tail operands are not the values it binds |
| `op` | `u32` | the target op at this position names no set or no op, states a result of a type no value holds, or touches memory where its row does not, or none where its row does |
| `words` |  | the tail operands are not an even count of at least two integers of one width |
| `split` | `Pair` | the left subject is no vector of integer lanes, or the right no integer type of which a lane is two or more whole words |
| `lane_words` | `Subject` | the tail operands are not two or more integers of one width that together are as wide as a lane of the vector |

## Functions

### sort

```mach
pub fun sort(t: *mirl.ir.type.table.Table, ty: Type) res[Sort, mirl.ir.type.table.Error]
```

what a class reads of a type

| Parameter | |
| :--- | :--- |
| `t` | the type table |
| `ty` | the type |
| **returns** | its sort, or the type table's refusal |

### within

```mach
pub fun within(t: *mirl.ir.type.table.Table, class: Class, ty: Type) res[bool, mirl.ir.type.table.Error]
```

whether a type, tested whole, is in a class

| Parameter | |
| :--- | :--- |
| `t` | the type table |
| `class` | the class |
| `ty` | the type |
| **returns** | whether it is, or the type table's refusal |

### check

```mach
pub fun check(t: *mirl.ir.type.table.Table, op: Opcode, inst: Instance, out: *std.collections.vector.Vector[Type]) res[bool, Error]
```

type an instance of an opcode

| Parameter | |
| :--- | :--- |
| `t` | the type table the instance's types are in |
| `op` | the opcode |
| `inst` | the instance |
| `out` | where the result types are pushed, in order |
| **returns** | whether its results are secret, by the row's secrecy rule, or the first rule the instance breaks |

### takes_returns

```mach
pub fun takes_returns(r: *Row) bool
```

whether a row reads the result types of the function its instance is in,
which an instance of any other row may leave empty

### check_row

```mach
pub fun check_row(t: *mirl.ir.type.table.Table, r: *Row, inst: *Instance, out: *std.collections.vector.Vector[Type]) res[bool, Error]
```

type an instance of a row already looked up, as `check`

