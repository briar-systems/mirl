[mirl](../../README.md) / [ir](../README.md) / [opcode](README.md) / **row**

# mirl.ir.opcode.row

the opcode row schema: everything an opcode is, stated once as data

the verifier, the printer, the parser and every pass read the same row. a
fixed list holds its stated entries first, and an unstated entry ends it.

Source: [`src/ir/opcode/row.mach`](../../../../src/ir/opcode/row.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Opcode`](#opcode) | `def` | an opcode, as an id into the opcode table |
| [`Role`](#role) | `tag` | what an operand is to its operation |
| [`Operand`](#operand) | `rec` | a fixed operand of a row |
| [`Holds`](#holds) | `tag` | what an immediate holds |
| [`Slot`](#slot) | `rec` | an immediate of a row: a fact of the instance that is not a value |
| [`Immediate`](#immediate) | `tag` | the immediate an instance gives for a slot |
| [`Operands`](#operands) | `def` | the fixed lists of a row, each its stated entries then unstated ones |
| [`Slots`](#slots) | `def` |  |
| [`Rules`](#rules) | `def` |  |
| [`Results`](#results) | `def` |  |
| [`Traps`](#traps) | `def` |  |
| [`Arity`](#arity) | `tag` | how many of something an instance has |
| [`Effects`](#effects) | `rec` | what executing an instance may do beyond giving its results |
| [`VectorClass`](#vectorclass) | `tag` | how an operation applies to vectors |
| [`Order`](#order) | `tag` | how an operation orders what it combines or compares |
| [`Indexed`](#indexed) | `rec` | an element index operand and the array it steps through |
| [`Forms`](#forms) | `tag` | how an operation forms an address |
| [`Row`](#row) | `rec` | one opcode |
| [`Through`](#through) | `rec` | what an operation does to memory through one of its operands |

| Functions | |
| :--- | :--- |
| [`fixed`](#fixed) | the number of fixed operands a row states |
| [`slots`](#slots-1) | the number of immediates a row states |
| [`base`](#base) | the position of the first fixed operand that is an address, the one a typed address form starts at, none when the row takes no address |
| [`through`](#through-1) | what an operation does to memory through an operand: what its effects state through the one address it takes, and of a copy's two, the write through the first and the read through the second |
| [`callee`](#callee) | the position of the fixed operand that is a callee, none for a row with none |
| [`states_access`](#states_access) | whether a row states the secrecy of the one memory access it makes: it reads through an address operand and its results' secrecy is declared, as a load, an atomic read, read-modify-write or compare-exchange |
| [`states_write`](#states_write) | whether a row states the secrecy of the memory it writes: it writes a value it is given (`stored`) through an address operand and reads no memory, as a store |
| [`states_copy`](#states_copy) | whether a row states the secrecy of the bytes it copies: it reads memory through one address operand and writes what it read through another, and gives no result, as a copy |
| [`states_memory`](#states_memory) | whether a row states the secrecy of the memory it reaches, as an access, a store or a copy does |
| [`divides`](#divides) | whether a row traps on a zero operand, a signed overflow or a quotient that does not fit, as a division does |
| [`divides_long`](#divides_long) | whether a row divides a two-word dividend by a word divisor, as its trap on a quotient that does not fit the word states |
| [`lanewise`](#lanewise) | whether a row computes each lane of its one result from the same lane of its operands alone, giving a value of their type: a lanewise operation of ordinary values with no immediate, which never traps and touches no memory |

---

## Types

### Opcode

```mach
pub def Opcode: u32
```

an opcode, as an id into the opcode table

### Role

```mach
pub tag Role: u8 {
    unstated;
    value;
    address;
    stored;
    offset;
    index;
    length;
    condition;
    callee;
    argument;
    returned;
}
```

what an operand is to its operation

| Case | Payload | |
| :--- | :--- | :--- |
| `value` |  | an ordinary input |
| `address` |  | a pointer the operation reads or writes through |
| `stored` |  | the value a store writes |
| `offset` |  | a byte count added to an address |
| `index` |  | an element count an address steps by |
| `length` |  | a byte count a memory operation covers |
| `condition` |  | what a branch decides on |
| `callee` |  | the address of the function called |
| `argument` |  | a value passed to the function called |
| `returned` |  | a value the function returns |

### Operand

```mach
pub rec Operand {
    name: str;
    role: Role;
}
```

a fixed operand of a row

| Field | Type | |
| :--- | :--- | :--- |
| `name` | `str` | its name in the text form |
| `role` | `Role` | what it is to the operation |

### Holds

```mach
pub tag Holds: u8 {
    unstated;
    ty;
    alignment;
    ordering;
    lane;
    lanes;
    named;
    places;
    member;
    cases;
    function;
    assembly;
    op;
    state;
    truth;
}
```

what an immediate holds

| Case | Payload | |
| :--- | :--- | :--- |
| `ty` |  | a type |
| `alignment` |  | a byte alignment, a power of two |
| `ordering` |  | a memory ordering |
| `lane` |  | one lane index |
| `lanes` |  | a list of lane indices |
| `named` |  | how many of a call's arguments are named |
| `places` |  | a list of the places pieces travel at |
| `member` |  | one member index of an aggregate |
| `cases` |  | a list of case values, one per target after the first |
| `function` |  | a function of the module |
| `assembly` |  | an inline assembly block |
| `op` |  | a target op, an instruction set of the target's catalog and an op in it |
| `state` |  | a value of a state axis of the target's instruction set, as `dit=on` |
| `truth` |  | the truth table of a function of three bits |

### Slot

```mach
pub rec Slot {
    name:  str;
    holds: Holds;
}
```

an immediate of a row: a fact of the instance that is not a value

| Field | Type | |
| :--- | :--- | :--- |
| `name` | `str` | its name in the text form |
| `holds` | `Holds` | what it holds |

### Immediate

```mach
pub tag Immediate: u8 {
    ty:        Type;
    alignment: u64;
    ordering:  Ordering;
    lane:      u32;
    lanes:     Slice[u32];
    named:     Named;
    places:    Slice[Placed];
    member:    u32;
    cases:     Slice[u64];
    function:  Function;
    assembly:  *Assembly;
    op:        *Op;
    state:     View;
    truth:     u8;
}
```

the immediate an instance gives for a slot

a lane list, a place list, a case list, a block, a target op or a state value's spelling is borrowed from the caller
wherever an immediate is passed, and an instruction keeps a copy of its own.

| Case | Payload | |
| :--- | :--- | :--- |
| `ty` | `Type` | a type |
| `alignment` | `u64` | a byte alignment |
| `ordering` | `Ordering` | a memory ordering |
| `lane` | `u32` | one lane index |
| `lanes` | `Slice[u32]` | a list of lane indices |
| `named` | `Named` | how many of a call's arguments are named |
| `places` | `Slice[Placed]` | one place for each piece, in order |
| `member` | `u32` | one member index |
| `cases` | `Slice[u64]` | the case values in order, each a selector's bits read unsigned |
| `function` | `Function` | a function of the module |
| `assembly` | `*Assembly` | an inline assembly block, its text and operands |
| `op` | `*Op` | a target op, its set, its name and its results |
| `state` | `View` | a state value, spelled `<axis>=<value>` as the instruction set names its axis and value |
| `truth` | `u8` | a truth table, bit `4a + 2b + c` the function's value at the bits a, b and c |

### Operands

```mach
pub def Operands: [4]Operand
```

the fixed lists of a row, each its stated entries then unstated ones

### Slots

```mach
pub def Slots:    [3]Slot
```

### Rules

```mach
pub def Rules:    [6]Rule
```

### Results

```mach
pub def Results:  [2]Result
```

### Traps

```mach
pub def Traps:    [2]Trap
```

### Arity

```mach
pub tag Arity: u8 {
    exact:    u32;
    at_least: u32;
}
```

how many of something an instance has

| Case | Payload | |
| :--- | :--- | :--- |
| `exact` | `u32` | exactly this many |
| `at_least` | `u32` | this many or more |

### Effects

```mach
pub rec Effects {
    traps:        Traps;
    reads:        bool;
    writes:       bool;
    speculatable: bool;
    mergeable:    bool;
    keepable:     bool;
    orientable:   bool;
}
```

what executing an instance may do beyond giving its results

| Field | Type | |
| :--- | :--- | :--- |
| `traps` | `Traps` | when it traps, none for an operation that never does |
| `reads` | `bool` | it may read memory |
| `writes` | `bool` | it may write memory |
| `speculatable` | `bool` | it may run where its result is not needed |
| `mergeable` | `bool` | two instances with the same operands give the same results and one may stand for both |
| `keepable` | `bool` | an instance may be marked kept, so its write is a fixed fact |
| `orientable` | `bool` | it reads one range and writes another that may overlap it, and an instance may be marked with the orders it may run in |

### VectorClass

```mach
pub tag VectorClass: u8 {
    unstated;
    none;
    lanewise;
    across;
}
```

how an operation applies to vectors

| Case | Payload | |
| :--- | :--- | :--- |
| `none` |  | it takes no vector as a lane operation |
| `lanewise` |  | it applies lane by lane, and its classes speak of the lanes |
| `across` |  | it takes one vector as a whole, and its classes speak of the lanes of that vector |

### Order

```mach
pub tag Order: u8 {
    unstated;
    none;
    ordered;
    unordered;
    sequential;
    reassociable;
}
```

how an operation orders what it combines or compares

the order is stated by the row, never inferred.

| Case | Payload | |
| :--- | :--- | :--- |
| `none` |  | the operation has no order to state |
| `ordered` |  | a compare is false when an operand is not a number, and an ordered test is true only when neither is not a number |
| `unordered` |  | a compare is true when an operand is not a number, and an unordered test is true when either is not a number |
| `sequential` |  | a reduction combines the lanes one after another from the first, so the result is exactly the one that order gives |
| `reassociable` |  | a reduction combines the lanes in any order and grouping, so the result is any one such an order gives |

### Indexed

```mach
pub rec Indexed {
    operand: u32;
    of:      Subject;
}
```

an element index operand and the array it steps through

| Field | Type | |
| :--- | :--- | :--- |
| `operand` | `u32` | the position of the fixed operand that is the index |
| `of` | `Subject` | the array type subject |

### Forms

```mach
pub tag Forms: u8 {
    unstated;
    none;
    arithmetic;
    member:   Member;
    index:    Indexed;
    function: u32;
}
```

how an operation forms an address

a typed form states where its address is from the type it walks, so a
target whose addressing is logical reaches memory through it, and one whose
addressing is physical folds it to a byte offset.

| Case | Payload | |
| :--- | :--- | :--- |
| `none` |  | it forms no address |
| `arithmetic` |  | it forms or reads an address as a number, a byte offset or an integer, which only physical addressing gives meaning |
| `member` | `Member` | the address of the member its member immediate names of the structure it states, at the address it takes |
| `index` | `Indexed` | the address of the element its index operand names of the array it states, at the address it takes, the index read as signed |
| `function` | `u32` | the address of the function the immediate at this slot names, the only way code names a function's address |

### Row

```mach
pub rec Row {
    name:       str;
    operands:   Operands;
    tail:       Role;
    immediates: Slots;
    targets:    Arity;
    terminator: bool;
    rules:      Rules;
    results:    Results;
    effects:    Effects;
    overshift:  Overshift;
    secrecy:    Secrecy;
    order:      Order;
    vector:     VectorClass;
    forms:      Forms;
    algebra:    Algebra;
    folding:    Entry;
    pass_only:  bool;
    switches:   bool;
    tail_call:  bool;
}
```

one opcode

| Field | Type | |
| :--- | :--- | :--- |
| `name` | `str` | its name in the text form |
| `operands` | `Operands` | its fixed operands, in order |
| `tail` | `Role` | the role of the operands after the fixed ones, unstated when there are none |
| `immediates` | `Slots` | its immediates, in order |
| `targets` | `Arity` | how many blocks it branches to |
| `terminator` | `bool` | it ends its block |
| `rules` | `Rules` | the constraints on an instance |
| `results` | `Results` | how each result is derived, in order |
| `effects` | `Effects` | what it may do |
| `overshift` | `Overshift` | what a shift by the width or more gives |
| `secrecy` | `Secrecy` | how its results' secrecy follows |
| `order` | `Order` | how it orders what it combines or compares |
| `vector` | `VectorClass` | its vector class |
| `forms` | `Forms` | how it forms an address |
| `algebra` | `Algebra` | what it is algebraically |
| `folding` | `Entry` | how it evaluates on constants |
| `pass_only` | `bool` | only a pass of mirl makes it, so a module given to a schedule holds none |
| `switches` | `bool` | it is the timing switch's, which reads and writes the state the code's timing runs under and no memory |
| `tail_call` | `bool` | an instance may carry the tail mark |

### Through

```mach
pub rec Through {
    reads:  bool;
    writes: bool;
}
```

what an operation does to memory through one of its operands

| Field | Type | |
| :--- | :--- | :--- |
| `reads` | `bool` | it reads memory through the operand |
| `writes` | `bool` | it writes memory through it |

## Functions

### fixed

```mach
pub fun fixed(r: *Row) u32
```

the number of fixed operands a row states

### slots

```mach
pub fun slots(r: *Row) u32
```

the number of immediates a row states

### base

```mach
pub fun base(r: *Row) opt[u32]
```

the position of the first fixed operand that is an address, the one a typed
address form starts at, none when the row takes no address

### through

```mach
pub fun through(r: *Row, n: u32) Through
```

what an operation does to memory through an operand: what its effects state through the one address it takes, and of
a copy's two, the write through the first and the read through the second. nothing through an operand that is no
address, or through one a row with no effect on memory only steps from

| Parameter | |
| :--- | :--- |
| `r` | the operation's row |
| `n` | the operand's position |
| **returns** | what it does through that operand |

### callee

```mach
pub fun callee(r: *Row) opt[u32]
```

the position of the fixed operand that is a callee, none for a row with none

### states_access

```mach
pub fun states_access(r: *Row) bool
```

whether a row states the secrecy of the one memory access it makes: it
reads through an address operand and its results' secrecy is declared, as a
load, an atomic read, read-modify-write or compare-exchange. a front end
states such an access secret with its secret mark and public with the
public flag, from the type of the pointer it reads through

### states_write

```mach
pub fun states_write(r: *Row) bool
```

whether a row states the secrecy of the memory it writes: it writes a value it is given (`stored`) through an address
operand and reads no memory, as a store. a front end states that memory secret with its secret mark and public with
the public flag, from the type of the place it writes, never from the value's

### states_copy

```mach
pub fun states_copy(r: *Row) bool
```

whether a row states the secrecy of the bytes it copies: it reads memory through one address operand and writes what
it read through another, and gives no result, as a copy. the bytes it moves are what its source and its destination
share, so a front end states both secret with its secret mark, where the destination's type holds a secret, and both
public with the public flag, where neither type does. a copy from secret memory into public memory is a
declassification, which no copy states

### states_memory

```mach
pub fun states_memory(r: *Row) bool
```

whether a row states the secrecy of the memory it reaches, as an access, a store or a copy does

### divides

```mach
pub fun divides(r: *Row) bool
```

whether a row traps on a zero operand, a signed overflow or a quotient that
does not fit, as a division does

### divides_long

```mach
pub fun divides_long(r: *Row) bool
```

whether a row divides a two-word dividend by a word divisor, as its trap on
a quotient that does not fit the word states

### lanewise

```mach
pub fun lanewise(r: *Row) bool
```

whether a row computes each lane of its one result from the same lane of its operands alone, giving a value of their
type: a lanewise operation of ordinary values with no immediate, which never traps and touches no memory. a vector of
such an operation gives in each lane what the scalar gave, so a pass that packs scalars takes any of them the
target computes packed. a comparison, a conversion and a select are none, as a lane of theirs is no value of one type

