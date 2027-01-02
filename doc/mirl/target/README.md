[mirl](../README.md) / **target**

# mirl.target

| Module | |
| :--- | :--- |
| [`address`](address.md) | how code on a target reaches an address: the relocation model, how far an address may lie, how each thread-local model of the ir is reached, and the code models a target offers a build to pick among |
| [`assemble`](assemble.md) | a target assembled from the five parts of its tuple |
| [`axis`](axis.md) | the axes a target is assembled from, each a list of rows of its own |
| [`basis`](basis.md) | the basis a build stands on: masc's instruction set for a target's architecture and the extensions selected from it once, the baseline and the ones a build adds, under a context that admits the baseline |
| [`build`](build.md) | what a build holds of its target once the family serving it opened it |
| [`capability`](capability.md) | the capability declarations a target states and the pipeline reads |
| [`compile`](compile.md) | the compilation of a module for a target, the entry mach calls |
| [`data`](data.md) | the image of a global's initial value: its bytes and the addresses in it |
| [`families`](families.md) | the family registry: every target family mirl serves, one row each |
| [`family`](family.md) | a target family: the targets one back end serves, as one registered record |
| [`folding`](folding.md) | what a target's selection takes into a memory operand: the steps forming an address, into that of the load or store that reads it, and the load of a vector, into that of the operation that reads it |
| [`head`](head.md) | the selection an inline assembly block states, read over the context of the function it stands in |
| [`layout`](layout.md) | data layout: the size, alignment and member offsets of any ir type |
| [`lowered`](lowered.md) | how a function's code computes a format the build holds no unit for in a wider one it holds |
| [`options`](options.md) | how a module is compiled for a target, the one record every layer of a compilation reads: the pass schedule, the family's back end and the register machine's steps |
| [`record`](record.md) | the target record: which architecture and system, and what they declare |
| [`remark`](remark.md) | missed loop optimizations and why, retained only while the instructions they are about remain in a loop, and the optimizations a function asks for that were made |
| [`routine`](routine.md) | a routine a target's declarations name, whose code is text of the target's own instruction set, which mirl delivers into the modules that need it (`mirl.legal.helper.deliver`) |
| [`shuffled`](shuffled.md) | how a function's code takes a shuffle of vectors, run by run of its result |
| [`steps`](steps.md) | how an address is formed: the value it starts from, the steps past it, and how far each moves it under a layout |
| [`vector`](vector.md) | the vector unit a build splits a fixed-length vector to |
| [`warning`](warning.md) | the warnings a compilation gives, which it returns as data and never writes, so a front end decides how to show them, or to refuse one its build does not accept |
| [`widening`](widening.md) | the selection each function of one module is compiled under |

| Directory | |
| :--- | :--- |
| [`abi/`](abi/README.md) |  |
| [`capability/`](capability/README.md) | the capability declarations a target states and the pipeline reads |
| [`register/`](register/README.md) |  |
| [`spirv/`](spirv/README.md) |  |
| [`wasm/`](wasm/README.md) |  |

