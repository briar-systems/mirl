[mirl](../../README.md) / [machine](../README.md) / [select](README.md) / **form**

# mirl.machine.select.form

the rules a table's address forms complete

a rule that names an access (`rule.Access`) is selected as one rule per
form of the table that completes it, those forms that save more first and
forms that save as much in table order: an instance. its nodes are the rule's, followed by the form's past its node 0,
which stands for the access and is the node and operand the access reads,
or with the form's node 1 taken as the root where the access is an address
the root computes. its expansion is the rule's expansion of the form's
kind, the sources `access` and `part` replaced with the form's address,
and its cost the rule's less what the form saves. a rule that names no
access is its own one instance. the instances are made once per build,
and selection reads them in place of the table's rules, so an operation is
written once and an address form once, and neither multiplies the other.

Source: [`src/machine/select/form.mach`](../../../../src/machine/select/form.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Defect`](#defect) | `rec` | a table that breaks the contract of its forms |
| [`Error`](#error) | `tag` | why the instances were not made |
| [`Instances`](#instances) | `rec` | every instance of a table's rules, each the instance of one rule and at most one form |

| Functions | |
| :--- | :--- |
| [`dnit`](#dnit) | give back what `x` holds |
| [`build`](#build) | the instances of a table's rules |
| [`rules_of`](#rules_of) | the instances as the table's rules are read |
| [`folds`](#folds) | whether a load or store rule of table `t` and a form completing it name an address of reach `r` in the access's memory operand (`mirl.target.folding`): the form's nodes take the address as `mirl.legal.address` forms it, a displacement over an index scaled by a shift or a product, and every position of the rule's expansion taking a part of the address holds that part as selection asks of it |
| [`takes`](#takes) | whether a rule of table `t` covers operation `code` over packed lanes and the load of one of its operands (`mirl.target.folding`) |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NONE` | `u32` | `0xffffffff` | no node or operand |
| `UNREAD` | `str` | `"an access reads no operand or result of its rule"` | what a form or an access breaks in a rule table |
| `NO_ACCESS` | `str` | `"a form has no node 0 for the access"` |  |
| `FORM_NODE` | `str` | `"a form's node reads a node after it or no operand of the access"` |  |
| `FORM_REF` | `str` | `"a form names an operand its nodes do not give"` |  |
| `UNBASED` | `str` | `"an access's part names a base, an index or a write back its form does not have"` |  |
| `SPLIT` | `str` | `"an access's part reads an address its form cannot give as parts"` |  |
| `BACK` | `str` | `"a form writes back a node it does not have, or names no base to write it into"` |  |
| `TOO_MANY` | `str` | `"a rule and a form together have more nodes than a pattern holds"` |  |
| `UNACCESSED` | `str` | `"a rule names its access in a source but states no access"` |  |

## Types

### Defect

```mach
pub rec Defect {
    rule: u32;
    form: u32;
    what: str;
}
```

a table that breaks the contract of its forms

| Field | Type | |
| :--- | :--- | :--- |
| `rule` | `u32` | the rule's index in the table |
| `form` | `u32` | the form's index, NONE where the rule breaks it alone |
| `what` | `str` | what it breaks |

### Error

```mach
pub tag Error: u8 {
    alloc:  std.allocator.Error;
    defect: Defect;
}
```

why the instances were not made

| Case | Payload | |
| :--- | :--- | :--- |
| `alloc` | `std.allocator.Error` | the allocator refused |
| `defect` | `Defect` | the table breaks the contract |

### Instances

```mach
pub rec Instances {
    rules:   std.collections.vector.Vector[Rule];
    origins: std.collections.vector.Vector[u32];
    forms:   std.collections.vector.Vector[u32];
    nodes:   std.collections.vector.Vector[Node];
    emits:   std.collections.vector.Vector[Emit];
    sources: std.collections.vector.Vector[Source];
}
```

every instance of a table's rules, each the instance of one rule and at
most one form

| Field | Type | |
| :--- | :--- | :--- |
| `rules` | `std.collections.vector.Vector[Rule]` | the instances, in the order selection breaks ties in |
| `origins` | `std.collections.vector.Vector[u32]` | per instance, the table's rule it is |
| `forms` | `std.collections.vector.Vector[u32]` | per instance, the form completing it, NONE for a rule with no access |
| `nodes` | `std.collections.vector.Vector[Node]` | the nodes of the instances of forms |
| `emits` | `std.collections.vector.Vector[Emit]` | their expansions |
| `sources` | `std.collections.vector.Vector[Source]` | the sources of those expansions |

## Functions

### dnit

```mach
pub fun dnit(x: *Instances) err[std.allocator.Error]
```

give back what `x` holds

### build

```mach
pub fun build(a: *std.allocator.Allocator, t: *Table) res[Instances, Error]
```

the instances of a table's rules

| Parameter | |
| :--- | :--- |
| `a` | the allocator they take |
| `t` | the table |

### rules_of

```mach
pub fun rules_of(x: *Instances) Rules
```

the instances as the table's rules are read

### folds

```mach
pub fun folds(t: *Table, r: Reach) bool
```

whether a load or store rule of table `t` and a form completing it name an address of reach `r` in the access's
memory operand (`mirl.target.folding`): the form's nodes take the address as `mirl.legal.address` forms it, a
displacement over an index scaled by a shift or a product, and every position of the rule's expansion taking a part
of the address holds that part as selection asks of it. a rule's type tests are not read, so the answer is the one
for the access the table names best

### takes

```mach
pub fun takes(t: *Table, code: Opcode) bool
```

whether a rule of table `t` covers operation `code` over packed lanes and the load of one of its operands
(`mirl.target.folding`). as in `folds` a rule's type tests are read for no more than that it takes lanes, so the
answer is the one for the lanes the table takes best

