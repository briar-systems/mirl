[mirl](../README.md) / **ir**

# mirl.ir

| Module | |
| :--- | :--- |
| [`assembly`](assembly.md) | inline assembly items: an opaque block of target assembly and what it binds |
| [`attribute`](attribute.md) | attribute records: facts one target family needs about a function or global |
| [`block`](block.md) | blocks: parameters in place of phi, and a list of instructions |
| [`body`](body.md) | the edits of a function body that keep its use lists, edges and value binding records in step |
| [`constant`](constant.md) | constants: the values a module states without running it |
| [`contents`](contents.md) | what a body holds: every opcode it made an instruction of and every type it gave a value or named in an immediate |
| [`form`](form.md) | the named forms: operations the ir spells as a pattern of its own opcodes, with no opcode of their own, which a target may compute as one |
| [`function`](function.md) | functions: a signature, attributes and a body of blocks |
| [`global`](global.md) | globals: storage a module names, with its initial value and placement |
| [`id`](id.md) | the ids that name the entities of a module and the bodies of its functions |
| [`instruction`](instruction.md) | instructions: an opcode applied to values, immediates and edges |
| [`journal`](journal.md) | the journal of a body: what each edit made through the body's functions (`mirl.ir.body`) changed, in order |
| [`language`](language.md) | source languages: what a module's code was written in, as its front end states it, each a name and the code a debug producer writes for it |
| [`linkage`](linkage.md) | linkage: how far a function or global is seen, stated by rows of mink's symbol model, which owns them |
| [`metadata`](metadata.md) | the one metadata record every instruction carries |
| [`module`](module.md) | modules: the functions, globals, constants and types one unit of code holds |
| [`native`](native.md) | target op items: one instruction of an instruction set the target's catalog names |
| [`place`](place.md) | where a call's pieces travel, as the calling convention places them |
| [`point`](point.md) | value bindings at program points: records that give a source variable a value from a point of a block on |
| [`pool`](pool.md) | storage a function body hands out in runs that stay where they are until the body goes |
| [`reference`](reference.md) | the opcode reference: every row of the opcode table written as markdown |
| [`relaxation`](relaxation.md) | the float relaxations a build or a function permits: the departures from exact float semantics the optimiser and selection may take, as one stated set |
| [`run`](run.md) | the records standing at one point, linked in order and found by the bits they give |
| [`stamp`](stamp.md) | the revision an analysis answers for, which every read of it checks where the cache checks its reads |
| [`together`](together.md) | which blocks hold an instruction the invocations of a shader run together |
| [`uniform`](uniform.md) | whether a vector holds one value in every lane, read off how it is made |
| [`value`](value.md) | values: what an instruction operand or a branch argument names |
| [`wording`](wording.md) | the words for why the module, a builder or the opcode table's checker refused something, which the text parser and the failure reporter both say |

| Directory | |
| :--- | :--- |
| [`cfg/`](cfg/README.md) |  |
| [`constant/`](constant/README.md) | constants: the values a module states without running it |
| [`debug/`](debug/README.md) |  |
| [`opcode/`](opcode/README.md) |  |
| [`text/`](text/README.md) |  |
| [`type/`](type/README.md) |  |

