[mirl](../../README.md) / [opt](../README.md) / [vectorise](README.md) / **access**

# mirl.opt.vectorise.access

stream origins, distance tests and entry guards

Source: [`src/opt/vectorise/access.mach`](../../../../src/opt/vectorise/access.mach)

Uses types from [`mirl.pass.refusal`](../../pass/refusal.md).

| Functions | |
| :--- | :--- |
| [`jump`](#jump) | end the block the builder is at in a branch to a block, passing arguments |
| [`fork`](#fork) | end the block the builder is at in a branch on a condition |
| [`element`](#element) | the element address of a stream at trip `at`, its origin indexed by it, past it by its shift where it has one |
| [`ahead`](#ahead) | point the builder ahead of the edge into loop `at`: the edge `s` states for the loop taken, read before it moves |
| [`alike`](#alike) | whether two streams walk one array alike: of one base address, element type and stride, their indices of the same terms, so they lie a constant number of elements apart on every trip |
| [`shared`](#shared) | take as stream `a`'s origin the origin of an earlier stream of `streams` it walks alike with (`alike`), which made its own, `a` shifted by the bytes it lies past it: a run of streams of one array at offsets, as a search's chain of byte compares reads, holds one address, and each access is the shared element address plus a constant, which a target's addressing folds |
| [`adjust`](#adjust) | make a stream's origin (`partial` of no term skipped) |
| [`tested`](#tested) | the overlap test of a stored stream against a loaded one (`overlap.past`), of the addresses `partial` makes of each against the other, made ahead of the deeper of their two loops and of `also`, a loop the caller's other operands fix |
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

the element address of a stream at trip `at`, its origin indexed by it, past it by its shift where it has one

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

### shared

```mach
pub fun shared(x: *Run, st: *Site, s: *Shape, streams: Slice[*Stream], a: *Stream) res[bool, mirl.pass.refusal.Error]
```

take as stream `a`'s origin the origin of an earlier stream of `streams` it walks alike with (`alike`), which made
its own, `a` shifted by the bytes it lies past it: a run of streams of one array at offsets, as a search's chain of
byte compares reads, holds one address, and each access is the shared element address plus a constant, which a
target's addressing folds. answers whether it found one

### adjust

```mach
pub fun adjust(x: *Run, st: *Site, s: *Shape, n: u32, a: *Stream) err[mirl.pass.refusal.Error]
```

make a stream's origin (`partial` of no term skipped)

### tested

```mach
pub fun tested(x: *Run, st: *Site, s: *Shape, n: u32, to: *Stream, from: *Stream, also: u32, bytes: opt[u64], back: u64) res[Value, mirl.pass.refusal.Error]
```

the overlap test of a stored stream against a loaded one (`overlap.past`), of the addresses `partial` makes of each
against the other, made ahead of the deeper of their two loops and of `also`, a loop the caller's other operands fix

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

