[mirl](../../README.md) / [pass](../README.md) / [analysis](README.md) / **named**

# mirl.pass.analysis.named

what names each function of a unit: how many references to it the unit's code and initial values hold, so a pass
knows which functions only the unit's own references keep (`mirl.ir.linkage.object_kept`) nothing names and which
one call names alone

a reference is a function's address in the unit: a call's callee, a `func.addr` immediate, a constant an inline
block binds, an address or a distance in a global's initial value, at any depth of an aggregate. a function's own
body naming it is no reference, since a recursion nothing else names is entered by nothing. some namings the ir does
not count, and a function held by one is `HELD`, never unnamed: the loader runs it (`FunctionData.init`), it carries
a target family's attributes, which may make it an entry or a bridge the family names, or its name stands in the text
of an inline block of the unit, which emission resolves through the module's names (`module.find`).

cost: one walk of every live instruction's operands, edge arguments and immediates, one of every initial value, and,
where a block of inline assembly stands in the unit, one search of every block's text per function so kept.

Source: [`src/pass/analysis/named.mach`](../../../../src/pass/analysis/named.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Named`](#named) | `rec` | how many references name each function, by index, `HELD` for one held by what the ir does not count |

| Functions | |
| :--- | :--- |
| [`init`](#init) | no counts yet |
| [`dnit`](#dnit) | give back the counts' storage |
| [`less`](#less) | count `f` named once less, saying whether nothing names it any more |
| [`count`](#count) | how many references name `f`, a function only its own references keep, `HELD` for one held by what the ir does not count |
| [`body_names`](#body_names) | push onto `out` every function the body of `f` names, as many times as it names it, its own name included: each operand and edge argument holding an address and each function immediate of its live instructions |
| [`of`](#of) | count what names each function of module m only its own references keep into `n`, the only counts a reader may read: a module with none is not read at all, so every count of it stays 0 |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `HELD` | `u32` | `0xffffffff` | the count of a function something the ir does not count names, which no reference taken away brings to zero |

## Types

### Named

```mach
pub rec Named {
    counts: std.collections.vector.Vector[u32];
}
```

how many references name each function, by index, `HELD` for one held by what the ir does not count

## Functions

### init

```mach
pub fun init(a: *std.allocator.Allocator) Named
```

no counts yet

### dnit

```mach
pub fun dnit(n: *Named)
```

give back the counts' storage

### less

```mach
pub fun less(n: *Named, f: Function) bool
```

count `f` named once less, saying whether nothing names it any more

### count

```mach
pub fun count(n: *Named, f: Function) u32
```

how many references name `f`, a function only its own references keep, `HELD` for one held by what the ir does not count

### body_names

```mach
pub fun body_names(m: *Module, f: Function, out: *std.collections.vector.Vector[Function]) err[std.allocator.Error]
```

push onto `out` every function the body of `f` names, as many times as it names it, its own name included: each
operand and edge argument holding an address and each function immediate of its live instructions

### of

```mach
pub fun of(m: *Module, n: *Named) err[std.allocator.Error]
```

count what names each function of module m only its own references keep into `n`, the only counts a reader may
read: a module with none is not read at all, so every count of it stays 0

