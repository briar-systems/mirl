[mirl](../../README.md) / [machine](../README.md) / [frame](README.md) / **based**

# mirl.machine.frame.based

the addresses whose base is a frame slot, as the laid out frame places them

an address names a frame slot as its base (`mirl.machine.operand.Address.frame`) from selection until the lowering of
copies, which runs once the frame is laid out and places every slot. there the base becomes the register the slot's
place is taken from, the stack or frame pointer or the base register of a realigned frame, and the place's offset is
added into the displacement, where the instruction's position takes the sum. where it does not, as an offset that
scales or a sum past what the position's displacement holds, the address is formed apart, as it was before the
frame took it: the slot's address made in a register by the frame code's add of its place, and the address based
on that register with its own displacement, which selection already held to the position.

an inline block's memory operand in a frame slot becomes such an address of no displacement as the frame is written
(`mirl.machine.frame.finish`), and masc answers whether every statement naming it takes the slot's offset.

Source: [`src/machine/frame/based.mach`](../../../../src/machine/frame/based.mach)

Uses types from [`mirl.machine.operand`](../operand.md).

| Type | | |
| :--- | :--- | :--- |
| [`Apart`](#apart) | `rec` | the slot's address formed apart, in a register the caller chooses |
| [`Placed`](#placed) | `tag` | where a frame based address stands once its slot is placed |

| Functions | |
| :--- | :--- |
| [`address_bits`](#address_bits) | the bits of an address off the stack pointer of layout `l`, which its displacement is extended to |
| [`of_slot`](#of_slot) | the address of frame slot `slot` itself, which an inline block reaches the slot through |
| [`place`](#place) | where address `a` at operand `n` of an instruction of opcode `op`, its base frame slot `slot`, stands under layout `l`, whose addresses are `address` bits wide, or the allocator's refusal |
| [`through`](#through) | address `a` based on register `r`, which holds its frame slot's address |
| [`frame_of`](#frame_of) | the frame slot operand `o` is an address based on, none for any other operand |

---

## Types

### Apart

```mach
pub rec Apart {
    base: masc.core.register.Id;
    by:   Offset;
}
```

the slot's address formed apart, in a register the caller chooses

| Field | Type | |
| :--- | :--- | :--- |
| `base` | `masc.core.register.Id` | the register the slot's place is taken from |
| `by` | `Offset` | the place's offset from it |

### Placed

```mach
pub tag Placed: u8 {
    dropped;
    whole: Address;
    apart: Apart;
}
```

where a frame based address stands once its slot is placed

| Case | Payload | |
| :--- | :--- | :--- |
| `dropped` |  | its slot has no place, which a frame gives only a slot nothing names |
| `whole` | `Address` | the address the instruction takes as it is, off the place's register |
| `apart` | `Apart` | the slot's address the instruction takes in a register of its own |

## Functions

### address_bits

```mach
pub fun address_bits(file: *masc.core.register.File, l: *Layout) u64
```

the bits of an address off the stack pointer of layout `l`, which its displacement is extended to

### of_slot

```mach
pub fun of_slot(slot: mirl.machine.operand.Slot) Address
```

the address of frame slot `slot` itself, which an inline block reaches the slot through

### place

```mach
pub fun place(l: *Layout, op: Opcode, n: u32, a: Address, slot: mirl.machine.operand.Slot, address: u64) res[Placed, std.allocator.Error]
```

where address `a` at operand `n` of an instruction of opcode `op`, its base frame slot `slot`, stands under layout `l`,
whose addresses are `address` bits wide, or the allocator's refusal

### through

```mach
pub fun through(a: Address, r: masc.core.register.Id) Address
```

address `a` based on register `r`, which holds its frame slot's address

### frame_of

```mach
pub fun frame_of(o: Operand) opt[mirl.machine.operand.Slot]
```

the frame slot operand `o` is an address based on, none for any other operand

