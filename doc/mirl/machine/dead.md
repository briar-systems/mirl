[mirl](../README.md) / [machine](README.md) / **dead**

# mirl.machine.dead

whether locations an instruction would leave changed are dead after it, once registers are allocated

a stage after allocation that writes an instruction in another row, or drops
one, asks of the locations the change leaves holding another value, as the
flags x86's xor writes and its move does not: on every path from the
instruction an instruction writes all of them before any instruction reads
one of them or a location sharing storage with one, or the path leaves the
function, past which no convention hands a value back in them. what an
instruction reads and writes is masc's footprint of its row and the
locations it states beyond its row. the footprint of a placed instruction is
asked of masc once and kept by the function until the instruction is written
anew (`mirl.machine.footprints`). a write of some of them alone kills
none, an inline block or a loop counts as a read, and a pseudo, which
emits nothing, as neither. the stages that ask run after the frame, the
copies and the loops and before layout, so every location is assigned,
nearly every instruction is a row, and the block operands name every
successor of a block. a block that reads none of them and writes not all of
them passes the question to its successors, each block read once per
question.

a value binding record holds nothing alive, so one may stand where a location
is dead and still read it. a stage that leaves such a location holding
another value takes the location from every record the change reaches, those
standing past it on some path before an instruction writes the whole of it.

Source: [`src/machine/dead.mach`](../../../src/machine/dead.mach)

Uses types from [`mirl.machine.instruction`](instruction.md), [`mirl.machine.vstate`](vstate.md).

| Type | | |
| :--- | :--- | :--- |
| [`Scan`](#scan) | `rec` | what the questions of one function hold |

| Functions | |
| :--- | :--- |
| [`init`](#init) | a scan of function `f`, allocated with a register file, which `dnit` gives back |
| [`dnit`](#dnit) | give back what a scan holds |
| [`asked`](#asked) | masc's footprint of row `r` holding `given`, none where masc leaves it undecided |
| [`clear`](#clear) | no rows asked of, and no instruction held |
| [`hold`](#hold) | hold what the last footprint asked leaves after what was held before it, as one more instruction of the ones a stage would change: the rows they write or leave unspecified, of those the ones the last to touch each leaves defined, and what leaves a row defined in every bit |
| [`changed`](#changed) | ask also of the rows the instructions held by `hold` and the one the last footprint asked would leave unlike each other, the last standing in for the held: a row one touches and the other does not, unless both leave it defined in every bit, as `vmovdqu ymm0` and `vpxor xmm0` under vex leave ymm0, and a row the held leave defined and the last leaves unspecified |
| [`defined`](#defined) | ask also of every row the instructions held by `hold` leave defined, as where they are dropped |
| [`add`](#add) | ask also of register `reg` |
| [`remove`](#remove) | ask no more of register `reg` |
| [`verdict`](#verdict) | what instruction `at` says of the rows asked of |
| [`dead_after`](#dead_after) | whether every row of `x.beyond` is dead after position `k` of block `b`, the instruction there read by none of the scan, true when none is asked of |
| [`bound`](#bound) | the register a value binding record reads, none where it reads anything else |
| [`overlap`](#overlap) | whether registers `p` and `q` of a register file share storage |
| [`overwrites`](#overwrites) | whether a write of register `p` overwrites every bit of register `q`, as the file's row of `p` states what a write of it leaves of the rest of its storage, as x86's eax zeroing the rest of rax or aarch64's w0 the rest of x0 |
| [`shares`](#shares) | whether registers `p` and `q` share storage |
| [`unbind`](#unbind) | take each location of `x.beyond` from the value binding records a change of it after position `k` of block `b` reaches, which then read nothing |
| [`drops`](#drops) | take what the instruction at position `k` of block `b` writes, which a stage is about to drop, from the value binding records it reaches |
| [`aim`](#aim) | ask of every row the last footprint asked writes or leaves unspecified, and of the rows and the memory it reads too where `reads` |
| [`reads_aimed`](#reads_aimed) | whether the last footprint asked reads a row sharing storage with one of `x.beyond` |
| [`disturbs`](#disturbs) | whether instruction `at` writes or leaves unspecified a location sharing storage with a row of `x.beyond`, or may change what a read of memory finds where the question asks of memory: it may write some, whose place is not compared, it orders the accesses around it or it is volatile, as selection states an atomic access |
| [`reads`](#reads) | whether instruction `at` reads a location sharing storage with a row of `x.beyond`, true where it is no row or masc leaves its footprint undecided, false for a pseudo, which emits nothing |
| [`before`](#before) | the one block before block `b`, none where `b` is the entry, has more or none, or is its own |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `LIVE` | `u8` | `0` | what the instructions a scan reads say of the locations |
| `DEAD` | `u8` | `1` |  |
| `THROUGH` | `u8` | `2` |  |

## Types

### Scan

```mach
pub rec Scan {
    f:       *Function;
    ctx:     *masc.core.state.Context;
    file:    *masc.core.register.File;
    fp:      masc.core.footprint.Footprint;
    loads:   bool;
    beyond:  std.collections.vector.Vector[u64];
    memory:  bool;
    kept:    std.collections.vector.Vector[u64];
    defined: std.collections.vector.Vector[u64];
    whole:   std.collections.vector.Vector[u64];
    held:    std.collections.vector.Vector[masc.core.effect.Written];
    asking:  std.collections.vector.Vector[u64];
    graph:   Graph;
    seen:    std.collections.vector.Vector[u32];
    scan:    u32;
    stack:   std.collections.vector.Vector[u32];
    reached: std.collections.vector.Vector[u32];
    room:    mirl.machine.instruction.Room;
}
```

what the questions of one function hold

| Field | Type | |
| :--- | :--- | :--- |
| `f` | `*Function` | the function |
| `ctx` | `*masc.core.state.Context` | the context masc's footprints are asked under |
| `file` | `*masc.core.register.File` | its register file |
| `fp` | `masc.core.footprint.Footprint` | the footprint an instruction is asked into (`asked`) |
| `loads` | `bool` | whether the row last asked reads memory |
| `beyond` | `std.collections.vector.Vector[u64]` | the rows the question asks of, which the asking stage sets |
| `memory` | `bool` | whether the question asks of the memory a row reads too, any write of memory then touching it |
| `kept` | `std.collections.vector.Vector[u64]` | the rows the instructions held write or leave unspecified |
| `defined` | `std.collections.vector.Vector[u64]` | of those, the rows the last of them to touch each leaves defined |
| `whole` | `std.collections.vector.Vector[u64]` | the flags the instructions held leave defined whatever their operand values |
| `held` | `std.collections.vector.Vector[masc.core.effect.Written]` | the writes the instructions held make, which may leave rows they do not name defined in every bit, as a vex write of xmm0 leaves ymm0 |
| `asking` | `std.collections.vector.Vector[u64]` | the rows a question of several is asked of one by one, while `beyond` holds the one now asked |
| `graph` | `Graph` | the graph of its blocks |
| `seen` | `std.collections.vector.Vector[u32]` | by block, the question that last read it, one more than its number |
| `scan` | `u32` | the number of the question now asked, one more than the last |
| `stack` | `std.collections.vector.Vector[u32]` | the blocks the scan has still to read |
| `reached` | `std.collections.vector.Vector[u32]` | by instruction, the question whose change last reached the records before it, one more than its number |
| `room` | `mirl.machine.instruction.Room` | the storage masc's values of an instruction are read into |

## Functions

### init

```mach
pub fun init(a: *std.allocator.Allocator, f: *Function, ctx: *masc.core.state.Context) res[Scan, std.allocator.Error]
```

a scan of function `f`, allocated with a register file, which `dnit` gives back

| Parameter | |
| :--- | :--- |
| `a` | the allocator its storage takes |
| `f` | the function |
| `ctx` | the context masc's footprints are asked under |
| **returns** | the scan, or the allocator's refusal |

### dnit

```mach
pub fun dnit(x: *Scan)
```

give back what a scan holds

### asked

```mach
pub fun asked(x: *Scan, r: *masc.core.row.Row, given: Slice[Operand], state: opt[mirl.machine.vstate.State]) res[opt[*masc.core.footprint.Footprint], std.allocator.Error]
```

masc's footprint of row `r` holding `given`, none where masc leaves it undecided. it is the last footprint asked, which
`hold`, `changed`, `aim` and `reads_aimed` read, until the scan is asked of a placed instruction

### clear

```mach
pub fun clear(x: *Scan)
```

no rows asked of, and no instruction held

### hold

```mach
pub fun hold(x: *Scan) err[std.allocator.Error]
```

hold what the last footprint asked leaves after what was held before it, as one more instruction of the ones a
stage would change: the rows they write or leave unspecified, of those the ones the last to touch each leaves
defined, and what leaves a row defined in every bit

only a flag the footprint writes is ended without a write of a register (`footprints.ends`), so the flags are read off
the rows it touches. a write of a register ends rows the footprint does not name, by masc's rule those lying within
the register and the part of its bank the write extends into (`rf.overwrites`), so the writes are held and asked of a
row once it is known which rows matter (`left_whole`)

| Parameter | |
| :--- | :--- |
| `x` | the scan |
| **returns** | ok, or the allocator's refusal |

### changed

```mach
pub fun changed(x: *Scan)
```

ask also of the rows the instructions held by `hold` and the one the last footprint asked would leave unlike each
other, the last standing in for the held: a row one touches and the other does not, unless both leave it defined in
every bit, as `vmovdqu ymm0` and `vpxor xmm0` under vex leave ymm0, and a row the held leave defined and the last
leaves unspecified. a row both leave defined is taken as left the same, which the stage asking states of its rows

### defined

```mach
pub fun defined(x: *Scan)
```

ask also of every row the instructions held by `hold` leave defined, as where they are dropped

### add

```mach
pub fun add(x: *Scan, reg: masc.core.register.Id)
```

ask also of register `reg`

### remove

```mach
pub fun remove(x: *Scan, reg: masc.core.register.Id)
```

ask no more of register `reg`

### verdict

```mach
pub fun verdict(x: *Scan, at: Instruction) res[u8, std.allocator.Error]
```

what instruction `at` says of the rows asked of

| Parameter | |
| :--- | :--- |
| `x` | the scan, its rows asked of set |
| `at` | the instruction |
| **returns** | LIVE, DEAD or THROUGH, or the allocator's refusal |

### dead_after

```mach
pub fun dead_after(x: *Scan, b: Block, k: usize) res[bool, std.allocator.Error]
```

whether every row of `x.beyond` is dead after position `k` of block `b`, the instruction there read by none of the
scan, true when none is asked of. rows no one instruction ends together are asked one by one, so rows written apart
are dead too, as the flags an `xor` writes are past a `clc` and a `ret` that each end some

### bound

```mach
pub fun bound(reads: Reading) opt[masc.core.register.Id]
```

the register a value binding record reads, none where it reads anything else

### overlap

```mach
pub fun overlap(file: *masc.core.register.File, p: masc.core.register.Id, q: masc.core.register.Id) bool
```

whether registers `p` and `q` of a register file share storage

| Parameter | |
| :--- | :--- |
| `file` | the file |
| `p` | one register |
| `q` | the other |
| **returns** | whether they do |

### overwrites

```mach
pub fun overwrites(file: *masc.core.register.File, p: masc.core.register.Id, q: masc.core.register.Id) bool
```

whether a write of register `p` overwrites every bit of register `q`, as the file's row of `p` states what a write of
it leaves of the rest of its storage, as x86's eax zeroing the rest of rax or aarch64's w0 the rest of x0

| Parameter | |
| :--- | :--- |
| `file` | the file |
| `p` | the register written |
| `q` | the other |
| **returns** | whether it does, false where the file has no row of either |

### shares

```mach
pub fun shares(x: *Scan, p: masc.core.register.Id, q: masc.core.register.Id) bool
```

whether registers `p` and `q` share storage

### unbind

```mach
pub fun unbind(x: *Scan, b: Block, k: usize) err[std.allocator.Error]
```

take each location of `x.beyond` from the value binding records a change of it after position `k` of block `b`
reaches, which then read nothing. the rows asked of are gone on return

| Parameter | |
| :--- | :--- |
| `x` | the scan, its rows asked of set, dead after the position |
| `b` | the block |
| `k` | the position |
| **returns** | ok, or the allocator's refusal |

### drops

```mach
pub fun drops(x: *Scan, b: Block, k: usize) err[std.allocator.Error]
```

take what the instruction at position `k` of block `b` writes, which a stage is about to drop, from the value binding
records it reaches. the rows asked of are gone on return

### aim

```mach
pub fun aim(x: *Scan, reads: bool)
```

ask of every row the last footprint asked writes or leaves unspecified, and of the rows and the memory it reads too
where `reads`

### reads_aimed

```mach
pub fun reads_aimed(x: *Scan) bool
```

whether the last footprint asked reads a row sharing storage with one of `x.beyond`

### disturbs

```mach
pub fun disturbs(x: *Scan, at: Instruction) res[bool, std.allocator.Error]
```

whether instruction `at` writes or leaves unspecified a location sharing storage with a row of `x.beyond`, or may
change what a read of memory finds where the question asks of memory: it may write some, whose place is not compared,
it orders the accesses around it or it is volatile, as selection states an atomic access. true where it is no row,
masc leaves its footprint undecided, or it transfers control other than by a jump, as a call writes what its
convention clobbers, which its row does not state, false for a pseudo, which emits nothing

### reads

```mach
pub fun reads(x: *Scan, at: Instruction) res[bool, std.allocator.Error]
```

whether instruction `at` reads a location sharing storage with a row of `x.beyond`, true where it is no row or masc
leaves its footprint undecided, false for a pseudo, which emits nothing

### before

```mach
pub fun before(x: *Scan, b: Block) opt[Block]
```

the one block before block `b`, none where `b` is the entry, has more or none, or is its own

