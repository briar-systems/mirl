[mirl](../../README.md) / [machine](../README.md) / [select](README.md) / **datum**

# mirl.machine.select.datum

the data a selection table's rules read from read-only data, and the globals that hold them

a rule names a datum where it names a symbol (`rule.Ref.datum`), so a rule
reads one through whatever its target forms a symbol's address with: x86-64's
rip-relative memory operand, or the two instructions aarch64's adrp and ldr or
risc-v's auipc and a load are. selection runs per function, possibly on
several threads, and adds nothing to the module, so the pool legalisation
makes each datum a global first: local, constant, its bytes at its alignment,
one per bytes and alignment, named by mirl's prefix, `data`, the alignment
and every byte in hex from the first, as `__mirl_data16_ffffffffffffff7f...`.
it makes one for every datum a rule names whose root's opcode an instruction
has and whose root's type tests that instruction passes
(`mirl.machine.timing.may_select`), its other nodes, its hook and its rows'
requirements left out. that is every rule the engine may choose for the
instruction whatever extensions its function adds, so the engine always
finds the global it reads.

a datum a former computes from a rule's root (`rule.Ref.formed`), as the
vector of indices a shuffle's lanes make, is made the same way for every
instruction the engine may choose the rule for, laid out from that
instruction alone, so two instructions of one lane list read one global.

a datum is a constant of the table or of the root's immediates and types,
public, and the address it is read at is the global's, so reading one reads
nothing of the program.

Source: [`src/machine/select/datum.mach`](../../../../src/machine/select/datum.mach)

Uses types from [`mirl.ir.id`](../../ir/id.md), [`mirl.machine.select.rule`](rule.md).

| Type | | |
| :--- | :--- | :--- |
| [`Walk`](#walk) | `rec` | the datum operand `k` of instruction `e` of expansion `x` of a rule names, none where it names none, counting every expansion of the rule in order (`rule.expansions`) and stopping past the last |

| Functions | |
| :--- | :--- |
| [`well_formed`](#well_formed) | whether a datum keeps the schema: some bytes, at most MAX_DATUM, at an alignment that is a power of two of at most three digits |
| [`name`](#name) | the name of the global a datum is read from, written at `out`, which holds MAX_NAME bytes, for a datum that keeps the schema |
| [`symbol`](#symbol) | the global of the module a datum is read from, none where the module holds no global of its name |
| [`named`](#named) | the datum a source names, a datum of the table or one formed from the root, none for a source that names none |
| [`formed`](#formed) | the datum a former lays out at `buffer`, which holds MAX_DATUM bytes, for the root of a match, none where the root makes none |
| [`next`](#next) | the next datum a rule names from a walk on, none past the last |
| [`reads`](#reads) | whether a rule names some datum |
| [`forms`](#forms) | whether a rule names a datum formed from its root, whose bytes differ by the instruction it is chosen for |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `MAX_NAME` | `usize` | `24 + 2 * rule.MAX_DATUM::usize` | the most bytes a datum's name holds: the prefix, `data`, an alignment of up to three digits, `_` and two digits a byte |

## Types

### Walk

```mach
pub rec Walk {
    x: u32;
    e: u32;
    k: u32;
}
```

the datum operand `k` of instruction `e` of expansion `x` of a rule names,
none where it names none, counting every expansion of the rule in order
(`rule.expansions`) and stopping past the last

| Field | Type | |
| :--- | :--- | :--- |
| `x` | `u32` | the expansion |
| `e` | `u32` | the instruction in it |
| `k` | `u32` | the operand of it |

## Functions

### well_formed

```mach
pub fun well_formed(d: *Datum) bool
```

whether a datum keeps the schema: some bytes, at most MAX_DATUM, at an
alignment that is a power of two of at most three digits

### name

```mach
pub fun name(d: *Datum, out: *u8) View
```

the name of the global a datum is read from, written at `out`, which holds
MAX_NAME bytes, for a datum that keeps the schema

### symbol

```mach
pub fun symbol(m: *Module, d: *Datum) opt[mirl.ir.id.Symbol]
```

the global of the module a datum is read from, none where the module holds
no global of its name

### named

```mach
pub fun named(s: Source) opt[Ref]
```

the datum a source names, a datum of the table or one formed from the root,
none for a source that names none

### formed

```mach
pub fun formed(f: mirl.machine.select.rule.Former, mt: *Match, buffer: *u8) opt[Datum]
```

the datum a former lays out at `buffer`, which holds MAX_DATUM bytes, for
the root of a match, none where the root makes none. its reader checks it
keeps the schema

### next

```mach
pub fun next(r: *Rule, w: *Walk) opt[Ref]
```

the next datum a rule names from a walk on, none past the last. a datum named
twice is met twice

### reads

```mach
pub fun reads(r: *Rule) bool
```

whether a rule names some datum

### forms

```mach
pub fun forms(r: *Rule) bool
```

whether a rule names a datum formed from its root, whose bytes differ by
the instruction it is chosen for

