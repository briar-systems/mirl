[mirl](../../README.md) / [target](../README.md) / **wasm**

# mirl.target.wasm

| Module | |
| :--- | :--- |
| [`abi`](abi.md) | webassembly's basic c abi, at either address width |
| [`assembly`](assembly.md) | an inline assembly block's wasm form |
| [`axes`](axes.md) | the webassembly rows of every axis a target is assembled from |
| [`code`](code.md) | the code of one function: its structured control from the region tree, and the selection of each instruction |
| [`error`](error.md) | why the webassembly back end refused a scheduled module |
| [`family`](family.md) | the webassembly family: the targets whose values live in the locals of a function, whose control is structured, whose addresses are physical and which evaluate on an operand stack |
| [`line`](line.md) | the line records of a module's code, stated on mink's object |
| [`local`](local.md) | where each value of a function is held: on the operand stack, or in a local |
| [`module`](module.md) | a scheduled module as one relocatable wasm object, stated through masc's wasm module maker as mink's neutral object |
| [`operand`](operand.md) | how the code of an instruction reads its operands off the operand stack |
| [`relocation`](relocation.md) | what a relocatable object names by symbol, and the relocations of it |
| [`select`](select.md) | the wasm instruction each ir operation is at each value type, where it is one |
| [`signature`](signature.md) | the wasm function type of an ir signature, read from its placement |
| [`unit`](unit.md) | what the code of every function of a module is emitted against |
| [`value`](value.md) | the wasm value type of an ir type |
| [`writer`](writer.md) | the hand-over of wasm instructions to masc, one at a time |

