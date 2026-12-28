[mirl](../../README.md) / [opt](../README.md) / [unroll](README.md) / **counted**

# mirl.opt.unroll.counted

what the forms of the unroller, the lane pass and the removal of idle loops read of a counted loop
(`mirl.pass.analysis.induction`): the relation it stays under, whether its test leaves at a value, its bound as the
loop stands, and a number at the width of its stepping parameter (doc/analysis/unroll.md)

Source: [`src/opt/unroll/counted.mach`](../../../../src/opt/unroll/counted.mach)

Uses types from [`mirl.transform.region`](../../transform/region.md).

| Type | | |
| :--- | :--- | :--- |
| [`Stay`](#stay) | `tag` | the relation a counted loop stays under, read with its stepping parameter on the left |

| Functions | |
| :--- | :--- |
| [`stay_of`](#stay_of) | the relation a counted loop stays under: its compare read with the stepping parameter on the left, and negated when the loop leaves on it |
| [`leaves`](#leaves) | whether a counted loop's test leaves it where the stepping operand and the bound are these numbers |
| [`standing`](#standing) | a loop's count with its bound read off the compare its header branches on as the loop stands |
| [`steps`](#steps) | a constant step taken a number of times, as one constant of the step's type |
| [`wrapped`](#wrapped) | a number at a width, the bits above it clear |

---

## Types

### Stay

```mach
pub tag Stay: u8 {
    unequal;
    below;
    above;
}
```

the relation a counted loop stays under, read with its stepping parameter on the left

| Case | Payload | |
| :--- | :--- | :--- |
| `unequal` |  | it stays while the parameter differs from the bound |
| `below` |  | it stays while the parameter lies below the bound |
| `above` |  | it stays while the parameter lies above the bound |

## Functions

### stay_of

```mach
pub fun stay_of(ct: Counted) opt[Stay]
```

the relation a counted loop stays under: its compare read with the stepping parameter on the left, and negated when
the loop leaves on it

| Parameter | |
| :--- | :--- |
| `ct` | the loop's count |
| **returns** | the relation, none for a compare that states none of them |

### leaves

```mach
pub fun leaves(ct: Counted, at: u64, bound: u64, w: u32) bool
```

whether a counted loop's test leaves it where the stepping operand and the bound are these numbers

| Parameter | |
| :--- | :--- |
| `ct` | the loop's count |
| `at` | the stepping operand |
| `bound` | the bound |
| `w` | the width of both, at most 64 |
| **returns** | whether it does |

### standing

```mach
pub fun standing(x: *mirl.transform.region.Run, head: Block, ct: Counted) opt[Counted]
```

a loop's count with its bound read off the compare its header branches on as the loop stands. the analysis was read
before the pass copied earlier loops, which may have routed the bound through a parameter, so every form reads the
bound here before it trusts it

| Parameter | |
| :--- | :--- |
| `x` | the run over the function |
| `head` | the loop's header |
| `ct` | the count the induction analysis read |
| **returns** | the count with its bound as it stands, none where the header does not end in a branch on a compare of two values, or where the bound is secret, as every form branches on it |

### steps

```mach
pub fun steps(code: u32, by: i64, times: u64, bits: u32) opt[u64]
```

a constant step taken a number of times, as one constant of the step's type

| Parameter | |
| :--- | :--- |
| `code` | the opcode that adds the step |
| `by` | the step, as signed |
| `times` | how many times it is taken |
| `bits` | the width of its type |
| **returns** | the steps' sum at that width, none for a `ptr.add` whose sum the width does not hold as signed: its count is extended to the pointer's width before it is added, so steps that pass the narrow width do not wrap at it |

### wrapped

```mach
pub fun wrapped(v: u64, bits: u32) u64
```

a number at a width, the bits above it clear

| Parameter | |
| :--- | :--- |
| `v` | the number |
| `bits` | the width |
| **returns** | `v` with every bit at or above `bits` clear |

