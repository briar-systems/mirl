[mirl](../../README.md) / [pass](../README.md) / [analysis](README.md) / **induction**

# mirl.pass.analysis.induction

inductions: the header parameters of each loop that step by a constant on every trip, and the loops a compare of one
against a bound that does not change in the loop counts

a header parameter steps when every edge into the header from inside its loop passes it the sum of itself and one
constant: `add` or `sub` of an integer constant, or `ptr.add` of one in bytes, the same constant on every such edge.
the step is that constant, at the parameter's width, and a reader asks the ranges whether it wraps: the row states
the shape alone. a loop is counted when it holds no loop, has one latch, and its header ends in a `cbr` on an integer
compare of a stepping parameter, or of the sum the latch passes it, with a value the loop does not define, one target
in the loop and the other out of it, and the header leaves the loop by that one edge alone. the row then states which
compare, the operands' order, the bound and the target that leaves, from which a reader forms the number of trips,
and whether other blocks of the loop leave it too, so the compare bounds the trips rather than counting them.

a test some other block leaves a loop by, as the bottom one rotation leaves, is no row. `tested` reads it of the body
as it stands, for a reader that asks whether the loop ends rather than how many trips it runs (`mirl.opt.ends`).

cost: one walk over each loop's header parameters and the edges into the header, and one look at its terminator.

Source: [`src/pass/analysis/induction.mach`](../../../../src/pass/analysis/induction.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Step`](#step) | `rec` | a header parameter that steps by a constant on every trip |
| [`Counted`](#counted) | `rec` | a loop a compare of a stepping parameter against a bound counts |
| [`Test`](#test) | `rec` | how a compare of a stepping operand with a bound leaves a loop |
| [`Tested`](#tested) | `rec` | a test a block of a loop leaves it by, wherever in the loop the block stands |
| [`Inductions`](#inductions) | `rec` | the inductions of a function |

| Functions | |
| :--- | :--- |
| [`dnit`](#dnit) | give back the storage of a function's inductions |
| [`stepped`](#stepped) | the constant a value adds to a parameter |
| [`outside`](#outside) | whether a value stands outside a loop: a constant, or a parameter or result of a block the loop does not hold |
| [`passed_to`](#passed_to) | the value `v` holds where it is a parameter of a block one edge enters, what that edge passes it, followed through every such block, as rotation leaves the block that tests a loop at its bottom |
| [`step_through`](#step_through) | a parameter of a loop's header as a stepping one of the body as it stands, read past the blocks of one edge its next value came by, which the analysis leaves to the passes that read a loop tested at its bottom |
| [`comparing`](#comparing) | whether an opcode is an integer compare a counted loop may end on |
| [`tested`](#tested-1) | the test block `at` of a loop leaves it by, of the body as it stands, each value read past the blocks of one edge it came by (`step_through`), so the test rotation leaves at the bottom of a loop is found as one in its header is |
| [`test_of`](#test_of) | how the compare that counts a loop leaves it |
| [`compute`](#compute) | the inductions of body `b` of `m` over its loops |
| [`steps`](#steps) | the stepping parameters of loop `lp` |
| [`headed`](#headed) | the count the compare at the end of a loop's header gives, whether or not the loop holds another, which `counted` answers for an innermost loop alone |
| [`counted`](#counted-1) | the count of loop `lp`, none when it is not counted |

---

## Types

### Step

```mach
pub rec Step {
    loop:  u32;
    index: u32;
    value: Value;
    next:  Value;
    step:  i64;
}
```

a header parameter that steps by a constant on every trip

| Field | Type | |
| :--- | :--- | :--- |
| `loop` | `u32` | the loop, by its index in the loops analysis |
| `index` | `u32` | the parameter's position among the header's |
| `value` | `Value` | the parameter |
| `next` | `Value` | the value one in-loop edge passes it, the sum, the first such edge's where several pass the same step |
| `step` | `i64` | what each trip adds, a signed count of the parameter's units: an integer's, or bytes for a pointer |

### Counted

```mach
pub rec Counted {
    loop:    u32;
    step:    u32;
    compare: u32;
    next:    bool;
    left:    bool;
    bound:   Value;
    leaves:  bool;
    start:   opt[Value];
    early:   bool;
}
```

a loop a compare of a stepping parameter against a bound counts

| Field | Type | |
| :--- | :--- | :--- |
| `loop` | `u32` | the loop |
| `step` | `u32` | the stepping parameter, by its position among `steps` |
| `compare` | `u32` | the compare's opcode, an integer compare |
| `next` | `bool` | the compare reads the sum the latch passes, not the parameter |
| `left` | `bool` | the stepping operand is the compare's first, the bound its second |
| `bound` | `Value` | the value the loop does not define that the parameter is compared with |
| `leaves` | `bool` | the loop is left when the compare is true, else when it is false |
| `start` | `opt[Value]` | the value the one edge into the header from outside the loop passes, none when several do |
| `early` | `bool` | other blocks of the loop leave it too, so the loop runs at most the trips the compare counts |

### Test

```mach
pub rec Test {
    compare: u32;
    left:    bool;
    leaves:  bool;
}
```

how a compare of a stepping operand with a bound leaves a loop

| Field | Type | |
| :--- | :--- | :--- |
| `compare` | `u32` | the compare's opcode, an integer compare |
| `left` | `bool` | the stepping operand is the compare's first, the bound its second |
| `leaves` | `bool` | the loop is left when the compare is true, else when it is false |

### Tested

```mach
pub rec Tested {
    step:  Step;
    bound: Value;
    test:  Test;
}
```

a test a block of a loop leaves it by, wherever in the loop the block stands

| Field | Type | |
| :--- | :--- | :--- |
| `step` | `Step` | the stepping parameter the test reads, or whose sum it reads |
| `bound` | `Value` | the value the loop does not define that it is compared with |
| `test` | `Test` | how the compare leaves the loop |

### Inductions

```mach
pub rec Inductions {
    steps:   std.collections.vector.Vector[Step];
    first:   std.collections.vector.Vector[u32];
    counted: std.collections.vector.Vector[Counted];
    count:   std.collections.vector.Vector[u32];
    stamp:   Stamp;
}
```

the inductions of a function

| Field | Type | |
| :--- | :--- | :--- |
| `steps` | `std.collections.vector.Vector[Step]` | every stepping parameter, loop by loop in the loops analysis's order |
| `first` | `std.collections.vector.Vector[u32]` | per loop, where its steps start in `steps`, and one more entry, the end of the last loop's |
| `counted` | `std.collections.vector.Vector[Counted]` | every counted loop |
| `count` | `std.collections.vector.Vector[u32]` | per loop, its position in `counted`, NOT_COUNTED for a loop that is not counted |
| `stamp` | `Stamp` | the revision it answers for, where the cache checks its reads |

## Functions

### dnit

```mach
pub fun dnit(n: *Inductions) err[std.allocator.Error]
```

give back the storage of a function's inductions

### stepped

```mach
pub fun stepped(m: *Module, b: *Body, p: Value, v: Value) opt[i64]
```

the constant a value adds to a parameter

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `b` | the function's body |
| `p` | the parameter |
| `v` | the value |
| **returns** | the constant, signed at the parameter's width and in bytes for a pointer, none when `v` is not `p` plus or minus one |

### outside

```mach
pub fun outside(b: *Body, l: *Loops, lp: u32, v: Value) bool
```

whether a value stands outside a loop: a constant, or a parameter or result of a block the loop does not hold

| Parameter | |
| :--- | :--- |
| `b` | the function's body |
| `l` | its loops |
| `lp` | the loop |
| `v` | the value |
| **returns** | whether it does |

### passed_to

```mach
pub fun passed_to(b: *Body, v: Value) Value
```

the value `v` holds where it is a parameter of a block one edge enters, what that edge passes it, followed through
every such block, as rotation leaves the block that tests a loop at its bottom. any other value is itself

| Parameter | |
| :--- | :--- |
| `b` | the function's body |
| `v` | the value, of a block the entry reaches |
| **returns** | what it holds |

### step_through

```mach
pub fun step_through(m: *Module, b: *Body, l: *Loops, lp: u32, k: usize) opt[Step]
```

a parameter of a loop's header as a stepping one of the body as it stands, read past the blocks of one edge its next
value came by, which the analysis leaves to the passes that read a loop tested at its bottom

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `b` | the function's body |
| `l` | its loops |
| `lp` | the loop |
| `k` | the parameter's position in the header |
| **returns** | the stepping parameter, none where it is none |

### comparing

```mach
pub fun comparing(op: u32) bool
```

whether an opcode is an integer compare a counted loop may end on

| Parameter | |
| :--- | :--- |
| `op` | the opcode |
| **returns** | whether it is one |

### tested

```mach
pub fun tested(m: *Module, b: *Body, l: *Loops, lp: u32, at: Block) opt[Tested]
```

the test block `at` of a loop leaves it by, of the body as it stands, each value read past the blocks of one edge it
came by (`step_through`), so the test rotation leaves at the bottom of a loop is found as one in its header is

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `b` | the function's body |
| `l` | its loops |
| `lp` | the loop |
| `at` | a block of it |
| **returns** | the test, none where the block does not leave the loop by a compare of a stepping parameter, or of the sum an edge back into the header passes it, with a value the loop does not define |

### test_of

```mach
pub fun test_of(ct: Counted) Test
```

how the compare that counts a loop leaves it

### compute

```mach
pub fun compute(a: *std.allocator.Allocator, m: *Module, b: *Body, l: *Loops) res[Inductions, std.allocator.Error]
```

the inductions of body `b` of `m` over its loops

### steps

```mach
pub fun steps(n: *Inductions, lp: u32) Slice[Step]
```

the stepping parameters of loop `lp`

### headed

```mach
pub fun headed(n: *Inductions, b: *Body, l: *Loops, lp: u32) opt[Counted]
```

the count the compare at the end of a loop's header gives, whether or not the loop holds another, which `counted`
answers for an innermost loop alone

| Parameter | |
| :--- | :--- |
| `n` | the inductions of the function |
| `b` | its body |
| `l` | its loops |
| `lp` | the loop |
| **returns** | the count, none where its header counts nothing |

### counted

```mach
pub fun counted(n: *Inductions, lp: u32) opt[Counted]
```

the count of loop `lp`, none when it is not counted

