[mirl](../README.md) / [ir](README.md) / **journal**

# mirl.ir.journal

the journal of a body: what each edit made through the body's functions (`mirl.ir.body`) changed, in order

every edit appends the changes it makes, and the journal's revision is the count of changes ever appended, so a
reader that holds facts of the body as of one revision reads what changed since from the entries past it. the
journal keeps entries only while some reader holds facts of the body (`open`), and a reader whose revision falls
before the first entry kept finds no history and reads the body afresh. a change the body's functions cannot
describe, such as a write to its records in place, is `whole`, which says that anything may have changed.
doc/analysis/journal.md states the contract each analysis keeps over it.

Source: [`src/ir/journal.mach`](../../../src/ir/journal.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Arc`](#arc) | `rec` | an edge between two blocks, or the two blocks a move takes instructions between |
| [`Entry`](#entry) | `tag` | one change an edit made |
| [`Journal`](#journal) | `rec` | a body's journal |

| Functions | |
| :--- | :--- |
| [`init`](#init) | an empty journal at revision 0, kept by no reader |
| [`dnit`](#dnit) | give back a journal's storage |
| [`revision`](#revision) | the revision the body stands at: every change ever appended |
| [`record`](#record) | append a change |
| [`since`](#since) | the changes made since revision `from`, valid until the next change, none where the journal no longer holds them |
| [`open`](#open) | a reader begins holding facts of the body, so the journal keeps its entries from now on |
| [`close`](#close) | a reader holds no facts of the body any more |
| [`trim`](#trim) | forget the entries before revision `from`, which no reader needs any more |

---

## Types

### Arc

```mach
pub rec Arc {
    from: Block;
    to:   Block;
}
```

an edge between two blocks, or the two blocks a move takes instructions between

| Field | Type | |
| :--- | :--- | :--- |
| `from` | `Block` | its source |
| `to` | `Block` | its target |

### Entry

```mach
pub tag Entry: u8 {
    whole;
    values;
    records;
    contents: Block;
    moved:    Arc;
    linked:   Arc;
    unlinked: Arc;
    made:     Block;
    erased:   Block;
}
```

one change an edit made

| Case | Payload | |
| :--- | :--- | :--- |
| `whole` |  | anything may have changed |
| `values` |  | what values are changed past the instructions it notes: their types, their definitions, the proofs and promises, or how the entry's parameters arrive |
| `records` |  | only value binding records changed |
| `contents` | `Block` | the instructions a block places changed, or their operations, operands, results, edge arguments, metadata or order, and no edge's target |
| `moved` | `Arc` | instructions holding no edge moved from one block to another, or within one, unchanged |
| `linked` | `Arc` | an edge from an instruction placed in a block was added, once for each edge, parallel ones included |
| `unlinked` | `Arc` | an edge from an instruction placed in a block was removed, once for each edge |
| `made` | `Block` | a block was made, holding nothing and entered by no edge |
| `erased` | `Block` | a block was erased |

### Journal

```mach
pub rec Journal {
    base:    u64;
    entries: std.collections.vector.Vector[Entry];
    readers: u32;
}
```

a body's journal

| Field | Type | |
| :--- | :--- | :--- |
| `base` | `u64` | the revision of the first entry kept |
| `entries` | `std.collections.vector.Vector[Entry]` | the entries kept, in the order the edits made them |
| `readers` | `u32` | how many readers hold facts of the body, entries kept only while one does |

## Functions

### init

```mach
pub fun init(a: *std.allocator.Allocator) Journal
```

an empty journal at revision 0, kept by no reader

### dnit

```mach
pub fun dnit(j: *Journal) err[std.allocator.Error]
```

give back a journal's storage

### revision

```mach
pub fun revision(j: *Journal) u64
```

the revision the body stands at: every change ever appended

### record

```mach
pub fun record(j: *Journal, e: Entry)
```

append a change. a journal no reader keeps counts it and keeps nothing, and a refused append forgets the history
instead, so a reader finds none and reads the body afresh

### since

```mach
pub fun since(j: *Journal, from: u64) opt[Slice[Entry]]
```

the changes made since revision `from`, valid until the next change, none where the journal no longer holds them

### open

```mach
pub fun open(j: *Journal)
```

a reader begins holding facts of the body, so the journal keeps its entries from now on

### close

```mach
pub fun close(j: *Journal)
```

a reader holds no facts of the body any more. with no reader left the entries go

### trim

```mach
pub fun trim(j: *Journal, from: u64)
```

forget the entries before revision `from`, which no reader needs any more. the entries are moved down only once
half of them can go, so trimming after every read costs no more than the entries appended

