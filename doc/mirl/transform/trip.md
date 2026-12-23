[mirl](../README.md) / [transform](README.md) / **trip**

# mirl.transform.trip

trip bounds for increasing loops with a unit step

Source: [`src/transform/trip.mach`](../../../src/transform/trip.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Span`](#span) | `rec` | integers from `low` up to, not including, `high` |

| Functions | |
| :--- | :--- |
| [`fixed`](#fixed) | the integers a loop's stepping parameter takes, from its start up to its bound, where a signed and an unsigned compare at the parameter's width order them alike, so the span holds whichever the loop makes |

---

## Types

### Span

```mach
pub rec Span {
    low:  u64;
    high: u64;
}
```

integers from `low` up to, not including, `high`

| Field | Type | |
| :--- | :--- | :--- |
| `low` | `u64` | the first integer |
| `high` | `u64` | the integer past the last |

## Functions

### fixed

```mach
pub fun fixed(m: *Module, b: *Body, first: Value, limit: Value) opt[Span]
```

the integers a loop's stepping parameter takes, from its start up to its bound, where a signed and an unsigned
compare at the parameter's width order them alike, so the span holds whichever the loop makes

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `b` | the body the two values are of |
| `first` | the start, an integer |
| `limit` | the bound, an integer of the start's type |
| **returns** | the span, none where either is no constant or is negative as a signed integer of its width, or the start lies past the bound |

