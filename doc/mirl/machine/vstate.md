[mirl](../README.md) / [machine](README.md) / **vstate**

# mirl.machine.vstate

the configuration state an instruction runs under

some rows' register groups turn on state an instruction sets at run time
and no operand holds, as risc-v's vtype that vsetvli sets. masc states it as
its configuration hooks over an opaque state: the set's hooks read and
write the state's spelling, say what groups a row's operands form under it,
and name it. a state holds those bits only, so the machine form carries it
and names no set, and its text spells it after the hooks' name.

Source: [`src/machine/vstate.mach`](../../../src/machine/vstate.mach)

| Type | | |
| :--- | :--- | :--- |
| [`State`](#state) | `rec` | a configuration state |

| Functions | |
| :--- | :--- |
| [`same`](#same) | whether two instructions state one configuration state, or both none |
| [`configured`](#configured) | the configuration a query of set `s` asks under for state `st`: the set's hooks and the state in force, none for an instruction that states none |
| [`needs`](#needs) | the first operand of row `r` whose groups turn on a configuration state, none when the row needs no state |
| [`under`](#under) | the state an instruction of row `r` takes of state `s` it was stated under, as a loop's step of the loop's: `s` when the row needs one, none otherwise |
| [`spell`](#spell) | state `st` spelled onto `out` in the spelling of the hooks of a set that has a configuration state, refused only when `out` cannot grow |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NONE` | `opt[State]` | `opt[State].none{...}` | the state of an instruction that states none |

## Types

### State

```mach
pub rec State {
    config: masc.core.config.State;
}
```

a configuration state

| Field | Type | |
| :--- | :--- | :--- |
| `config` | `masc.core.config.State` | the bits masc's hooks of the set read |

## Functions

### same

```mach
pub fun same(a: opt[State], b: opt[State]) bool
```

whether two instructions state one configuration state, or both none

### configured

```mach
pub fun configured(s: *masc.core.set.Set, st: opt[State]) masc.core.config.Configured
```

the configuration a query of set `s` asks under for state `st`: the set's
hooks and the state in force, none for an instruction that states none

### needs

```mach
pub fun needs(r: *masc.core.row.Row) opt[u32]
```

the first operand of row `r` whose groups turn on a configuration state,
none when the row needs no state. masc answers it from the row alone, as
with no state in force it reads no context

### under

```mach
pub fun under(r: *masc.core.row.Row, s: opt[State]) opt[State]
```

the state an instruction of row `r` takes of state `s` it was stated
under, as a loop's step of the loop's: `s` when the row needs one, none
otherwise

### spell

```mach
pub fun spell(hooks: *masc.core.config.Hooks, st: State, out: *std.collections.vector.Vector[u8]) err[std.allocator.Error]
```

state `st` spelled onto `out` in the spelling of the hooks of a set that
has a configuration state, refused only when `out` cannot grow

