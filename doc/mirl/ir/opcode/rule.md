[mirl](../../README.md) / [ir](../README.md) / [opcode](README.md) / **rule**

# mirl.ir.opcode.rule

the typing rule vocabulary: what a row states and the one checker reads

a row's rules are constraints over its subjects, and its results are each
derived from a subject. a new kind of rule is a new case here and in the
checker, never a branch on an opcode.

Source: [`src/ir/opcode/rule.mach`](../../../../src/ir/opcode/rule.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Subject`](#subject) | `tag` | what a rule speaks of |
| [`Class`](#class) | `tag` | a set of types |
| [`Sort`](#sort) | `tag` | what a class reads of a type |
| [`Bound`](#bound) | `rec` | a subject and the class it must be in |
| [`Pair`](#pair) | `rec` | two subjects |
| [`Ordering`](#ordering) | `tag` | the memory orderings an atomic access or fence can state |
| [`Orderings`](#orderings) | `rec` | which orderings an immediate may state, each true when allowed |
| [`Allowed`](#allowed) | `rec` | the orderings the immediate at a position may hold |
| [`Lane`](#lane) | `rec` | a lane index immediate and the vectors it indexes |
| [`Member`](#member) | `rec` | a member index immediate and the aggregate it indexes |
| [`Fit`](#fit) | `rec` | a subject and the member whose type it must be |
| [`Cases`](#cases) | `rec` | a case list immediate and the selector its values are of |
| [`Count`](#count) | `rec` | a lane list immediate and the vector whose lane count it must match |
| [`Listed`](#listed) | `rec` | an immediate stating something of each piece or argument of a call, and the function type it speaks of |
| [`Rule`](#rule) | `tag` | one constraint a row places on an instance |
| [`Result`](#result) | `tag` | how a row derives its results |
| [`Division`](#division) | `rec` | a division's operand positions |
| [`Trap`](#trap) | `tag` | when an instance traps, a defined trap on every target |
| [`Overshift`](#overshift) | `tag` | what a shift by its operand's width or more gives |
| [`Secrecy`](#secrecy) | `tag` | how the secrecy of the results follows from the instance |

| Functions | |
| :--- | :--- |
| [`admits`](#admits) | whether a class admits a type, tested whole |
| [`holds`](#holds) | whether an ordering is one of a set |
| [`index`](#index) | the position of an ordering in its tag, a number unique to each ordering for hashing and comparing, never an order of strength, which joined and holds state |
| [`joined`](#joined) | the weakest ordering at least as strong as both, an acquire and a release joining as acq_rel, as one access that keeps both orderings must |

---

## Types

### Subject

```mach
pub tag Subject: u8 {
    unstated;
    operand:   u32;
    immediate: u32;
}
```

what a rule speaks of

operand and immediate positions count from zero over the row's fixed
operands and its immediates.

| Case | Payload | |
| :--- | :--- | :--- |
| `operand` | `u32` | the type of the fixed operand at this position |
| `immediate` | `u32` | the type the immediate at this position holds |

### Class

```mach
pub tag Class: u8 {
    unstated;
    any;
    integer;
    width: u32;
    float;
    format: Format;
    pointer;
    function;
    bytes;
    vector;
    mask;
    data;
    scalar;
    membered;
    array;
    aggregate;
}
```

a set of types

in a lanewise row a vector subject is tested lane by lane, so `integer`
there admits a vector of integers. in an across row the subject must be a
vector and its lanes are tested. in any other row the subject is tested
whole, and `vector` is the class that admits a vector.

| Case | Payload | |
| :--- | :--- | :--- |
| `any` |  | every type |
| `integer` |  | an integer of any width |
| `width` | `u32` | an integer of exactly this width, such as 1 for a condition |
| `float` |  | a float in any number format |
| `format` | `Format` | a float in exactly this number format |
| `pointer` |  | a pointer in any address space |
| `function` |  | a function type |
| `bytes` |  | an integer whose width is a whole number of bytes |
| `vector` |  | a vector of any lane type |
| `mask` |  | a vector of conditions, a comparison's mask |
| `data` |  | a vector of any lane type but a condition |
| `scalar` |  | an integer, a float or a pointer, which has no lanes |
| `membered` |  | a structure or a union, whose members a member immediate names |
| `array` |  | an array, sized or run-time, whose elements an index reaches |
| `aggregate` |  | a structure, an array or a union, whose members an index names |

### Sort

```mach
pub tag Sort: u8 {
    other;
    integer: u32;
    float:   Format;
    pointer;
    function;
    mask;
    data;
    structure;
    array;
    union;
}
```

what a class reads of a type

| Case | Payload | |
| :--- | :--- | :--- |
| `other` |  | a type only `any` admits |
| `integer` | `u32` | an integer, of this width |
| `float` | `Format` | a float, in this number format |
| `pointer` |  | a pointer |
| `function` |  | a function type |
| `mask` |  | a vector of conditions |
| `data` |  | a vector of any other lane type |
| `structure` |  | a structure |
| `array` |  | an array, sized or run-time |
| `union` |  | a union |

### Bound

```mach
pub rec Bound {
    subject: Subject;
    class:   Class;
}
```

a subject and the class it must be in

### Pair

```mach
pub rec Pair {
    left:  Subject;
    right: Subject;
}
```

two subjects

### Ordering

```mach
pub tag Ordering: u8 {
    relaxed;
    acquire;
    release;
    acq_rel;
    seq_cst;
}
```

the memory orderings an atomic access or fence can state

### Orderings

```mach
pub rec Orderings {
    relaxed: bool;
    acquire: bool;
    release: bool;
    acq_rel: bool;
    seq_cst: bool;
}
```

which orderings an immediate may state, each true when allowed

### Allowed

```mach
pub rec Allowed {
    slot:      u32;
    orderings: Orderings;
}
```

the orderings the immediate at a position may hold

| Field | Type | |
| :--- | :--- | :--- |
| `slot` | `u32` | the position of the immediate |
| `orderings` | `Orderings` | the orderings it may hold |

### Lane

```mach
pub rec Lane {
    slot: u32;
    over: Pair;
}
```

a lane index immediate and the vectors it indexes

a single lane or each lane of a list must be below the lane count of the
left subject plus that of the right when it is stated.

| Field | Type | |
| :--- | :--- | :--- |
| `slot` | `u32` | the position of the immediate, which holds a lane or a lane list |
| `over` | `Pair` | the vectors the lanes index |

### Member

```mach
pub rec Member {
    slot: u32;
    of:   Subject;
}
```

a member index immediate and the aggregate it indexes

the index names a member of a structure or a union, or an element of an
array, so it is below the member count or the array's element count.

| Field | Type | |
| :--- | :--- | :--- |
| `slot` | `u32` | the position of the immediate, which holds a member index |
| `of` | `Subject` | the aggregate subject |

### Fit

```mach
pub rec Fit {
    subject: Subject;
    member:  Member;
}
```

a subject and the member whose type it must be

| Field | Type | |
| :--- | :--- | :--- |
| `subject` | `Subject` | the subject |
| `member` | `Member` | the member of an aggregate it is the type of |

### Cases

```mach
pub rec Cases {
    slot: u32;
    of:   Subject;
}
```

a case list immediate and the selector its values are of

| Field | Type | |
| :--- | :--- | :--- |
| `slot` | `u32` | the position of the immediate, which holds a case list |
| `of` | `Subject` | the selector subject |

### Count

```mach
pub rec Count {
    slot: u32;
    of:   Subject;
}
```

a lane list immediate and the vector whose lane count it must match

| Field | Type | |
| :--- | :--- | :--- |
| `slot` | `u32` | the position of the immediate, which holds a lane list |
| `of` | `Subject` | the vector subject |

### Listed

```mach
pub rec Listed {
    slot: u32;
    of:   Subject;
}
```

an immediate stating something of each piece or argument of a call, and the
function type it speaks of

| Field | Type | |
| :--- | :--- | :--- |
| `slot` | `u32` | the position of the immediate |
| `of` | `Subject` | the function type subject, or unstated for the tail operands alone |

### Rule

```mach
pub tag Rule: u8 {
    unstated;
    is:         Bound;
    agree:      Pair;
    parameters: Subject;
    returns;
    conform:  Pair;
    element:  Pair;
    wider:    Pair;
    bits:     Pair;
    halved:   Pair;
    summed:   Pair;
    widened:  Pair;
    lane:     Lane;
    count:    Count;
    lanes_of: Subject;
    ordering: Allowed;
    named:    Listed;
    places:   Listed;
    member:   Member;
    fits:     Fit;
    cases:    Cases;
    assembly: u32;
    op:       u32;
    words;
    split:      Pair;
    lane_words: Subject;
}
```

one constraint a row places on an instance

bits are counted over a whole subject from the type table and the number
format table alone, never a data layout, so a subject with no stated bit
width (a pointer or an aggregate) cannot be compared by `wider` or `bits`.

| Case | Payload | |
| :--- | :--- | :--- |
| `is` | `Bound` | the subject is in the class |
| `agree` | `Pair` | the two subjects are the same type |
| `parameters` | `Subject` | the tail operands are the parameters of the function type the subject is, in number and type |
| `returns` |  | the tail operands are the results of the function the instruction is in, in number and type |
| `conform` | `Pair` | both subjects are scalars, or both are vectors of the same lane count |
| `element` | `Pair` | the lane types of the two subjects are the same, a scalar being its own lane |
| `wider` | `Pair` | the left subject has more bits than the right |
| `bits` | `Pair` | the two subjects have the same number of bits |
| `halved` | `Pair` | both subjects are vectors of integer lanes, the left holding half the lanes of the right, each twice as wide |
| `summed` | `Pair` | both subjects are vectors of integer lanes of the same bits in all, the left holding fewer lanes, each wider, and the right's lane count a multiple of the left's |
| `widened` | `Pair` | both subjects are vectors of integer lanes of the same lane count, the left's lanes wider |
| `lane` | `Lane` | the lane immediate indexes within the vectors |
| `count` | `Count` | the lane list holds one index per lane of the vector |
| `lanes_of` | `Subject` | the tail operands are the lanes of the vector type the subject is, in number and type |
| `ordering` | `Allowed` | the ordering immediate is one of those allowed |
| `named` | `Listed` | the named count is stated and no more than the parameters of the function type |
| `places` | `Listed` | the place list holds one place per parameter and result of the function type, or per tail operand when it names none |
| `member` | `Member` | the member immediate names a member of the aggregate |
| `fits` | `Fit` | the subject is the type of the member |
| `cases` | `Cases` | the case list holds one value per target after the first, in strictly increasing order, each below two to the width of the selector, an integer of at most 64 bits |
| `assembly` | `u32` | the block at this slot is well formed and the tail operands are the values it binds, in number and type |
| `op` | `u32` | the target op at this slot names a set and an op, its results are values, and it touches memory exactly when the row may. the operands it binds are its target's catalog's to check |
| `words` |  | the tail operands are an even count of at least two, every one an integer of one width: the expected words, then as many desired words, each low word first |
| `split` | `Pair` | the left subject is a vector of integer lanes and the right an integer type, each lane as wide as two or more of it |
| `lane_words` | `Subject` | the tail operands are the words of one lane of the vector the subject is, low word first: two or more integers of one width that together are as wide as the lane |

### Result

```mach
pub tag Result: u8 {
    unstated;
    same:     Subject;
    mask:     Subject;
    results:  Subject;
    element:  Subject;
    member:   Member;
    assembly: u32;
    op:       u32;
    words;
    split: Pair;
}
```

how a row derives its results

| Case | Payload | |
| :--- | :--- | :--- |
| `same` | `Subject` | one result of the subject's type |
| `mask` | `Subject` | one result of i1, or of a vector of i1 with the subject's lanes when the subject is a vector |
| `results` | `Subject` | the results of the function type the subject is, in order |
| `element` | `Subject` | one result of the lane type of the vector the subject is |
| `member` | `Member` | one result of the type of the member |
| `assembly` | `u32` | one result per register the block at this slot writes, of the type its operand states, in order |
| `op` | `u32` | the results the target op at this slot states, in order |
| `words` |  | one result of the tail's word type per word of its first half, in order |
| `split` | `Pair` | one result of the right subject's type per word of a lane of the vector the left is, low word first |

### Division

```mach
pub rec Division {
    dividend: u32;
    divisor:  u32;
}
```

a division's operand positions

| Field | Type | |
| :--- | :--- | :--- |
| `dividend` | `u32` | the position of the dividend, or of its high word where the dividend is two words |
| `divisor` | `u32` | the position of the divisor |

### Trap

```mach
pub tag Trap: u8 {
    unstated;
    zero:     u32;
    overflow: Division;
    exceeds:  Division;
    fault:    u32;
    callee;
    always;
}
```

when an instance traps, a defined trap on every target

| Case | Payload | |
| :--- | :--- | :--- |
| `zero` | `u32` | the fixed operand at this position is zero, in any lane |
| `overflow` | `Division` | the dividend is the least signed value and the divisor is all ones, in any lane |
| `exceeds` | `Division` | the quotient of a two-word dividend by the divisor does not fit a word: the high word is no less than the divisor, both read as unsigned, in any lane |
| `fault` | `u32` | the address the fixed operand at this position holds cannot be accessed |
| `callee` |  | the function called traps |
| `always` |  | every execution traps, so the row is a terminator that is a defined trap and never an undefined path |

### Overshift

```mach
pub tag Overshift: u8 {
    none;
    zero;
    sign;
}
```

what a shift by its operand's width or more gives

| Case | Payload | |
| :--- | :--- | :--- |
| `none` |  | the row is not a shift |
| `zero` |  | every bit is zero |
| `sign` |  | every bit is the shifted operand's sign bit |

### Secrecy

```mach
pub tag Secrecy: u8 {
    unstated;
    none;
    propagates;
    declassifies;
    declared;
}
```

how the secrecy of the results follows from the instance

| Case | Payload | |
| :--- | :--- | :--- |
| `none` |  | the row has no results |
| `propagates` |  | a result is secret when any operand is |
| `declassifies` |  | every result is public |
| `declared` |  | a result is secret when the instruction's metadata says so |

## Functions

### admits

```mach
pub fun admits(c: Class, s: Sort) bool
```

whether a class admits a type, tested whole

| Parameter | |
| :--- | :--- |
| `c` | the class |
| `s` | what the class reads of the type |
| **returns** | whether the type is in the class |

### holds

```mach
pub fun holds(set: Orderings, o: Ordering) bool
```

whether an ordering is one of a set

### index

```mach
pub fun index(o: Ordering) u8
```

the position of an ordering in its tag, a number unique to each ordering for
hashing and comparing, never an order of strength, which joined and holds state

### joined

```mach
pub fun joined(a: Ordering, b: Ordering) Ordering
```

the weakest ordering at least as strong as both, an acquire and a release
joining as acq_rel, as one access that keeps both orderings must

