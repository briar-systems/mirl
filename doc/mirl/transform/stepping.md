[mirl](../README.md) / [transform](README.md) / **stepping**

# mirl.transform.stepping

put a stepping parameter beside one a loop's header holds

the new parameter holds a line of the one it stands beside (`Line`): a multiple of it, by a constant or a value the
loop does not change, in its type or a wider integer, plus a constant and a value or address the loop does not
change. each edge into the header from outside the loop passes the line at the start, and each edge from inside the
new parameter plus the step times the multiple. every number wraps at the line's width, so in the type of the old
parameter the new one is always the line, and in a wider type it is the line of the extension while no step wraps the
old one, which the caller proves.

Source: [`src/transform/stepping.mach`](../../../src/transform/stepping.mach)

Uses types from [`mirl.pass.refusal`](../pass/refusal.md).

| Type | | |
| :--- | :--- | :--- |
| [`Entry`](#entry) | `rec` | the one edge into a loop from outside it, as its stepping parameter sees it |
| [`Times`](#times) | `tag` | what a line multiplies a stepping parameter by |
| [`Line`](#line) | `rec` | what a new parameter holds of the stepping one it stands beside: `plus + times * parameter + past` |

| Functions | |
| :--- | :--- |
| [`public`](#public) | whether a stepping parameter and every start an edge from outside its loop passes it are public |
| [`entry_of`](#entry_of) | the one edge into the header of a stepping parameter's loop from outside the loop |
| [`beside`](#beside) | add the parameter that holds a line of a stepping parameter to the header of its loop |
| [`seeded`](#seeded) | add a stepping parameter whose starts are already known |

---

## Types

### Entry

```mach
pub rec Entry {
    at:    Instruction;
    start: Value;
}
```

the one edge into a loop from outside it, as its stepping parameter sees it

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `Instruction` | the branch the edge leaves by |
| `start` | `Value` | what it passes the parameter |

### Times

```mach
pub tag Times: u8 {
    known: u64;
    given: Value;
}
```

what a line multiplies a stepping parameter by

| Case | Payload | |
| :--- | :--- | :--- |
| `known` | `u64` | a constant, its bits |
| `given` | `Value` | a public value of the line's type defined outside the loop |

### Line

```mach
pub rec Line {
    ty:    Type;
    kind:  Opcode;
    times: Times;
    plus:  opt[Value];
    past:  u64;
}
```

what a new parameter holds of the stepping one it stands beside: `plus + times * parameter + past`

| Field | Type | |
| :--- | :--- | :--- |
| `ty` | `Type` | the type its number is counted in, that of the stepping one or a wider integer of at most 64 bits |
| `kind` | `Opcode` | how a start is extended to a wider type, `EXT_S` or `EXT_U`, read for no other type |
| `times` | `Times` | the multiple |
| `plus` | `opt[Value]` | a public value added to it, defined outside the loop: a number of its type, or an address of its width, which makes the parameter one of the address's type |
| `past` | `u64` | a constant added to it |

## Functions

### public

```mach
pub fun public(b: *Body, l: *Loops, sp: Step) bool
```

whether a stepping parameter and every start an edge from outside its loop passes it are public

| Parameter | |
| :--- | :--- |
| `b` | the function's body |
| `l` | its loops |
| `sp` | the stepping parameter |
| **returns** | whether none of them is secret |

### entry_of

```mach
pub fun entry_of(b: *Body, l: *Loops, sp: Step) opt[Entry]
```

the one edge into the header of a stepping parameter's loop from outside the loop

| Parameter | |
| :--- | :--- |
| `b` | the function's body |
| `l` | its loops |
| `sp` | the stepping parameter |
| **returns** | the edge, none where there are more |

### beside

```mach
pub fun beside(s: *Site, l: *Loops, sp: Step, n: *Line) res[Value, mirl.pass.refusal.Error]
```

add the parameter that holds a line of a stepping parameter to the header of its loop

| Parameter | |
| :--- | :--- |
| `s` | the site, over the function |
| `l` | the function's loops |
| `sp` | the stepping parameter, public with every start of it (`public`), its header not the function's entry |
| `n` | the line, by a value only where one edge enters the loop (`entry_of`) |
| **returns** | the new parameter, or why the edit was refused |

### seeded

```mach
pub fun seeded(s: *Site, l: *Loops, lp: u32, ty: Type, starts: Slice[Value], by: Value) res[Value, mirl.pass.refusal.Error]
```

add a stepping parameter whose starts are already known

| Parameter | |
| :--- | :--- |
| `s` | the site, over the function |
| `l` | the function's loops |
| `lp` | the loop, its header not the function's entry |
| `ty` | the parameter's type |
| `starts` | a public value per predecessor, a stand-in for each back edge |
| `by` | the public step, in bytes for a pointer |
| **returns** | the new parameter, or why the edit was refused |

