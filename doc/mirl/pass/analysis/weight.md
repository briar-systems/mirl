[mirl](../../README.md) / [pass](../README.md) / [analysis](README.md) / **weight**

# mirl.pass.analysis.weight

the work of the calls of a unit, in instructions: those of the body a call runs, each once, which a body that loops or
calls on runs more than

a call of a function the unit follows (`calls.followed`) runs that function's body. a call through a value runs one of
the functions whose address is a value somewhere, and of those the unit shows, the ones its module takes the address
of (`entered.taken`) whose parameters and results are the call's. the largest of them stands for the call. the
convention is left out of the match, as a target may place a signature alike under two of its rows and call either
through the other.

that is an estimate and no fact: another object may hand the call a function this one never sees. so it may weigh what
a change of the code costs and saves, and never decide whether the change is right.

cost: linear in the unit's instructions, values, uses and constants once, and a lookup for each call after that.

Source: [`src/pass/analysis/weight.mach`](../../../../src/pass/analysis/weight.mach)

Uses types from [`mirl.pass.refusal`](../refusal.md).

| Type | | |
| :--- | :--- | :--- |
| [`Reached`](#reached) | `tag` | what the functions a call through a value may run hold |
| [`Weights`](#weights) | `rec` | the work of the calls of a unit, as its bodies stood when it was found |

| Functions | |
| :--- | :--- |
| [`dnit`](#dnit) | give back the storage of the weights |
| [`init`](#init) | the weights of no unit, whose storage is taken from `a` |
| [`clear`](#clear) | forget the weights, keeping their storage |
| [`empty`](#empty) | whether the weights are those of no unit |
| [`find`](#find) | find the work of the calls of module `m` as its bodies stand |
| [`called`](#called) | the instructions the call `i` of body `b` runs |

---

## Types

### Reached

```mach
pub tag Reached: u8 {
    unfit;
    unknown;
    most: usize;
}
```

what the functions a call through a value may run hold

| Case | Payload | |
| :--- | :--- | :--- |
| `unfit` |  | the module takes the address of none |
| `unknown` |  | one of them has no body the unit follows |
| `most` | `usize` | the instructions of the largest |

### Weights

```mach
pub rec Weights {
    sizes:   std.collections.vector.Vector[opt[usize]];
    reached: std.collections.vector.Vector[Reached];
}
```

the work of the calls of a unit, as its bodies stood when it was found

| Field | Type | |
| :--- | :--- | :--- |
| `sizes` | `std.collections.vector.Vector[opt[usize]]` | by function, the instructions of its body, none for one the unit does not follow |
| `reached` | `std.collections.vector.Vector[Reached]` | by the function type a call through a value states, its convention left out, what such a call may run. a type past the end is one no function whose address is taken has |

## Functions

### dnit

```mach
pub fun dnit(w: *Weights) err[std.allocator.Error]
```

give back the storage of the weights

### init

```mach
pub fun init(a: *std.allocator.Allocator) Weights
```

the weights of no unit, whose storage is taken from `a`

### clear

```mach
pub fun clear(w: *Weights)
```

forget the weights, keeping their storage

### empty

```mach
pub fun empty(w: *Weights) bool
```

whether the weights are those of no unit

### find

```mach
pub fun find(w: *Weights, m: *Module) err[mirl.pass.refusal.Error]
```

find the work of the calls of module `m` as its bodies stand

| Parameter | |
| :--- | :--- |
| `w` | the weights, empty, and left empty where they are refused |
| `m` | the module |
| **returns** | ok, or the allocator's refusal |

### called

```mach
pub fun called(w: *Weights, m: *Module, b: *Body, i: Instruction) res[opt[usize], mirl.pass.refusal.Error]
```

the instructions the call `i` of body `b` runs

| Parameter | |
| :--- | :--- |
| `w` | the weights |
| `m` | the module they were found over |
| `b` | the body the call stands in |
| `i` | the call |
| **returns** | how many, none where the unit does not show a function it may run or does not follow one of them, or the allocator's refusal |

