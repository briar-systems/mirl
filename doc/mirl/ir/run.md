[mirl](../README.md) / [ir](README.md) / **run**

# mirl.ir.run

the records standing at one point, linked in order and found by the bits they give

a run (`mirl.ir.point.Run`) is a list in the order its records hold. its records also form a search tree, ordered by
variable and then by first bit, so an edit finds the records of a variable's bits without a walk of the run. no two
records of one variable at a point share a bit, but for the whole variable's, which stands before its parts in both
orders, so the tree orders the parts by their last bits as well.

the tree is a treap: a record stands above another where the hash of its position is higher (`rank`), so its depth is
logarithmic in whatever order records come and go, and the same edits always make the same tree. a record names its
neighbours in both as positions plus one, 0 for none, as a run names its ends.

Source: [`src/ir/run.mach`](../../../src/ir/run.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Records`](#records) | `def` | the records of a body, which runs link |

| Functions | |
| :--- | :--- |
| [`at`](#at) | record `r`, by its position plus one |
| [`top`](#top) | the record at the top of the tree record `r` stands in |
| [`enter`](#enter) | put record `r`, which stands in no tree, in the tree whose top is `t` |
| [`leave`](#leave) | take record `r` out of the tree whose top is `t`, in which it stands |
| [`first_of`](#first_of) | the record of the whole of a variable in the tree whose top is `t`, or else its first part, 0 where it has none |
| [`part_of`](#part_of) | the first part of a variable giving a bit of `bits` in the tree whose top is `t`, 0 where none does |
| [`shorter`](#shorter) | whether run `x` holds no more records than run `y`, in as many steps as the shorter holds |
| [`follow`](#follow) | link record `r`, in no run, into a list just after record `after`, whose run ends where it ended |
| [`chain`](#chain) | link the list of run `y` after the list of run `x`, neither empty |
| [`unlink`](#unlink) | unlink record `r` from the list of the run that holds it, `run` told where it begins and ends from then on |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `EMPTY` | `Run` | `Run{...}` | the empty run |

## Types

### Records

```mach
pub def Records: std.collections.vector.Vector[Point]
```

the records of a body, which runs link

## Functions

### at

```mach
pub fun at(p: *Records, r: u32) *Point
```

record `r`, by its position plus one

### top

```mach
pub fun top(p: *Records, r: u32) u32
```

the record at the top of the tree record `r` stands in

### enter

```mach
pub fun enter(p: *Records, t: u32, r: u32) u32
```

put record `r`, which stands in no tree, in the tree whose top is `t`

| Parameter | |
| :--- | :--- |
| `p` | the records |
| `t` | the top, 0 for the empty tree |
| `r` | the record |
| **returns** | the top from then on |

### leave

```mach
pub fun leave(p: *Records, t: u32, r: u32) u32
```

take record `r` out of the tree whose top is `t`, in which it stands

| Parameter | |
| :--- | :--- |
| `p` | the records |
| `t` | the top |
| `r` | the record |
| **returns** | the top from then on, 0 once the tree is empty |

### first_of

```mach
pub fun first_of(p: *Records, t: u32, binding: Binding) u32
```

the record of the whole of a variable in the tree whose top is `t`, or else its first part, 0 where it has none

### part_of

```mach
pub fun part_of(p: *Records, t: u32, binding: Binding, bits: Bits) u32
```

the first part of a variable giving a bit of `bits` in the tree whose top is `t`, 0 where none does

### shorter

```mach
pub fun shorter(p: *Records, x: Run, y: Run) bool
```

whether run `x` holds no more records than run `y`, in as many steps as the shorter holds

### follow

```mach
pub fun follow(p: *Records, after: u32, r: u32)
```

link record `r`, in no run, into a list just after record `after`, whose run ends where it ended

### chain

```mach
pub fun chain(p: *Records, x: Run, y: Run) Run
```

link the list of run `y` after the list of run `x`, neither empty

### unlink

```mach
pub fun unlink(p: *Records, run: *Run, r: u32)
```

unlink record `r` from the list of the run that holds it, `run` told where it begins and ends from then on

