[mirl](../README.md) / [lib](README.md) / **mirl**

# mirl.lib.mirl

the IR and code generator of the mach toolchain, as a library

this is mirl's one declared public list: every module a dependent imports
is forwarded here, and every other module of src is internal to mirl and
may change without notice. a dependent imports a module by its own path, so
the list is held by review, as nothing in the build enforces it. a module
joins the list when a dependent first imports it and leaves it when the
last one stops. a name two modules share takes its parent's name here, which
no dependent reads.

Source: [`src/lib/mirl.mach`](../../../src/lib/mirl.mach)

## Forwards

| Name | Kind | From | |
| :--- | :--- | :--- | :--- |
| `slice` | `module` | [`mirl.base.slice`](../base/slice.md) | owned copies of slices and byte views, their comparison and hashing, and vectors filled with one value |
| `stats` | `module` | [`mirl.base.stats`](../base/stats.md) | per-stage timings and counts of one compilation |
| `builder` | `module` | [`mirl.build.builder`](../build/builder.md) | the builder: the one maker of instructions and value binding records |
| `build_failure` | `module` | [`mirl.build.failure`](../build/failure.md) | why a builder stopped, and what it was building when it did |
| `ct` | `module` | [`mirl.ct`](../ct.md) | constant time: the question a constant-time function's code asks of masc |
| `failure` | `module` | [`mirl.failure`](../failure.md) | mirl's failures worded for a reader, from the outer case to the leaf, each with its report: the class a tool's exit code follows, the rule a refusal breaks, what it is about and where it stands |
| `eval` | `module` | [`mirl.fold.eval`](../fold/eval.md) | the folder: one operation of the opcode table evaluated on constants |
| `fold_record` | `module` | [`mirl.fold.record`](../fold/record.md) | the folder's request and result records |
| `assembly` | `module` | [`mirl.ir.assembly`](../ir/assembly.md) | inline assembly items: an opaque block of target assembly and what it binds |
| `attribute` | `module` | [`mirl.ir.attribute`](../ir/attribute.md) | attribute records: facts one target family needs about a function or global |
| `body` | `module` | [`mirl.ir.body`](../ir/body.md) | the edits of a function body that keep its use lists, edges and value binding records in step |
| `constant` | `module` | [`mirl.ir.constant`](../ir/constant.md) | constants: the values a module states without running it |
| `entry` | `module` | [`mirl.ir.debug.entry`](../ir/debug/entry.md) | the debug types of a module: declaring, defining, linking pointees and reading |
| `debug_place` | `module` | [`mirl.ir.debug.place`](../ir/debug/place.md) | the source places of a module: the directory its files resolve against, files, locations, functions, scopes and variable bindings |
| `debug_record` | `module` | [`mirl.ir.debug.record`](../ir/debug/record.md) | the records of the debug table: ids, debug type descriptions and source places |
| `debug_table` | `module` | [`mirl.ir.debug.table`](../ir/debug/table.md) | the debug table of one module: its storage, its refusals and the copies it owns |
| `function` | `module` | [`mirl.ir.function`](../ir/function.md) | functions: a signature, attributes and a body of blocks |
| `global` | `module` | [`mirl.ir.global`](../ir/global.md) | globals: storage a module names, with its initial value and placement |
| `id` | `module` | [`mirl.ir.id`](../ir/id.md) | the ids that name the entities of a module and the bodies of its functions |
| `instruction` | `module` | [`mirl.ir.instruction`](../ir/instruction.md) | instructions: an opcode applied to values, immediates and edges |
| `language` | `module` | [`mirl.ir.language`](../ir/language.md) | source languages: what a module's code was written in, as its front end states it, each a name and the code a debug producer writes for it |
| `linkage` | `module` | [`mirl.ir.linkage`](../ir/linkage.md) | linkage: how far a function or global is seen, stated by rows of mink's symbol model, which owns them |
| `metadata` | `module` | [`mirl.ir.metadata`](../ir/metadata.md) | the one metadata record every instruction carries |
| `module` | `module` | [`mirl.ir.module`](../ir/module.md) | modules: the functions, globals, constants and types one unit of code holds |
| `native` | `module` | [`mirl.ir.native`](../ir/native.md) | target op items: one instruction of an instruction set the target's catalog names |
| `row` | `module` | [`mirl.ir.opcode.row`](../ir/opcode/row.md) | the opcode row schema: everything an opcode is, stated once as data |
| `rule` | `module` | [`mirl.ir.opcode.rule`](../ir/opcode/rule.md) | the typing rule vocabulary: what a row states and the one checker reads |
| `opcode_table` | `module` | [`mirl.ir.opcode.table`](../ir/opcode/table.md) | the opcode table: one row per opcode, and the ids that name them |
| `ir_place` | `module` | [`mirl.ir.place`](../ir/place.md) | where a call's pieces travel, as the calling convention places them |
| `point` | `module` | [`mirl.ir.point`](../ir/point.md) | value bindings at program points: records that give a source variable a value from a point of a block on |
| `relaxation` | `module` | [`mirl.ir.relaxation`](../ir/relaxation.md) | the float relaxations a build or a function permits: the departures from exact float semantics the optimiser and selection may take, as one stated set |
| `item` | `module` | [`mirl.ir.text.item`](../ir/text/item.md) | printing a module: its header, typedefs, debug table, globals and functions |
| `printer` | `module` | [`mirl.ir.text.printer`](../ir/text/printer.md) | the printer's state and the pieces every statement of the text is written from |
| `calling` | `module` | [`mirl.ir.type.calling`](../ir/type/calling.md) | the convention a function type is called under, as mink's psabi row |
| `format` | `module` | [`mirl.ir.type.format`](../ir/type/format.md) | the number format table: one row per float format a type can name |
| `type_table` | `module` | [`mirl.ir.type.table`](../ir/type/table.md) | the per-module type table: interning and the accessors every reader uses |
| `value` | `module` | [`mirl.ir.value`](../ir/value.md) | values: what an instruction operand or a branch argument names |
| `machine_compile` | `module` | [`mirl.machine.compile`](../machine/compile.md) | the compilation of a module for a register machine, see doc/machine/emit.md |
| `handover` | `module` | [`mirl.machine.emit.handover`](../machine/emit/handover.md) | emission of the laid out machine form into masc, which encodes it into a mink object |
| `inline` | `module` | [`mirl.machine.inline`](../machine/inline.md) | inline assembly blocks in the machine form |
| `engine` | `module` | [`mirl.machine.select.engine`](../machine/select/engine.md) | the selection engine: ir functions into the machine form by a target's table |
| `timing` | `module` | [`mirl.machine.timing`](../machine/timing.md) | the machine form's constant-time check of a selected function |
| `pass_failure` | `module` | [`mirl.pass.failure`](../pass/failure.md) | why a run of the schedule stopped |
| `schedule` | `module` | [`mirl.pass.schedule`](../pass/schedule.md) | the schedule: tables of rows, and the one walk that checks them |
| `va` | `module` | [`mirl.target.abi.va`](../target/abi/va.md) | the va_list a front end hands on, read from the convention it calls under |
| `assemble` | `module` | [`mirl.target.assemble`](../target/assemble.md) | a target assembled from the five parts of its tuple |
| `basis` | `module` | [`mirl.target.basis`](../target/basis.md) | the basis a build stands on: masc's instruction set for a target's architecture and the extensions selected from it once, the baseline and the ones a build adds, under a context that admits the baseline |
| `build` | `module` | [`mirl.target.build`](../target/build.md) | what a build holds of its target once the family serving it opened it |
| `capability` | `module` | [`mirl.target.capability`](../target/capability.md) | the capability declarations a target states and the pipeline reads |
| `target_compile` | `module` | [`mirl.target.compile`](../target/compile.md) | the compilation of a module for a target, the entry mach calls |
| `families` | `module` | [`mirl.target.families`](../target/families.md) | the family registry: every target family mirl serves, one row each |
| `target_family` | `module` | [`mirl.target.family`](../target/family.md) | a target family: the targets one back end serves, as one registered record |
| `layout` | `module` | [`mirl.target.layout`](../target/layout.md) | data layout: the size, alignment and member offsets of any ir type |
| `options` | `module` | [`mirl.target.options`](../target/options.md) | how a module is compiled for a target, the one record every layer of a compilation reads: the pass schedule, the family's back end and the register machine's steps |
| `target_record` | `module` | [`mirl.target.record`](../target/record.md) | the target record: which architecture and system, and what they declare |
| `register_family` | `module` | [`mirl.target.register.family`](../target/register/family.md) | the register family: the targets whose values live in registers the pipeline allocates, whose control is unstructured, whose addresses are physical and which evaluate in registers |
| `isa` | `module` | [`mirl.target.register.isa`](../target/register/isa.md) | the instruction sets the register family carries, one record each |
| `machine` | `module` | [`mirl.target.register.machine`](../target/register/machine.md) | the build of a register machine: masc's instruction set for its architecture, the target's baseline extensions and the ones a build adds selected from it once, the registers that selection gives and every calling convention row of the target resolved through them |
| `register_schema` | `module` | [`mirl.target.register.schema`](../target/register/schema.md) | the attribute schema of the register family |
| `spirv_error` | `module` | [`mirl.target.spirv.error`](../target/spirv/error.md) | why the spir-v back end refused a scheduled module |
| `spirv_holding` | `module` | [`mirl.target.spirv.holding`](../target/spirv/holding.md) | whether a module holds a value of a type in a shader's own memory, asked of the type before anything is built of it |
| `spirv_schema` | `module` | [`mirl.target.spirv.schema`](../target/spirv/schema.md) | the attribute schema of the spir-v family |
| `wasm_error` | `module` | [`mirl.target.wasm.error`](../target/wasm/error.md) | why the webassembly back end refused a scheduled module |
| `verify_failure` | `module` | [`mirl.verify.failure`](../verify/failure.md) | the verifier's refusals: the rule a module broke, where, and why |
| `verify_table` | `module` | [`mirl.verify.table`](../verify/table.md) | the rule table and the verifier that walks it |

