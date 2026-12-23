[mirl](../README.md) / [machine](README.md) / **encode**

# mirl.machine.encode

the writing of each instruction in the encoding the build admits once registers are allocated

an instruction of a row an encoding names (`isa.Encoding`) is written in the
first encoding of that row whose row the build admits, its operands taken by
the encoding's parts: x86's `mulps xmm3, xmm1`, its first operand read and
written, as `vmulps xmm3, xmm3, xmm1` under avx. in a function that requires
constant time an encoding whose row's timing depends on an input the first
row's does not is passed over, so the encoding never weakens what the walk
of the function proved (`mirl.machine.emit.timed`). this runs after every
stage that makes an instruction, the frame, the copies, the loops, the
zeroing and the fusing, and before layout, so the encoding of every
instruction is chosen here, from the build's selection. selection writes an
instruction in an encoding that reads apart what its row ties
(`splits`) as it makes it, the same encoding this stage would choose, so
allocation places no copy to keep the value the tie reads, and this stage
finds no encoding of that row left to write. an instruction whose
registers lie past its row's ranges, which allocation gives it only where
the build admits the row's wider row, is then written in the wider row, its
operands at the positions that row takes them (`mirl.machine.wider`).

nothing here names a set: the rows are the set's encodings, read as data.

Source: [`src/machine/encode.mach`](../../../src/machine/encode.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Error`](#error) | `tag` | why a function's instructions were not all encoded |

| Functions | |
| :--- | :--- |
| [`refused_at`](#refused_at) | the instruction a refusal names, of the function read, none for one that names none |
| [`chosen`](#chosen) | the first encoding of row `r` that the build admits and, where `timed`, keeps the timing of `r`, nil for none |
| [`sorted`](#sorted) | whether a set's encodings are in the order of their rows' indices, as the stage reads them, an encoding of one row after another of it keeping the order they are tried in |
| [`splits`](#splits) | whether encoding `e` reads apart an operand its row reads and writes as one, so an instruction of its row whose tie the allocation has yet to place is written in it with no copy to keep the read value |
| [`parted`](#parted) | the operands of encoding `e` taken from `given`, an instruction's operands at its row, written to `out`, which holds mo.MAX_OPERANDS, none where a part names a position `given` does not have |
| [`encode`](#encode) | write every instruction of function `f` in the first encoding of its row the build admits, and in its wider row where its registers lie past that row's ranges |

---

## Types

### Error

```mach
pub tag Error: u8 {
    alloc:   std.allocator.Error;
    refused: Instruction;
}
```

why a function's instructions were not all encoded

| Case | Payload | |
| :--- | :--- | :--- |
| `alloc` | `std.allocator.Error` | the allocator refused storage |
| `refused` | `Instruction` | an encoding's operands do not stand with its row, at this instruction, which is a fault of the set's encodings |

## Functions

### refused_at

```mach
pub fun refused_at(e: Error) opt[Instruction]
```

the instruction a refusal names, of the function read, none for one that names none

### chosen

```mach
pub fun chosen(es: Encodings, ctx: *masc.core.state.Context, r: *masc.core.row.Row, timed: bool) *Encoding
```

the first encoding of row `r` that the build admits and, where `timed`, keeps the timing of `r`, nil for none. the
encodings are in the order of their rows' indices (`sorted`), so the first of `r`'s is found by binary search

### sorted

```mach
pub fun sorted(es: Encodings) opt[u32]
```

whether a set's encodings are in the order of their rows' indices, as the stage reads them, an encoding of one row
after another of it keeping the order they are tried in

| Parameter | |
| :--- | :--- |
| `es` | the encodings |
| **returns** | the place of the first encoding out of order, none when every one is in order |

### splits

```mach
pub fun splits(e: *Encoding) bool
```

whether encoding `e` reads apart an operand its row reads and writes as one, so an instruction of its row whose tie
the allocation has yet to place is written in it with no copy to keep the read value

### parted

```mach
pub fun parted(e: *Encoding, given: Slice[Operand], out: *Operand) opt[Slice[Operand]]
```

the operands of encoding `e` taken from `given`, an instruction's operands at its row, written to `out`, which holds
mo.MAX_OPERANDS, none where a part names a position `given` does not have

### encode

```mach
pub fun encode(f: *Function, ctx: *masc.core.state.Context, es: Encodings, timed: bool) err[Error]
```

write every instruction of function `f` in the first encoding of its row the build admits, and in its wider row
where its registers lie past that row's ranges

| Parameter | |
| :--- | :--- |
| `f` | the allocated, framed function, every operand a location or a slot, not yet laid out |
| `ctx` | the build's context, which admits each encoding's row |
| `es` | the set's encodings |
| `timed` | whether the function requires constant time, so no encoding weakens a row's timing |
| **returns** | ok, or why an instruction was not written, the function then holding the ones written before it |

