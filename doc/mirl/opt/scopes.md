[mirl](../README.md) / [opt](README.md) / **scopes**

# mirl.opt.scopes

the debug scopes and variables of a copy of a function's code made at a call

the instructions and value binding records an inliner copies name the scopes and variables of the function they came
from. a debugger must read them as that function's, called where it was, and each copy's apart from every other's. so
a copy stands under an inlining site of its own, naming the call and the function, and each scope and variable of the
function it names is made again under that site the first time it is met. each states the one it is the copy of, so
every copy leads back to the one description its function's source gives.

Source: [`src/opt/scopes.mach`](../../../src/opt/scopes.mach)

Uses types from [`mirl.pass.refusal`](../pass/refusal.md).

| Type | | |
| :--- | :--- | :--- |
| [`Scopes`](#scopes) | `rec` | the scopes and variables of one copy |

| Functions | |
| :--- | :--- |
| [`init`](#init) | open the scopes of a copy, making the site it stands under |
| [`dnit`](#dnit) | give back what the scopes hold, the entries of the debug table made for them staying in it |
| [`scope`](#scope) | the scope the copy of code standing in a scope of the function stands in |
| [`variable`](#variable) | the copy's own variable of a variable of the function, or why it was refused |
| [`listed`](#listed) | the list of the copy's own variables of a list of the function's, or why it was refused |
| [`restate`](#restate) | give a copied instruction the copy's own scope and variables, in place of the function's its record was copied with |
| [`retie`](#retie) | give every value binding record of a copied block the copy's own variable, in place of the function's |

---

## Types

### Scopes

```mach
pub rec Scopes {
    m:         *Module;
    root:      opt[Scope];
    scopes:    std.collections.map.Map[u32, u32];
    variables: std.collections.map.Map[u32, u32];
    lists:     std.collections.map.Map[u32, u32];
}
```

the scopes and variables of one copy

| Field | Type | |
| :--- | :--- | :--- |
| `m` | `*Module` | the module |
| `root` | `opt[Scope]` | the site the copy stands under, none in a module that describes no source |
| `scopes` | `std.collections.map.Map[u32, u32]` | the copy of each of the function's scopes met so far |
| `variables` | `std.collections.map.Map[u32, u32]` | the copy of each of its variables met so far |
| `lists` | `std.collections.map.Map[u32, u32]` | the copy of each of its lists of storage bindings met so far |

## Functions

### init

```mach
pub fun init(m: *Module, callee: Function, call: *Metadata) res[Scopes, mirl.pass.refusal.Error]
```

open the scopes of a copy, making the site it stands under

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `callee` | the function copied |
| `call` | what the call it is copied at states, whose scope the site stands in |
| **returns** | the scopes, which `dnit` gives back, or why the site was refused, nothing then held |

### dnit

```mach
pub fun dnit(x: *Scopes)
```

give back what the scopes hold, the entries of the debug table made for them staying in it

### scope

```mach
pub fun scope(x: *Scopes, s: opt[Scope]) res[opt[Scope], mirl.pass.refusal.Error]
```

the scope the copy of code standing in a scope of the function stands in

| Parameter | |
| :--- | :--- |
| `x` | the copy's scopes |
| `s` | the scope of the function, or none for its own body |
| **returns** | the copy's own, the site it stands under for the function's body, or why it was refused |

### variable

```mach
pub fun variable(x: *Scopes, b: Binding) res[Binding, mirl.pass.refusal.Error]
```

the copy's own variable of a variable of the function, or why it was refused

### listed

```mach
pub fun listed(x: *Scopes, list: Bindings) res[Bindings, mirl.pass.refusal.Error]
```

the list of the copy's own variables of a list of the function's, or why it was refused

### restate

```mach
pub fun restate(x: *Scopes, f: Function, i: Instruction) err[mirl.pass.refusal.Error]
```

give a copied instruction the copy's own scope and variables, in place of the function's its record was copied with

| Parameter | |
| :--- | :--- |
| `x` | the copy's scopes |
| `f` | the function the copy stands in |
| `i` | the copied instruction |
| **returns** | ok, or why it was refused |

### retie

```mach
pub fun retie(x: *Scopes, f: Function, k: Block) err[mirl.pass.refusal.Error]
```

give every value binding record of a copied block the copy's own variable, in place of the function's

| Parameter | |
| :--- | :--- |
| `x` | the copy's scopes |
| `f` | the function the copy stands in |
| `k` | the copied block |
| **returns** | ok, or why it was refused |

