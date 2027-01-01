[mirl](../README.md) / [machine](README.md) / **footprints**

# mirl.machine.footprints

what masc's footprint says each instruction of a machine function touches, kept while the instruction stands

the stages after register allocation walk one function in turn, and each walk asks what it passes over what it reads
and overwrites (`mirl.machine.dead`). masc answers from the instruction's row, operands and vector state alone under
the function's one context, so a function owns the answers (`mirl.machine.function.Function`), every stage shares
them, and an instruction's is forgotten when the function writes one of the three.

an instruction touches a few rows of a register file that may hold thousands, so its rows are listed, one instruction
after another in one pool. what a forgotten instruction listed stays in the pools until the function is emptied, as
few instructions are rewritten once they are asked of.

Source: [`src/machine/footprints.mach`](../../../src/machine/footprints.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Kept`](#kept) | `rec` | what one instruction touches |
| [`Write`](#write) | `rec` | a register an instruction writes |
| [`Footprints`](#footprints) | `rec` | what the instructions of one function touch |

| Functions | |
| :--- | :--- |
| [`init`](#init) | footprints of no instruction, which `dnit` gives back |
| [`dnit`](#dnit) | give back the footprints' storage |
| [`clear`](#clear) | forget every instruction, the storage kept |
| [`forget`](#forget) | forget instruction `i`, which is about to be written |
| [`truncate`](#truncate) | forget every instruction from the `count`-th on, whose numbers new ones will take |
| [`of`](#of) | what is kept of instruction `i`, none where it is not asked of since it was written |
| [`ends`](#ends) | whether footprint `fp` ends row `row` of its file without a write of a register, by masc's rule: a flag it leaves unspecified, or defined whatever its operand values |
| [`read_in`](#read_in) | the rows of word `w` footprint `fp` reads |
| [`add`](#add) | keep the footprint of instruction `i` |
| [`reads`](#reads) | the rows instruction `k` reads |
| [`ended`](#ended) | the rows instruction `k` ends without a write of a register (`ends`) |
| [`touched`](#touched) | the rows instruction `k` writes or leaves unspecified |
| [`writes`](#writes) | the writes instruction `k` makes |

---

## Types

### Kept

```mach
pub rec Kept {
    decided: bool;
    leaves:  bool;
    renews:  bool;
    first:   u32;
    reads:   u32;
    touches: u32;
    ends:    u32;
    write:   u32;
    writes:  u32;
}
```

what one instruction touches

| Field | Type | |
| :--- | :--- | :--- |
| `decided` | `bool` | whether masc decides the instruction's footprint, nothing below stated where it does not |
| `leaves` | `bool` | whether it may transfer control other than by a jump |
| `renews` | `bool` | whether memory read before it may read otherwise after it: it may write memory, or it orders the accesses around it, past which another agent's writes may be seen |
| `first` | `u32` | where its rows start in the pool: those it reads, then those it touches |
| `reads` | `u32` | how many rows it reads, less the flags it only passes on (`read_in`) |
| `touches` | `u32` | how many rows it writes or leaves unspecified, those it ends without a write of a register (`ends`) first |
| `ends` | `u32` | how many of those it ends so |
| `write` | `u32` | its first write in the pool |
| `writes` | `u32` | how many writes it makes |

### Write

```mach
pub rec Write {
    row:    u32;
    extend: opt[masc.core.register.Extend];
}
```

a register an instruction writes

| Field | Type | |
| :--- | :--- | :--- |
| `row` | `u32` | its row in the register file |
| `extend` | `opt[masc.core.register.Extend]` | what the write leaves in the rest of the register's bank, none for what the row states |

### Footprints

```mach
pub rec Footprints {
    places: std.collections.vector.Vector[u32];
    kept:   std.collections.vector.Vector[Kept];
    rows:   std.collections.vector.Vector[u32];
    writes: std.collections.vector.Vector[Write];
}
```

what the instructions of one function touch

| Field | Type | |
| :--- | :--- | :--- |
| `places` | `std.collections.vector.Vector[u32]` | by instruction, one more than its place in `kept`, 0 or past the end for one not asked of since it was written |
| `kept` | `std.collections.vector.Vector[Kept]` | what is kept of each instruction asked of |
| `rows` | `std.collections.vector.Vector[u32]` | the pool of the rows they touch |
| `writes` | `std.collections.vector.Vector[Write]` | the pool of the writes they make |

## Functions

### init

```mach
pub fun init(a: *std.allocator.Allocator) Footprints
```

footprints of no instruction, which `dnit` gives back

### dnit

```mach
pub fun dnit(s: *Footprints) err[std.allocator.Error]
```

give back the footprints' storage

### clear

```mach
pub fun clear(s: *Footprints)
```

forget every instruction, the storage kept

### forget

```mach
pub fun forget(s: *Footprints, i: Instruction)
```

forget instruction `i`, which is about to be written

### truncate

```mach
pub fun truncate(s: *Footprints, count: usize)
```

forget every instruction from the `count`-th on, whose numbers new ones will take

### of

```mach
pub fun of(s: *Footprints, i: Instruction) opt[*Kept]
```

what is kept of instruction `i`, none where it is not asked of since it was written. it stands until the next is
added

### ends

```mach
pub fun ends(fp: *masc.core.footprint.Footprint, row: u32) bool
```

whether footprint `fp` ends row `row` of its file without a write of a register, by masc's rule: a flag it leaves
unspecified, or defined whatever its operand values

### read_in

```mach
pub fun read_in(fp: *masc.core.footprint.Footprint, w: usize) u64
```

the rows of word `w` footprint `fp` reads

a flag some operand values leave as it was, as an x86 shift by a zero count leaves every flag, is neither read nor
ended: the instruction passes it on, and what reads it further on is still met there

### add

```mach
pub fun add(s: *Footprints, i: Instruction, count: usize, r: *masc.core.row.Row, asked: opt[*masc.core.footprint.Footprint]) res[*Kept, std.allocator.Error]
```

keep the footprint of instruction `i`

| Parameter | |
| :--- | :--- |
| `s` | the footprints |
| `i` | the instruction, of which nothing is kept |
| `count` | how many instructions the function has |
| `r` | its row |
| `asked` | its footprint, none where masc leaves it undecided |
| **returns** | what is kept of it, or the allocator's refusal, nothing then kept of it |

### reads

```mach
pub fun reads(s: *Footprints, k: *Kept) Slice[u32]
```

the rows instruction `k` reads

### ended

```mach
pub fun ended(s: *Footprints, k: *Kept) Slice[u32]
```

the rows instruction `k` ends without a write of a register (`ends`)

### touched

```mach
pub fun touched(s: *Footprints, k: *Kept) Slice[u32]
```

the rows instruction `k` writes or leaves unspecified

### writes

```mach
pub fun writes(s: *Footprints, k: *Kept) Slice[Write]
```

the writes instruction `k` makes

