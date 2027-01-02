[mirl](../../README.md) / [opt](../README.md) / [vectorise](README.md) / **model**

# mirl.opt.vectorise.model

Source: [`src/opt/vectorise/model.mach`](../../../../src/opt/vectorise/model.mach)

Uses types from [`mirl.pass.analysis.induction`](../../pass/analysis/induction.md).

| Type | | |
| :--- | :--- | :--- |
| [`Stream`](#stream) | `rec` | an array the loop walks one element a trip |
| [`Exit`](#exit) | `rec` | a branch of the trip that leaves the loop where a lanewise test of the trip holds |
| [`Shape`](#shape) | `rec` | a loop the pass may take |
| [`Accesses`](#accesses) | `rec` | what the latch's accesses are |
| [`Counter`](#counter) | `rec` | the stepping parameter and its sum with one as a lanewise operation reads them, lane k of a vector trip at index `at` holding `at + k` or `at + k + 1` |
| [`Access`](#access) | `rec` | one access of the latch |
| [`Lying`](#lying) | `tag` | how the second access of a pair lies against the first, over every two trips |
| [`Pair`](#pair) | `rec` | two accesses of the trip, a store among them, in the order a vector trip makes them (`mirl.opt.vectorise.pairs`) |
| [`Run`](#run) | `rec` | one run over a function |
| [`Frame`](#frame) | `rec` | what of loop `n`'s shape is read before the chain of its trip |
| [`Entry`](#entry) | `rec` | the one edge into a loop's header from outside the loop |
| [`Made`](#made) | `rec` | what the pass made of each scalar value of the latch it carries out on vectors |
| [`Via`](#via) | `rec` | how a conversion is formed |
| [`Carried`](#carried) | `rec` | a vector a form carries from trip to trip beside those of the loop's own values (`mirl.opt.vectorise.nest.mask`) |
| [`Source`](#source) | `tag` | an operand of a step of the vector loop |
| [`Ramp`](#ramp) | `rec` | the lanes of the stepping parameter plus a constant at a lane type: lane k of a vector trip at index `at` holds `at + k + offset`, wrapped to the lane |
| [`Step`](#step) | `rec` | one operation of the vector loop, over vectors of the loop's lane count |
| [`Asked`](#asked) | `tag` | what a plan asks the target to compute packed |
| [`Reached`](#reached) | `rec` | how far a plan came |
| [`Plan`](#plan) | `rec` | the steps of the vector loop in order, what stands for the scalar values of the latch, and the constants they read |
| [`Constant`](#constant) | `rec` | a constant the vector loop reads, the same integer in every lane |
| [`Factors`](#factors) | `rec` | the extensions a multiply `i` of the latch multiplies, none where it is no product of widened lanes: each operand either the result of an extension of the latch, read by nothing but the multiply, the stepping parameter or its step (`counted_by`) whose every lane fits the extended type under the extension's kind (`ramp_fits`), or a constant that fits it (`narrow_constant`), at least one an extension and every extension of one kind from one lane type |
| [`Accumulator`](#accumulator) | `rec` | an accumulator of the loop: a header parameter each trip combines one value into by an operation the pass may regroup, or, where a select chooses the parameter's next value, combines a value into only where a condition holds |
| [`Hit`](#hit) | `rec` | where a vector of the trip leaves for the scalar loop when a lane takes an exit: the block, none where the loop has no exit, and what it is passed, the vector's index and each accumulator's vector before it |
| [`Tested`](#tested) | `rec` | the lanes an exit's mask is tested at |
| [`Slid`](#slid) | `rec` | a load of the trip a level's loop forms, in place of loading it, from the vector its trip loads of another stream of its array and the one the trip before loaded, by a slide (`mirl.ir.form`'s slide) |
| [`Carry`](#carry) | `rec` | a stream whose vector a level's loop loads on each trip and passes on to the next, for the loads slid from it |
| [`Carrying`](#carrying) | `rec` | what one trip of a level's loop carries: the level's carried streams, the loads it slides from them, and the vector of each carried stream the trip before loaded, in their order |
| [`Level`](#level) | `rec` | one vector loop of the chain a lanewise loop runs its trips through, widest first |
| [`Search`](#search) | `rec` | the search the pass extracted from a loop, as the run that takes it reads it: the search loop's header and the values its stepping parameter takes, the span of the loop it was extracted from (`search.extract`) |
| [`Outcome`](#outcome) | `tag` | what one attempt on a loop did: the loop taken, or else a search extracted from it (`search.extract`) |

| Functions | |
| :--- | :--- |
| [`read`](#read) | operand `k` of a step, below its count |
| [`further`](#further) | keep the one of two that came further in `best`, `here` where they came as far |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `DEPTH` | `u32` | `16` | the most operations an index is followed through |

## Types

### Stream

```mach
pub rec Stream {
    series:  Series;
    indexed: Type;
    align:   u64;
    rest:    opt[Value];
}
```

an array the loop walks one element a trip

| Field | Type | |
| :--- | :--- | :--- |
| `series` | `Series` | the original memory access and its affine index |
| `indexed` | `Type` | the type the element address states, whose stride is the element's size |
| `align` | `u64` | the element alignment a vector may use, from the address alone where an exit can skip its first lane |
| `rest` | `opt[Value]` | invariant part of the element index at the stepping parameter's width, none for zero (`access.adjust`) |

### Exit

```mach
pub rec Exit {
    branch:    Instruction;
    condition: Value;
    taken:     bool;
}
```

a branch of the trip that leaves the loop where a lanewise test of the trip holds

| Field | Type | |
| :--- | :--- | :--- |
| `branch` | `Instruction` | the `cbr` ending a block of the trip, one edge to the next block of the trip and one out of the loop |
| `condition` | `Value` | the value it tests, a comparison of the trip |
| `taken` | `bool` | the loop is left where the condition holds, else where it does not |

### Shape

```mach
pub rec Shape {
    head:     Block;
    latch:    Block;
    trip:     std.collections.vector.Vector[Block];
    exits:    std.collections.vector.Vector[Exit];
    iv:       u32;
    word:     Type;
    limit:    Value;
    closed:   bool;
    bound:    Value;
    compare:  Opcode;
    left:     bool;
    entering: Instruction;
    edge:     u32;
    start:    Value;
    step:     Value;
}
```

a loop the pass may take

| Field | Type | |
| :--- | :--- | :--- |
| `head` | `Block` | its header |
| `latch` | `Block` | the last block of its trip, whose branch goes back to the header |
| `trip` | `std.collections.vector.Vector[Block]` | the blocks a trip runs after the header, in order, the latch last: each but the latch ends in an exit, and the latch may |
| `exits` | `std.collections.vector.Vector[Exit]` | the branch of each block of the trip that has one, in order |
| `iv` | `u32` | the stepping parameter, by its position among the header's |
| `word` | `Type` | its type, an integer as wide as the pointer |
| `limit` | `Value` | the value it is compared with |
| `closed` | `bool` | a trip runs at the limit too |
| `bound` | `Value` | the value the parameter holds past its last trip, the limit itself, or one past it where the test is closed, which `settle` makes |
| `compare` | `Opcode` | the compare's opcode |
| `left` | `bool` | the stepping parameter is the compare's first operand |
| `entering` | `Instruction` | the terminator of the one edge into the header from outside the loop |
| `edge` | `u32` | that edge's position among the terminator's |
| `start` | `Value` | what that edge passes the stepping parameter |
| `step` | `Value` | the latch's sum of the stepping parameter and one |

### Accesses

```mach
pub rec Accesses {
    loads:   std.collections.vector.Vector[Access];
    stores:  std.collections.vector.Vector[Access];
    ops:     std.collections.vector.Vector[Instruction];
    counter: Counter;
    exits:   std.collections.vector.Vector[Exit];
    given:   bool;
}
```

what the latch's accesses are

| Field | Type | |
| :--- | :--- | :--- |
| `loads` | `std.collections.vector.Vector[Access]` | each load: its stream and its result |
| `stores` | `std.collections.vector.Vector[Access]` | each store: its stream and the value it stores |
| `ops` | `std.collections.vector.Vector[Instruction]` | each lanewise operation, in the order the latch holds them |
| `counter` | `Counter` | the stepping parameter as those operations read it |
| `exits` | `std.collections.vector.Vector[Exit]` | the shape's exits, each condition one of those operations |
| `given` | `bool` | the operations are one part of a nest's trip (`mirl.opt.vectorise.nest`), whose reading refused every value no vector can be made of (`nest.read.unheld`), so a step may read any |

### Counter

```mach
pub rec Counter {
    iv:   Value;
    step: Value;
    span: opt[Span];
}
```

the stepping parameter and its sum with one as a lanewise operation reads them, lane k of a vector trip at index
`at` holding `at + k` or `at + k + 1`

| Field | Type | |
| :--- | :--- | :--- |
| `iv` | `Value` | the stepping parameter |
| `step` | `Value` | its sum with one |
| `span` | `opt[Span]` | the values the stepping parameter takes on a trip where the start and the bound are constants, from `low` up to, not including, `high`, as the loop's compare orders them and each below 2^63: none otherwise |

### Access

```mach
pub rec Access {
    stream: Stream;
    value:  Value;
    at:     Instruction;
    rank:   usize;
}
```

one access of the latch

| Field | Type | |
| :--- | :--- | :--- |
| `stream` | `Stream` | the array |
| `value` | `Value` | what a load gives or a store writes |
| `at` | `Instruction` | the access |
| `rank` | `usize` | its place among the trip's accesses, loads and stores alike, in the order the trip makes them |

### Lying

```mach
pub tag Lying: u8 {
    apart;
    at: u64;
    distance;
    ranges;
}
```

how the second access of a pair lies against the first, over every two trips

| Case | Payload | |
| :--- | :--- | :--- |
| `apart` |  | the two share no byte |
| `at` | `u64` | it lies this many bytes past the first on each trip, at the address width |
| `distance` |  | it lies some fixed distance from the first, elements of one size, which a test ahead of the loop reads |
| `ranges` |  | the two walk at paces of their own, elements of two sizes, so a test ahead of the loop reads whether the bytes each touches over the whole loop share one |

### Pair

```mach
pub rec Pair {
    first:  usize;
    second: usize;
    size:   u64;
    back:   u64;
    lying:  Lying;
}
```

two accesses of the trip, a store among them, in the order a vector trip makes them (`mirl.opt.vectorise.pairs`). a
vector trip of `c` lanes gives what its trips gave unless the second lies past the first by less than `c` elements,
where a lane of the first would come before the earlier trip's second it must follow

| Field | Type | |
| :--- | :--- | :--- |
| `first` | `usize` | the access made first, by position among the accesses, the loads and then the stores |
| `second` | `usize` | the store made after it, by its position among them |
| `size` | `u64` | the bytes of an element of the second |
| `back` | `u64` | the bytes below the first the second must not reach into either: one element where the trip makes the second before the first, a load that reads what the store wrote on its own trip, and zero otherwise |
| `lying` | `Lying` | how they lie |

### Run

```mach
pub rec Run {
    c:      *Context;
    f:      Function;
    l:      *Loops;
    layout: Layout;
    mem:    *Memory;
    a:      *std.allocator.Allocator;
    nans:   Slice[Nans];
    search: opt[Search];
    byte:   Type;
    was:    Set;
}
```

one run over a function

| Field | Type | |
| :--- | :--- | :--- |
| `c` | `*Context` | the run |
| `f` | `Function` | the function |
| `l` | `*Loops` | its loops |
| `layout` | `Layout` | the target's data layout of the module's types |
| `mem` | `*Memory` | its memory analysis |
| `a` | `*std.allocator.Allocator` | storage for one loop's lists |
| `nans` | `Slice[Nans]` | the nan rules the folder reads |
| `search` | `opt[Search]` | the search extracted from a loop that the run takes, none where it takes a loop of the function |
| `byte` | `Type` | the integer type of a byte, which an i1 is held as in a lane (`mirl.opt.vectorise.base.held_of`) |
| `was` | `Set` | the analyses pinned before the run pinned the ones it reads (`cache.pin`), which a search it takes releases them to before it reads them again |

### Frame

```mach
pub rec Frame {
    ct:    Counted;
    start: Value;
    st:    mirl.pass.analysis.induction.Step;
    latch: Block;
    first: Block;
    entry: Entry;
}
```

what of loop `n`'s shape is read before the chain of its trip

| Field | Type | |
| :--- | :--- | :--- |
| `ct` | `Counted` | its count |
| `start` | `Value` | the value its stepping parameter starts at |
| `st` | `mirl.pass.analysis.induction.Step` | its step |
| `latch` | `Block` | its one latch |
| `first` | `Block` | the block the header's edge into the loop enters |
| `entry` | `Entry` | the one edge entering its header |

### Entry

```mach
pub rec Entry {
    terminator: Instruction;
    edge:       u32;
}
```

the one edge into a loop's header from outside the loop

| Field | Type | |
| :--- | :--- | :--- |
| `terminator` | `Instruction` | the terminator it leaves |
| `edge` | `u32` | its position among the terminator's |

### Made

```mach
pub rec Made {
    from:      std.collections.vector.Vector[Value];
    to:        std.collections.vector.Vector[Value];
    constants: std.collections.vector.Vector[Value];
    carried:   std.collections.vector.Vector[Value];
    passed:    std.collections.vector.Vector[Value];
}
```

what the pass made of each scalar value of the latch it carries out on vectors

| Field | Type | |
| :--- | :--- | :--- |
| `from` | `std.collections.vector.Vector[Value]` | the scalar values |
| `to` | `std.collections.vector.Vector[Value]` | the vector each stands as, in the same order |
| `constants` | `std.collections.vector.Vector[Value]` | the vector of each constant of the plan, in its order |
| `carried` | `std.collections.vector.Vector[Value]` | each vector the form carries, as the trip reads it (`Carried`) |
| `passed` | `std.collections.vector.Vector[Value]` | the same as the next trip reads it, known once the steps are made |

### Via

```mach
pub rec Via {
    width:  u32;
    last:   Opcode;
    length: u32;
}
```

how a conversion is formed

| Field | Type | |
| :--- | :--- | :--- |
| `width` | `u32` | the bits of the integer it goes through, zero where the conversion is formed itself |
| `last` | `Opcode` | the conversion from that integer |
| `length` | `u32` | the instructions all of it takes over the lanes it is formed at |

### Carried

```mach
pub rec Carried {
    at:   u32;
    lane: Type;
}
```

a vector a form carries from trip to trip beside those of the loop's own values (`mirl.opt.vectorise.nest.mask`)

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `u32` | its position among them |
| `lane` | `Type` | the type of its lanes |

### Source

```mach
pub tag Source: u8 {
    value:    Value;
    step:     u32;
    constant: u32;
    ramp:     Ramp;
    carried:  Carried;
}
```

an operand of a step of the vector loop

| Case | Payload | |
| :--- | :--- | :--- |
| `value` | `Value` | a scalar of the loop, a load's result or an accumulator, whose vector the loop makes, or a value the loop does not define, splat to every lane ahead of it |
| `step` | `u32` | the result of an earlier step, by its position |
| `constant` | `u32` | a constant of the plan, by its position |
| `ramp` | `Ramp` | the lanes of the stepping parameter or its step (`Counter`) |
| `carried` | `Carried` | a vector the form carries from trip to trip that stands for no scalar of the loop (`Carried`) |

### Ramp

```mach
pub rec Ramp {
    offset: u64;
    lane:   Type;
}
```

the lanes of the stepping parameter plus a constant at a lane type: lane k of a vector trip at index `at` holds
`at + k + offset`, wrapped to the lane

| Field | Type | |
| :--- | :--- | :--- |
| `offset` | `u64` | the constant |
| `lane` | `Type` | the lane type |

### Step

```mach
pub rec Step {
    code:   Opcode;
    first:  Source;
    second: Source;
    third:  Source;
    count:  u32;
    lane:   Type;
    lanes:  u32;
    origin: Instruction;
}
```

one operation of the vector loop, over vectors of the loop's lane count

| Field | Type | |
| :--- | :--- | :--- |
| `code` | `Opcode` | the operation |
| `first` | `Source` | its first operand |
| `second` | `Source` | its second, where it reads two or more |
| `third` | `Source` | its third, where it reads three |
| `count` | `u32` | how many operands it reads |
| `lane` | `Type` | the scalar type of its result's lanes |
| `lanes` | `u32` | its result's lane count, the loop's but for a widening sum's (`summed`) |
| `origin` | `Instruction` | the instruction of the latch it reads as |

### Asked

```mach
pub tag Asked: u8 {
    operation: Instruction;
    reduction: Instruction;
    exit:      Instruction;
    lanes;
    other;
}
```

what a plan asks the target to compute packed

| Case | Payload | |
| :--- | :--- | :--- |
| `operation` | `Instruction` | an operation of the latch |
| `reduction` | `Instruction` | what puts the lanes of an accumulator together after the loop, by the operation that combines into it |
| `exit` | `Instruction` | the test that some lane leaves, by the branch it leaves at |
| `lanes` |  | how many lanes of a nest are still in its inner loop |
| `other` |  | a vector of a value the loop loads, stores or reads, or what is asked before the first operation is |

### Reached

```mach
pub rec Reached {
    passed: usize;
    at:     Asked;
}
```

how far a plan came. of several given up, the one that came furthest tells what keeps the loop scalar, as the target
computes what stopped the others at its count

| Field | Type | |
| :--- | :--- | :--- |
| `passed` | `usize` | how many things it asked and was given before |
| `at` | `Asked` | what it asked last, and was refused where it was given up |

### Plan

```mach
pub rec Plan {
    steps:     std.collections.vector.Vector[Step];
    from:      std.collections.vector.Vector[Value];
    to:        std.collections.vector.Vector[Source];
    constants: std.collections.vector.Vector[Constant];
    passed:    std.collections.vector.Vector[Source];
    reached:   Reached;
}
```

the steps of the vector loop in order, what stands for the scalar values of the latch, and the constants they read

| Field | Type | |
| :--- | :--- | :--- |
| `steps` | `std.collections.vector.Vector[Step]` | the steps |
| `from` | `std.collections.vector.Vector[Value]` | the values of the latch a step or a load's vector stands for |
| `to` | `std.collections.vector.Vector[Source]` | what stands for each, in the same order, a step or the load |
| `constants` | `std.collections.vector.Vector[Constant]` | the constants a step reads (`Source.constant`) |
| `passed` | `std.collections.vector.Vector[Source]` | what each vector the form carries is on the next trip (`Carried`), by its position |
| `reached` | `Reached` | how far it came |

### Constant

```mach
pub rec Constant {
    lane: Type;
    bits: u64;
}
```

a constant the vector loop reads, the same integer in every lane

| Field | Type | |
| :--- | :--- | :--- |
| `lane` | `Type` | the integer type of its lanes |
| `bits` | `u64` | the integer |

### Factors

```mach
pub rec Factors {
    kind: Opcode;
    from: Type;
}
```

the extensions a multiply `i` of the latch multiplies, none where it is no product of widened lanes: each operand
either the result of an extension of the latch, read by nothing but the multiply, the stepping parameter or its step
(`counted_by`) whose every lane fits the extended type under the extension's kind (`ramp_fits`), or a constant that
fits it (`narrow_constant`), at least one an extension and every extension of one kind from one lane type. an
extension's operand may itself be a truncation of the stepping parameter or its step (`ramp_of`), whose lanes are the
ramp at the narrower type, exact as wrapped

| Field | Type | |
| :--- | :--- | :--- |
| `kind` | `Opcode` | the extension, `ext.u` or `ext.s` |
| `from` | `Type` | the lane type it extends |

### Accumulator

```mach
pub rec Accumulator {
    index:  u32;
    param:  Value;
    op:     Instruction;
    reduce: Opcode;
    start:  Value;
    result: Value;
    choice: Instruction;
    taken:  bool;
    other:  Value;
    lanes:  u32;
    whole:  Opcode;
    flip:   u64;
}
```

an accumulator of the loop: a header parameter each trip combines one value into by an operation the pass may
regroup, or, where a select chooses the parameter's next value, combines a value into only where a condition holds

| Field | Type | |
| :--- | :--- | :--- |
| `index` | `u32` | its position among the header's parameters |
| `param` | `Value` | the parameter |
| `op` | `Instruction` | the operation of the latch that combines a value into it |
| `reduce` | `Opcode` | the reduction of its vector's lanes |
| `start` | `Value` | what the edge from outside passes it |
| `result` | `Value` | what the branch back passes it: the operation's result, or the select's |
| `choice` | `Instruction` | the select between the operation's result and the parameter, NO_INSTRUCTION where there is none |
| `taken` | `bool` | the select takes the operation's result where its condition holds |
| `other` | `Value` | the value the operation combines into it |
| `lanes` | `u32` | the lanes of its vector at the count planned, the loop's but where it sums runs of narrower lanes widened (`summed`) |
| `whole` | `Opcode` | the reduction the accumulator is, by which what its vector's lanes reduce to combines with what it held |
| `flip` | `u64` | the bits its vector holds each lane with flipped, zero but for a minimum or maximum of lanes kept as ones of the other signedness (`extremed`), whose lanes `reduce` reduces before the flip is undone |

### Hit

```mach
pub rec Hit {
    block: Block;
    args:  Slice[Value];
}
```

where a vector of the trip leaves for the scalar loop when a lane takes an exit: the block, none where the loop has
no exit, and what it is passed, the vector's index and each accumulator's vector before it

### Tested

```mach
pub rec Tested {
    lane:  Type;
    count: u32;
}
```

the lanes an exit's mask is tested at

### Slid

```mach
pub rec Slid {
    load:  usize;
    carry: usize;
    lanes: u32;
}
```

a load of the trip a level's loop forms, in place of loading it, from the vector its trip loads of another stream
of its array and the one the trip before loaded, by a slide (`mirl.ir.form`'s slide)

| Field | Type | |
| :--- | :--- | :--- |
| `load` | `usize` | the load, by its position among the trip's |
| `carry` | `usize` | the stream it is formed from, by its position among the level's carried streams |
| `lanes` | `u32` | how many elements that stream lies past it, fewer than the level's count, zero for the same elements |

### Carry

```mach
pub rec Carry {
    load:  usize;
    first: usize;
    lanes: u32;
}
```

a stream whose vector a level's loop loads on each trip and passes on to the next, for the loads slid from it

| Field | Type | |
| :--- | :--- | :--- |
| `load` | `usize` | its load, by its position among the trip's |
| `first` | `usize` | the slid load lying farthest below it, whose vector at the level's first trip, moved up by `lanes`, the loop is entered with in place of a vector of the trip before |
| `lanes` | `u32` | how many elements that load lies below it |

### Carrying

```mach
pub rec Carrying {
    carried: Slice[Carry];
    slid:    Slice[Slid];
    before:  Slice[Value];
}
```

what one trip of a level's loop carries: the level's carried streams, the loads it slides from them, and the vector
of each carried stream the trip before loaded, in their order. a body that carries nothing has no slid load

### Level

```mach
pub rec Level {
    count:   u32;
    steps:   Plan;
    accs:    std.collections.vector.Vector[Accumulator];
    length:  u64;
    once:    bool;
    carried: std.collections.vector.Vector[Carry];
    slid:    std.collections.vector.Vector[Slid];
}
```

one vector loop of the chain a lanewise loop runs its trips through, widest first

| Field | Type | |
| :--- | :--- | :--- |
| `count` | `u32` | its lanes |
| `steps` | `Plan` | the steps planned at that count |
| `accs` | `std.collections.vector.Vector[Accumulator]` | the accumulators, each at the lanes `plan` gave it at that count |
| `length` | `u64` | the instructions one of its trips takes (`mirl.opt.vectorise.price.vector_trip`) |
| `once` | `bool` | the level before it runs twice its count, so it runs at most one vector and needs no loop |
| `carried` | `std.collections.vector.Vector[Carry]` | the streams its loop carries from trip to trip (`mirl.opt.vectorise.slide`), read only where it has a loop |
| `slid` | `std.collections.vector.Vector[Slid]` | the loads it forms from them |

### Search

```mach
pub rec Search {
    head: Block;
    span: Span;
}
```

the search the pass extracted from a loop, as the run that takes it reads it: the search loop's header and the
values its stepping parameter takes, the span of the loop it was extracted from (`search.extract`)

| Field | Type | |
| :--- | :--- | :--- |
| `head` | `Block` | the search loop's header |
| `span` | `Span` | the values the loop's stepping parameter takes |

### Outcome

```mach
pub tag Outcome: u8 {
    kept;
    taken;
    undone;
}
```

what one attempt on a loop did: the loop taken, or else a search extracted from it (`search.extract`)

| Case | Payload | |
| :--- | :--- | :--- |
| `kept` |  | took nothing and changed nothing, and the run's analyses still hold |
| `taken` |  | took the loop or a search extracted from it, so the graph changed and the analyses are read again |
| `undone` |  | extracted a search the pass did not take and rewound it, leaving the function as it was, the run's analyses dropped and the loop's header noted so no search is extracted from it again |

## Functions

### read

```mach
pub fun read(s: *Step, k: usize) Source
```

operand `k` of a step, below its count

### further

```mach
pub fun further(best: *Reached, here: Reached)
```

keep the one of two that came further in `best`, `here` where they came as far

