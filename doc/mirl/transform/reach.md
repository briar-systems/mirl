[mirl](../README.md) / [transform](README.md) / **reach**

# mirl.transform.reach

the bytes an access of a nest of two loops may touch over every trip of the outer one, as a run a guard ahead of the
nest tests (`mirl.transform.overlap`)

`reach_of` reads the run from where the access lands, and `run_of` forms it in the guard from the least and greatest
values of the two stepping parameters.

Source: [`src/transform/reach.mach`](../../../src/transform/reach.mach)

Uses types from [`mirl.pass.refusal`](../pass/refusal.md), [`mirl.transform.overlap`](overlap.md).

| Type | | |
| :--- | :--- | :--- |
| [`Walker`](#walker) | `rec` | a stepping parameter as a run reads it |
| [`Nest`](#nest) | `rec` | the nest whose accesses are asked about |
| [`Reach`](#reach) | `rec` | the bytes an access of the nest may touch over every trip of the outer loop: the whole object at its base where `whole`, else its base plus the offset `scale` times the sum of its parts, plus `constant`, over every value the two parameters take, with `size` bytes on from the furthest |
| [`Box`](#box) | `rec` | the least and greatest values of the two parameters over every trip of the nest, by their positions |

| Functions | |
| :--- | :--- |
| [`reach_of`](#reach_of) | the run an access landing at `p` may touch over every trip of the outer loop, none where nothing known bounds it or the run is not counted in numbers as wide as its address |
| [`inseparable`](#inseparable) | whether two runs are of one object and one of them is the whole of it, so no test holds them apart |
| [`past`](#past) | how many bytes past the first byte of `a` the first byte of `b` lies on any one trip of the outer loop, a signed number of the addresses' width, where both step over the same parts of one object alike and neither moves with the inner parameter, none where that is not so |
| [`run_of`](#run_of) | the run of an access, the parameters running over the box: from the address at the least sum of the offset's parts, or at the greatest where the scale is negative, spanning the strides of the scale between the two sums |
| [`length`](#length) | the instructions a guard takes to form a run (`run_of`), the byte past its last and the test that it is no longer than a guard may hold (`mirl.transform.overlap`) |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `INNER` | `usize` | `0` | the inner parameter, by its position among a nest's walkers and a run's parts |
| `OUTER` | `usize` | `1` | the outer one |

## Types

### Walker

```mach
pub rec Walker {
    value:   Value;
    bounded: bool;
    whole:   bool;
    signed:  bool;
}
```

a stepping parameter as a run reads it

| Field | Type | |
| :--- | :--- | :--- |
| `value` | `Value` | the parameter |
| `bounded` | `bool` | its compare holds it on one side of the bound, the side its step moves it away from, so the values it takes lie between its start and the bound. no run reads one that is not |
| `whole` | `bool` | it takes every number between its least and greatest value and never the bound, so an extension of it that reads it as its compare does is least and greatest where it is |
| `signed` | `bool` | its compare orders it as a signed number |

### Nest

```mach
pub rec Nest {
    m:       *Module;
    b:       *Body;
    l:       *Loops;
    mem:     *Memory;
    outer:   u32;
    bits:    u32;
    walkers: [2]Walker;
}
```

the nest whose accesses are asked about

| Field | Type | |
| :--- | :--- | :--- |
| `m` | `*Module` | the module |
| `b` | `*Body` | the function's body |
| `l` | `*Loops` | its loops |
| `mem` | `*Memory` | its memory |
| `outer` | `u32` | the outer loop |
| `bits` | `u32` | the width of the addresses the runs are numbers of |
| `walkers` | `[2]Walker` | the inner and the outer parameter |

### Reach

```mach
pub rec Reach {
    base:     Base;
    pointer:  Type;
    whole:    bool;
    moved:    [2]opt[Value];
    term:     opt[Value];
    narrow:   bool;
    unsigned: bool;
    scale:    i64;
    constant: i64;
    size:     u64;
}
```

the bytes an access of the nest may touch over every trip of the outer loop: the whole object at its base where
`whole`, else its base plus the offset `scale` times the sum of its parts, plus `constant`, over every value the
two parameters take, with `size` bytes on from the furthest. the parts are one each parameter forms, where there is
one, and `term` where there is one. a part narrower than an address stands alone and is extended to the address's
width, as a signed number unless `unsigned`

| Field | Type | |
| :--- | :--- | :--- |
| `base` | `Base` | the allocation |
| `pointer` | `Type` | the type of the access's address |
| `whole` | `bool` | the run is the object the base is |
| `moved` | `[2]opt[Value]` | for each parameter, itself, or a product or left shift of it by a value the outer loop does not define |
| `term` | `opt[Value]` | a value the outer loop does not define the offset adds |
| `narrow` | `bool` | the one part is narrower than an address |
| `unsigned` | `bool` | a narrow part is extended as an unsigned number |
| `scale` | `i64` | what the offset's value is multiplied by |
| `constant` | `i64` | the constant the offset adds |
| `size` | `u64` | the bytes the access covers, or the object's where whole |

### Box

```mach
pub rec Box {
    low:  [2]Value;
    high: [2]Value;
}
```

the least and greatest values of the two parameters over every trip of the nest, by their positions

## Functions

### reach_of

```mach
pub fun reach_of(n: *Nest, p: Place, pointer: Type) opt[Reach]
```

the run an access landing at `p` may touch over every trip of the outer loop, none where nothing known bounds it
or the run is not counted in numbers as wide as its address. a part of its offset narrower than the address stands
alone, and is a parameter only where that is whole and its compare reads it as the extension does, so it never wraps
over the run and its extension runs from the extension of its least value to that of its greatest

| Parameter | |
| :--- | :--- |
| `n` | the nest |
| `p` | where the access lands |
| `pointer` | the type of its address |
| **returns** | the run, or none |

### inseparable

```mach
pub fun inseparable(a: *Reach, b: *Reach) bool
```

whether two runs are of one object and one of them is the whole of it, so no test holds them apart

### past

```mach
pub fun past(n: *Nest, a: *Reach, b: *Reach) opt[i64]
```

how many bytes past the first byte of `a` the first byte of `b` lies on any one trip of the outer loop, a signed number
of the addresses' width, where both step over the same parts of one object alike and neither moves with the inner
parameter, none where that is not so

### run_of

```mach
pub fun run_of(n: *Nest, st: *Site, word: Type, r: *Reach, box: *Box) res[mirl.transform.overlap.Run, mirl.pass.refusal.Error]
```

the run of an access, the parameters running over the box: from the address at the least sum of the offset's parts,
or at the greatest where the scale is negative, spanning the strides of the scale between the two sums. the sum is
least where each part is (`ends_of`), and the strides are the sum of each part's, which the guard forms checked
so a count that wraps the word refuses the run (`overlap.Count`). it names no access yet

| Parameter | |
| :--- | :--- |
| `n` | the nest |
| `st` | the site, in the guard |
| `word` | the type as wide as an address |
| `r` | what the access reaches |
| `box` | the ends of the two parameters, formed ahead of the site |
| **returns** | the run, or why it could not be formed |

### length

```mach
pub fun length(n: *Nest, r: *Reach) u64
```

the instructions a guard takes to form a run (`run_of`), the byte past its last and the test that it is no longer than
a guard may hold (`mirl.transform.overlap`)

