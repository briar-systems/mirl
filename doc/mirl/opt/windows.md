[mirl](../README.md) / [opt](README.md) / **windows**

# mirl.opt.windows

windows: the range of one integer that an unsigned compare against constants tests, read alike by the pass that
folds compares and the one that joins the branches on them

an equality with a constant tests the window of that one value and an inequality its outside, and `(x + k) <=u s`
tests the s + 1 values from -k and `s <u (x + k)` their outside (`of`). two windows of one value that meet or
overlap, joined by an or of insides or an and of outsides, are the one window they cover (`union`), and two of one
length whose least values differ in one bit the length never carries into are one window of the value with that bit
clear (`apart`). algebraic simplification makes each such join one compare (`mirl.opt.algebraic`). if-conversion
joins the branches of a chain only where the join is one window (`one`, `mirl.opt.ifconvert.chain`), since a join
of windows that stay apart trades a branch for logic every pass and makes no compare.

Source: [`src/opt/windows.mach`](../../../src/opt/windows.mach)

Uses types from [`mirl.pass.refusal`](../pass/refusal.md).

| Type | | |
| :--- | :--- | :--- |
| [`Window`](#window) | `rec` | a range one unsigned compare tests: whether x less `from` is at most `span`, or past it where `outside` |

| Functions | |
| :--- | :--- |
| [`of`](#of) | the range the unsigned compare `v` against a constant tests, of a value or of a sum of a value and a constant, none for any other |
| [`union`](#union) | the range two ranges of one value that meet or overlap cover, read alike, none where they do not |
| [`joined`](#joined) | the window a value tests as an operand of an or or an and `code`, none where its sense is not the one `code` joins: insides for an or, outsides for an and |
| [`apart`](#apart) | the one bit two windows of one value and one length differ in, read as a join `code` of insides for an or or of outsides for an and, where the length never carries into it, so the join is the window of the value with that bit clear |
| [`one`](#one) | whether conditions `c1` and `c2`, joined by `code`, test one window together: each a compare or a join `code` of compares that is one window, read `depth` deep, and the two windows meeting, overlapping or a bit apart |

---

## Types

### Window

```mach
pub rec Window {
    x:       Value;
    from:    u64;
    span:    u64;
    bits:    u32;
    outside: bool;
}
```

a range one unsigned compare tests: whether x less `from` is at most `span`, or past it where `outside`

| Field | Type | |
| :--- | :--- | :--- |
| `x` | `Value` | the value |
| `from` | `u64` | the least value of the range |
| `span` | `u64` | its length less one |
| `bits` | `u32` | the width of x, at most 64 |
| `outside` | `bool` | the compare holds outside the range |

## Functions

### of

```mach
pub fun of(m: *Module, f: Function, b: *Body, v: Value) res[opt[Window], mirl.pass.refusal.Error]
```

the range the unsigned compare `v` against a constant tests, of a value or of a sum of a value and a constant, none
for any other. an equality with a constant tests the range of that one value, and an inequality its outside

### union

```mach
pub fun union(p: Window, q: Window) opt[Window]
```

the range two ranges of one value that meet or overlap cover, read alike, none where they do not. ranges wrap at
the width, so the one whose start the other's reaches, counting up from it, comes first, and two that cover every
value give a range of every value, its span the mask

### joined

```mach
pub fun joined(m: *Module, f: Function, b: *Body, v: Value, code: Opcode) res[opt[Window], mirl.pass.refusal.Error]
```

the window a value tests as an operand of an or or an and `code`, none where its sense is not the one `code` joins:
insides for an or, outsides for an and

### apart

```mach
pub fun apart(p: Window, q: Window, code: Opcode) opt[u64]
```

the one bit two windows of one value and one length differ in, read as a join `code` of insides for an or or of
outsides for an and, where the length never carries into it, so the join is the window of the value with that bit
clear. the least of each window has the same bits below that one, and their sum with the length stays below it, so
every value of each holds the bit as its least does and the bits above it. none for any other two

| Parameter | |
| :--- | :--- |
| `p` | one window |
| `q` | the other |
| `code` | the or or the and that joins them |
| **returns** | the bit |

### one

```mach
pub fun one(m: *Module, f: Function, b: *Body, c1: Value, c2: Value, code: Opcode, depth: u32) res[bool, mirl.pass.refusal.Error]
```

whether conditions `c1` and `c2`, joined by `code`, test one window together: each a compare or a join `code` of
compares that is one window, read `depth` deep, and the two windows meeting, overlapping or a bit apart

| Parameter | |
| :--- | :--- |
| `c1` | the first condition |
| `c2` | the second |
| `code` | the or or the and that joins them |
| `depth` | how many joins deep each is read |
| **returns** | whether the join is one window |

