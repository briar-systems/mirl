[mirl](../README.md) / [verify](README.md) / **table**

# mirl.verify.table

the rule table and the verifier that walks it

a rule is a row: its id, a short description and its check. the rows run in
order, each over the module's facts and the bodies its scope walks, so a
later rule reads only what the earlier ones hold, and the first rule broken
is the refusal. the typing row walks each body once for typing and secrecy
both, and the secrecy row answers what that walk found.

Source: [`src/verify/table.mach`](../../../src/verify/table.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Row`](#row) | `rec` | one rule, whose id is its position in the table |

| Functions | |
| :--- | :--- |
| [`rows`](#rows) | the number of rules |
| [`row`](#row-1) | the row of a rule, none for an id past the last |
| [`against`](#against) | verify a module against a target |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `TARGET` | `Rule` | `0` | each rule's id, its row's position among them |
| `WIDTH` | `Rule` | `1` |  |
| `LAYOUT` | `Rule` | `2` |  |
| `INITIAL` | `Rule` | `3` |  |
| `ATTRIBUTE` | `Rule` | `4` |  |
| `REFERENCE` | `Rule` | `5` |  |
| `TERMINATOR` | `Rule` | `6` |  |
| `EDGE` | `Rule` | `7` |  |
| `TYPING` | `Rule` | `8` |  |
| `SECRECY` | `Rule` | `9` |  |
| `DOMINANCE` | `Rule` | `10` |  |
| `DEBUG` | `Rule` | `11` |  |
| `BINDING` | `Rule` | `12` |  |
| `STRUCTURED` | `Rule` | `13` |  |
| `CALL` | `Rule` | `14` |  |
| `LINKAGE` | `Rule` | `15` |  |
| `PLACEMENT` | `Rule` | `16` |  |
| `THREAD` | `Rule` | `17` |  |
| `ADDRESSING` | `Rule` | `18` |  |
| `FUNCTIONS` | `Rule` | `19` |  |
| `CONVENTION` | `Rule` | `20` |  |
| `ASSEMBLY` | `Rule` | `21` |  |
| `EXTENSIONS` | `Rule` | `22` |  |
| `OP` | `Rule` | `23` |  |
| `SPECIALIZATION` | `Rule` | `24` |  |
| `HANDLE` | `Rule` | `25` |  |
| `SECRET` | `Rule` | `26` |  |
| `MADE` | `Rule` | `27` |  |
| `AVAILABLE` | `Rule` | `28` |  |
| `STORAGE` | `Rule` | `29` |  |
| `ABSOLUTE` | `Rule` | `30` |  |
| `MERGED` | `Rule` | `31` |  |
| `PROMISE` | `Rule` | `32` |  |

## Types

### Row

```mach
pub rec Row {
    name:  str;
    what:  str;
    check: Check;
}
```

one rule, whose id is its position in the table

| Field | Type | |
| :--- | :--- | :--- |
| `name` | `str` | its short name |
| `what` | `str` | what it holds of a module |
| `check` | `Check` | its check |

## Functions

### rows

```mach
pub fun rows() usize
```

the number of rules

### row

```mach
pub fun row(r: Rule) opt[Row]
```

the row of a rule, none for an id past the last

### against

```mach
pub fun against(m: *Module, t: *Target, ctx: opt[*masc.core.state.Context], stage: Stage, scope: Scope) err[Error]
```

verify a module against a target

the verifier allocates from the module's allocator, and gives everything back.

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `t` | the target the module names |
| `ctx` | the context the build's selection opened, which types are laid out under, `target_layout.NO_BUILD` where no family opened one |
| `stage` | how far the module has come, open before legalisation |
| `scope` | whose bodies are walked, whole unless every other body was verified under the same stage and only the module's facts and the marked functions have changed since |
| **returns** | ok when every rule holds, the first rule broken, or the allocator's refusal, which is never an answer of valid |

