[mirl](../README.md) / [target](README.md) / **routine**

# mirl.target.routine

a routine a target's declarations name, whose code is text of the target's own instruction set, which mirl delivers
into the modules that need it (`mirl.legal.helper.deliver`)

Source: [`src/target/routine.mach`](../../../src/target/routine.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Routine`](#routine) | `rec` | one routine, a function of the ir's text form, naked where its text lays no frame |

---

## Types

### Routine

```mach
pub rec Routine {
    text:     str;
    contract: u32;
}
```

one routine, a function of the ir's text form, naked where its text lays no frame

| Field | Type | |
| :--- | :--- | :--- |
| `text` | `str` | its definition, its name `$name` and its contract `$contract`, with any other name its row states filled in |
| `contract` | `u32` | the version of what it does and how it is called, its copies' identity in a link, raised when either changes, so a link that would mix two refuses both |

