[mirl](../README.md) / [base](README.md) / **fail**

# mirl.base.fail

the allocator's refusals: the one a failure of any type ends at, and the first of a sequence of releases

storage the allocator refused is the environment's failure whatever was being done, so a reader asks it of a failure
before anything else. `starved` answers for every error type by walking its declaration, so a case added to one is
read with no word of its own.

Source: [`src/base/fail.mach`](../../../src/base/fail.mach)

| Functions | |
| :--- | :--- |
| [`starved`](#starved) | the allocator's refusal a failure ends at, wherever in its chain it stands |
| [`keep`](#keep) | keep the first failure of a sequence |

---

## Functions

### starved

```mach
pub fun starved[E](e: E) opt[std.allocator.Error]
```

the allocator's refusal a failure ends at, wherever in its chain it stands

the case it holds is followed, and within a record each field, down to a refusal of the allocator's. what a failure
only refers to, by a pointer or a slice, is no part of its chain, so the walk ends where the types nested in `E` do.
masc's builder keeps no refusal of the allocator's of its own but words that storage ran out, so its refusal is read
by masc's own answer.

| Parameter | |
| :--- | :--- |
| `[E]` | the failure's type, a tag or a record |
| `e` | the failure |
| **returns** | the allocator's refusal, none for a failure that does not end at one |

### keep

```mach
pub fun keep(first: *err[std.allocator.Error], r: err[std.allocator.Error])
```

keep the first failure of a sequence

| Parameter | |
| :--- | :--- |
| `first` | the failure kept so far, ok while none has failed |
| `r` | the outcome of the next release |

