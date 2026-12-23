[mirl](../../README.md) / [machine](../README.md) / [select](README.md) / **candidates**

# mirl.machine.select.candidates

the rules an instruction can match, found by what defines its operands and
by the type of the value its rules' type tests most often read

rules are grouped by the opcode of their root, and each group is split by
what its rules ask of the root's first two operands: a constant, or the
result of an instruction of an opcode, which a child node covers. a group
is split again by the type of its key, the operand or result of the root
the type tests of most of its rules read, by the classes those tests name.
an instruction looks up its opcode, the shapes of those two operands and
the type of its key, and reads one list of rules, those of its group whose
pattern can match it and whose tests of the key can hold, in the group's
order: the rules whose root names a form first, as legalisation leaves a
form's parts for its rules to take whole (`mirl.ir.form`), then by cost,
the least first, and rules of one cost in table order. the
lists only drop rules `matches` or a type test of `guard` would refuse, so
the first rule of a list that matches and holds is the first of the group.

a type is read through its atom: the classes the tests name split every
type into atoms, and each class holds of every type of an atom or of none.
an integer of a width some test names is an atom of its own, as is a float
of a format some test names, and every other integer, float, pointer or
kind of type falls into one atom per kind, a vector into one per atom of
its lanes. a class a test names holds of an atom as it holds of its types,
so whether a rule's tests of the key can hold is known for each atom once.

a root that commutes matches its two operands either way round, so
each of its lists holds the rules that stand either way, and a key that is
one of those two operands is read of both, an atom only when both are of
it. the lists and the atoms are built once per build from the table.

the constant rules are one group of their own, with no shapes, keyed by the
constant they build.

Source: [`src/machine/select/candidates.mach`](../../../../src/machine/select/candidates.mach)

Uses types from [`mirl.ir.opcode.row`](../../ir/opcode/row.md), [`mirl.ir.type.table`](../../ir/type/table.md).

| Type | | |
| :--- | :--- | :--- |
| [`Split`](#split) | `rec` | how the rules of one root opcode are split by the shapes they ask of its first two operands, class 0 of each being every shape they do not ask, and by the atom of its key, class 0 being every rule |
| [`Candidates`](#candidates) | `rec` | the rule lists of a table |

| Functions | |
| :--- | :--- |
| [`defined_by`](#defined_by) | the shape of an operand a result of an instruction of opcode `op` defines |
| [`atom_of`](#atom_of) | the atom of a type, NONE for one the table refuses or a vector of vectors |
| [`split_of`](#split_of) | how an instruction of opcode index `op` is keyed, the split itself, which names the key and whether it is paired |
| [`list`](#list) | the list for an instruction of opcode index `op`, whose first two operands have the shapes `left` and `right` and whose key is of atom `atom`, NONE where it has no key or none of an atom, as its position in `starts` |
| [`dnit`](#dnit) | give back what `c` holds |
| [`build`](#build) | the lists of a table's rules |
| [`build_constants`](#build_constants) | the lists of a table's constant rules, one group read as opcode index 0, whose shapes are always ANY |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `ANY` | `u32` | `0` | the shape of an operand no rule of a group asks about |
| `CONSTANT` | `u32` | `1` | the shape of a constant operand |
| `NONE` | `u32` | `0xffffffff` | a group with no key, or a key whose type is of no atom |
| `RESULTS` | `u32` | `16` | the key of operand k of the root is k, of result k is RESULTS + k, and the constant a constant rule builds is BUILT |
| `BUILT` | `u32` | `32` |  |

## Types

### Split

```mach
pub rec Split {
    left:   u32;
    lefts:  u32;
    right:  u32;
    rights: u32;
    key:    u32;
    paired: bool;
    types:  u32;
    kinds:  u32;
    cells:  u32;
}
```

how the rules of one root opcode are split by the shapes they ask of its
first two operands, class 0 of each being every shape they do not ask, and
by the atom of its key, class 0 being every rule

| Field | Type | |
| :--- | :--- | :--- |
| `left` | `u32` | where the shapes asked of operand 0 start in `keys` |
| `lefts` | `u32` | how many there are |
| `right` | `u32` | where the shapes asked of operand 1 start in `keys` |
| `rights` | `u32` | how many there are |
| `key` | `u32` | the operand or result whose type the split reads, NONE for none |
| `paired` | `bool` | the key is operand 0 of a root that commutes, read of operands 0 and 1 alike |
| `types` | `u32` | where the class of each atom starts in `types` |
| `kinds` | `u32` | how many classes of atom there are, 1 for a group with no key |
| `cells` | `u32` | where its kinds * (lefts + 1) * (rights + 1) lists start in `starts` |

### Candidates

```mach
pub rec Candidates {
    splits:  std.collections.vector.Vector[Split];
    keys:    std.collections.vector.Vector[u32];
    widths:  std.collections.vector.Vector[u32];
    formats: std.collections.vector.Vector[u32];
    types:   std.collections.vector.Vector[u32];
    starts:  std.collections.vector.Vector[u32];
    rules:   std.collections.vector.Vector[u32];
    swaps:   std.collections.vector.Vector[u32];
    turns:   std.collections.vector.Vector[u32];
}
```

the rule lists of a table

| Field | Type | |
| :--- | :--- | :--- |
| `splits` | `std.collections.vector.Vector[Split]` | per ir opcode, how its rules are split, or one split of every constant rule |
| `keys` | `std.collections.vector.Vector[u32]` | the shapes each split asks |
| `widths` | `std.collections.vector.Vector[u32]` | the integer widths the table's tests name, each an atom |
| `formats` | `std.collections.vector.Vector[u32]` | the float formats the table's tests name, each an atom |
| `types` | `std.collections.vector.Vector[u32]` | per keyed split, the class of each atom |
| `starts` | `std.collections.vector.Vector[u32]` | where each list starts in `rules`, then one past the last list |
| `rules` | `std.collections.vector.Vector[u32]` | the rule indices of every list, each in its group's order |
| `swaps` | `std.collections.vector.Vector[u32]` | per rule, one bit per node whose operands commute, which selects the ways round it is tried |
| `turns` | `std.collections.vector.Vector[u32]` | per rule, one bit per node the pattern states exchanged, always taken the other way round |

## Functions

### defined_by

```mach
pub fun defined_by(op: mirl.ir.opcode.row.Opcode) u32
```

the shape of an operand a result of an instruction of opcode `op` defines

### atom_of

```mach
pub fun atom_of(c: *Candidates, t: *mirl.ir.type.table.Table, ty: Type) u32
```

the atom of a type, NONE for one the table refuses or a vector of vectors

| Parameter | |
| :--- | :--- |
| `c` | the lists |
| `t` | the type table the type is of |
| `ty` | the type |

### split_of

```mach
pub fun split_of(c: *Candidates, op: u32) *Split
```

how an instruction of opcode index `op` is keyed, the split itself, which
names the key and whether it is paired

### list

```mach
pub fun list(c: *Candidates, op: u32, left: u32, right: u32, atom: u32) u32
```

the list for an instruction of opcode index `op`, whose first two operands
have the shapes `left` and `right` and whose key is of atom `atom`, NONE
where it has no key or none of an atom, as its position in `starts`

### dnit

```mach
pub fun dnit(c: *Candidates) err[std.allocator.Error]
```

give back what `c` holds

### build

```mach
pub fun build(a: *std.allocator.Allocator, rules: Rules, count: u32) res[Candidates, std.allocator.Error]
```

the lists of a table's rules

| Parameter | |
| :--- | :--- |
| `a` | the allocator they take |
| `rules` | the rules, each root's opcode below `count` |
| `count` | how many ir opcodes there are |

### build_constants

```mach
pub fun build_constants(a: *std.allocator.Allocator, rules: Rules) res[Candidates, std.allocator.Error]
```

the lists of a table's constant rules, one group read as opcode index 0,
whose shapes are always ANY

| Parameter | |
| :--- | :--- |
| `a` | the allocator they take |
| `rules` | the constant rules |

