[mirl](../../../README.md) / [ir](../../README.md) / [text](../README.md) / [parse](README.md) / **item**

# mirl.ir.text.parse.item

reading the items of a module: typedefs, globals and functions

a global or function is declared when its statement is read, so every
symbol exists before a literal names one. a global's initial value and a
body are read later from the position saved here, and a symbol's attribute
decorators once the symbol is declared.

Source: [`src/ir/text/parse/item.mach`](../../../../../src/ir/text/parse/item.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Initial`](#initial) | `rec` | a global whose initial value is still to be read |
| [`Described`](#described) | `rec` | a symbol whose debug entry is still to be resolved, since the debug table may come after it |
| [`Body`](#body) | `rec` | a function whose body is still to be read |

| Functions | |
| :--- | :--- |
| [`typedef`](#typedef) | read a typedef: `rec` or `uni`, a name and its members, interning the type and naming it and its members unless the text spells them as unnamed |
| [`declaration`](#declaration) | read a symbol's statement: its decorators, `pub` or `ext`, and a global or a function |
| [`describe`](#describe) | give a symbol the debug entry its decorator names |
| [`initial`](#initial-1) | read a global's initial value, of the global's type, and give it to the global |

---

## Types

### Initial

```mach
pub rec Initial {
    global: Global;
    at:     Mark;
}
```

a global whose initial value is still to be read

| Field | Type | |
| :--- | :--- | :--- |
| `global` | `Global` | the global |
| `at` | `Mark` | the start of the value |

### Described

```mach
pub rec Described {
    symbol: Symbol;
    name:   Token;
}
```

a symbol whose debug entry is still to be resolved, since the debug table
may come after it

| Field | Type | |
| :--- | :--- | :--- |
| `symbol` | `Symbol` | the symbol |
| `name` | `Token` | the name of its variable, a global's, or its description, a function's |

### Body

```mach
pub rec Body {
    function:   Function;
    parameters: Mark;
    at:         Mark;
    placed:     opt[Mark];
    proofs:     opt[Mark];
}
```

a function whose body is still to be read

| Field | Type | |
| :--- | :--- | :--- |
| `function` | `Function` | the function |
| `parameters` | `Mark` | its parameter list, which names the entry block's parameters |
| `at` | `Mark` | its `{` |
| `placed` | `opt[Mark]` | the list of its entry's places, when it is placed |
| `proofs` | `opt[Mark]` | the list of its proofs' entry blocks, when it states proofs, read once its blocks are made |

## Functions

### typedef

```mach
pub fun typedef(p: *Parser)
```

read a typedef: `rec` or `uni`, a name and its members, interning the type
and naming it and its members unless the text spells them as unnamed

### declaration

```mach
pub fun declaration(p: *Parser, initials: *std.collections.vector.Vector[Initial], described: *std.collections.vector.Vector[Described], bodies: *std.collections.vector.Vector[Body])
```

read a symbol's statement: its decorators, `pub` or `ext`, and a global or
a function

### describe

```mach
pub fun describe(p: *Parser, d: Described)
```

give a symbol the debug entry its decorator names

### initial

```mach
pub fun initial(p: *Parser, i: Initial)
```

read a global's initial value, of the global's type, and give it to the global

