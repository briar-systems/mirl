[mirl](../../README.md) / [opt](../README.md) / [vectorise](README.md) / **shape**

# mirl.opt.vectorise.shape

Source: [`src/opt/vectorise/shape.mach`](../../../../src/opt/vectorise/shape.mach)

Uses types from [`mirl.pass.refusal`](../../pass/refusal.md).

| Functions | |
| :--- | :--- |
| [`frame_of`](#frame_of) | the frame of loop `n` where it passes every test of its shape but the chain of its trip: its count, its step, its one latch, its header and the one edge entering it |
| [`framed`](#framed) | the frame of loop `n`, whose header counts its trips as `ct` states, whether or not it holds another loop |
| [`shape_of`](#shape_of) | the shape of loop `n` where it is one the pass may take |
| [`shaped`](#shaped) | the shape of loop `n` of frame `f`, its trip the blocks and the exits given |
| [`in_trip`](#in_trip) | whether block `k` is one of the trip's |
| [`exiting`](#exiting) | whether instruction `i` is one of the trip's exit branches |
| [`entering_of`](#entering_of) | the edge into loop `n`'s header from outside it, none where there is not exactly one |
| [`placement`](#placement) | the outermost loop around loop `n`, `n` included, that defines none of `values`, every loop from `n` out to it entered by one edge: a computation of them made ahead of that loop's edge in runs once where it would run on every entry of `n` |
| [`deeper`](#deeper) | of two loops around the loop taken, the one deeper in the nest, which the other holds or is |
| [`address_bits`](#address_bits) | the width of an address in a space, none where the target states none |
| [`width_of`](#width_of) | the width of address `v`, none where it is none or the target states none (`address_bits`) |
| [`pointer_wide`](#pointer_wide) | whether the stepping parameter is as wide as an address in the space of a stream's base, the word the guard reads addresses at, which a loop of a narrower counter is refused for |
| [`comparison_of`](#comparison_of) | whether value `v` is the result of a comparison |
| [`combines`](#combines) | whether instruction `i` of the trip combines conditions (`condition_bits`), an operation the vector loop carries |
| [`accesses`](#accesses) | the trip's accesses onto `into`, false where it holds anything but them, their element addresses and the operations computing the indices, operations the vector loop may carry (`carried_op`), the step, the exits and the branch back |
| [`fixed_of`](#fixed_of) | the values the stepping parameter takes where the start the edge from outside passes and the bound are constants, as `span_of` bounds them, none otherwise |
| [`public_tests`](#public_tests) | whether every value a branch the pass makes reads is public: the start, the limit, and each base and term of every stream |

---

## Functions

### frame_of

```mach
pub fun frame_of(x: *Run, ind: *Inductions, n: u32) opt[Frame]
```

the frame of loop `n` where it passes every test of its shape but the chain of its trip: its count, its step, its
one latch, its header and the one edge entering it. joining the blocks of its trip (`straighten`) changes none of
them, so a loop failing one is left as it is

### framed

```mach
pub fun framed(x: *Run, ind: *Inductions, n: u32, ct: Counted) opt[Frame]
```

the frame of loop `n`, whose header counts its trips as `ct` states, whether or not it holds another loop

### shape_of

```mach
pub fun shape_of(x: *Run, ind: *Inductions, n: u32) opt[Shape]
```

the shape of loop `n` where it is one the pass may take

### shaped

```mach
pub fun shaped(x: *Run, n: u32, f: Frame, trip: std.collections.vector.Vector[Block], exits: std.collections.vector.Vector[Exit]) Shape
```

the shape of loop `n` of frame `f`, its trip the blocks and the exits given

### in_trip

```mach
pub fun in_trip(s: *Shape, k: Block) bool
```

whether block `k` is one of the trip's

### exiting

```mach
pub fun exiting(s: *Shape, i: Instruction) bool
```

whether instruction `i` is one of the trip's exit branches

### entering_of

```mach
pub fun entering_of(x: *Run, n: u32) opt[Entry]
```

the edge into loop `n`'s header from outside it, none where there is not exactly one

### placement

```mach
pub fun placement(x: *Run, n: u32, values: Slice[Value]) u32
```

the outermost loop around loop `n`, `n` included, that defines none of `values`, every loop from `n` out to it
entered by one edge: a computation of them made ahead of that loop's edge in runs once where it would run on every
entry of `n`

### deeper

```mach
pub fun deeper(x: *Run, a: u32, b: u32) u32
```

of two loops around the loop taken, the one deeper in the nest, which the other holds or is

### address_bits

```mach
pub fun address_bits(x: *Run, space: u32) opt[u32]
```

the width of an address in a space, none where the target states none

### width_of

```mach
pub fun width_of(x: *Run, v: Value) opt[u32]
```

the width of address `v`, none where it is none or the target states none (`address_bits`)

### pointer_wide

```mach
pub fun pointer_wide(x: *Run, s: *Shape, base: Value) bool
```

whether the stepping parameter is as wide as an address in the space of a stream's base, the word the guard reads
addresses at, which a loop of a narrower counter is refused for

### comparison_of

```mach
pub fun comparison_of(x: *Run, v: Value) bool
```

whether value `v` is the result of a comparison

### combines

```mach
pub fun combines(x: *Run, acc: *Accesses, i: Instruction) bool
```

whether instruction `i` of the trip combines conditions (`condition_bits`), an operation the vector loop carries

### accesses

```mach
pub fun accesses(x: *Run, n: u32, s: *Shape, into: *Accesses) res[bool, mirl.pass.refusal.Error]
```

the trip's accesses onto `into`, false where it holds anything but them, their element addresses and the
operations computing the indices, operations the vector loop may carry (`carried_op`), the step, the exits and the
branch back. every exit's condition is an operation it carries. the loop's remark names the instruction it is refused at

### fixed_of

```mach
pub fun fixed_of(x: *Run, s: *Shape) opt[Span]
```

the values the stepping parameter takes where the start the edge from outside passes and the bound are constants,
as `span_of` bounds them, none otherwise. a closed test of a constant is a strict one by now (`mirl.opt.recount`),
but where its limit is the last number of its order and it never fails

### public_tests

```mach
pub fun public_tests(x: *Run, s: *Shape, acc: *Accesses) bool
```

whether every value a branch the pass makes reads is public: the start, the limit, and each base and term of every
stream

