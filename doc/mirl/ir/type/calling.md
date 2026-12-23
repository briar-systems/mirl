[mirl](../../README.md) / [ir](../README.md) / [type](README.md) / **calling**

# mirl.ir.type.calling

the convention a function type is called under, as mink's psabi row

a signature names the row of mink's catalog it is called under, never a
spelling of mirl's, so a row is keyed by mink's `Abi` from the text to the
back end. a bridge row, a row that shares an image with code of another
convention, as arm64ec's thunks do, is no row a target can be built for, so
mink's catalog has none: it is its abi's row in a bridge role of mirl's own,
spelled by the row's name and the role's word, `arm64ec.x64`.

Source: [`src/ir/type/calling.mach`](../../../../src/ir/type/calling.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Role`](#role) | `tag` | the role a row plays beside its abi's own row: arm64ec's bridge, the only bridge mirl carries, and mach's own convention |
| [`Calling`](#calling) | `rec` | the convention a signature is called under |
| [`Spelling`](#spelling) | `rec` | a row's spelling, held in place |

| Functions | |
| :--- | :--- |
| [`own`](#own) | the abi's own row |
| [`same_role`](#same_role) | whether two roles are one |
| [`same`](#same) | whether two signatures are called under one row, or both under the default |
| [`hash`](#hash) | a hash of the row a signature is called under, by the abi's name and the role, so it is the same on every run and stays when the row is restated on another architecture |
| [`restate`](#restate) | the row of another architecture a row is restated as, of the same name and role, none when the architecture has no row of the name |
| [`spell`](#spell) | a row's spelling: the abi's name, then a dot and the role's word for a bridge role |
| [`arch_named`](#arch_named) | the row of mink's architecture catalog a text spells |
| [`abi_named`](#abi_named) | the psabi row of an architecture a text spells, none when its family has none of that name for it |
| [`resolve`](#resolve) | the row a spelling names on an architecture: a psabi row of it by its name, or by its name, a dot and a bridge role's word |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `DEFAULT` | `opt[Calling]` | `opt[Calling].none{...}` | the target's default row, which a signature that names none is called under |
| `SPELLED` | `usize` | `64` | the most bytes a spelling takes |

## Types

### Role

```mach
pub tag Role: u8 {
    own;
    x64;
    native;
    check;
    mach;
}
```

the role a row plays beside its abi's own row: arm64ec's bridge, the only
bridge mirl carries, and mach's own convention

| Case | Payload | |
| :--- | :--- | :--- |
| `own` |  | the abi's own row, spelled by the abi's name alone |
| `x64` |  | the row emulated x64 code is reached under, `.x64` |
| `native` |  | the abi's row with the callee's address leading, `.native` |
| `check` |  | the row of the call that checks an indirect callee, `.check` |
| `mach` |  | mach's own convention for calls no foreign code makes or takes, its frame the abi's own, `.mach` |

### Calling

```mach
pub rec Calling {
    abi:  *mink.catalog.arch.Abi;
    role: Role;
}
```

the convention a signature is called under

| Field | Type | |
| :--- | :--- | :--- |
| `abi` | `*mink.catalog.arch.Abi` | mink's psabi row |
| `role` | `Role` | the role the row plays beside the abi's own |

### Spelling

```mach
pub rec Spelling {
    bytes: [SPELLED]u8;
    len:   usize;
}
```

a row's spelling, held in place

| Field | Type | |
| :--- | :--- | :--- |
| `bytes` | `[SPELLED]u8` | its bytes |
| `len` | `usize` | how many |

## Functions

### own

```mach
pub fun own(abi: *mink.catalog.arch.Abi) Calling
```

the abi's own row

### same_role

```mach
pub fun same_role(a: Role, b: Role) bool
```

whether two roles are one

### same

```mach
pub fun same(a: opt[Calling], b: opt[Calling]) bool
```

whether two signatures are called under one row, or both under the default

### hash

```mach
pub fun hash(h: u64, c: opt[Calling]) u64
```

a hash of the row a signature is called under, by the abi's name and the
role, so it is the same on every run and stays when the row is restated on
another architecture

### restate

```mach
pub fun restate(c: Calling, arch: *mink.catalog.arch.Arch) opt[Calling]
```

the row of another architecture a row is restated as, of the same name and
role, none when the architecture has no row of the name

### spell

```mach
pub fun spell(c: Calling, s: *Spelling) View
```

a row's spelling: the abi's name, then a dot and the role's word for a
bridge role. the view is of `s`

### arch_named

```mach
pub fun arch_named(v: View) opt[*mink.catalog.arch.Arch]
```

the row of mink's architecture catalog a text spells

### abi_named

```mach
pub fun abi_named(arch: *mink.catalog.arch.Arch, v: View) opt[*mink.catalog.arch.Abi]
```

the psabi row of an architecture a text spells, none when its family has
none of that name for it

### resolve

```mach
pub fun resolve(arch: *mink.catalog.arch.Arch, v: View) opt[Calling]
```

the row a spelling names on an architecture: a psabi row of it by its name,
or by its name, a dot and a bridge role's word. none when it names none

