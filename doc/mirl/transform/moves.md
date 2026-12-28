[mirl](../README.md) / [transform](README.md) / **moves**

# mirl.transform.moves

select widths for copies and fills

Source: [`src/transform/moves.mach`](../../../src/transform/moves.mach)

| Functions | |
| :--- | :--- |
| [`step`](#step) | the width of the next access of a run: the widest power of two at most the word that the alignment of the run's address admits and the bytes left hold |
| [`aligned_at`](#aligned_at) | the alignment an access at an offset from an aligned address may assume |
| [`count`](#count) | how many accesses a run of bytes takes in word moves |
| [`in_words`](#in_words) | whether a copy or fill of a run is made in word moves rather than as one bulk operation |
| [`overlaps`](#overlaps) | whether a target's copies and fills of a length not known are moved by overlapping units (mirl.legal.bulk): it addresses memory physically, carries out a misaligned access and has a word of at least two bytes |

---

## Functions

### step

```mach
pub fun step(left: u64, align: u64, word: u64) u64
```

the width of the next access of a run: the widest power of two at most the
word that the alignment of the run's address admits and the bytes left hold

| Parameter | |
| :--- | :--- |
| `left` | the bytes left to move, at least one |
| `align` | the alignment of the address the access starts at |
| `word` | the widest access, in bytes, a power of two |

### aligned_at

```mach
pub fun aligned_at(align: u64, offset: u64) u64
```

the alignment an access at an offset from an aligned address may assume

| Parameter | |
| :--- | :--- |
| `align` | the alignment of the address, a power of two |
| `offset` | the bytes past it |
| **returns** | the alignment of the address at the offset, at most align |

### count

```mach
pub fun count(size: u64, align: u64, at: u64, word: u64) u64
```

how many accesses a run of bytes takes in word moves

| Parameter | |
| :--- | :--- |
| `size` | the bytes |
| `align` | the alignment of the address the run is an offset from |
| `at` | the run's start past that address, so a run that starts at an odd byte is moved in whole words past it |
| `word` | the widest access, in bytes |

### in_words

```mach
pub fun in_words(caps: *Capabilities, size: u64, align: u64, at: u64, word: u64) bool
```

whether a copy or fill of a run is made in word moves rather than as one
bulk operation

| Parameter | |
| :--- | :--- |
| `caps` | the target's capabilities |
| `size` | the bytes |
| `align` | the alignment of the address the run is an offset from |
| `at` | the run's start past that address |
| `word` | the widest access, in bytes |

### overlaps

```mach
pub fun overlaps(t: *Target) bool
```

whether a target's copies and fills of a length not known are moved by overlapping units (mirl.legal.bulk): it
addresses memory physically, carries out a misaligned access and has a word of at least two bytes

