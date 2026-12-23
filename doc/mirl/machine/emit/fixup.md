[mirl](../../README.md) / [machine](../README.md) / [emit](README.md) / **fixup**

# mirl.machine.emit.fixup

the set's fixup kind for a relocation kind

a machine operand names the relocation kind it is applied under, a row of
mink's vocabulary, and masc's operands name the set's own fixup kinds, which
the set binds to those rows, each on the architectures the binding names.
this is the set's bindings on one architecture read backwards, an index
built once and searched by the kind, so a kind another architecture of the
set binds otherwise, as i386's NTPOFF beside x86-64's TPOFF on TPOFF32, is
never a second candidate.

Source: [`src/machine/emit/fixup.mach`](../../../../src/machine/emit/fixup.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Index`](#index) | `rec` | the bindings of one set, ordered by kind |
| [`Found`](#found) | `tag` | what a relocation kind comes to in a set |

| Functions | |
| :--- | :--- |
| [`make`](#make) | index a set's bindings on an architecture |
| [`dnit`](#dnit) | give back an index's storage |
| [`find`](#find) | the fixup kind a relocation kind is applied as |

---

## Types

### Index

```mach
pub rec Index {
    pairs: std.collections.vector.Vector[Pair];
}
```

the bindings of one set, ordered by kind

### Found

```mach
pub tag Found: u8 {
    bound: masc.core.operand.FixupKind;
    unbound;
    ambiguous;
}
```

what a relocation kind comes to in a set

| Case | Payload | |
| :--- | :--- | :--- |
| `bound` | `masc.core.operand.FixupKind` | the fixup kind |
| `unbound` |  | the set binds no fixup kind to it |
| `ambiguous` |  | the set binds several and the operand's own is none of them |

## Functions

### make

```mach
pub fun make(a: *std.allocator.Allocator, s: *masc.core.set.Set, arch: *Arch) res[Index, std.allocator.Error]
```

index a set's bindings on an architecture

### dnit

```mach
pub fun dnit(x: *Index) err[std.allocator.Error]
```

give back an index's storage

### find

```mach
pub fun find(x: *Index, kind: *mink.model.reloc.Kind, own: masc.core.operand.FixupKind) Found
```

the fixup kind a relocation kind is applied as

| Parameter | |
| :--- | :--- |
| `x` | the index |
| `kind` | the relocation kind |
| `own` | the fixup kind the operand takes by default, preferred among several |

