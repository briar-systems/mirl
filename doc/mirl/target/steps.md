[mirl](../README.md) / [target](README.md) / **steps**

# mirl.target.steps

how an address is formed: the value it starts from, the steps past it, and how far each moves it under a layout

a step forms an address past the one its first operand gives: a `ptr.add` of a byte offset, a `ptr.member` of a
structure or union at its member's offset, or a `ptr.index` of an array at an index times the array's stride. the
address legalisation folds the typed two into the first (`mirl.legal.address`), so a reader of open ir and one of
legalised ir walk the same steps. how far a step moves an address is known where its offset is constant, and it is the
machine's: an offset or index is read as signed at its own width, an index times the stride and every sum of steps
wrap at the width of the root's pointer, which every step keeps, and the distance is that word read as signed, so an
address constant's own offset wraps at it too. where that pointer has no representation in memory, as under logical
addressing, an offset is a position in a structure and never wraps, and where the layout states neither, no distance
is known. nothing is derived from an array's length, so a step by an index not constant moves an address by an amount
not known.

this is the one owner of the walk and of the distances. the slots analysis (`mirl.pass.analysis.slots`), the
constant-time check of a global's secret bytes (`mirl.ct.global`), the reads of fixed globals (`mirl.opt.fixed`) and
the legalisations' reading of overlap (`mirl.transform.ranges`) take it, and the address legalisation folds a
constant step by the same arithmetic (`element_offset`, `wrap`). the memory analysis (`mirl.pass.analysis.memory`)
walks the same steps for itself, as it follows an offset that is not constant, as a multiple of a value.

cost: per step, a read of its operands, its immediates and the layout of the type it names.

Source: [`src/target/steps.mach`](../../../src/target/steps.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Formed`](#formed) | `rec` | an address as the value its steps start from and how far they move it |

| Functions | |
| :--- | :--- |
| [`past`](#past) | whether an opcode forms an address past the one its first operand gives |
| [`from`](#from) | whether use `d` of address `v` forms an address past it: a step whose first operand is `v` and no other is |
| [`former`](#former) | the step that forms address `v` past another, none for a value no step makes |
| [`root_of`](#root_of) | the value an address is formed from past every step |
| [`wrap`](#wrap) | `x` reduced to a word of `bits`, the low `bits` bits kept |
| [`signed`](#signed) | a word of `bits` read as signed |
| [`element_offset`](#element_offset) | the byte offset of the element at constant index `known`, read as signed at its type's `width`, of an array of stride `stride`, at a word of `bits` |
| [`moved_by`](#moved_by) | how far a step moves its address under layout `l`, wrapped at the width of a pointer of its space and read as signed, none where it is not constant or the layout states none |
| [`formed`](#formed-1) | an address as the value its steps start from and how far they move it under layout `l`, every distance at the width of the root's pointer, which bounds the address the machine forms as much as a step does |
| [`add`](#add) | `f` moved `by` bytes further, wrapped at its pointer's width |
| [`gap`](#gap) | the distance from address `to` up to address `from` of one root, wrapped at the pointer's width and read as signed |

---

## Types

### Formed

```mach
pub rec Formed {
    root:   Value;
    known:  bool;
    offset: i64;
    space:  u32;
    bits:   u32;
}
```

an address as the value its steps start from and how far they move it

| Field | Type | |
| :--- | :--- | :--- |
| `root` | `Value` | the value the steps start from |
| `known` | `bool` | whether every step moves it by a known distance, false too where the root is no pointer whose width the layout states |
| `offset` | `i64` | the distance, wrapped at `bits` and read as signed, where known |
| `space` | `u32` | the address space of the root's pointer, which every step keeps, where known |
| `bits` | `u32` | the width its distances wrap at, the root's pointer's, or 64 where that pointer has no representation in memory, whose distances never wrap, where known |

## Functions

### past

```mach
pub fun past(code: Opcode) bool
```

whether an opcode forms an address past the one its first operand gives

### from

```mach
pub fun from(d: *InstructionData, v: Value) bool
```

whether use `d` of address `v` forms an address past it: a step whose first operand is `v` and no other is

### former

```mach
pub fun former(b: *Body, v: Value) opt[Instruction]
```

the step that forms address `v` past another, none for a value no step makes

### root_of

```mach
pub fun root_of(b: *Body, v: Value) Value
```

the value an address is formed from past every step

### wrap

```mach
pub fun wrap(x: u64, bits: u32) u64
```

`x` reduced to a word of `bits`, the low `bits` bits kept

### signed

```mach
pub fun signed(x: u64, bits: u32) i64
```

a word of `bits` read as signed

### element_offset

```mach
pub fun element_offset(known: u64, width: u32, stride: u64, bits: u32) u64
```

the byte offset of the element at constant index `known`, read as signed at its type's `width`, of an array of
stride `stride`, at a word of `bits`

### moved_by

```mach
pub fun moved_by(m: *Module, l: *Layout, b: *Body, step: Instruction) opt[i64]
```

how far a step moves its address under layout `l`, wrapped at the width of a pointer of its space and read as
signed, none where it is not constant or the layout states none

### formed

```mach
pub fun formed(m: *Module, l: *Layout, b: *Body, v: Value) Formed
```

an address as the value its steps start from and how far they move it under layout `l`, every distance at the
width of the root's pointer, which bounds the address the machine forms as much as a step does

### add

```mach
pub fun add(f: *Formed, by: i64)
```

`f` moved `by` bytes further, wrapped at its pointer's width

### gap

```mach
pub fun gap(to: Formed, from: Formed) i64
```

the distance from address `to` up to address `from` of one root, wrapped at the pointer's width and read as signed

