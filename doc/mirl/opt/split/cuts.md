[mirl](../../README.md) / [opt](../README.md) / [split](README.md) / **cuts**

# mirl.opt.split.cuts

where the slots splitting takes apart are cut: at the cuts each slot's own accesses make, and at those a copy between
two of them carries from one slot to the other

a copy between two slots is made piece by piece only where both are cut alike over the bytes it moves. so each cut
strictly inside those bytes of one slot is a cut of the other at the same distance from the copy's start, and a cut
carried into a slot is carried on by every other copy that reaches it, until no copy has one side cut where the other
is not.

a cut is carried over a copy once, and a copy of `len` bytes has fewer than `len` places inside it, so the carrying
ends whatever cycle the copies make, in time and room no larger than the bytes of the copies added. a caller adds
only the copies a target moves in a few words, so that is linear in the copies, and no slot however long is cut more
often than such copies of it have bytes.

Source: [`src/opt/split/cuts.mach`](../../../../src/opt/split/cuts.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Cuts`](#cuts) | `rec` | the cuts of every slot |

| Functions | |
| :--- | :--- |
| [`init`](#init) | no slots, allocating from `a` |
| [`dnit`](#dnit) | give back what `c` holds, and not the cuts its slots were added with |
| [`add`](#add) | add a slot its own accesses cut at `own`, as the next number |
| [`of`](#of) | the cuts of slot `slot` in ascending order |
| [`forget`](#forget) | cut slot `slot` as its own accesses do alone |
| [`tied`](#tied) | the slot that stands for every slot copies tie to `slot`, one after another, the same for each of them |
| [`join`](#join) | add a copy of `len` bytes between slot `x` from its byte `at` and another slot `y` from its byte `there`, which of them is read being no matter |
| [`index`](#index) | the index of the cut at `at` among `cuts`, none where no cut is there |
| [`carry`](#carry) | carry every cut over every copy that reaches it, and make each slot's cuts those it has then |

---

## Types

### Cuts

```mach
pub rec Cuts {
    own:     std.collections.vector.Vector[Slice[u64]];
    slots:   std.collections.vector.Vector[Slice[u64]];
    ties:    std.collections.vector.Vector[u32];
    links:   std.collections.vector.Vector[Link];
    longest: u64;
    carried: std.collections.vector.Vector[Cut];
    found:   std.collections.set.Set[Cut];
    merged:  std.collections.vector.Vector[u64];
}
```

the cuts of every slot

| Field | Type | |
| :--- | :--- | :--- |
| `own` | `std.collections.vector.Vector[Slice[u64]]` | per slot, the cuts its own accesses make, in ascending order |
| `slots` | `std.collections.vector.Vector[Slice[u64]]` | per slot, all of its cuts, in ascending order |
| `ties` | `std.collections.vector.Vector[u32]` | per slot, one copies tie it to, itself for the one that stands for all of them |
| `links` | `std.collections.vector.Vector[Link]` | each copy between two slots, from both of its ends, by slot and first byte once carried |
| `longest` | `u64` | the bytes of the longest copy |
| `carried` | `std.collections.vector.Vector[Cut]` | the cuts copies carried in, in the order found and then by slot and byte |
| `found` | `std.collections.set.Set[Cut]` | the same cuts, to tell whether one was found before |
| `merged` | `std.collections.vector.Vector[u64]` | the cuts of every slot one was carried into, its own among them |

## Functions

### init

```mach
pub fun init(a: *std.allocator.Allocator) Cuts
```

no slots, allocating from `a`

### dnit

```mach
pub fun dnit(c: *Cuts)
```

give back what `c` holds, and not the cuts its slots were added with

### add

```mach
pub fun add(c: *Cuts, own: Slice[u64]) err[std.allocator.Error]
```

add a slot its own accesses cut at `own`, as the next number

| Parameter | |
| :--- | :--- |
| `c` | the cuts |
| `own` | its cuts in ascending order, which outlive `c` |
| **returns** | none, or why there was no room |

### of

```mach
pub fun of(c: *Cuts, slot: u32) Slice[u64]
```

the cuts of slot `slot` in ascending order

### forget

```mach
pub fun forget(c: *Cuts, slot: u32)
```

cut slot `slot` as its own accesses do alone

### tied

```mach
pub fun tied(c: *Cuts, slot: u32) u32
```

the slot that stands for every slot copies tie to `slot`, one after another, the same for each of them

### join

```mach
pub fun join(c: *Cuts, x: u32, at: u64, y: u32, there: u64, len: u64, carries: bool) err[std.allocator.Error]
```

add a copy of `len` bytes between slot `x` from its byte `at` and another slot `y` from its byte `there`, which of them
is read being no matter

| Parameter | |
| :--- | :--- |
| `c` | the cuts |
| `x` | one slot |
| `at` | the copy's first byte there |
| `y` | the other |
| `there` | the copy's first byte there |
| `len` | how many bytes it moves |
| `carries` | whether it carries cuts, rather than only tying the two |
| **returns** | none, or why there was no room |

### index

```mach
pub fun index(cuts: Slice[u64], at: u64) opt[u32]
```

the index of the cut at `at` among `cuts`, none where no cut is there

### carry

```mach
pub fun carry(c: *Cuts) res[bool, std.allocator.Error]
```

carry every cut over every copy that reaches it, and make each slot's cuts those it has then

| Parameter | |
| :--- | :--- |
| `c` | the cuts, every slot and copy added |
| **returns** | whether any slot has a cut its own accesses do not make, or why there was no room |

