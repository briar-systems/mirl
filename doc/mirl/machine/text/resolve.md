[mirl](../../README.md) / [machine](../README.md) / [text](README.md) / **resolve**

# mirl.machine.text.resolve

what the names of a machine form text mean, resolved from a target

a target's instruction set is the one masc's registry serves its
architecture with, and its memory-backed classes are the ones of that set's
record in the registry of mirl.machine.isa records the caller hands in, none
when it carries no record of the set. an architecture no set serves is
refused, naming it, and no other environment stands in for it.

Source: [`src/machine/text/resolve.mach`](../../../../src/machine/text/resolve.mach)

Uses types from [`mirl.ir.module`](../../ir/module.md).

| Type | | |
| :--- | :--- | :--- |
| [`Error`](#error) | `tag` | why a text's environment could not be resolved |

| Functions | |
| :--- | :--- |
| [`of`](#of) | the environment of a module's target, through masc's registry and the record of the set in `isas` |

---

## Types

### Error

```mach
pub tag Error: u8 {
    target:       mirl.ir.module.Tuple;
    unregistered: str;
    alloc:        std.allocator.Error;
}
```

why a text's environment could not be resolved

| Case | Payload | |
| :--- | :--- | :--- |
| `target` | `mirl.ir.module.Tuple` | the module's tuple is no row of the target table, as the module spells it |
| `unregistered` | `str` | no registered instruction set serves the architecture, named |
| `alloc` | `std.allocator.Error` | the allocator refused storage |

## Functions

### of

```mach
pub fun of(m: *Module, isas: *Isas) res[Env, Error]
```

the environment of a module's target, through masc's registry and the
record of the set in `isas`

