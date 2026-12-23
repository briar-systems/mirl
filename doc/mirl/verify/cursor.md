[mirl](../README.md) / [verify](README.md) / **cursor**

# mirl.verify.cursor

the walk the rules share: the bodies a run walks, the live blocks of a body,
and the instructions a block lists, in their orders. a rule holds a cursor of
each level and does its own setup between them. an erased block is never
given, and an instruction is given only by the block that lists it, so an
erased or detached one is skipped

the instruction cursor follows each block's list, so it reads a body whose
lists the reference rule (`mirl.verify.body.references`) holds to be sound,
and that rule walks them by hand

Source: [`src/verify/cursor.mach`](../../../src/verify/cursor.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Bodies`](#bodies) | `rec` | a cursor over the functions whose bodies a run walks |
| [`Blocks`](#blocks) | `rec` | a cursor over the live blocks of a body |
| [`Instructions`](#instructions) | `rec` | a cursor over the instructions a block lists |

| Functions | |
| :--- | :--- |
| [`bodies`](#bodies-1) | a cursor before the first body `run` walks |
| [`next_body`](#next_body) | move to the next walked function, false past the last |
| [`blocks`](#blocks-1) | a cursor before the first live block of `body` |
| [`next_block`](#next_block) | move to the next live block, false past the last |
| [`instructions`](#instructions-1) | a cursor before the first instruction block `k` of `body` lists |
| [`next_instruction`](#next_instruction) | move to the next instruction of the block, false past the last |

---

## Types

### Bodies

```mach
pub rec Bodies {
    run:  *Run;
    next: usize;
    id:   Function;
    body: *Body;
}
```

a cursor over the functions whose bodies a run walks

| Field | Type | |
| :--- | :--- | :--- |
| `run` | `*Run` | the run |
| `next` | `usize` | the function to look at next |
| `id` | `Function` | the function the cursor stands on |
| `body` | `*Body` | its body |

### Blocks

```mach
pub rec Blocks {
    body: *Body;
    next: usize;
    id:   Block;
    data: *BlockData;
}
```

a cursor over the live blocks of a body

| Field | Type | |
| :--- | :--- | :--- |
| `body` | `*Body` | the body |
| `next` | `usize` | the block to look at next |
| `id` | `Block` | the block the cursor stands on |
| `data` | `*BlockData` | its record |

### Instructions

```mach
pub rec Instructions {
    body: *Body;
    next: Instruction;
    id:   Instruction;
    data: *InstructionData;
}
```

a cursor over the instructions a block lists

| Field | Type | |
| :--- | :--- | :--- |
| `body` | `*Body` | the body |
| `next` | `Instruction` | the instruction to give next, NO_INSTRUCTION past the last |
| `id` | `Instruction` | the instruction the cursor stands on |
| `data` | `*InstructionData` | its record |

## Functions

### bodies

```mach
pub fun bodies(run: *Run) Bodies
```

a cursor before the first body `run` walks

### next_body

```mach
pub fun next_body(c: *Bodies) bool
```

move to the next walked function, false past the last

### blocks

```mach
pub fun blocks(body: *Body) Blocks
```

a cursor before the first live block of `body`

### next_block

```mach
pub fun next_block(c: *Blocks) bool
```

move to the next live block, false past the last

### instructions

```mach
pub fun instructions(body: *Body, k: Block) Instructions
```

a cursor before the first instruction block `k` of `body` lists

### next_instruction

```mach
pub fun next_instruction(c: *Instructions) bool
```

move to the next instruction of the block, false past the last

