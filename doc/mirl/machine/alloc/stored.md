[mirl](../../README.md) / [machine](../README.md) / [alloc](README.md) / **stored**

# mirl.machine.alloc.stored

the frame slots a function keeps its address in, the bytes of them its instructions write, and the values a store of
the input leaves in one that still holds them wherever they are reloaded

a slot's bytes are its root's: the slot itself, or the slot the chain of `function.Within` it lies in ends at, from
the offset the chain adds up. a root keeps its address in when it is a local of fixed size and its address is never
anything but the base of an access. an instruction names it, or a slot within it, only as a marker, as a location of
a copy, spill or reload, as the slot of a slot address, or as the frame base of an access with no segment, symbol or
write back, and every virtual register holding its address, read as the storage rule follows one before allocation
(`remade.frames`), is read only as such a base, as the base of a memory access its row states
(`addressed.accessed_base`) or as the source of a move to a register holding the same root, a copy of its class or
an offset relation (`remade.moved`). any other read of such a register, any other instruction naming the slot, and a
slot address or a copy into a register holding anything else let the root's address out. then nothing reaches a
kept root but those, so the bytes an instruction writes there are the ones it states (`written`): a copy, spill or
marker writes its slot's bytes, an access whose frame base is a slot of the root writes the bytes its displacement
and width place, every byte where an index adds to it, and a row writing memory through a register holding the
root's address may write any byte of it. a call or an access through a register holding no slot's address writes
none of a kept root. a slot of the input whose root lets its address out may change by any write of memory, so the
value map and the contents proof hold nothing in it (`escaped`).

a plain store writes a register of a virtual register whole to bytes of a kept root, as a spill of it to a slot of
those bytes would (`plain`): a copy or spill of the register into a slot of fixed size, or a row of two operands,
the register and an address whose base is a slot of a kept root and its displacement alone, whose one access writes
the register's low bits there by the very row the frame code stores a register of its class at that width by
(`Sizes.stores`). the value map and the contents proof take a row's plain store as that spill, to the bytes it
writes, and every other write of a kept root as clearing the bytes it writes, so a reload from bytes a plain store
wrote is proved as a reload from a spill slot is.

a value has a home (`homes`) where a plain store of it can stand for its spill: one instruction writes it, the whole
of its register and naming it nowhere else, the first plain store of it after that write in the same block writes it
at the bytes and width a spill of it would take, with no instruction between the two that leaves registers undefined
beyond its row, and the bytes hold it at every other read of it: on every path to the read the store came after the
last write of the value and the last write of any of those bytes. that is a forward problem over the blocks
(`mirl.ir.cfg.flow`), whose facts are the candidates' bytes not holding their value, made at the entry, at a write
of the value and at a write of the bytes, and ended at the plain store. a read between the value's write and its
store reads the piece the write leaves open, so it needs no reload. the allocator then reloads the value from its
home, the store's slot or a slot within it at the store's displacement, and never stores it: the store of the input
is its spill. with s slots, i instructions, r register operands, c candidates and h the candidates held into or out
of a block summed over the blocks, the reading is O(s + i + r) and the problem O(c + i + r + h).

Source: [`src/machine/alloc/stored.mach`](../../../../src/machine/alloc/stored.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Bytes`](#bytes) | `rec` | bytes of a root slot, from `start` up to `end`, ANY for every byte of it |
| [`Frames`](#frames) | `rec` | the frame reading of a function |
| [`Plain`](#plain) | `rec` | a plain store |
| [`Home`](#home) | `rec` | a value's home: the bytes within a slot a plain store of it leaves it in, which hold it wherever it is reloaded |

| Functions | |
| :--- | :--- |
| [`overlap`](#overlap) | whether two runs of bytes share one |
| [`frames_init`](#frames_init) | a reading holding nothing yet |
| [`frames_clear`](#frames_clear) | a reading of no function, its storage kept |
| [`frames_dnit`](#frames_dnit) | give back a reading's storage |
| [`kept`](#kept) | whether slot `s` of the function read is in a root that keeps its address in |
| [`frames`](#frames-1) | the frame reading of input function `f`, into `out`: the bytes of its root each slot is, which roots keep their address in, and the root each virtual register holds the address of |
| [`slot_bytes`](#slot_bytes) | the bytes of its root each slot of `f` is, into `out`, and the slots whose bytes are in each root, into `rooted`, a list per slot |
| [`escaped`](#escaped) | whether slot `s` of a form whose first slots are the input's is one of the input's in a root that lets its address out, so what it holds may change by any write of memory |
| [`written`](#written) | the bytes of kept roots instruction `d` writes, onto `out`, emptied first |
| [`plain`](#plain-1) | the plain store instruction `d` of function `f` is, none for any other instruction |
| [`homes`](#homes) | the homes of the values of input function `f`, into `out` by virtual register |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NONE` | `u32` | `0xffffffff` | no slot, root, value or instruction |
| `ANY` | `u64` | `0xffffffffffffffff` | the end of bytes that run to wherever the access reaches, an access at no known offset |
| `HOMELESS` | `Home` | `Home{...}` | no home |

## Types

### Bytes

```mach
pub rec Bytes {
    root:  u32;
    start: u64;
    end:   u64;
}
```

bytes of a root slot, from `start` up to `end`, ANY for every byte of it

### Frames

```mach
pub rec Frames {
    slots: std.collections.vector.Vector[Bytes];
    kept:  std.collections.vector.Vector[bool];
    held:  std.collections.vector.Vector[u32];
}
```

the frame reading of a function

| Field | Type | |
| :--- | :--- | :--- |
| `slots` | `std.collections.vector.Vector[Bytes]` | each slot, the bytes of its root it is |
| `kept` | `std.collections.vector.Vector[bool]` | each slot, whether its root keeps its address in |
| `held` | `std.collections.vector.Vector[u32]` | each virtual register, the root whose address it holds at every write, as the storage rule reads it, NONE for none |

### Plain

```mach
pub rec Plain {
    data:  u32;
    slot:  Slot;
    disp:  u64;
    bytes: Bytes;
}
```

a plain store

| Field | Type | |
| :--- | :--- | :--- |
| `data` | `u32` | the operand of the register it stores |
| `slot` | `Slot` | its address's frame base |
| `disp` | `u64` | its address's displacement |
| `bytes` | `Bytes` | the bytes it writes |

### Home

```mach
pub rec Home {
    store: Instruction;
    slot:  Slot;
    disp:  u64;
    size:  u64;
}
```

a value's home: the bytes within a slot a plain store of it leaves it in, which hold it wherever it is reloaded

| Field | Type | |
| :--- | :--- | :--- |
| `store` | `Instruction` | the plain store, NONE for a value of no home |
| `slot` | `Slot` | the slot the store's address names |
| `disp` | `u64` | its displacement into that slot |
| `size` | `u64` | the bytes it writes, the size of a spill slot of the value |

## Functions

### overlap

```mach
pub fun overlap(x: Bytes, y: Bytes) bool
```

whether two runs of bytes share one

### frames_init

```mach
pub fun frames_init(a: *std.allocator.Allocator) Frames
```

a reading holding nothing yet

### frames_clear

```mach
pub fun frames_clear(fr: *Frames)
```

a reading of no function, its storage kept

### frames_dnit

```mach
pub fun frames_dnit(fr: *Frames) err[std.allocator.Error]
```

give back a reading's storage

### kept

```mach
pub fun kept(fr: *Frames, s: u32) bool
```

whether slot `s` of the function read is in a root that keeps its address in

### frames

```mach
pub fun frames(a: *std.allocator.Allocator, f: *Function, out: *Frames) err[std.allocator.Error]
```

the frame reading of input function `f`, into `out`: the bytes of its root each slot is, which roots keep their
address in, and the root each virtual register holds the address of

### slot_bytes

```mach
pub fun slot_bytes(a: *std.allocator.Allocator, f: *Function, out: *std.collections.vector.Vector[Bytes], rooted: *Lists[u32]) err[std.allocator.Error]
```

the bytes of its root each slot of `f` is, into `out`, and the slots whose bytes are in each root, into `rooted`, a
list per slot

### escaped

```mach
pub fun escaped(fr: *Frames, s: u32) bool
```

whether slot `s` of a form whose first slots are the input's is one of the input's in a root that lets its address
out, so what it holds may change by any write of memory

### written

```mach
pub fun written(fr: *Frames, origin: Slice[u32], d: *InstructionData, out: *std.collections.vector.Vector[Bytes]) err[std.allocator.Error]
```

the bytes of kept roots instruction `d` writes, onto `out`, emptied first. `origin` gives each virtual register the
input's it stands for, empty where `d` is the input's own

### plain

```mach
pub fun plain(fr: *Frames, f: *Function, at: *Locations, stores: Slice[*masc.core.row.Row], d: *InstructionData) opt[Plain]
```

the plain store instruction `d` of function `f` is, none for any other instruction

| Parameter | |
| :--- | :--- |
| `fr` | the frame reading of the input, whose slots `f` begins with |
| `f` | the function `d` is in |
| `at` | the locations of the target |
| `stores` | the frame code's store row of each class at each size, by class key times 64 plus bytes less one |
| `d` | the instruction |

### homes

```mach
pub fun homes(a: *std.allocator.Allocator, f: *Function, g: *Graph, fr: *Frames, at: *Locations, stores: Slice[*masc.core.row.Row], clobbers: *Lists[u32], made: Slice[Made], sizes: Slice[u64], out: *std.collections.vector.Vector[Home]) err[std.allocator.Error]
```

the homes of the values of input function `f`, into `out` by virtual register

| Parameter | |
| :--- | :--- |
| `a` | the allocator the reading takes |
| `f` | the input function |
| `g` | its blocks' edges |
| `fr` | its frame reading |
| `at` | the locations of the target |
| `stores` | the frame code's store row of each class at each size, by class key times 64 plus bytes less one |
| `clobbers` | the clobber sets of each instruction of `f` |
| `made` | what each value is made again from (`remade.of`) |
| `sizes` | each value's spill slot size in bytes, 0 for a value of none |

