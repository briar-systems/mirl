[mirl](../../README.md) / [pass](../README.md) / [analysis](README.md) / **range**

# mirl.pass.analysis.range

value ranges: the unsigned bounds of an integer value where a block reads it

the range of a vector of integers holds every lane of it, and every operation here is one of each lane alone, so
it is found as a scalar's is.

a range is two numbers of the value's own width, up to 512 bits. every rule
is written once over the type `N` that holds a bound (`mirl.fold.number`). a
query counts in one word, and one that meets a value wider than that stops and
is asked again in the folder's multiword numbers. ir integers are signless, so
a reader asks its signed questions of the unsigned range. every answer is
sound alone: a value no rule bounds, a cycle, a chain deeper than the fixed
bound or a query past the step budget answers the full width of its type. a
query the analysis cannot answer at all is a failure, never a range.

a range comes from a constant, from the operation that defines the value, from
a comparison of it, or of a count of its bits that leaves it not zero, whose
branch edge dominates the reading block, and from the arguments every
predecessor passes a block parameter, each narrowed by the test that takes
its edge. the decisions of compares these facts give, and the facts they
lean on, are stated in doc/analysis/decisions.md. at a loop header with a
back edge the range widens to the full type, unless the loop is counted: the
parameter starts at the entry arguments, steps by a constant each trip, and
the header leaves the loop once the parameter reaches a bound. a signed test
bounds it as an unsigned one does where the entry and every value the
parameter reaches are at most 2^(n-1) - 1, the bound read as the greatest
value the other operand takes read signed, which is at most 2^(n-1) - 1 even
where that operand is any number, since a parameter that is never negative
passes a signed test only below that greatest value. a loop counting down is
counted alike where the parameter starts at most 2^(n-1) - 1 and the test it
leaves by is a lower bound: unsigned where the step never carries below zero,
signed where the bound is not negative, so the step never carries below
-2^(n-1). a back edge may also pass the parameter unchanged, or a value it
starts again from, such as a counter reset to zero, and a step of one tested
unequal to a constant above every value the parameter takes stays below that
constant. where an argument reads the parameter again, as a nest carries a
counter between its loops, the loop is counted again assuming the range the
count before found, and a count within its assumption holds by induction.

the range of a block parameter, and of a value where a block reads it, found
under no assumption is kept for the function's later queries: a parameter read
again is found once, a loop header is counted once, and the guards above a
value are walked once, however many queries reach them. a range that read a
parameter whose own range was still being found, which answered its assumption
or full, holds only within its query and is not kept. every range kept holds of
the values taken, so one found under it holds alike. a kept range costs a query
none of its steps. one a bound cut short is kept with the steps and the depth
it had left, and serves a query with no more left than that.

a kept range outlives an edit that changed nothing it was found from
(`mirl.pass.analysis.edits`). it is a fact of the instructions it read, the
values they name and the graph, so it is kept with the blocks that placed those
instructions, those of the kept ranges it was found under among them. an edit
forgets the ranges that read a block the body's journal names, and every one
where an edge was added or taken away or a value changed its type or
definition. so the edits of the body that reach an instruction without naming
its block break this analysis, and doc/analysis/journal.md lists what each must
name.

within a query a range may wrap: lo above hi holds the values from lo to the
greatest and from zero to hi, the numbers from lo - 2^n to hi read signed, as
a sum of a constant that is negative read signed gives, `i - 1` of i in [0, 7]
being [-1, 6]. a wrapping range holds the sign bit's flip at hi below it and
at lo above it, so it is a range of numbers read signed, and a signed test
narrows it as an unsigned test narrows a range of numbers read unsigned: a
guard `0 <=s i - 1` makes that [0, 6]. a sum, a difference, a select, the
merge of a parameter, a sign extension and a signed shift right read a wrapping
range as it is, and the last two give one of any operand that may be negative.
every other operation reads it as the full one, and so does every answer the
analysis gives but the greatest magnitude (`magnitude_at`), which is of the
numbers read signed.

Source: [`src/pass/analysis/range.mach`](../../../../src/pass/analysis/range.mach)

Uses types from [`mirl.pass.refusal`](../refusal.md).

| Type | | |
| :--- | :--- | :--- |
| [`Bounds`](#bounds) | `rec` | the unsigned bounds of a value, both inclusive and both within its width |
| [`Range`](#range) | `def` | the bounds of a value of any width, which every query answers in |
| [`Ranges`](#ranges) | `rec` | the ranges of one function's values, read from its body, graph, dominance and loops, which the cache brings up to date before it hands this out |

| Functions | |
| :--- | :--- |
| [`make`](#make) | an empty set of ranges over a function's analyses, keeping what it finds in the module's allocator until `dnit` |
| [`dnit`](#dnit) | give back the ranges a set kept |
| [`update`](#update) | bring a set to the body as it stands, its graph, dominance and loops brought there already |
| [`single`](#single) | whether a range holds one value alone |
| [`holds`](#holds) | whether a range holds a value |
| [`range_at`](#range_at) | the unsigned range of an integer value where a block reads it |
| [`magnitude_at`](#magnitude_at) | the greatest magnitude of the numbers an integer value takes where a block reads it, in any lane of a vector of them |
| [`unwrapped`](#unwrapped) | whether a value plus a constant stays within the value's width where a block reads the value, both read signed or both unsigned, so the extension of the sum is the sum of the extensions |
| [`compared`](#compared) | what an integer comparison of `a` with `b` answers where block `at` reads them, or on the edge from `at` into block `to` where `to` is some, none where the facts there leave it open |
| [`range_on`](#range_on) | the range of a value on the edge from block `at` into block `to`, for a reader that asks many comparisons of it there (`between`) |
| [`between`](#between) | what an integer comparison answers of any value of one range and any of another |
| [`agrees`](#agrees) | whether every range a set kept that holds of the body is the one a new set finds, for a check of the edits it followed (doc/analysis/journal.md) |

---

## Types

### Bounds

```mach
pub rec Bounds[N] {
    lo: N;
    hi: N;
}
```

the unsigned bounds of a value, both inclusive and both within its width

| Field | Type | |
| :--- | :--- | :--- |
| `[N]` |  | what holds a bound (`mirl.fold.number`) |
| `lo` | `N` | the least value it takes |
| `hi` | `N` | the greatest value it takes |

### Range

```mach
pub def Range: Bounds[Wide]
```

the bounds of a value of any width, which every query answers in

### Ranges

```mach
pub rec Ranges {
    m:     *Module;
    f:     Function;
    g:     *Graph;
    d:     *Dominance;
    l:     *Loops;
    lay:   Layout;
    rows:  u64;
    edits: Edits;
    near:  std.collections.map.Map[u64, Kept[u64]];
    far:   std.collections.map.Map[u64, Kept[Wide]];
}
```

the ranges of one function's values, read from its body, graph, dominance and
loops, which the cache brings up to date before it hands this out. the ranges
it keeps between queries are facts of the body, and it follows the body's
edits itself at the start of each query, so a reader may hold it across its
own edits (doc/analysis/journal.md)

| Field | Type | |
| :--- | :--- | :--- |
| `m` | `*Module` | the module |
| `f` | `Function` | the function |
| `g` | `*Graph` | its graph |
| `d` | `*Dominance` | its dominance |
| `l` | `*Loops` | its loops |
| `lay` | `Layout` | the target's layout, which states the width of an address |
| `rows` | `u64` | the revision of the body the graph, dominance and loops answer for |
| `edits` | `Edits` | the edits of the body, which say what is kept still holds |
| `near` | `std.collections.map.Map[u64, Kept[u64]]` | the ranges kept in one word, by value and reading block (`where_read`) |
| `far` | `std.collections.map.Map[u64, Kept[Wide]]` | those kept in any width, by queries that met a value one word does not hold |

## Functions

### make

```mach
pub fun make(m: *Module, f: Function, b: *Body, g: *Graph, d: *Dominance, l: *Loops, lay: Layout) Ranges
```

an empty set of ranges over a function's analyses, keeping what it finds in the module's allocator until `dnit`

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `f` | the function |
| `b` | its body |
| `g` | its graph |
| `d` | its dominance |
| `l` | its loops |
| `lay` | the target's layout |
| **returns** | the ranges, none found yet |

### dnit

```mach
pub fun dnit(r: *Ranges) err[std.allocator.Error]
```

give back the ranges a set kept

### update

```mach
pub fun update(r: *Ranges, b: *Body, changes: Slice[Entry])
```

bring a set to the body as it stands, its graph, dominance and loops brought there already. a query asked while
those were pinned read them as they stood before the edits since, so where an edge changed meanwhile nothing found
then is kept

| Parameter | |
| :--- | :--- |
| `r` | the ranges |
| `b` | the function's body |
| `changes` | its changes since the graph, dominance and loops were last brought up to date |

### single

```mach
pub fun single(r: Range) bool
```

whether a range holds one value alone

### holds

```mach
pub fun holds(r: Range, x: Wide) bool
```

whether a range holds a value

### range_at

```mach
pub fun range_at(r: *Ranges, v: Value, at: Block) res[Range, mirl.pass.refusal.Error]
```

the unsigned range of an integer value where a block reads it

| Parameter | |
| :--- | :--- |
| `r` | the ranges of the function |
| `v` | the value |
| `at` | the block that reads it |
| **returns** | its range, or why the query was refused: a value or block the function does not have, or a value that is not an integer or a vector of them |

### magnitude_at

```mach
pub fun magnitude_at(r: *Ranges, v: Value, signed: bool, at: Block) res[Wide, mirl.pass.refusal.Error]
```

the greatest magnitude of the numbers an integer value takes where a block reads it, in any lane of a vector of them

| Parameter | |
| :--- | :--- |
| `r` | the ranges of the function |
| `v` | the value |
| `signed` | whether it is read signed |
| `at` | the block that reads it |
| **returns** | the magnitude, at most 2^(n-1) of n bits read signed, or why the query was refused, as `range_at` states |

### unwrapped

```mach
pub fun unwrapped(r: *Ranges, v: Value, by: i64, signed: bool, at: Block) res[bool, mirl.pass.refusal.Error]
```

whether a value plus a constant stays within the value's width where a block reads the value, both read signed or both
unsigned, so the extension of the sum is the sum of the extensions

| Parameter | |
| :--- | :--- |
| `r` | the ranges of the function |
| `v` | the value, an integer of at most 64 bits |
| `by` | the constant, which the unsigned reading takes as a step down where it is negative |
| `signed` | whether the value and the sum are read signed |
| `at` | the block that reads the value |
| **returns** | whether no value it takes there wraps, or why the query was refused, as `range_at` states |

### compared

```mach
pub fun compared(r: *Ranges, c: Comparison, a: Value, b: Value, at: Block, to: opt[Block]) res[opt[bool], mirl.pass.refusal.Error]
```

what an integer comparison of `a` with `b` answers where block `at` reads them, or on the edge from `at` into
block `to` where `to` is some, none where the facts there leave it open. the facts are the ranges of the two read
alike, signed for a signed comparison, and the tests that compare the two whose edges dominate the reader, or are
the edge itself: the comparison holds where every ordering they leave possible meets it, and fails where none does

| Parameter | |
| :--- | :--- |
| `r` | the ranges of the function |
| `c` | the comparison |
| `a` | its first operand |
| `b` | its second |
| `at` | the block that reads them, or the block the edge leaves |
| `to` | the block the edge enters, none for the block itself |
| **returns** | whether the comparison holds, none where it is open or either operand is no integer, or why the query was refused |

### range_on

```mach
pub fun range_on(r: *Ranges, v: Value, at: Block, to: Block) res[opt[Range], mirl.pass.refusal.Error]
```

the range of a value on the edge from block `at` into block `to`, for a reader that asks many comparisons of it there
(`between`)

| Parameter | |
| :--- | :--- |
| `r` | the ranges of the function |
| `v` | the value |
| `at` | the block the edge leaves |
| `to` | the block it enters |
| **returns** | its unsigned range, none where it is no integer, or why the query was refused |

### between

```mach
pub fun between(c: Comparison, x: Range, y: Range, bits: u32) opt[bool]
```

what an integer comparison answers of any value of one range and any of another. `compared` knows more, the tests of
the two values together

| Parameter | |
| :--- | :--- |
| `c` | the comparison |
| `x` | the range of its first operand, unsigned |
| `y` | the range of its second, unsigned |
| `bits` | the width of both |
| **returns** | whether it holds, none where the ranges leave it open |

### agrees

```mach
pub fun agrees(held: *Ranges, fresh: *Ranges) bool
```

whether every range a set kept that holds of the body is the one a new set finds, for a check of the edits it
followed (doc/analysis/journal.md)

| Parameter | |
| :--- | :--- |
| `held` | the set |
| `fresh` | one that has found nothing yet, over the body as it stands |
| **returns** | whether no range kept contradicts it |

