[mirl](../../README.md) / [machine](../README.md) / [copy](README.md) / **move**

# mirl.machine.copy.move

the moves a set states between locations, and their index

a set states each way it moves the whole value of one location into
another as a row of masc's catalog and what each of its operand positions
takes, and each way it exchanges two locations of one class. the lowering of
copies finds the row of a pair here and nowhere else, so it names no
instruction. a move is found by the classes of its two locations and the
storage they take through the selection, which must be exactly the bits it
moves, so one class whose width follows an extension, as risc-v's float
registers follow f, d and q, states one move per width and the selection
admits the one that fits. a move another replaces under an extension
requires that extension missing, so one move of a pair is ever admitted.

Source: [`src/machine/copy/move.mach`](../../../../src/machine/copy/move.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Part`](#part) | `tag` | what an operand position of a move takes |
| [`Parts`](#parts) | `rec` | parts as a pointer to static parts and a count |
| [`Move`](#move) | `rec` | one way the set moves the whole value of a location into another |
| [`Moves`](#moves) | `rec` | moves as a pointer to static moves and a count |
| [`Table`](#table) | `rec` | a set's moves |
| [`Index`](#index) | `rec` | the admitted moves of a table, for one selection and one set of locations |
| [`Listed`](#listed) | `rec` | a move of the table the index refuses |
| [`Error`](#error) | `tag` | why a table was not indexed |

| Functions | |
| :--- | :--- |
| [`index`](#index-1) | index a set's moves for a context and the locations of a target |
| [`dnit`](#dnit) | give back an index's storage |
| [`storage_of`](#storage_of) | the storage a location takes through the selection, none for a register whose storage no fixed part plus a part per unit states |
| [`move_of`](#move_of) | the move of a pair of locations, none when the set states none |
| [`narrowest`](#narrowest) | the location a copy of a value of `bits` held in location `loc` moves it through: the register holding the low `bits` of `loc`'s (`storage.holds_low`) that takes the least storage and that the index moves whole to and from its own class, `loc` itself where none takes less than it does |
| [`swap_of`](#swap_of) | the swap of two locations of one class, none when the set states none |

---

## Types

### Part

```mach
pub tag Part: u8 {
    to;
    from;
    literal: i64;
    fixed:   masc.core.register.Id;
    absent;
}
```

what an operand position of a move takes

| Case | Payload | |
| :--- | :--- | :--- |
| `to` |  | the location written, for a swap the first of the two |
| `from` |  | the location read, for a swap the second |
| `literal` | `i64` | a fixed immediate |
| `fixed` | `masc.core.register.Id` | a register masc's file names, as the zero register of an or |
| `absent` |  | nothing, at a position the row takes one or none of, as an evex move's opmask and zeroing |

### Parts

```mach
pub rec Parts {
    at:  *Part;
    len: u32;
}
```

parts as a pointer to static parts and a count

### Move

```mach
pub rec Move {
    to:       Holder;
    from:     Holder;
    bits:     masc.core.quantity.Scaled;
    row:      *masc.core.row.Row;
    parts:    Parts;
    requires: masc.core.requirement.Requirement;
    through:  *masc.core.register.Class;
}
```

one way the set moves the whole value of a location into another

| Field | Type | |
| :--- | :--- | :--- |
| `to` | `Holder` | the class of the location written |
| `from` | `Holder` | the class of the location read, for a swap the class of both |
| `bits` | `masc.core.quantity.Scaled` | the bits it moves, scaled as masc states widths, which both locations' storage through the selection must be exactly |
| `row` | `*masc.core.row.Row` | the row of masc's catalog, which the selection must admit |
| `parts` | `Parts` | what each operand position of the row takes, in order |
| `requires` | `masc.core.requirement.Requirement` | what the selection must hold beside what the row requires, none for nothing, as a move another one stands in for under an extension requires that extension missing |
| `through` | `*masc.core.register.Class` | the class whose register of the same number, which holds the location's, the row names for both, as a zmm move of an xmm register, nil where it names the locations themselves |

### Moves

```mach
pub rec Moves {
    at:  *Move;
    len: u32;
}
```

moves as a pointer to static moves and a count

### Table

```mach
pub rec Table {
    moves: Moves;
    swaps: Moves;
}
```

a set's moves

| Field | Type | |
| :--- | :--- | :--- |
| `moves` | `Moves` | the moves between two locations |
| `swaps` | `Moves` | the exchanges of two locations of one class, none for a set with none |

### Index

```mach
pub rec Index {
    keys:  u32;
    moves: Lists[Entry];
    swaps: Lists[Entry];
}
```

the admitted moves of a table, for one selection and one set of locations

| Field | Type | |
| :--- | :--- | :--- |
| `keys` | `u32` | how many classes the locations are members of |
| `moves` | `Lists[Entry]` | the moves by the key of the class written times keys plus the key of the class read, each list by the storage it moves |
| `swaps` | `Lists[Entry]` | the swaps by the key of their class, each list by storage |

### Listed

```mach
pub rec Listed {
    swap: bool;
    at:   u32;
}
```

a move of the table the index refuses

| Field | Type | |
| :--- | :--- | :--- |
| `swap` | `bool` | whether it is a swap |
| `at` | `u32` | its place in its list |

### Error

```mach
pub tag Error: u8 {
    alloc:   std.allocator.Error;
    foreign: Listed;
    twice:   Listed;
}
```

why a table was not indexed

| Case | Payload | |
| :--- | :--- | :--- |
| `alloc` | `std.allocator.Error` | the allocator refused storage |
| `foreign` | `Listed` | a move naming a class of no register file of the locations, or a swap between two classes |
| `twice` | `Listed` | a second admitted move of one pair of classes and one storage |

## Functions

### index

```mach
pub fun index(a: *std.allocator.Allocator, t: *Table, at: *Locations, ctx: *masc.core.state.Context) res[Index, Error]
```

index a set's moves for a context and the locations of a target

| Parameter | |
| :--- | :--- |
| `a` | the allocator the index takes |
| `t` | the set's moves |
| `at` | the locations of the target |
| `ctx` | the build's context, which admits each row, and whose view fixes the storage each move takes |
| **returns** | the index, or why it was refused |

### dnit

```mach
pub fun dnit(x: *Index) err[std.allocator.Error]
```

give back an index's storage

### storage_of

```mach
pub fun storage_of(at: *Locations, regs: *masc.core.register.Available, p: Physical) opt[Storage]
```

the storage a location takes through the selection, none for a register
whose storage no fixed part plus a part per unit states

### move_of

```mach
pub fun move_of(x: *Index, at: *Locations, regs: *masc.core.register.Available, to: u32, from: u32) opt[*Move]
```

the move of a pair of locations, none when the set states none

| Parameter | |
| :--- | :--- |
| `x` | the index |
| `at` | the locations |
| `regs` | the registers the selection gives |
| `to` | the location written |
| `from` | the location read |

### narrowest

```mach
pub fun narrowest(x: *Index, at: *Locations, regs: *masc.core.register.Available, loc: u32, bits: u64) u32
```

the location a copy of a value of `bits` held in location `loc` moves it through: the register holding the low
`bits` of `loc`'s (`storage.holds_low`) that takes the least storage and that the index moves whole to and from its
own class, `loc` itself where none takes less than it does. a copy moves its value, never the rest of the register it
is held in, so a 128-bit vector in a 256-bit register moves as its 128-bit view

| Parameter | |
| :--- | :--- |
| `x` | the index |
| `at` | the locations |
| `regs` | the registers the selection gives |
| `loc` | the location holding the value |
| `bits` | the bits of the value, 0 for its location's whole register |
| **returns** | the location the copy names |

### swap_of

```mach
pub fun swap_of(x: *Index, at: *Locations, regs: *masc.core.register.Available, a: u32, b: u32) opt[*Move]
```

the swap of two locations of one class, none when the set states none

