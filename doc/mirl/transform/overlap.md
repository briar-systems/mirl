[mirl](../README.md) / [transform](README.md) / **overlap**

# mirl.transform.overlap

emit overlap checks and publish only proofs that cover all iterations

Source: [`src/transform/overlap.mach`](../../../src/transform/overlap.mach)

Uses types from [`mirl.pass.cache`](../pass/cache.md), [`mirl.pass.refusal`](../pass/refusal.md).

| Type | | |
| :--- | :--- | :--- |
| [`Run`](#run) | `rec` | a run of bytes a guard tests, and the accesses it stands for |
| [`Span`](#span) | `rec` | how far a run moves: `count` strides of `stride` bytes |
| [`Count`](#count) | `rec` | a count of strides, a number of the word type formed in the guard, and the condition that forming it wrapped the word, none where it is one difference of the ends of a range it runs over |
| [`Claim`](#claim) | `rec` | what a guard tests: each run of one side against each run of the other, so every access of a run of the first shares no byte with every access of a run of the second |
| [`Stand`](#stand) | `rec` | where a guard stands, which `prove` reads to hold the writer to coverage |

| Functions | |
| :--- | :--- |
| [`number`](#number) | an address read as a number of the word type |
| [`past_at`](#past_at) | whether destination `to` lies past source `from` by between one byte and `bytes` less one, both numbers of the word type (`number`) |
| [`past`](#past) | whether address `to` lies past address `from` by between one byte and `bytes` less one (`past_at`) |
| [`meets`](#meets) | whether the bytes from `a` up to `a_end` and those from `b` up to `b_end` share one, all four numbers of the word type, each run at least one byte long and their lengths together no more than the word's range (`long`) |
| [`paced`](#paced) | whether the bytes two arrays walked in step hold over `trips` elements share one, each element right after the one before it |
| [`past_known`](#past_known) | whether a destination `apart` bytes above a source, at a width of `bits`, lies past it by between one byte and `bytes` less one, the case `past` tests for, decided for numbers known before the loop runs |
| [`exact`](#exact) | the count `v`, the difference of the least and greatest of a range, which never wraps where the range is not empty |
| [`plus`](#plus) | the sum of two counts, wrapped where either did or their sum does |
| [`times`](#times) | count `a` times `by`, a number of the word type read unsigned, wrapped where `a` did or the product does |
| [`test`](#test) | whether any run of any claim's first side shares a byte with a run of its second, or any run is too long to test (`long`), the condition a guard enters the copy it leaves as it was on |
| [`stand`](#stand-1) | where a guard stands (`Stand`), read from the loops of the graph its blocks are final in |
| [`prove`](#prove) | record what the claims a guard tested (`test`) prove, once the guard's blocks are final |
| [`version`](#version) | install the branch after the caller has emitted its fault-ordered inputs |

---

## Types

### Run

```mach
pub rec Run {
    start: Value;
    span:  opt[Span];
    size:  u64;
    of:    Slice[Instruction];
}
```

a run of bytes a guard tests, and the accesses it stands for. the guard forms the byte past its last itself (`ends`),
so no run states a length that wrapped the word

| Field | Type | |
| :--- | :--- | :--- |
| `start` | `Value` | its first byte, a number of the word type formed in the guard |
| `span` | `opt[Span]` | how far it moves, none where it stays |
| `size` | `u64` | the bytes it covers wherever it has moved to |
| `of` | `Slice[Instruction]` | the accesses whose every byte it covers, on every trip of the loops between the guard and the accesses |

### Span

```mach
pub rec Span {
    count:  Count;
    stride: u64;
}
```

how far a run moves: `count` strides of `stride` bytes

### Count

```mach
pub rec Count {
    value:   Value;
    wrapped: opt[Value];
}
```

a count of strides, a number of the word type formed in the guard, and the condition that forming it wrapped the
word, none where it is one difference of the ends of a range it runs over. a count of sums and products is formed
through `plus` and `times`, so a count that wrapped to a small one is refused with the run (`long`)

### Claim

```mach
pub rec Claim {
    firsts:  Slice[Run];
    seconds: Slice[Run];
}
```

what a guard tests: each run of one side against each run of the other, so every access of a run of the first shares
no byte with every access of a run of the second

| Field | Type | |
| :--- | :--- | :--- |
| `firsts` | `Slice[Run]` | the runs of the first side |
| `seconds` | `Slice[Run]` | the runs of the second |

### Stand

```mach
pub rec Stand {
    l:      *Loops;
    around: opt[u32];
    guard:  Block;
    entry:  Block;
}
```

where a guard stands, which `prove` reads to hold the writer to coverage

| Field | Type | |
| :--- | :--- | :--- |
| `l` | `*Loops` | the loops of the graph the guard's blocks are final in |
| `around` | `opt[u32]` | the innermost of them that holds the guard, none where none does |
| `guard` | `Block` | the block the guard's runs are formed in, which they read nothing of but its own pure operations, its loads and what stands outside it |
| `entry` | `Block` | the block the guard's taken edge enters, the proof's entry |

## Functions

### number

```mach
pub fun number(st: *Site, word: Type, address: Value) Value
```

an address read as a number of the word type

| Parameter | |
| :--- | :--- |
| `st` | the site |
| `word` | an integer as wide as an address |
| `address` | the address |
| **returns** | the number |

### past_at

```mach
pub fun past_at(st: *Site, word: Type, to: Value, from: Value, bytes: Value) res[Value, mirl.pass.refusal.Error]
```

whether destination `to` lies past source `from` by between one byte and `bytes` less one, both numbers of the word
type (`number`)

| Parameter | |
| :--- | :--- |
| `st` | the site |
| `word` | the word type |
| `to` | the destination's number |
| `from` | the source's number |
| `bytes` | the length |
| **returns** | the condition, true where it does |

### past

```mach
pub fun past(st: *Site, word: Type, to: Value, from: Value, bytes: Value) res[Value, mirl.pass.refusal.Error]
```

whether address `to` lies past address `from` by between one byte and `bytes` less one (`past_at`)

| Parameter | |
| :--- | :--- |
| `st` | the site |
| `word` | the word type |
| `to` | the destination |
| `from` | the source |
| `bytes` | the length, of the word type |
| **returns** | the condition, true where it does |

### meets

```mach
pub fun meets(st: *Site, word: Type, a: Value, a_end: Value, b: Value, b_end: Value) res[Value, mirl.pass.refusal.Error]
```

whether the bytes from `a` up to `a_end` and those from `b` up to `b_end` share one, all four numbers of the word
type, each run at least one byte long and their lengths together no more than the word's range (`long`)

| Parameter | |
| :--- | :--- |
| `st` | the site |
| `word` | the word type |
| `a` | the first run's start |
| `a_end` | the byte past its last |
| `b` | the second run's start |
| `b_end` | the byte past its last |
| **returns** | the condition, true where they share a byte |

### paced

```mach
pub fun paced(st: *Site, word: Type, trips: Value, a: Value, a_size: u64, b: Value, b_size: u64) res[Value, mirl.pass.refusal.Error]
```

whether the bytes two arrays walked in step hold over `trips` elements share one, each element right after the one
before it. the two lengths are one count of elements, so one compare tells that together they wrap the word, which
answers that they meet

| Parameter | |
| :--- | :--- |
| `st` | the site |
| `word` | the word type |
| `trips` | the elements each walks, at least one, a number of the word type |
| `a` | the first array's start, a number |
| `a_size` | the bytes of its element |
| `b` | the second array's start, a number |
| `b_size` | the bytes of its element |
| **returns** | the condition, true where they share a byte |

### past_known

```mach
pub fun past_known(apart: u64, bytes: u64, bits: u32) bool
```

whether a destination `apart` bytes above a source, at a width of `bits`, lies past it by between one byte and
`bytes` less one, the case `past` tests for, decided for numbers known before the loop runs

### exact

```mach
pub fun exact(v: Value) Count
```

the count `v`, the difference of the least and greatest of a range, which never wraps where the range is not empty

### plus

```mach
pub fun plus(st: *Site, a: Count, b: Count) Count
```

the sum of two counts, wrapped where either did or their sum does

### times

```mach
pub fun times(st: *Site, a: Count, by: Value) Count
```

count `a` times `by`, a number of the word type read unsigned, wrapped where `a` did or the product does

### test

```mach
pub fun test(st: *Site, word: Type, claims: Slice[Claim]) res[Value, mirl.pass.refusal.Error]
```

whether any run of any claim's first side shares a byte with a run of its second, or any run is too long to test
(`long`), the condition a guard enters the copy it leaves as it was on

| Parameter | |
| :--- | :--- |
| `st` | the site, at the guard |
| `word` | the word type |
| `claims` | the claims, at least one with a run on each side |
| **returns** | the condition, true where two runs share a byte |

### stand

```mach
pub fun stand(c: *mirl.pass.cache.Cache, f: Function, guard: Block, entry: Block) res[Stand, mirl.pass.refusal.Error]
```

where a guard stands (`Stand`), read from the loops of the graph its blocks are final in

| Parameter | |
| :--- | :--- |
| `c` | the cache |
| `f` | the function |
| `guard` | the block the guard's runs are formed in |
| `entry` | the block the guard's taken edge enters |

### prove

```mach
pub fun prove(m: *Module, f: Function, s: *Stand, claims: Slice[Claim]) res[u32, mirl.pass.refusal.Error]
```

record what the claims a guard tested (`test`) prove, once the guard's blocks are final. two runs are apart on every
trip of every loop around the guard where no loop holds it, or where one of the two is one run on every trip of the
outermost that does, so the test of any one trip holds that run apart from the other's of each trip. a claim one side
of which is all such runs is one proof. any other is up to two, that side's such runs against the whole of the other,
which hold every pair the test proved. a pair of runs that both change, or that finds the body's table full, is
recorded as nothing, which leaves its accesses held apart by nothing, as is sound

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `f` | the function |
| `s` | where the guard stands |
| `claims` | the claims it tested |
| **returns** | how many proofs it recorded, or why the body refused an edit |

### version

```mach
pub fun version(st: *Site, c: *mirl.pass.cache.Cache, word: Type, enter: Instruction, start: Block, tests: Block, slow: Branch, fast: Branch, claims: Slice[Claim]) err[mirl.pass.refusal.Error]
```

install the branch after the caller has emitted its fault-ordered inputs

