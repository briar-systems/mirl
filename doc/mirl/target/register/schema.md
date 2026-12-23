[mirl](../../README.md) / [target](../README.md) / [register](README.md) / **schema**

# mirl.target.register.schema

the attribute schema of the register family

a function that states `naked` with the datum 1 is its body as written:
selection moves none of its parameters, which arrive where the convention
places them, and the frame lays no prologue, epilogue or save around it.

one that states `noreturn` with the datum 1 beside it never returns, as a
program's entry or a thread's first code, and holds no return address: its
frame is the outermost one, which it states to the object's unwind table.
a function mirl lays the frame of holds its return address wherever its
control goes, so `noreturn` is refused without `naked`.

a thunk of a bridge between two conventions' code states each function it
serves by name, as `entry`, `exit` or `guest`, which the emitter states to
the object as its bridges.

Source: [`src/target/register/schema.mach`](../../../../src/target/register/schema.mach)

Uses types from [`mirl.ir.id`](../../ir/id.md).

| Functions | |
| :--- | :--- |
| [`naked`](#naked) | whether function `f` of `m` states `naked` |
| [`noreturn`](#noreturn) | whether function `f` of `m` states `noreturn`, so its frame is the outermost one |
| [`is`](#is) | whether an attribute is the register family's of a name |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `FAMILY` | `str` | `"register"` | the family word every register attribute is spelled with |
| `NAKED` | `str` | `"naked"` | the attributes of a function that is its body as written, by name |
| `NORETURN` | `str` | `"noreturn"` |  |
| `NAKED_DATUM` | `Violation` | `Violation{...}` | the ways an attribute breaks its entry's rule |
| `NORETURN_DATUM` | `Violation` | `Violation{...}` |  |
| `NORETURN_ALONE` | `Violation` | `Violation{...}` |  |
| `SERVED_DATUM` | `Violation` | `Violation{...}` |  |
| `ENTRY` | `str` | `"entry"` | the roles a thunk of a bridge serves a function in, each datum the name of the function served: an entry thunk the function an emulated caller enters, an exit thunk the callee a native caller leaves for, and a guest exit thunk the callee it stands in for |
| `EXIT` | `str` | `"exit"` |  |
| `GUEST` | `str` | `"guest"` |  |
| `SCHEMA` | `Schema` | `Schema{...}` |  |

## Functions

### naked

```mach
pub fun naked(m: *Module, f: mirl.ir.id.Function) bool
```

whether function `f` of `m` states `naked`

### noreturn

```mach
pub fun noreturn(m: *Module, f: mirl.ir.id.Function) bool
```

whether function `f` of `m` states `noreturn`, so its frame is the outermost one

### is

```mach
pub fun is(at: *Attribute, name: str) bool
```

whether an attribute is the register family's of a name

