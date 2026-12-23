[mirl](../../README.md) / [opt](../README.md) / [vectorise](README.md) / **pairs**

# mirl.opt.vectorise.pairs

the pairs of accesses whose order a vector trip changes. a vector trip makes every load, then every store, each for
all its lanes at once, so an access of one lane may come before one an earlier trip made. two loads never mind. each
other pair is settled here: by what is known of the two streams, by the count of a level, or by a test ahead of the
loop (doc/analysis/vectorise.md)

Source: [`src/opt/vectorise/pairs.mach`](../../../../src/opt/vectorise/pairs.mach)

Uses types from [`mirl.pass.refusal`](../../pass/refusal.md).

| Functions | |
| :--- | :--- |
| [`access`](#access) | access `k` of the trip, the loads and then the stores |
| [`pairs_of`](#pairs_of) | every pair of accesses of the trip a vector trip may make out of order, in the order of their second and then their first |
| [`guarded`](#guarded) | whether a pair is tested ahead of the loop |
| [`unstored`](#unstored) | whether load `k` shares no byte with any store of the loop on any two trips once its vectors run (`clear`) |
| [`crossed`](#crossed) | whether a vector trip of `count` lanes gives other results than its trips for a pair a constant distance apart (`mirl.transform.overlap.past_known`) |
| [`guard`](#guard) | the test of a guarded pair, made ahead of the loops whose entries fix what it reads, each stream's origin made before |
| [`cost`](#cost) | what a pair's test costs, in instructions of the loop's work |

---

## Functions

### access

```mach
pub fun access(acc: *Accesses, k: usize) *Access
```

access `k` of the trip, the loads and then the stores

| Parameter | |
| :--- | :--- |
| `acc` | the trip's accesses |
| `k` | its position |
| **returns** | the access |

### pairs_of

```mach
pub fun pairs_of(x: *Run, s: *Shape, acc: *Accesses) res[std.collections.vector.Vector[Pair], mirl.pass.refusal.Error]
```

every pair of accesses of the trip a vector trip may make out of order, in the order of their second and then their
first

| Parameter | |
| :--- | :--- |
| `x` | the run |
| `s` | the loop's shape |
| `acc` | its accesses |
| **returns** | the pairs, or why the list could not grow |

### guarded

```mach
pub fun guarded(p: *Pair) bool
```

whether a pair is tested ahead of the loop

| Parameter | |
| :--- | :--- |
| `p` | the pair |
| **returns** | whether nothing known before the loop runs settles it |

### unstored

```mach
pub fun unstored(pairs: *std.collections.vector.Vector[Pair], k: usize) bool
```

whether load `k` shares no byte with any store of the loop on any two trips once its vectors run (`clear`)

| Parameter | |
| :--- | :--- |
| `pairs` | the loop's pairs |
| `k` | the load, by its position |
| **returns** | whether every pair holding it is clear |

### crossed

```mach
pub fun crossed(p: *Pair, count: u32, bits: u32) bool
```

whether a vector trip of `count` lanes gives other results than its trips for a pair a constant distance apart
(`mirl.transform.overlap.past_known`)

| Parameter | |
| :--- | :--- |
| `p` | the pair |
| `count` | the lanes |
| `bits` | the width of an address |
| **returns** | whether it does, false for a pair at no known distance |

### guard

```mach
pub fun guard(x: *Run, st: *Site, s: *Shape, n: u32, acc: *Accesses, p: *Pair, count: u32) res[Value, mirl.pass.refusal.Error]
```

the test of a guarded pair, made ahead of the loops whose entries fix what it reads, each stream's origin made before

| Parameter | |
| :--- | :--- |
| `x` | the run |
| `st` | the site |
| `s` | the loop's shape |
| `n` | the loop |
| `acc` | its accesses |
| `p` | the pair (`guarded`) |
| `count` | the lanes of the widest level, whose test settles every narrower one |
| **returns** | a condition true where the loop's vectors would give other results than its trips |

### cost

```mach
pub fun cost(p: *Pair) u64
```

what a pair's test costs, in instructions of the loop's work

| Parameter | |
| :--- | :--- |
| `p` | the pair |
| **returns** | the cost, zero for a pair with no test |

