[mirl](../../README.md) / [target](../README.md) / [spirv](README.md) / **coherence**

# mirl.target.spirv.coherence

the operands that share what a target op reads or writes between
invocations: the Image Operands of a coherent storage image's texel and the
memory operands of an access through a pointer

Source: [`src/target/spirv/coherence.mach`](../../../../src/target/spirv/coherence.mach)

| Functions | |
| :--- | :--- |
| [`coherent_texels`](#coherent_texels) | a read of a coherent storage image under the vulkan memory model makes its texel visible, and a write makes it available, each non-private, at the QueueFamily scope, as the Coherent decoration GLSL450 writes instead states (spir-v 1.6, 3.14 image operands, and the vulkan memory model's availability and visibility) |
| [`shared_memory`](#shared_memory) | a target op that reads or writes memory other invocations share, through the one pointer it takes, with the memory operands a plain load or store of it carries (`access.shared`), as a cooperative matrix's load and store |

---

## Functions

### coherent_texels

```mach
pub fun coherent_texels(e: *Emitter, d: *InstructionData, tg: *masc.isa.spirv.typing.Typing, lead: u32, r: *masc.core.row.Row, slots: *std.collections.vector.Vector[Slot])
```

a read of a coherent storage image under the vulkan memory model makes its
texel visible, and a write makes it available, each non-private, at the
QueueFamily scope, as the Coherent decoration GLSL450 writes instead states
(spir-v 1.6, 3.14 image operands, and the vulkan memory model's
availability and visibility). an image a function takes as a parameter is
coherent where the module binds a coherent storage image, since no qualifier
reaches a parameter. a call that sets the bit itself keeps its own scope

| Parameter | |
| :--- | :--- |
| `e` | the emitter |
| `d` | the instruction's data |
| `tg` | the row's typing |
| `lead` | the operands the set supplies before the op's own |
| `r` | the row |
| `slots` | the instruction's operand slots, its mask slot replaced |

### shared_memory

```mach
pub fun shared_memory(e: *Emitter, i: Instruction, d: *InstructionData, lead: u32, r: *masc.core.row.Row, slots: *std.collections.vector.Vector[Slot])
```

a target op that reads or writes memory other invocations share, through the
one pointer it takes, with the memory operands a plain load or store of it
carries (`access.shared`), as a cooperative matrix's load and store. a call
that sets the bit itself keeps its own scope

| Parameter | |
| :--- | :--- |
| `e` | the emitter |
| `i` | the instruction |
| `d` | the instruction's data |
| `lead` | the operands the set supplies before the op's own |
| `r` | the row |
| `slots` | the instruction's operand slots, its memory operands slot replaced |

