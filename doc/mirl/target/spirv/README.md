[mirl](../../README.md) / [target](../README.md) / **spirv**

# mirl.target.spirv

| Module | |
| :--- | :--- |
| [`access`](access.md) | memory through logical and physical pointers |
| [`axes`](axes.md) | the spir-v rows of every axis a target is assembled from |
| [`buffer`](buffer.md) | the instructions of a module held in the sections of its logical layout until every one is made |
| [`code`](code.md) | the code of one function: its structured control from the region tree, and the selection of each instruction |
| [`coherence`](coherence.md) | the operands that share what a target op reads or writes between invocations: the Image Operands of a coherent storage image's texel and the memory operands of an access through a pointer |
| [`constant`](constant.md) | the constants a function's values are made of: the bits of one, the constant instruction of the module a value made of constants alone is, and what a stack slot holds where a call reads it as a constant |
| [`debug`](debug.md) | where a module's code came from |
| [`emitter`](emitter.md) | what the code of one function is emitted with, and the steps every instruction is made of |
| [`error`](error.md) | why the spir-v back end refused a scheduled module |
| [`family`](family.md) | the spir-v family: the targets with no registers, whose control is structured, whose addresses are logical and which evaluate in registers of their own, the values of an ssa module |
| [`handles`](handles.md) | the handle kinds spir-v mints, each a type its row of masc's set makes |
| [`holding`](holding.md) | whether a module holds a value of a type in a shader's own memory, asked of the type before anything is built of it |
| [`image`](image.md) | the images target ops take: the words of an image type, the rules masc's typing of a row holds a call's image and Image Operands to, and where a sampled image made by a target op may be used |
| [`intrinsic`](intrinsic.md) | the code of one target op: the instruction its row states, its result type made from masc's typing of the row, its arguments held to what that typing asks of them, and the pointer, truth value or signed texel the program holds converted to and from what the instruction takes |
| [`module`](module.md) | a scheduled module as one spir-v module of mink's container |
| [`operand`](operand.md) | the slot each value takes for one operand of a target op's row: an id, an enumerant with the params it brings or a number written inline, and what the operand is to the order the row states, held to the values vulkan admits of a scope or semantics |
| [`ops`](ops.md) | the tables of spir-v's core set of the target op catalog |
| [`overlaid`](overlaid.md) | the payloads of a tag in memory the host lays out, read and written as the integers that memory holds them as |
| [`parameter`](parameter.md) | what the pointer parameters of a module's functions point to |
| [`reach`](reach.md) | what each entry point of a module reaches |
| [`rows`](rows.md) | what masc's typing states of the row a target op names: the typing itself, which slots it makes a pointer's pointee and which execution models the op runs in |
| [`schema`](schema.md) | the attribute schema of the spir-v family |
| [`types`](types.md) | the types, constants and global variables of a module |
| [`uniform`](uniform.md) | which values of a module may differ between the invocations that reach them together |
| [`unit`](unit.md) | what every instruction of a module is made against |

