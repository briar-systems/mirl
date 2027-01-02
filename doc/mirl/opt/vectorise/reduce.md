[mirl](../../README.md) / [opt](../README.md) / [vectorise](README.md) / **reduce**

# mirl.opt.vectorise.reduce

recognise reductions and plan their accumulators

Source: [`src/opt/vectorise/reduce.mach`](../../../../src/opt/vectorise/reduce.mach)

Uses types from [`mirl.pass.refusal`](../../pass/refusal.md).

| Type | | |
| :--- | :--- | :--- |
| [`Summed`](#summed) | `rec` | how a widening sum is formed (`sum_route`) |

| Functions | |
| :--- | :--- |
| [`summing`](#summing) | whether an operation is a widening sum, `ext.sum.u` or `ext.sum.s` |
| [`sum_of`](#sum_of) | the widening sum of the kind of an extension |
| [`length_sum`](#length_sum) | the instructions widening sum `code` of `c` lanes of `from` into lanes of `to` takes packed, as the vector legalisation takes it: over the pieces of its result, each the sum of a piece of its operand (`units.price_regroups`) |
| [`sum_route`](#sum_route) | how widening sum `code` of `c` lanes of `from` into lanes of `to` is formed in the fewest instructions, none where no way is computed packed: by itself, or as the sum into a narrower integer, formed the same way, summed again into `to` |
| [`summed`](#summed-1) | the steps that form widening sum `code` of `s`, `c` lanes of `from`, into lanes of `to` (`sum_route`), answering the last, none where no way is computed packed |
| [`deferred`](#deferred) | whether the vector loop forms no step of its own for extension `i`: read only by the sum of an accumulator that chooses by no condition, which sums runs of the extension's operand widened into fewer lanes in its place where a way is computed packed (`sum_route`), since the accumulator's lanes are only ever summed |
| [`factors_of`](#factors_of) | the factors of multiply `i` of the latch where both are lanes of one narrower type extended one way, each extension read by nothing but the multiply, none for any other instruction |
| [`product_of`](#product_of) | the widening product a multiply `i` of the latch is formed as at `c` lanes, none where it is not one: a product of widened lanes (`factors_of`) that a unit computes packed (`served_step`) |
| [`dot_of`](#dot_of) | the widening product sum a multiply `i` of the latch is formed as at `c` lanes, none where it is not one: a product of widened lanes (`factors_of`) read only by the sum of an accumulator that chooses by no condition, whose lanes are only ever summed, so the sums of runs of adjacent products (`mul.sum.u`, `mul.sum.s`) stand for the products in fewer, wider lanes, where a unit computes that at the accumulator's own lane, the multiply's (`sum_served`) |
| [`factor`](#factor) | whether extension `i` is read only by a multiply formed as a widening product sum (`dot_of`) or a widening product (`product_of`), which reads the extension's operand in its place |
| [`factor_sources`](#factor_sources) | the operands of a product of widened lanes, multiply `i` (`factors_of`), into `srcs`: the operand of each extension it reads in its place, the lanes of the stepping parameter at the extensions' lane type where it reads that, and a constant narrowed to that type (`narrow_constant`), false where an operand is a value the vector loop does not hold |
| [`multiplied`](#multiplied) | the step of widening product `code` standing for multiply `i`, reading its factors in place of the extensions (`factor_sources`) |
| [`tallied`](#tallied) | the condition accumulator `a` counts, none where it counts none: it chooses by no condition and sums the zero extension of a condition of the trip (`condition_bits`), read by nothing else, as `n + ext.u(c)` |
| [`deferred_by`](#deferred_by) | whether accumulator `a` sums runs of the operand of extension `i` widened in the extension's place (`deferred`) |
| [`accumulators`](#accumulators) | the accumulators of the loop onto `into`: every header parameter but the index, false where one is not an accumulator, and where one is an i1, which no lane holds but as its byte (`held_of`) |

---

## Types

### Summed

```mach
pub rec Summed {
    width:  u32;
    length: u32;
}
```

how a widening sum is formed (`sum_route`)

| Field | Type | |
| :--- | :--- | :--- |
| `width` | `u32` | the bits of the integer it is summed into first, zero where it is formed itself |
| `length` | `u32` | the instructions all of it takes |

## Functions

### summing

```mach
pub fun summing(op: Opcode) bool
```

whether an operation is a widening sum, `ext.sum.u` or `ext.sum.s`

### sum_of

```mach
pub fun sum_of(kind: Opcode) Opcode
```

the widening sum of the kind of an extension

### length_sum

```mach
pub fun length_sum(x: *Run, code: Opcode, from: Type, to: Type, c: u32) res[opt[u32], mirl.pass.refusal.Error]
```

the instructions widening sum `code` of `c` lanes of `from` into lanes of `to` takes packed, as the vector
legalisation takes it: over the pieces of its result, each the sum of a piece of its operand
(`units.price_regroups`). none where the function's code does not compute it packed

### sum_route

```mach
pub fun sum_route(x: *Run, code: Opcode, from: Type, to: Type, c: u32, depth: u32) res[opt[Summed], mirl.pass.refusal.Error]
```

how widening sum `code` of `c` lanes of `from` into lanes of `to` is formed in the fewest instructions, none where no
way is computed packed: by itself, or as the sum into a narrower integer, formed the same way, summed again into
`to`. a sum of sums of runs is the sum of the runs joined. of ways as short, the sum itself comes first and then the
widest integer

### summed

```mach
pub fun summed(x: *Run, p: *Plan, code: Opcode, s: Source, from: Type, to: Type, c: u32, origin: Instruction) res[opt[u32], mirl.pass.refusal.Error]
```

the steps that form widening sum `code` of `s`, `c` lanes of `from`, into lanes of `to` (`sum_route`), answering
the last, none where no way is computed packed

### deferred

```mach
pub fun deferred(x: *Run, accs: *std.collections.vector.Vector[Accumulator], c: u32, i: Instruction) res[bool, mirl.pass.refusal.Error]
```

whether the vector loop forms no step of its own for extension `i`: read only by the sum of an accumulator that
chooses by no condition, which sums runs of the extension's operand widened into fewer lanes in its place where a
way is computed packed (`sum_route`), since the accumulator's lanes are only ever summed

### factors_of

```mach
pub fun factors_of(x: *Run, acc: *Accesses, i: Instruction) opt[Factors]
```

the factors of multiply `i` of the latch where both are lanes of one narrower type extended one way, each extension read
by nothing but the multiply, none for any other instruction

### product_of

```mach
pub fun product_of(x: *Run, acc: *Accesses, c: u32, i: Instruction) res[opt[Opcode], mirl.pass.refusal.Error]
```

the widening product a multiply `i` of the latch is formed as at `c` lanes, none where it is not one: a product of
widened lanes (`factors_of`) that a unit computes packed (`served_step`)

### dot_of

```mach
pub fun dot_of(x: *Run, acc: *Accesses, accs: *std.collections.vector.Vector[Accumulator], c: u32, i: Instruction) res[opt[Opcode], mirl.pass.refusal.Error]
```

the widening product sum a multiply `i` of the latch is formed as at `c` lanes, none where it is not one: a product
of widened lanes (`factors_of`) read only by the sum of an accumulator that chooses by no condition, whose lanes are
only ever summed, so the sums of runs of adjacent products (`mul.sum.u`, `mul.sum.s`) stand for the products in
fewer, wider lanes, where a unit computes that at the accumulator's own lane, the multiply's (`sum_served`). a sum
of products into a narrower lane extended after would wrap where the products' sum overflows it, so there is no
route through one

### factor

```mach
pub fun factor(x: *Run, acc: *Accesses, accs: *std.collections.vector.Vector[Accumulator], c: u32, i: Instruction) res[bool, mirl.pass.refusal.Error]
```

whether extension `i` is read only by a multiply formed as a widening product sum (`dot_of`) or a widening product
(`product_of`), which reads the extension's operand in its place

### factor_sources

```mach
pub fun factor_sources(x: *Run, n: u32, acc: *Accesses, p: *Plan, i: Instruction, srcs: *Source) res[bool, mirl.pass.refusal.Error]
```

the operands of a product of widened lanes, multiply `i` (`factors_of`), into `srcs`: the operand of each extension
it reads in its place, the lanes of the stepping parameter at the extensions' lane type where it reads that, and a
constant narrowed to that type (`narrow_constant`), false where an operand is a value the vector loop does not hold

### multiplied

```mach
pub fun multiplied(x: *Run, n: u32, acc: *Accesses, p: *Plan, c: u32, code: Opcode, i: Instruction) res[bool, mirl.pass.refusal.Error]
```

the step of widening product `code` standing for multiply `i`, reading its factors in place of the extensions
(`factor_sources`)

### tallied

```mach
pub fun tallied(x: *Run, acc: *Accesses, a: *Accumulator) opt[Value]
```

the condition accumulator `a` counts, none where it counts none: it chooses by no condition and sums the zero
extension of a condition of the trip (`condition_bits`), read by nothing else, as `n + ext.u(c)`

### deferred_by

```mach
pub fun deferred_by(x: *Run, a: *Accumulator, c: u32, i: Instruction) res[bool, mirl.pass.refusal.Error]
```

whether accumulator `a` sums runs of the operand of extension `i` widened in the extension's place (`deferred`)

### accumulators

```mach
pub fun accumulators(x: *Run, s: *Shape, acc: *Accesses, into: *std.collections.vector.Vector[Accumulator]) res[bool, mirl.pass.refusal.Error]
```

the accumulators of the loop onto `into`: every header parameter but the index, false where one is not an
accumulator, and where one is an i1, which no lane holds but as its byte (`held_of`). an accumulator is read by
nothing else of the latch, and is one of two. its latch reads it in an operation of the latch's that combines it with
one other value and that `mirl.transform.reduction.reduction_of` takes, and the branch back passes the operation's
result, read by nothing else. or the branch back passes a select, read by nothing else, of the parameter and either
that operation's result, read by nothing but the select, by a condition of the latch, an operation's or a loaded i1,
the operation an integer sum, or or exclusive or, whose identity zero leaves a value as it is, or a value a
comparison, read by nothing but the select, orders the integer parameter against, the select then keeping the greater
or the lesser of the two (`mirl.transform.reduction.extreme_of`)

