[mirl](../README.md) / [machine](README.md) / **point**

# mirl.machine.point

value binding records of a machine function: where a source variable's
value is from a point of the code on, as the ir's records state it above

selection gives each ir record a machine record before the first machine
instruction made for the ir instruction it stood before, reading the virtual
register of the value it read, or the constant itself. allocation turns the
register into a place that holds its value where the record stands
(`mirl.machine.alloc.value`): the location it was given, the slot it is
spilled to, or another register its value was copied to, and nothing where
no place holds the value any longer. every stage that writes a function anew
carries the records to the instruction their own now begins at, so a record
reaches the laid out code at its point. a record stays a record, never a
use, and holds nothing alive.

a slot a value is spilled to holds it until the function writes another there,
in a slot of its own that stands for the spill (`mirl.machine.alloc.value`),
or the frame's sharing lets another take the storage
(`mirl.machine.frame.share`). a record of its own states either: one that
binds nothing and ends what the slot gave. a variable's own slot is its
storage, which its stores alone change.

Source: [`src/machine/point.mach`](../../../src/machine/point.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Reading`](#reading) | `tag` | what a machine record reads |
| [`Point`](#point) | `rec` | one machine record |

---

## Types

### Reading

```mach
pub tag Reading: u8 {
    unavailable;
    register: Register;
    slot:     Slot;
    spill:    Slot;
    constant: Constant;
    taken:    Slot;
}
```

what a machine record reads

| Case | Payload | |
| :--- | :--- | :--- |
| `unavailable` |  | nothing, the value having no place in the machine form |
| `register` | `Register` | a register, virtual until allocation |
| `slot` | `Slot` | a frame slot, the variable's own storage |
| `spill` | `Slot` | a frame slot the value is spilled to, which holds it until another value takes the storage |
| `constant` | `Constant` | a constant of the module, which needs no place |
| `taken` | `Slot` | nothing, and from here on the slot no longer holds what a spill read there. the record's other fields say nothing |

### Point

```mach
pub rec Point {
    at:         Instruction;
    binding:    Binding;
    piece:      Bits;
    reads:      Reading;
    expression: Expression;
    from:       Type;
    width:      u64;
}
```

one machine record

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `Instruction` | the instruction it stands before |
| `binding` | `Binding` | the variable it binds |
| `piece` | `Bits` | the bits of the variable it gives, WHOLE for all of them |
| `reads` | `Reading` | what gives them |
| `expression` | `Expression` | the salvage steps that give them from what it reads |
| `from` | `Type` | the ir type of what it reads, which the steps start from |
| `width` | `u64` | the low bits of the register it reads that hold the value, 0 for the whole register (`function.Width`). an allocation states it, a virtual register stating its own |

