[mirl](../../README.md) / [target](../README.md) / [wasm](README.md) / **module**

# mirl.target.wasm.module

a scheduled module as one relocatable wasm object, stated through masc's wasm module maker as mink's neutral object

the object is a valid module binary with a "linking" section, as tool-conventions' Linking.md states, which mink
writes from the neutral object and links into a final module. its functions another module defines are imported from
env, named explicitly by no symbol, so the link keeps each nothing defines from the module a claim or the host names,
and what the link defines by the name mink's link gives it
(mink.link.wasm.made): its linear memory as env.__linear_memory, its stack pointer as env.__stack_pointer, and
where a body calls through the table, the table as env.__indirect_function_table. without Linking.md's
call-indirect-overlong feature a call_indirect's table is a single byte no relocation reaches, so the table is named
by its import alone. the globals the module defines that name one section share one data segment named by it, so
the link keeps or drops them together, and a global that names none is a data segment of its own, named by the kind
of section its placement takes, then a dot and its name. the segments are laid out from 0 so each global has an
address in the object's own layout, and a global another module defines is an undefined data symbol. the object's symbols are every function,
every global and the stack pointer in the order mirl.target.wasm.relocation gives, each bound and shown by its
linkage, a function another module defines and the stack pointer naming their imports. every symbolic operand of a
body and every address in an initial value is a relocation of its body's or segment's section at its offset there,
of the neutral kind of its fixup's site. a symbol the module marks exported has an export directive, and the object
has no export, table or element segment of its own, as the link lays them out. the target features the code uses are
the object's wasm-features trait, and where the module states source files the object states the line records of
its bodies (mirl.target.wasm.line), which mink lowers to a DWARF line table.

Source: [`src/target/wasm/module.mach`](../../../../src/target/wasm/module.mach)

| Functions | |
| :--- | :--- |
| [`compile`](#compile) | compile a scheduled module into mink's relocatable object of one wasm module |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `PAGE` | `u64` | `0x1_0000` | the bytes of a page of linear memory |
| `IMPORTS` | `str` | `"env"` | the module an object names for every import, as the tool conventions name an import its producer attributes to no module: the link gives each the module a claim or the host names |

## Functions

### compile

```mach
pub fun compile(a: *std.allocator.Allocator, m: *Module, b: *Build, t: *Target, debug: bool, warnings: *std.collections.vector.Vector[Warning]) res[mink.model.object.Object, Error]
```

compile a scheduled module into mink's relocatable object of one wasm module

| Parameter | |
| :--- | :--- |
| `a` | the allocator every stage and the object take |
| `m` | the module, scheduled |
| `b` | the build the family opened |
| `t` | the target |
| `debug` | whether the build asks for debug information, the module's line records stated only then |
| `warnings` | the list each warning the module gives is appended to |
| **returns** | the object, or why it was not made |

