[mirl](../README.md) / [pass](README.md) / **setting**

# mirl.pass.setting

whether a build optimises, and the passes it turns on or off one by one

a build optimises or does not, and each optimisation pass follows that unless the build names the pass, by the
name its record gives it, on or off. a legalisation runs whatever the setting says. a pass is named by its place
in the list of every optimisation pass (`mirl.pass.rows.optimisations`), so a setting is a few words that a build's hash
reads and a copy carries whole

Source: [`src/pass/setting.mach`](../../../src/pass/setting.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Optimise`](#optimise) | `rec` | whether a build optimises and the passes it names |

| Functions | |
| :--- | :--- |
| [`index_of`](#index_of) | the place in `listed`, the list of every optimisation pass, of the one named `name`, none for a name no pass has |
| [`place_of`](#place_of) | the place in `listed`, the list of every optimisation pass, of the pass `p`, none for a pass it does not hold |
| [`chose`](#chose) | the setting `o` with optimisation pass `i` turned on or off, the last word on it |
| [`named`](#named) | whether the build `o` turns optimisation pass `i` on or off, none where it does not name it |
| [`runs`](#runs) | whether optimisation pass `i` runs under `o`: as the build names it, or as the build optimises |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `MOST` | `usize` | `64` | how many optimisation passes a setting can name, the bits of a word |
| `OFF` | `Optimise` | `Optimise{...}` | a build that does not optimise and names no pass |
| `ON` | `Optimise` | `Optimise{...}` | a build that optimises and names no pass |

## Types

### Optimise

```mach
pub rec Optimise {
    on:     bool;
    named:  u64;
    chosen: u64;
}
```

whether a build optimises and the passes it names

| Field | Type | |
| :--- | :--- | :--- |
| `on` | `bool` | whether it optimises, which every pass it does not name follows |
| `named` | `u64` | bit i set when the build names optimisation pass i |
| `chosen` | `u64` | bit i set when the build turns pass i on, read only where `named` holds bit i |

## Functions

### index_of

```mach
pub fun index_of(listed: Slice[*Pass], name: str) opt[u32]
```

the place in `listed`, the list of every optimisation pass, of the one named `name`, none for a name no pass
has

### place_of

```mach
pub fun place_of(listed: Slice[*Pass], p: *Pass) opt[u32]
```

the place in `listed`, the list of every optimisation pass, of the pass `p`, none for a pass it does not hold

### chose

```mach
pub fun chose(o: Optimise, i: u32, on: bool) Optimise
```

the setting `o` with optimisation pass `i` turned on or off, the last word on it

### named

```mach
pub fun named(o: *Optimise, i: u32) opt[bool]
```

whether the build `o` turns optimisation pass `i` on or off, none where it does not name it

### runs

```mach
pub fun runs(o: *Optimise, i: u32) bool
```

whether optimisation pass `i` runs under `o`: as the build names it, or as the build optimises

