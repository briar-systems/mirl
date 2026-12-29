[mirl](../README.md) / [target](README.md) / **shuffled**

# mirl.target.shuffled

how a function's code takes a shuffle of vectors, run by run of its result

a run no unit shuffles whole is its two halves put together where a unit states the halves of a vector of its lanes.
any other run is shuffles of the pieces of the operands it reads, a piece being the largest part of an operand's run a
unit shuffles: one shuffle of the one or two it reads, and one more for each further piece, with what is put together
so far (`Reads`). a run that reads more pieces than half its lanes is taken lane by lane, as an extract and an insert
each cost no more there.

this module decides and makes nothing. the vector legalisation makes what it answers (`mirl.legal.vector`), and
algebraic simplification asks what that takes before it makes a shuffle of a build (`mirl.opt.algebraic`), so the two
never differ. a function requiring constant time plans no shuffle that every rule for takes a time its lanes decide
(`takes_order`), and takes the run another way, at worst lane by lane. a run here is of lanes, and an operand its place
in the shuffle, so neither the values nor the ir is read.

Source: [`src/target/shuffled.mach`](../../../src/target/shuffled.mach)

Uses types from [`mirl.target.vector`](vector.md).

| Type | | |
| :--- | :--- | :--- |
| [`Error`](#error) | `tag` | why a shuffle was not planned |
| [`Order`](#order) | `rec` | a shuffle as its runs are taken |
| [`Source`](#source) | `rec` | where a lane of a shuffle's result comes from |
| [`Tile`](#tile) | `rec` | a piece of a shuffle's operand that a unit holds and shuffles, the lanes a run of the result reads together |
| [`Reads`](#reads) | `rec` | the pieces of the operands a run of the result reads |
| [`Taken`](#taken) | `tag` | how a run of the result is taken |

| Functions | |
| :--- | :--- |
| [`layout`](#layout) | the runs a function's code lays a vector out in, one whole run for a vector it holds |
| [`source`](#source-1) | where lane `i` of the result comes from |
| [`direct`](#direct) | whether a unit shuffles vectors of `reads` lanes into one of `gives`, in some order |
| [`takes_order`](#takes_order) | whether a function's code takes a shuffle by a rule that depends on no value it reads (`mirl.target.vector.takes_order`), true of every shuffle for one that requires no constant time |
| [`link`](#link) | the lanes shuffle `to` of the chain of a run takes (`Taken.chain`), the first being shuffle 1, of the first two pieces the run reads or of the one |
| [`picked`](#picked) | the lanes a run takes of the lanes `span` of the one operand it reads (`Taken.span`) |
| [`taken`](#taken-1) | how a run of the result is taken |
| [`half`](#half) | half `h` of a run, 0 the low one |
| [`steps`](#steps) | the shuffles, extracts and inserts a run of the result takes (`taken`), one for each |

---

## Types

### Error

```mach
pub tag Error: u8 {
    units: mirl.target.vector.Error;
    alloc: std.allocator.Error;
}
```

why a shuffle was not planned

| Case | Payload | |
| :--- | :--- | :--- |
| `units` | `mirl.target.vector.Error` | what the units pack could not be read |
| `alloc` | `std.allocator.Error` | storage ran out |

### Order

```mach
pub rec Order {
    a:       *Asked;
    lowers:  bool;
    lane:    opt[LaneType];
    same:    bool;
    inputs:  u32;
    list:    Slice[u32];
    held:    Slice[Run];
    scratch: *std.allocator.Allocator;
}
```

a shuffle as its runs are taken

| Field | Type | |
| :--- | :--- | :--- |
| `a` | `*Asked` | what the function's code asks of the units |
| `lowers` | `bool` | whether the half precision legalisation is still to run (`mirl.target.lowered.packed`) |
| `lane` | `opt[LaneType]` | its lane type, none for one no unit packs |
| `same` | `bool` | whether its two operands are one value |
| `inputs` | `u32` | the lanes of one operand |
| `list` | `Slice[u32]` | its lane list |
| `held` | `Slice[Run]` | the runs an operand is laid out in (`layout`) |
| `scratch` | `*std.allocator.Allocator` | storage the answers live in |

### Source

```mach
pub rec Source {
    side: u32;
    lane: u32;
}
```

where a lane of a shuffle's result comes from

| Field | Type | |
| :--- | :--- | :--- |
| `side` | `u32` | the operand, 0 or 1, 0 where the two are one value |
| `lane` | `u32` | its lane |

### Tile

```mach
pub rec Tile {
    side: u32;
    run:  Run;
}
```

a piece of a shuffle's operand that a unit holds and shuffles, the lanes a run of the result reads together

| Field | Type | |
| :--- | :--- | :--- |
| `side` | `u32` | the operand |
| `run` | `Run` | the run of its lanes |

### Reads

```mach
pub rec Reads {
    tiles: *Tile;
    count: u32;
    of:    *u32;
}
```

the pieces of the operands a run of the result reads

| Field | Type | |
| :--- | :--- | :--- |
| `tiles` | `*Tile` | the pieces, in the order the run first reads them |
| `count` | `u32` | how many |
| `of` | `*u32` | for each lane of the run the piece it is of |

### Taken

```mach
pub tag Taken: u8 {
    lane;
    cut;
    halves;
    chain: Reads;
    span:  Run;
    across;
    alone;
}
```

how a run of the result is taken

| Case | Payload | |
| :--- | :--- | :--- |
| `lane` |  | it is one lane, held as a scalar |
| `cut` |  | the lanes of one operand it is in order, which are held whole or one shuffle takes: a run of the operand's layout, one of its halves, or lanes of one piece |
| `halves` |  | its two halves, each taken as a run of its own, put together |
| `chain` | `Reads` | shuffles of the pieces it reads |
| `span` | `Run` | one shuffle of these lanes of the one operand it reads, put together first |
| `across` |  | the lanes of one operand it is in order, across the runs the operand is laid out in |
| `alone` |  | each of its lanes by itself, put together |

## Functions

### layout

```mach
pub fun layout(a: *Asked, lane: opt[LaneType], lanes: u32, scratch: *std.allocator.Allocator) res[Slice[Run], Error]
```

the runs a function's code lays a vector out in, one whole run for a vector it holds

| Parameter | |
| :--- | :--- |
| `a` | what the function's code asks of the units |
| `lane` | the vector's lane type, none for one no unit packs |
| `lanes` | its lane count |
| `scratch` | storage the runs live in |
| **returns** | the runs in lane order, or why they could not be read |

### source

```mach
pub fun source(o: *Order, i: u32) Source
```

where lane `i` of the result comes from

### direct

```mach
pub fun direct(a: *Asked, lowers: bool, lane: LaneType, reads: u32, gives: u32) res[bool, mirl.target.vector.Error]
```

whether a unit shuffles vectors of `reads` lanes into one of `gives`, in some order. whether a function that requires
constant time takes the order at hand is asked of each shuffle (`takes_order`), one a pass forms too

| Parameter | |
| :--- | :--- |
| `a` | what the function's code asks of the units |
| `lowers` | whether the half precision legalisation is still to run |
| `lane` | the lane type |
| `reads` | the lanes of each operand |
| `gives` | the lanes of the result |
| **returns** | whether one does, or why the units could not be read |

### takes_order

```mach
pub fun takes_order(a: *Asked, lowers: bool, lane: LaneType, named: Form, s: *Shuffle) res[bool, mirl.target.vector.Error]
```

whether a function's code takes a shuffle by a rule that depends on no value it reads
(`mirl.target.vector.takes_order`), true of every shuffle for one that requires no constant time

| Parameter | |
| :--- | :--- |
| `a` | what the function's code asks of the units |
| `lowers` | whether the half precision legalisation is still to run |
| `lane` | the lane type |
| `named` | the form the shuffle is computed as, `form.WHOLE` for the opcode itself |
| `s` | the shuffle |
| **returns** | whether it does, or why the units could not be read |

### link

```mach
pub fun link(o: *Order, r: Run, q: *Reads, to: u32) res[Slice[u32], Error]
```

the lanes shuffle `to` of the chain of a run takes (`Taken.chain`), the first being shuffle 1, of the first two pieces
the run reads or of the one. it puts each lane of its pieces where the run has it, and one past it reads what is put
together so far, whose lanes stay, and then its piece

| Parameter | |
| :--- | :--- |
| `o` | the shuffle |
| `r` | the run |
| `q` | the pieces it reads |
| `to` | which shuffle |
| **returns** | the lane of its two operands joined each lane of the run is, or why no storage held them |

### picked

```mach
pub fun picked(o: *Order, r: Run, span: Run) res[Slice[u32], Error]
```

the lanes a run takes of the lanes `span` of the one operand it reads (`Taken.span`)

| Parameter | |
| :--- | :--- |
| `o` | the shuffle |
| `r` | the run |
| `span` | the lanes of the operand put together first |
| **returns** | the lane of `span` each lane of the run is, or why no storage held them |

### taken

```mach
pub fun taken(o: *Order, r: Run) res[Taken, Error]
```

how a run of the result is taken

| Parameter | |
| :--- | :--- |
| `o` | the shuffle |
| `r` | the run, one of the result's layout or a half of one taken as its halves |
| **returns** | how, or why it could not be planned |

### half

```mach
pub fun half(r: Run, h: u32) Run
```

half `h` of a run, 0 the low one

### steps

```mach
pub fun steps(o: *Order, r: Run) res[u32, Error]
```

the shuffles, extracts and inserts a run of the result takes (`taken`), one for each. lanes read where they are held
take none, and a lane taken alone an extract and an insert

| Parameter | |
| :--- | :--- |
| `o` | the shuffle |
| `r` | the run |
| **returns** | how many, or why the run could not be planned |

