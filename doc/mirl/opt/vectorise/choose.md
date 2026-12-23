[mirl](../../README.md) / [opt](../README.md) / [vectorise](README.md) / **choose**

# mirl.opt.vectorise.choose

width selection and cost of guarded vector loops

Source: [`src/opt/vectorise/choose.mach`](../../../../src/opt/vectorise/choose.mach)

Uses types from [`mirl.pass.refusal`](../../pass/refusal.md), [`mirl.target.remark`](../../target/remark.md).

| Type | | |
| :--- | :--- | :--- |
| [`Tail`](#tail) | `tag` | how a lanewise loop runs the trips its narrowest level leaves |
| [`Selection`](#selection) | `rec` | vectorisation decisions fixed before the first IR edit |

| Functions | |
| :--- | :--- |
| [`remark_of`](#remark_of) | the remark that loop `n` stays scalar for `cause`, about the branch that ends its header |
| [`choose`](#choose) | select legal widths and guards before rewriting the loop |

---

## Types

### Tail

```mach
pub tag Tail: u8 {
    scalar;
    overlapping;
}
```

how a lanewise loop runs the trips its narrowest level leaves

| Case | Payload | |
| :--- | :--- | :--- |
| `scalar` |  | the loop itself, entered at the index the levels reached |
| `overlapping` |  | one more vector of the narrowest level ending at the bound, whose lanes redo trips a level ran, then the loop entered at the bound, so it runs none. only where redoing a trip changes nothing: no accumulator, and every stream it loads apart from every one it stores |

### Selection

```mach
pub rec Selection {
    levels: std.collections.vector.Vector[Level];
    accs:   std.collections.vector.Vector[Accumulator];
    tested: std.collections.vector.Vector[Pair];
    tail:   Tail;
    fixed:  opt[Span];
}
```

vectorisation decisions fixed before the first IR edit

| Field | Type | |
| :--- | :--- | :--- |
| `levels` | `std.collections.vector.Vector[Level]` | legal widths in execution order |
| `accs` | `std.collections.vector.Vector[Accumulator]` | scalar values carried between levels |
| `tested` | `std.collections.vector.Vector[Pair]` | the pairs of accesses tested ahead of the loop |
| `tail` | `Tail` | how to handle the remaining iterations |
| `fixed` | `opt[Span]` | exact iteration bounds when known |

## Functions

### remark_of

```mach
pub fun remark_of(x: *Run, n: u32, cause: mirl.target.remark.Cause) mirl.target.remark.Remark
```

the remark that loop `n` stays scalar for `cause`, about the branch that ends its header

### choose

```mach
pub fun choose(x: *Run, n: u32, s: *Shape, acc: *Accesses, out: *Selection) res[bool, mirl.pass.refusal.Error]
```

select legal widths and guards before rewriting the loop

| Parameter | |
| :--- | :--- |
| `x` | pass state |
| `n` | loop number |
| `s` | loop shape |
| `acc` | ordered accesses |
| `out` | chosen plan when profitable |
| **returns** | whether to emit the plan |

