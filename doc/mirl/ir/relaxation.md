[mirl](../README.md) / [ir](README.md) / **relaxation**

# mirl.ir.relaxation

the float relaxations a build or a function permits: the departures from
exact float semantics the optimiser and selection may take, as one stated set

every member is off unless the build or the function names it, and code
under a set that holds none keeps exact semantics. a function's set is the
build's joined with its own (`mirl.ir.function.relaxations`), and an
expansion leaves the caller without each member the callee does not hold
whose liberty covers an operation of the callee (`liberties`,
`mirl.opt.inline`), so no operation ever takes a liberty its own source did
not grant. a member is one row of the table below, so a
relaxation is added as data, and a pass or a selection rule that takes a
liberty reads its member here and never a name. the set is independent of
the nan rule a format states: holding a member changes no nan fact. the
members are mach's `relax` set (mach doc/language/manifest.md, "float
relaxations"), named as mach's manifest names them.

Source: [`src/ir/relaxation.mach`](../../../src/ir/relaxation.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Member`](#member) | `rec` | one relaxation, by its bit in a set |
| [`Relaxations`](#relaxations) | `rec` | a set of relaxations, one bit per member |
| [`Row`](#row) | `rec` | one member a set may name |
| [`Error`](#error) | `tag` | why a list of names gives no set |

| Functions | |
| :--- | :--- |
| [`members`](#members) | every member a set may name, each by the name a build names it by, which `named` and `of` read |
| [`holds`](#holds) | whether a set holds a member |
| [`add`](#add) | a set with a member added |
| [`join`](#join) | the set holding every member of either set |
| [`meet`](#meet) | the set holding the members both sets hold |
| [`without`](#without) | the set holding the members of `a` that `b` does not hold |
| [`exact`](#exact) | whether a set holds no member, exact semantics |
| [`named`](#named) | the member a name names, none for a name no row declares |
| [`regrouped`](#regrouped) | the reassociable reduction a set lets stand for a sequential one, none where the set does not hold float reassociation or the opcode is no sequential sum or product |
| [`liberties`](#liberties) | the members whose liberty covers an operation, none for one every set leaves as it is: a load, a move, a comparison, a conversion or an operation on integers |
| [`of`](#of) | the set a list of names states, each named once |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `FLOAT_REASSOC` | `Member` | `Member{...}` | floating-point `+` and `*` may be treated as associative, so a sum, a product or a dot product reduction may be regrouped |
| `FLOAT_CONTRACT` | `Member` | `Member{...}` | a float add or subtract of a product may be contracted into one fused multiply-add, which rounds once where the pair rounded twice |
| `EXACT` | `Relaxations` | `Relaxations{...}` | the set of a build that permits no departure, the default |

## Types

### Member

```mach
pub rec Member {
    bit: u32;
}
```

one relaxation, by its bit in a set

### Relaxations

```mach
pub rec Relaxations {
    bits: u32;
}
```

a set of relaxations, one bit per member

### Row

```mach
pub rec Row {
    member: Member;
    name:   str;
}
```

one member a set may name

| Field | Type | |
| :--- | :--- | :--- |
| `member` | `Member` | the member |
| `name` | `str` | as a build names it |

### Error

```mach
pub tag Error: u8 {
    unknown: str;
    twice:   str;
}
```

why a list of names gives no set

| Case | Payload | |
| :--- | :--- | :--- |
| `unknown` | `str` | a name no row declares |
| `twice` | `str` | a name the list gives more than once |

## Functions

### members

```mach
pub fun members() Slice[Row]
```

every member a set may name, each by the name a build names it by, which `named` and `of` read

### holds

```mach
pub fun holds(s: Relaxations, m: Member) bool
```

whether a set holds a member

### add

```mach
pub fun add(s: Relaxations, m: Member) Relaxations
```

a set with a member added

### join

```mach
pub fun join(a: Relaxations, b: Relaxations) Relaxations
```

the set holding every member of either set

### meet

```mach
pub fun meet(a: Relaxations, b: Relaxations) Relaxations
```

the set holding the members both sets hold

### without

```mach
pub fun without(a: Relaxations, b: Relaxations) Relaxations
```

the set holding the members of `a` that `b` does not hold

### exact

```mach
pub fun exact(s: Relaxations) bool
```

whether a set holds no member, exact semantics

### named

```mach
pub fun named(name: str) opt[Member]
```

the member a name names, none for a name no row declares

### regrouped

```mach
pub fun regrouped(s: Relaxations, code: Opcode) opt[Opcode]
```

the reassociable reduction a set lets stand for a sequential one, none where
the set does not hold float reassociation or the opcode is no sequential sum
or product. the minimum and maximum reductions have no order to regroup

### liberties

```mach
pub fun liberties(code: Opcode) Relaxations
```

the members whose liberty covers an operation, none for one every set leaves as it is: a load, a move, a comparison, a
conversion or an operation on integers

### of

```mach
pub fun of(names: Slice[str]) res[Relaxations, Error]
```

the set a list of names states, each named once

| Parameter | |
| :--- | :--- |
| `names` | the names, as a build gives them |
| **returns** | the set, or the first name refused and why |

