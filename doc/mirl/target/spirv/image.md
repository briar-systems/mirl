[mirl](../../README.md) / [target](../README.md) / [spirv](README.md) / **image**

# mirl.target.spirv.image

the images target ops take: the words of an image type, the rules masc's
typing of a row holds a call's image and Image Operands to, and where a
sampled image made by a target op may be used

Source: [`src/target/spirv/image.mach`](../../../../src/target/spirv/image.mach)

| Type | | |
| :--- | :--- | :--- |
| [`ImageWords`](#imagewords) | `rec` | the words of an image type a row reads, a sampled image's being its image's |

| Functions | |
| :--- | :--- |
| [`image_words`](#image_words) | the words of the image `ty` is, or the image of the sampled image it is, none for any other type |
| [`texel_type`](#texel_type) | the texel scalar of the image `ty` is, its Sampled Type |
| [`call_image`](#call_image) | the operands of the image a call passes for its row's image operand, a pointer's being its pointee's, none where the row names none or the call passes no image there |
| [`imaged`](#imaged) | an image row's call held to the image and Image Operands masc's image rules state for the row: the image's Dim, Depth, MS, Arrayed and levels, and the bits the mask sets, the image a pointer operand points to being held as the image itself |
| [`confined`](#confined) | a sampled image a target op makes is consumed by an image instruction in the block that makes it, never passed, returned, stored or carried to another block (spir-v 1.6, 2.16.1, universal validation rules: all OpSampledImage instructions are in the block their result is consumed in, and that result is an operand of no OpPhi, OpSelect or non-image instruction), so a use of it outside a target op of its block is refused |

---

## Types

### ImageWords

```mach
pub rec ImageWords {
    dim:     u32;
    depth:   u32;
    arrayed: u32;
    ms:      u32;
    sampled: u32;
    format:  u32;
}
```

the words of an image type a row reads, a sampled image's being its image's

| Field | Type | |
| :--- | :--- | :--- |
| `dim` | `u32` | its Dim |
| `depth` | `u32` | its Depth |
| `arrayed` | `u32` | its Arrayed |
| `ms` | `u32` | its MS |
| `sampled` | `u32` | its Sampled |
| `format` | `u32` | its Image Format |

## Functions

### image_words

```mach
pub fun image_words(e: *Emitter, ty: Type) opt[ImageWords]
```

the words of the image `ty` is, or the image of the sampled image it is, none
for any other type

| Parameter | |
| :--- | :--- |
| `e` | the emitter |
| `ty` | the type |
| **returns** | the words, none where there are none |

### texel_type

```mach
pub fun texel_type(e: *Emitter, ty: Type) opt[Type]
```

the texel scalar of the image `ty` is, its Sampled Type

| Parameter | |
| :--- | :--- |
| `e` | the emitter |
| `ty` | the image type |
| **returns** | the scalar type, none for a type that is no image |

### call_image

```mach
pub fun call_image(e: *Emitter, i: Instruction, d: *InstructionData, tg: *masc.isa.spirv.typing.Typing, lead: u32) opt[ImageWords]
```

the operands of the image a call passes for its row's image operand, a pointer's being its pointee's, none where the
row names none or the call passes no image there

| Parameter | |
| :--- | :--- |
| `e` | the emitter |
| `i` | the instruction |
| `d` | the instruction's data |
| `tg` | the row's typing |
| `lead` | the operands the set supplies before the op's own |
| **returns** | the image's words, none where there are none |

### imaged

```mach
pub fun imaged(e: *Emitter, i: Instruction, d: *InstructionData, tg: *masc.isa.spirv.typing.Typing, lead: u32)
```

an image row's call held to the image and Image Operands masc's image rules
state for the row: the image's Dim, Depth, MS, Arrayed and levels, and the
bits the mask sets, the image a pointer operand points to being held as the
image itself. a call on an image of Unknown format and of no
SubpassData Dim needs the capability the row states for it, as OpImageRead
needs StorageImageReadWithoutFormat (spir-v 1.6, 3.3.10 image instructions)

| Parameter | |
| :--- | :--- |
| `e` | the emitter |
| `i` | the instruction |
| `d` | the instruction's data |
| `tg` | the row's typing |
| `lead` | the operands the set supplies before the op's own |

### confined

```mach
pub fun confined(e: *Emitter, d: *InstructionData)
```

a sampled image a target op makes is consumed by an image instruction in
the block that makes it, never passed, returned, stored or carried to
another block (spir-v 1.6, 2.16.1, universal validation rules: all
OpSampledImage instructions are in the block their result is consumed in,
and that result is an operand of no OpPhi, OpSelect or non-image
instruction), so a use of it outside a target op of its block is refused

| Parameter | |
| :--- | :--- |
| `e` | the emitter |
| `d` | the instruction's data |

