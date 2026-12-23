[mirl](../README.md) / [ir](README.md) / **global**

# mirl.ir.global

globals: storage a module names, with its initial value and placement

what a global owns is copied by `copy_data` and given back by `data_dnit`. a
function states the secrecy of its parameters and result in the same terms
(`Secrecy`), so the copies and checks of a statement are here for both.

Source: [`src/ir/global.mach`](../../../src/ir/global.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Tls`](#tls) | `tag` | how a thread-local global is reached |
| [`Section`](#section) | `rec` | a section a global or function names |
| [`Range`](#range) | `rec` | a byte range of a global's storage |
| [`Secrecy`](#secrecy) | `tag` | how much of a global is secret, at the granularity of a value's type: the whole global, or the byte ranges of an aggregate's secret fields and elements |
| [`GlobalData`](#globaldata) | `rec` | one global |
| [`Node`](#node) | `rec` | a global as its module holds it |

| Functions | |
| :--- | :--- |
| [`secret`](#secret) | whether a global states any secret byte |
| [`overlaps`](#overlaps) | whether the bytes `offset` to `offset + length` of a global of `size` bytes may share one with a secret range of `d`, none for an offset that is not known, which may reach any |
| [`canonical`](#canonical) | whether a range list is one a global may state: at least one range, each of some bytes, ascending, none overlapping or touching the one before it, so a set of bytes has one spelling |
| [`kind_row`](#kind_row) | whether a section kind is one of mink's rows |
| [`copy_data`](#copy_data) | a copy of what a global is declared as, its section and secret ranges its own, taking storage from `a` |
| [`data_dnit`](#data_dnit) | give back what a global's data copied by `copy_data` owns: its section and secret ranges |
| [`stated_secrets`](#stated_secrets) | whether `secrets` is a statement of the secret parameters a signature of `params` parameters may take: none, or one per parameter, each of whose range lists is one a global may state |
| [`stated_result`](#stated_result) | whether `s` is a statement of the secret result a signature of `results` results may take: public for none, and a range list a global may state |
| [`copy_secrets`](#copy_secrets) | a copy of a statement of secret parameters the caller owns, the list and each range list |
| [`secrets_dnit`](#secrets_dnit) | give back a statement of secret parameters copied by `copy_secrets` |
| [`copy_secrecy`](#copy_secrecy) | a copy of one statement of secrecy the caller owns, its range list included |
| [`secrecy_dnit`](#secrecy_dnit) | give back a statement of secrecy copied by `copy_secrecy` |

---

## Types

### Tls

```mach
pub tag Tls: u8 {
    general_dynamic;
    local_dynamic;
    initial_exec;
    local_exec;
}
```

how a thread-local global is reached

| Case | Payload | |
| :--- | :--- | :--- |
| `general_dynamic` |  | from any module, through the runtime's lookup |
| `local_dynamic` |  | from its own module, through the runtime's lookup |
| `initial_exec` |  | from a module loaded at start, at an offset fixed at load |
| `local_exec` |  | from the executable itself, at an offset fixed at link |

### Section

```mach
pub rec Section {
    name: View;
    kind: *mink.model.section.Kind;
}
```

a section a global or function names

| Field | Type | |
| :--- | :--- | :--- |
| `name` | `View` | its name |
| `kind` | `*mink.model.section.Kind` | the role it plays, a row of mink's section kinds |

### Range

```mach
pub rec Range {
    offset: u64;
    length: u64;
}
```

a byte range of a global's storage

| Field | Type | |
| :--- | :--- | :--- |
| `offset` | `u64` | its first byte, from the global's start |
| `length` | `u64` | how many bytes it covers, never 0 |

### Secrecy

```mach
pub tag Secrecy: u8 {
    public;
    whole;
    ranges: Slice[Range];
}
```

how much of a global is secret, at the granularity of a value's type: the
whole global, or the byte ranges of an aggregate's secret fields and
elements. a secret global's initial value is public, as a module's constant
is, and its bytes are secret once the program runs

| Case | Payload | |
| :--- | :--- | :--- |
| `public` |  | none of it |
| `whole` |  | every byte |
| `ranges` | `Slice[Range]` | the bytes of these ranges, at least one, ascending and none overlapping or touching another |

### GlobalData

```mach
pub rec GlobalData {
    name:      Id[Name];
    type:      Type;
    initial:   opt[Constant];
    alignment: opt[u64];
    section:   opt[Section];
    tls:       opt[Tls];
    linkage:   Linkage;
    constant:  bool;
    secret:    Secrecy;
    debug:     opt[Binding];
    literal:   bool;
}
```

one global

its symbol name is a handle of the module's names (`module.intern_name`),
and a section or range list given to a module is copied.

| Field | Type | |
| :--- | :--- | :--- |
| `name` | `Id[Name]` | its symbol name, a handle of the module's names |
| `type` | `Type` | the type of what it stores |
| `initial` | `opt[Constant]` | its initial value, a constant of its type, or none when another module defines it |
| `alignment` | `opt[u64]` | its alignment in bytes, a power of two, or none for the data layout's alignment of its type. a declaration assumes no more, and emission may place a definition that is not a literal past it as its target states (`mirl.target.capability.Widened`) |
| `section` | `opt[Section]` | the section it is placed in, or none for the one its other facts pick |
| `tls` | `opt[Tls]` | how it is reached when thread-local, or none when it is not |
| `linkage` | `Linkage` | how far it is seen |
| `constant` | `bool` | the program never writes it |
| `secret` | `Secrecy` | how much of it is secret |
| `debug` | `opt[Binding]` | the source variable it is, a binding of the module's debug table with no parameter position, or none when no source describes it |
| `literal` | `bool` | it holds the bytes of a value its source writes in place, as a string, which no source names as storage of its own, so emission places its definition at exactly its alignment. nothing may assume more of it, as code reads it at any address. its address is not its own: emission places one whose bytes say what it is where a link keeps one copy of equal ones (`mirl.target.address.literal_key`), so two equal literals, or one and the tail of another, may share an address |

### Node

```mach
pub rec Node {
    data:       GlobalData;
    attributes: std.collections.vector.Vector[Attribute];
}
```

a global as its module holds it

| Field | Type | |
| :--- | :--- | :--- |
| `data` | `GlobalData` | what it is |
| `attributes` | `std.collections.vector.Vector[Attribute]` | the attributes attached to it |

## Functions

### secret

```mach
pub fun secret(d: *GlobalData) bool
```

whether a global states any secret byte

### overlaps

```mach
pub fun overlaps(d: *GlobalData, size: u64, offset: opt[i64], length: u64) bool
```

whether the bytes `offset` to `offset + length` of a global of `size` bytes may share one with a secret range of
`d`, none for an offset that is not known, which may reach any

### canonical

```mach
pub fun canonical(ranges: Slice[Range]) bool
```

whether a range list is one a global may state: at least one range, each of some bytes, ascending, none overlapping
or touching the one before it, so a set of bytes has one spelling

### kind_row

```mach
pub fun kind_row(k: *mink.model.section.Kind) bool
```

whether a section kind is one of mink's rows

### copy_data

```mach
pub fun copy_data(a: *std.allocator.Allocator, data: GlobalData) res[GlobalData, std.allocator.Error]
```

a copy of what a global is declared as, its section and secret ranges its own, taking storage from `a`

| Parameter | |
| :--- | :--- |
| `a` | the allocator the copy takes storage from |
| `data` | what the global is declared as |
| **returns** | the copy, given back with `data_dnit`, or why storage was refused |

### data_dnit

```mach
pub fun data_dnit(a: *std.allocator.Allocator, data: GlobalData) err[std.allocator.Error]
```

give back what a global's data copied by `copy_data` owns: its section and secret ranges

| Parameter | |
| :--- | :--- |
| `a` | the allocator it was copied with |
| `data` | the copy |
| **returns** | nothing, or the first storage not given back |

### stated_secrets

```mach
pub fun stated_secrets(secrets: Slice[Secrecy], params: usize) bool
```

whether `secrets` is a statement of the secret parameters a signature of `params` parameters may take: none, or one
per parameter, each of whose range lists is one a global may state

| Parameter | |
| :--- | :--- |
| `secrets` | the statement |
| `params` | how many parameters the signature has |
| **returns** | whether it is such a statement |

### stated_result

```mach
pub fun stated_result(s: Secrecy, results: usize) bool
```

whether `s` is a statement of the secret result a signature of `results` results may take: public for none, and a
range list a global may state

| Parameter | |
| :--- | :--- |
| `s` | the statement |
| `results` | how many results the signature has |
| **returns** | whether it is such a statement |

### copy_secrets

```mach
pub fun copy_secrets(a: *std.allocator.Allocator, secrets: Slice[Secrecy]) res[Slice[Secrecy], std.allocator.Error]
```

a copy of a statement of secret parameters the caller owns, the list and each range list

| Parameter | |
| :--- | :--- |
| `a` | the allocator the copy takes storage from |
| `secrets` | the statement |
| **returns** | the copy, given back with `secrets_dnit`, or why storage was refused |

### secrets_dnit

```mach
pub fun secrets_dnit(a: *std.allocator.Allocator, secrets: Slice[Secrecy]) err[std.allocator.Error]
```

give back a statement of secret parameters copied by `copy_secrets`

| Parameter | |
| :--- | :--- |
| `a` | the allocator it was copied with |
| `secrets` | the statement |
| **returns** | nothing, or the first storage not given back |

### copy_secrecy

```mach
pub fun copy_secrecy(a: *std.allocator.Allocator, s: Secrecy) res[Secrecy, std.allocator.Error]
```

a copy of one statement of secrecy the caller owns, its range list included

| Parameter | |
| :--- | :--- |
| `a` | the allocator the copy takes storage from |
| `s` | the statement |
| **returns** | the copy, given back with `secrecy_dnit`, or why storage was refused |

### secrecy_dnit

```mach
pub fun secrecy_dnit(a: *std.allocator.Allocator, s: Secrecy) err[std.allocator.Error]
```

give back a statement of secrecy copied by `copy_secrecy`

| Parameter | |
| :--- | :--- |
| `a` | the allocator it was copied with |
| `s` | the statement |
| **returns** | nothing, or why its ranges were not given back |

