[mirl](../README.md) / [ir](README.md) / **point**

# mirl.ir.point

value bindings at program points: records that give a source variable a
value from a point of a block on

a record is not an instruction, and no instruction walk sees it. the records
standing at one point are a run: a list, in order, linked through the
records of the function's body. each instruction holds the run standing just
before it and each block the run at its end, so an edit that moves or erases
an instruction moves its run whole, touching only the records of the points
it changes. reading a value is never a use of it, so a
record holds nothing alive. when what it reads dies and cannot be salvaged it
becomes unavailable at its point, and is never dropped, since dropping it
would leave the variable's earlier value standing.

a salvage expression is a list of steps over what the record reads, each a
row of the step table below, so a producer encodes each kind once, as a
column of its row.

Source: [`src/ir/point.mach`](../../../src/ir/point.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Expression`](#expression) | `def` | a salvage expression, as an id into its module's expression lists |
| [`Takes`](#takes) | `tag` | what a step's argument is |
| [`Width`](#width) | `tag` | how a step's result type follows from what it reads |
| [`Row`](#row) | `rec` | one kind of step |
| [`Kind`](#kind) | `def` | a kind of step, as an id into the step table |
| [`Argument`](#argument) | `tag` | the argument a step is given, of the kind its row takes |
| [`Step`](#step) | `rec` | one step of a salvage expression |
| [`Operand`](#operand) | `rec` | what a record reads: a value of its function and an expression over it |
| [`Reads`](#reads) | `tag` | what a record gives its variable from its point on |
| [`Bits`](#bits) | `rec` | the bits of a variable a record gives, counted from the variable's lowest bit |
| [`Point`](#point) | `rec` | one record of a function's body |
| [`Part`](#part) | `rec` | one part of a composite binding a record is split into |
| [`Run`](#run) | `rec` | the records standing at one point, in order |

| Functions | |
| :--- | :--- |
| [`read`](#read) | the value a record reads, none when unavailable |
| [`whole`](#whole) | whether a part is the whole variable |
| [`end`](#end) | the bit after a part's last one, 0 for the whole variable |
| [`overlap`](#overlap) | whether two parts of one variable share a bit, the whole sharing every bit |
| [`rows`](#rows) | the number of kinds of step |
| [`row`](#row-1) | the row of a kind, none for an id past the last |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `PLAIN` | `Expression` | `0` | the empty expression: the variable is what the record reads, as it is |
| `WHOLE` | `Bits` | `Bits{...}` | the whole variable |
| `ADD` | `Kind` | `0` | a wrapping add of the constant |
| `SUB` | `Kind` | `1` | a wrapping subtract of the constant |
| `EXT_U` | `Kind` | `2` | a zero extension to the type |
| `EXT_S` | `Kind` | `3` | a sign extension to the type |
| `TRUNC` | `Kind` | `4` | a truncation to the type, keeping the low bits |
| `AT` | `Kind` | `5` | what the memory at the address holds, whenever it is asked |

## Types

### Expression

```mach
pub def Expression: u32
```

a salvage expression, as an id into its module's expression lists

a list never changes once made, so records that share an id share its steps.

### Takes

```mach
pub tag Takes: u8 {
    constant;
    to;
}
```

what a step's argument is

| Case | Payload | |
| :--- | :--- | :--- |
| `constant` |  | an integer constant of the type the step reads |
| `to` |  | the integer type the step gives |

### Width

```mach
pub tag Width: u8 {
    same;
    wider;
    narrower;
    held;
}
```

how a step's result type follows from what it reads

| Case | Payload | |
| :--- | :--- | :--- |
| `same` |  | the type it reads |
| `wider` |  | its argument, an integer type wider than the one it reads |
| `narrower` |  | its argument, an integer type narrower than the one it reads |
| `held` |  | its argument, the type of what the memory at the pointer it reads holds |

### Row

```mach
pub rec Row {
    name:   str;
    takes:  Takes;
    width:  Width;
    opcode: opt[Opcode];
    swaps:  bool;
}
```

one kind of step

a step undoes nothing: it states the value a variable had in terms of a value
that outlives it. its opcode is the operation whose result it recovers from
that operation's value operand, so a pass that removes such a result
rewrites the records reading it as a step over the operand.

| Field | Type | |
| :--- | :--- | :--- |
| `name` | `str` | its name in the text form |
| `takes` | `Takes` | what its argument is |
| `width` | `Width` | how its result type follows from what it reads |
| `opcode` | `opt[Opcode]` | the operation whose result it gives from that operation's first operand: a constant step's argument is the operation's second operand, and a type step's argument its result type. none for a step no removed result is recovered by |
| `swaps` | `bool` | the operation's constant may stand first as well |

### Kind

```mach
pub def Kind: u32
```

a kind of step, as an id into the step table

### Argument

```mach
pub tag Argument: u8 {
    constant: Constant;
    to:       Type;
}
```

the argument a step is given, of the kind its row takes

### Step

```mach
pub rec Step {
    kind:     Kind;
    argument: Argument;
}
```

one step of a salvage expression

| Field | Type | |
| :--- | :--- | :--- |
| `kind` | `Kind` | its row |
| `argument` | `Argument` | what it is applied with |

### Operand

```mach
pub rec Operand {
    value:      Value;
    expression: Expression;
}
```

what a record reads: a value of its function and an expression over it

| Field | Type | |
| :--- | :--- | :--- |
| `value` | `Value` | an instruction result, a block parameter or a constant's value |
| `expression` | `Expression` | the steps that give the variable from the value, in order |

### Reads

```mach
pub tag Reads: u8 {
    unavailable;
    operand: Operand;
}
```

what a record gives its variable from its point on

| Case | Payload | |
| :--- | :--- | :--- |
| `unavailable` |  | nothing, since what it read is gone |
| `operand` | `Operand` | the value an operand and its expression give |

### Bits

```mach
pub rec Bits {
    offset: u32;
    size:   u32;
}
```

the bits of a variable a record gives, counted from the variable's lowest bit

a record of a part gives that part alone and leaves the variable's other
bits as the records before it gave them, so the records of one variable
at one point, each of a part, are its composite binding: the pieces of a
value the compiler split, each read from its own value, or unavailable for
its bits alone. a zeroed part is the whole variable.

| Field | Type | |
| :--- | :--- | :--- |
| `offset` | `u32` | the first bit it gives |
| `size` | `u32` | how many bits it gives, 0 for the whole variable |

### Point

```mach
pub rec Point {
    binding:  Binding;
    piece:    Bits;
    reads:    Reads;
    next:     u32;
    previous: u32;
    above:    u32;
    low:      u32;
    high:     u32;
}
```

one record of a function's body

| Field | Type | |
| :--- | :--- | :--- |
| `binding` | `Binding` | the variable it binds |
| `piece` | `Bits` | the bits of the variable it gives, WHOLE for all of them |
| `reads` | `Reads` | what it gives them |
| `next` | `u32` | the position plus one of the record after it in its run, 0 for the last |
| `previous` | `u32` | the position plus one of the record before it in its run, 0 for the first |
| `above` | `u32` | the position plus one of the record it hangs from in its run's tree (`mirl.ir.run`), 0 for the top |
| `low` | `u32` | the position plus one of the record under it whose tree stands before it, 0 for none |
| `high` | `u32` | the position plus one of the record under it whose tree stands after it, 0 for none |

### Part

```mach
pub rec Part {
    piece: Bits;
    reads: Reads;
}
```

one part of a composite binding a record is split into

| Field | Type | |
| :--- | :--- | :--- |
| `piece` | `Bits` | its bits |
| `reads` | `Reads` | what gives them |

### Run

```mach
pub rec Run {
    first: u32;
    last:  u32;
}
```

the records standing at one point, in order

a zeroed run is empty.

| Field | Type | |
| :--- | :--- | :--- |
| `first` | `u32` | the position plus one of its first record in the body, 0 when empty |
| `last` | `u32` | the position plus one of its last record, 0 when empty |

## Functions

### read

```mach
pub fun read(r: Reads) opt[Value]
```

the value a record reads, none when unavailable

### whole

```mach
pub fun whole(b: Bits) bool
```

whether a part is the whole variable

### end

```mach
pub fun end(b: Bits) u32
```

the bit after a part's last one, 0 for the whole variable

### overlap

```mach
pub fun overlap(x: Bits, y: Bits) bool
```

whether two parts of one variable share a bit, the whole sharing every bit

### rows

```mach
pub fun rows() usize
```

the number of kinds of step

### row

```mach
pub fun row(k: Kind) opt[Row]
```

the row of a kind, none for an id past the last

