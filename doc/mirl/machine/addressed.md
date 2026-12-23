[mirl](../README.md) / [machine](README.md) / **addressed**

# mirl.machine.addressed

which frame slots of an allocated function let their address out of the registers

selection marks every frame local of an ir stack slot addressed, as the
alloca's result is its address. once allocation has placed every value, a
slot's address is formed only by the slot address pseudo-instruction, which
the frame expands into an add of a fixed offset to the stack or frame
pointer, and a walk of the encoded code follows a register holding it from
there. one the allocator made again past its slot by a displacement
(`mirl.machine.alloc.remade`) is the same add of another fixed offset, so it
holds the slot's address as surely as one with none. so a slot whose address is only ever the plain base of a memory
operand of a row instruction, in a register that holds it on every path that
reaches the access, is reached by no access the walk does not place in the
frame, and no callee is handed it. an address whose base is the slot itself
(`mirl.machine.operand.Address.frame`) is read as a base register surely
holding its address is. any other read of a register that may
hold a slot's address lets it out: a spill, which a reload brings back as a
pointer the walk no longer follows, a copy, a call's argument, an inline
block, an index, a segment, a base written back, an operand of arithmetic,
a register holding it on one path into a block and not on another, and a
write that leaves part of a register holding it. a slot an instruction names other
than a slot address, a spill or a reload lets it out too. the one read of it
arithmetic may make is the address of an access that states a frame extent
of that slot (`mirl.ir.metadata.Extent`), as each access of a loop a copy or
fill of the slot was made into: an instruction that only computes registers
from registers, reading no memory and transferring no control, makes what
it writes derived from every slot address it reads, an address it forms
without accessing memory there (x86 lea) included, and a derived register,
or the base of an access that adds an index to it, as aarch64's register
offset loads, keeps the slot in only as the base of such an access, which
the walk places by the range it states. the one arithmetic that is no such
read is a write of the whole of a register as one surely holding a slot's
address plus a number and nothing else (x86 lea of a base and displacement,
aarch64 add of an immediate, risc-v addi): the walk follows every register
as wide as the stack pointer through it at a known offset, so what it writes
holds the slot's address as surely as its source. this is decided
once for a function that requires constant time, whose walk states the slots
that keep their address in as private frame extents (`mirl.machine.emit.timed`),
as a forward pass over the physical registers to a fixed point.

the same pass, run once more at its fixed point, lists where each slot is
reached through a register (`reached`): every access whose base holds its
address or a value derived from it, for the sharing of frame slots, which
needs to know where a slot that keeps its address in is still read or
written.

Source: [`src/machine/addressed.mach`](../../../src/machine/addressed.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Reach`](#reach) | `rec` | an instruction that reaches a slot through a register holding its address or a value derived from it |

| Functions | |
| :--- | :--- |
| [`accesses`](#accesses) | whether an instruction accesses memory through its address operand `n`: any but a row whose operand there names no data, by a role of none or a width of 0, as masc reads an access (x86 lea's), which only forms the address |
| [`accessed_base`](#accessed_base) | whether register operand `n` of instruction `d` is the base of a memory access its row states, and whether it is a plain one, as aarch64 str's base register: an access through the address it holds, moved only by immediates, with no index |
| [`mark`](#mark) | each slot of the allocated function `f` marked addressed exactly where it lets its address out of the registers, every other slot marked not addressed |
| [`reaches`](#reaches) | which slots of the allocated function `f` let their address out, and where each of the others is reached through a register, leaving the slots' marks as they are |

---

## Types

### Reach

```mach
pub rec Reach {
    at:      Instruction;
    slot:    u32;
    sure:    bool;
    derived: bool;
}
```

an instruction that reaches a slot through a register holding its address
or a value derived from it

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `Instruction` | the instruction |
| `slot` | `u32` | the slot |
| `sure` | `bool` | the register holds it on every path that reaches the instruction, not on some paths only |
| `derived` | `bool` | the register holds a value arithmetic made from it, not the address itself at a known offset |

## Functions

### accesses

```mach
pub fun accesses(d: *InstructionData, n: u32) bool
```

whether an instruction accesses memory through its address operand `n`: any but a row whose operand there names no
data, by a role of none or a width of 0, as masc reads an access (x86 lea's), which only forms the address

### accessed_base

```mach
pub fun accessed_base(d: *InstructionData, n: u32) opt[bool]
```

whether register operand `n` of instruction `d` is the base of a memory access its row states, and whether it is a
plain one, as aarch64 str's base register: an access through the address it holds, moved only by immediates, with
no index. none where it is no base, written, or carried to another register by a relation

### mark

```mach
pub fun mark(a: *std.allocator.Allocator, f: *Function) err[std.allocator.Error]
```

each slot of the allocated function `f` marked addressed exactly where it lets its address out of the registers,
every other slot marked not addressed

| Parameter | |
| :--- | :--- |
| `a` | the allocator the pass's storage takes |
| `f` | the allocated function, every virtual register replaced by its location |
| **returns** | why there was no storage |

### reaches

```mach
pub fun reaches(a: *std.allocator.Allocator, f: *Function, escaped: *std.collections.vector.Vector[bool], reached: *std.collections.vector.Vector[Reach]) err[std.allocator.Error]
```

which slots of the allocated function `f` let their address out, and where
each of the others is reached through a register, leaving the slots'
marks as they are

| Parameter | |
| :--- | :--- |
| `a` | the allocator the pass's storage takes |
| `f` | the allocated function, every virtual register replaced by its location |
| `escaped` | filled with whether each slot lets its address out |
| `reached` | filled with every reach, in no order, a reach naming a slot that escaped among them |
| **returns** | why there was no storage |

