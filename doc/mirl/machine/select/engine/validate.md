[mirl](../../../README.md) / [machine](../../README.md) / [select](../README.md) / [engine](README.md) / **validate**

# mirl.machine.select.engine.validate

checking a target's table once, as its index is made: every rule, loop, case, jump and landing against the schema of
`mirl.machine.select.rule`

Source: [`src/machine/select/engine/validate.mach`](../../../../../src/machine/select/engine/validate.mach)

| Functions | |
| :--- | :--- |
| [`defect`](#defect) | |
| [`named`](#named) | the register a source names, fixed in masc's file or named by the convention's row, none for a source of another kind or one the row does not name |
| [`convened`](#convened) | whether a source names a register of the convention's row |
| [`tabled`](#tabled) | whether an emitted instruction is a jump table, whose operands the root's edges give |
| [`index`](#index) | make a record's table ready for a target, checking it against the schema, once per build |
| [`index_dnit`](#index_dnit) | give back an index, once no selector over it is left |

---

## Functions

### defect

```mach
pub fun defect(rule: u32, constant: bool, what: str) Error
```

### named

```mach
pub fun named(c: *Registers, s: Source) opt[masc.core.register.Id]
```

the register a source names, fixed in masc's file or named by the
convention's row, none for a source of another kind or one the row does not
name

### convened

```mach
pub fun convened(s: Source) bool
```

whether a source names a register of the convention's row

### tabled

```mach
pub fun tabled(emit: *Emit) bool
```

whether an emitted instruction is a jump table, whose operands the root's edges give

### index

```mach
pub fun index(a: *std.allocator.Allocator, isa: *Isa, target: *Target, context: *masc.core.state.Context, convention: *Registers) res[Index, Error]
```

make a record's table ready for a target, checking it against the schema,
once per build

| Parameter | |
| :--- | :--- |
| `a` | the allocator the index takes |
| `isa` | the record of the target's instruction set |
| `target` | the target |
| `context` | the target's selection under its architecture's state |
| `convention` | the registers of the target's default convention row, nil for a selection with no convention row, where a rule naming one of its registers is refused when it emits |
| **returns** | the index, or the first defect of the table, or a type the target reaches that the holds do not give exactly one class |

### index_dnit

```mach
pub fun index_dnit(x: *Index) err[std.allocator.Error]
```

give back an index, once no selector over it is left

