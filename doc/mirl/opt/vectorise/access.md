[mirl](../../README.md) / [opt](../README.md) / [vectorise](README.md) / **access**

# mirl.opt.vectorise.access

stream indices, distance tests and entry guards

Source: [`src/opt/vectorise/access.mach`](../../../../src/opt/vectorise/access.mach)

Uses types from [`mirl.pass.refusal`](../../pass/refusal.md).

| Functions | |
| :--- | :--- |
| [`jump`](#jump) | end the block the builder is at in a branch to a block, passing arguments |
| [`fork`](#fork) | end the block the builder is at in a branch on a condition |
| [`element`](#element) | the scalar address at the first trip of an access |
| [`start_number`](#start_number) | the number of the first byte of a stream for a whole-run overlap test |
| [`ahead`](#ahead) | point the builder ahead of the edge into loop `at`: the edge `s` states for the loop taken, read before it moves |
| [`alike`](#alike) | whether two streams walk one array alike: of one base address, element type and stride, their indices of the same terms, so they lie a constant number of elements apart on every trip |
| [`adjust`](#adjust) | make a stream's invariant index (`partial` of no term skipped) |
| [`tested`](#tested) | the distance test of a stored stream against another (`overlap.past_at`) |
| [`settle`](#settle) | make the bound of a shape, one past the limit of a closed test, ahead of the outermost loop that defines no limit |
| [`entry`](#entry) | the entry of the loop: a block in place of the edge from outside, which tests that a trip runs and branches to `taken`, passing it nothing, or to the header as before, passing `starts`, what the edge passed |
| [`trips`](#trips) | the trips of a loop that runs at least one, as an unsigned count of the stepping parameter's width, zero for a closed test every number passes |

---

## Functions

### jump

```mach
pub fun jump(st: *Site, to: Block, arguments: Slice[Value])
```

end the block the builder is at in a branch to a block, passing arguments

### fork

```mach
pub fun fork(st: *Site, condition: Value, yes: Block, yes_args: Slice[Value], no: Block, no_args: Slice[Value])
```

end the block the builder is at in a branch on a condition

### element

```mach
pub fun element(st: *Site, s: Stream, at: Value) Value
```

the scalar address at the first trip of an access. neither a partial index nor another stream's index is a
displacement the base is known to admit

| Parameter | |
| :--- | :--- |
| `st` | the site |
| `s` | the stream |
| `at` | the stepping parameter |
| **returns** | the element address |

### start_number

```mach
pub fun start_number(st: *Site, s: *Shape, a: *Stream) res[Value, mirl.pass.refusal.Error]
```

the number of the first byte of a stream for a whole-run overlap test

| Parameter | |
| :--- | :--- |
| `st` | the site |
| `s` | the loop's shape |
| `a` | the stream |
| **returns** | the number, or why it could not be made |

### ahead

```mach
pub fun ahead(x: *Run, st: *Site, s: *Shape, n: u32, at: u32) err[mirl.pass.refusal.Error]
```

point the builder ahead of the edge into loop `at`: the edge `s` states for the loop taken, read before it moves

### alike

```mach
pub fun alike(x: *Run, a: *Stream, b: *Stream) res[bool, mirl.pass.refusal.Error]
```

whether two streams walk one array alike: of one base address, element type and stride, their indices of the same
terms, so they lie a constant number of elements apart on every trip

### adjust

```mach
pub fun adjust(x: *Run, st: *Site, s: *Shape, n: u32, a: *Stream) err[mirl.pass.refusal.Error]
```

make a stream's invariant index (`partial` of no term skipped)

| Parameter | |
| :--- | :--- |
| `x` | the run |
| `st` | the site |
| `s` | the loop's shape |
| `n` | the loop |
| `a` | the stream to prepare |

### tested

```mach
pub fun tested(x: *Run, st: *Site, s: *Shape, n: u32, to: *Stream, from: *Stream, also: u32, bytes: opt[u64], back: u64) res[Value, mirl.pass.refusal.Error]
```

the distance test of a stored stream against another (`overlap.past_at`). compare the numbers at their partial
indices ahead of the deeper of their two loops and of `also`, a loop the caller's other operands fix

| Parameter | |
| :--- | :--- |
| `x` | the run |
| `st` | the site |
| `s` | the loop's shape |
| `n` | the loop |
| `to` | the stored stream |
| `from` | the other |
| `also` | a loop the test stands inside too |
| `bytes` | the length tested, none for the bytes the loop stores over all its trips |
| `back` | how many bytes below `from` a store may not lie less than, zero for none |
| **returns** | a condition true where `to` lies past `from` by less than the length, or below it by less than `back` |

### settle

```mach
pub fun settle(x: *Run, st: *Site, s: *Shape, n: u32) err[mirl.pass.refusal.Error]
```

make the bound of a shape, one past the limit of a closed test, ahead of the outermost loop that defines no limit.
where the limit is the last number of its order the bound is the first one, the loop never leaves by its test, and
the vectors run up to that bound, from which the header, entered with it, tests as it always did

### entry

```mach
pub fun entry(x: *Run, st: *Site, s: *Shape, taken: Block, starts: Slice[Value], sure: bool) err[mirl.pass.refusal.Error]
```

the entry of the loop: a block in place of the edge from outside, which tests that a trip runs and branches to
`taken`, passing it nothing, or to the header as before, passing `starts`, what the edge passed. where a trip is
`sure` to run, it enters `taken` with no test. the builder is left at the end of `taken`

### trips

```mach
pub fun trips(st: *Site, s: *Shape) Value
```

the trips of a loop that runs at least one, as an unsigned count of the stepping parameter's width, zero for a closed
test every number passes

