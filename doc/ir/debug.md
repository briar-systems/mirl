# The debug table

Each module has a debug table that describes the source behind its IR. It holds source files, locations, function descriptions, scopes, debug types and variable bindings. A producer of debug information such as `mirl.debug` reads this table and the IR together and nothing else, so a front end that wants a debugger to see its source types, lines and variables fills the table, attaches entries to instructions and binds variables at program points.

No record in the table holds a size or an offset. A producer asks the target's data layout for those, through the IR type an aggregate is laid out as (see [target.md](target.md)).

Every id into the table is a plain index and means something only in its module. The text form prints them by kind and position (see [text.md](text.md)).

## Files and locations

`file(table, path)` adds a source file and gives its id. The same path gives the same id. `location(table, position)` adds a location, which is a file, a line from one and a column from one. A location is always in a file the table gave out.

A path is kept as the producer spelled it, absolute or relative. `state_directory(table, path)` states the directory a relative path resolves against, the producer's compilation directory, in place of one stated before, and `directory(table)` gives it, or none where the producer stated none. A producer that spells paths relative to where it was run states that directory as an absolute path, so a debugger finds the files from anywhere. The text form writes the directory first in the debug block. A text read into a module that holds others (`parse_into`, as the offers of other modules are bound) keeps its own directory and never replaces the module's: where the two differ, each relative path the text states is joined to the text's directory, so it names the file the text meant.

## Functions

A function description says how the source declares a function, which its symbol name does not. It holds the function's source name, the debug type of its result, or none for one that returns nothing, the location that declares it and whether code of another module may name it. `describe(table, subprogram)` adds one and gives its id, and `subprogram(table, routine)` reads it. A description that names nothing, or a type or location the table does not hold, is refused.

`FunctionData.debug` names a function's description, or none for a function no source declares, and `mirl.ir.module.describe_function` sets it on a function already added. The text form spells it `#[debug(u)]` on the function. A definition states it, and so does every body a module takes from another to inline, since an inlined copy names its callee's description when the callee itself is gone.

## Scopes

A scope is what a part of a function's code and variables stand in, short of the function itself. `scope(table, enclosure)` adds one and gives its id, and `enclosure(table, scope)` reads it. A scope has a **parent**, the scope around it, or none where that is the body of the function compiled, and is one of two kinds.

| kind | what it holds |
|---|---|
| block | a block of the source that declares variables. It holds the location it opens at and its **origin** |
| inlined | one copy of a function's code inlined at a call. It holds the symbol name of the inlined function, which names it in every module, that function's description, or none for one no source declares, and the location of the call, or none for a call that states none |

The chain of parents reaches from the innermost scope out to the function that was compiled, which is no entry of the table, since every function that names a chain of blocks stands at its end. An instruction names the innermost scope it stands in, so the code of a scope is every instruction that names it or a scope under it. A variable names the scope it is declared in. `inlining(table, scope)` gives the innermost inlining at or around a scope, none for code of the function's own source.

A front end states a block for each block of the source that declares a variable, and names it on the block's instructions and variables. The block that is a function's body states one only where a variable of it takes a parameter's name, since a debugger could not tell the two apart in one scope. The inlining scopes are the inliners' (`mirl.opt.scopes`). Code copied at a call stands under a new site whose parent is the scope of the call, and each scope and variable of the inlined function that the copy names is made again under that site, so a function inlined twice has two of each and a debugger never takes one for the other or for the caller's. A copied block or variable names as its origin the one its function's source has, which is itself no copy, however many inlinings lie between, so every copy leads back to one description. The table refuses an origin that is a copy itself, and one of a block that is no block (`Error.origin`). An inlining has no origin, since its callee names what it is a copy of.

## Debug types

A debug type describes a source type. Its **key** is its identity across modules. The front end supplies it and the table never derives it, so two modules that describe the same source type under the same key describe one type. An entry also has a source name, empty when the type is anonymous.

The kinds are

| kind | what it describes |
|---|---|
| base | a scalar, with an encoding (signed, unsigned, float, boolean, character or address) and a width in bits of at least one |
| structure | members, each a source name, a debug type and the **field** of the IR structure it is laid out as |
| union | members laid out as fields of an IR union |
| tagged | a tagged union, laid out as an IR structure of a discriminant and one or more unions of the cases' payloads. It holds the discriminant member and the cases in source order, each with the discriminant value that selects it and an optional payload: the field of the layout that is the union holding it and its member of that union. A tagged union whose cases carry no payload may be laid out as its discriminant alone, and then no case has a payload |
| enumeration | a base debug type and named values in source order |
| array | an element debug type and a count, laid out as an IR array of that count or a vector of that many lanes, or with a count of 0 as a run-time array, whose length only the bound buffer knows |
| pointer | the key of its pointee, which is linked to the one entry described under that key |
| function | parameter and result debug types |

This is how a front end gives a debugger the source type of a lowered tagged union (see section 2.8 of [the specification](../ir.md)). The IR carries the structure of the discriminant and the union, and the debug type says which field is which and what each case means.

### Home

A type is described once in a program, and its entry's **home** says which module does it. The front end decides the home from facts of the program alone, never from the order modules are compiled in.

| home | who describes it |
|---|---|
| shared | every module that names it, each alike. A type no module owns, such as a scalar, a pointer or an instance of a generic, is shared |
| own | this module, which every other module names it from |
| outside | another module. The entry is complete once declared and gives no members, and only a structure, union or tagged union can be described outside (`Error.outside`) |

An entry declared a second time under its key must give the same home too. A producer writes an own type in full and an outside type as a reference to its key, which a debugger resolves against the module that owns it when that module is in the same program.

### Declaring and defining

An aggregate refers to itself and to others, so an entry is declared under its key before its members are walked. `declare(table, types, entry)` gives either a **fresh** open entry, whose members the caller walks and then gives with `define`, or the **known** entry already described under that key. A base or pointer entry is complete once declared. An entry declared a second time under its key must say the same thing, or the table refuses it as a conflict.

`define(table, types, entry, shape)` gives an open entry its members. A member that is laid out as a field of the owner's IR type must name a field that exists and agree with it, and a table refuses a member that does not, naming the entry being defined and the field (`Error.agree`, a `Disagree`). A case whose payload names a field of the layout that is no union is refused too (`Error.carried`, the case's index).

A pointer names its pointee by key. `pending(table)` gives the key of the first pointee that no entry is described under yet, and the caller describes it and asks again until none is left. `finish(table)` links every pointee and confirms that every entry is defined. A producer reads the table only after `finish` succeeds.

## Variable bindings

A binding ties a source variable to the code. It holds the variable's source name, its debug type, the location where it is declared, its position among the function's parameters when it is one, the scope it is declared in, or none for the function's own body, and its origin when it is the copy of an inlined function's. A parameter is declared in the body of its function, so it stands in no scope or directly in an inlining, never in a block (`Error.local`). A variable is bound in two ways, by where the binding is attached.

- **Storage.** An instruction whose result addresses the variable's storage, such as the `alloca` of a stack slot, names the binding in its metadata. Bindings are attached there as a list. `bindings(m, list)` makes a list of bindings that instructions can share, and a list never changes once made. The empty list is always the first.
- **Value.** A value binding record at a program point gives the variable a value from that point on.

A global is described by a binding too. `GlobalData.debug` names the variable it is, with no parameter position and in no scope, or none when no source describes it, and `mirl.ir.module.describe_global` sets it on a global already added. The text form spells it `#[debug(v)]` on the global.

## Value binding records

A record stands at a point of a block: just before one of its instructions, or at the block's entry, which is the point before its first instruction and how a block parameter gets one. It names a binding and what it reads, which is an operand and a salvage expression over it, or `unavailable`. The operand is any value of the function: an instruction result, a block parameter or a constant. A binding has to be at a point rather than on a value, since a value has no "from here on". After `x = y`, with `y` defined earlier, a binding on `y` would make `x` read as `y` before the assignment, and a constant has no point of definition at all.

A record is not an instruction. No instruction walk sees it, and it carries no scheduling, cost or ordering constraint. Reading a value is never a use of it, so a record holds nothing alive for liveness, dead code removal or any pass, and neither does a storage binding. Debug information never changes the code made: a pass decides from the uses alone, whether a slot goes, a branch is threaded or a value is folded into an address, and then moves the records and bindings what it did touches, or leaves their variables unavailable (`mirl.transform.described`). Records live in a pool of the body and stand in runs, each run also a search tree by variable and first bit (`mirl.ir.run`), so an edit that joins two runs finds the records of a variable's bits without a walk of either. Each instruction holds the run of records just before it and each block the run at its end, linked through the pool, and each value lists the pool positions of the records that read it. Every body edit keeps each record at its point by moving whole runs, so it costs nothing per record it does not touch.

- An instruction placed before another lands after the records standing before that one, and an instruction appended to a block lands after the records at its end.
- An erased instruction leaves its records to the instruction after it.
- A block split moves the records standing before the moved instructions with them, and a merge puts the merged block's records after those of the branch it replaces.
- A replacement of a value moves every record that reads it to the value that replaces it when that value is a constant or the caller states that it stands at every point of the old one (`Records.follow`). Otherwise those records become `unavailable`. A record never refuses a replacement. A merge moves the records of the parameters it removes to the arguments of the branch it replaces, and putting one instruction in the place of another moves the records of each result to the result that takes its place. Moving an instruction to stand before another (`mirl.ir.body.relocate`, which loop invariant code motion uses) leaves the records that stood before it to the instruction after it, and every record that reads its results keeps reading them, since the result stands at every point it dominated before.
- A copy of a region of blocks, in the same function or another, gives each copy its source's records at the same positions, reading through the map as an operand does.

A pass that builds a value at the head of a block moves the records standing there to where it is built with `mirl.ir.body.hand`, so they read it from their first point. A pass that moves a variable's value into memory turns its record into the storage form with `mirl.ir.body.store_binding`: the variable is bound to the storage the instruction it names addresses, which describes it at every point, and the record stands nowhere from then on.

When what a record reads goes, through an erased instruction, a removed parameter or an erased block, the record becomes `unavailable` at its point. It is never deleted, since that would leave the variable's earlier value standing as a stale answer. A pass that removes a value it can still describe salvages the record first with `mirl.ir.body.rebind`, giving it another operand and an expression that recovers the variable from it. `mirl.ir.body.salvage` finds that expression from the step table: when an operand is the result of an instruction a step row names, with a constant operand where the row takes one, it reads the instruction's other operand through that step, and otherwise it answers `unavailable`. Dead code removal salvages every record that reads a value it removes this way, through as many removed instructions as the chain holds.

A stack slot can go while the variable it holds stays in memory: the memory an argument came by reference in or was loaded from, or the destination a result is built in (doc/analysis/handover.md). Where that memory is itself a slot, it takes the variable beside any it holds, since a storage binding is a list. Otherwise a record at the address, read through the step `at`, describes it.

Records are made through the builder, by `mirl.build.builder.bind_at`, at the builder's cursor and with no sticky attribute. `copy_binding` copies one through a map.

### Composite bindings

A record can give part of a variable, a piece of bits at an offset from its lowest bit (`mirl.ir.point.Bits`), the whole variable when it states none. Consecutive records at one point that bind one variable compose: each gives its piece and the variable is all of them. The verifier refuses a piece past the width of a variable's base type and two overlapping pieces of one binding at one point. A pass that splits a value, as the legalization of wide integers splits an `i128` into words on RV64, splits each record that reads it into one record per part with `mirl.ir.body.split`, so splitting never makes a variable unavailable. A part the split cannot describe is `unavailable` in its own piece only.

### Below the IR

Selection gives each record a machine record (`mirl.machine.point.Point`) before the first instruction made for the instruction it stood before, reading the virtual register of its value or the constant. Allocation turns the register into a place that holds the value where the record stands, the location the register was given, the slot it is spilled to or another register it was copied to, or into nothing where none does (`mirl.machine.alloc.value`), and a storage binding becomes a record of the slot at the function's entry. Every stage that writes the function anew carries the records to the instruction its own now begins at. `mirl.machine.range.ranges` then runs over the framed function, block by block: a variable is where its last record put it until a later record, a write to its register or to the slot its value is spilled to, or a call that clobbers it ends that, and at a block's entry it is where every predecessor agrees. Each range is a location of `Where` from one instruction to another or to the block's end, its pieces composed. A value with no location over a stretch has no range there, which a producer writes as optimised out.

### DWARF

`mirl.debug.records.state` states the module's debug records on the object masc made (`mink.model.debug`, `Object.debug`), and mink lowers them to one DWARF 5 compile unit for every format whose lowering has an info row (`mink.lower.dwarf.info`). The unit's directory, its `DW_AT_comp_dir`, is the one the debug table states, or `.` for a module that states none. The unit's `DW_AT_language` is the code of the source language the module states, and a unit of a module that states none has no `DW_AT_language`. A language states its own code. Of mirl's rows, one DWARF has a standard code for is written with it, `c` as `DW_LANG_C11` (`0x1d`). One it has none for takes a code from the user range, chosen once here and never reused: `mach` is `0x804d`, `DW_LANG_lo_user` with the low byte `M`. Strings, addresses, location lists and range lists are indexed forms with their bases in the unit. Each type of the debug table is an entry whose byte size and member offsets the layout routine gives, as mirl states them, a tagged union is a structure of its discriminant and a `DW_TAG_variant_part` of its cases (variants with no members for cases with no payload), and a function is a subprogram whose frame base is the canonical frame address. A variable's location list has an entry per range dwarf can state, each range a mark at its start and end, one mark per label, of `DW_OP_reg`/`DW_OP_breg` (a register the target's DWARF column leaves unnumbered named by the widest numbered register at its lowest bits, as x86-64's `ymm0` by `xmm0`'s 17), `DW_OP_fbreg`, or a constant with `DW_OP_stack_value`, the salvage steps over it, `DW_OP_stack_value` left out where the last is `at`, and `DW_OP_piece` or `DW_OP_bit_piece` per piece. A function its table describes is named, declared and typed by its description, and one no source declares has its symbol's name alone. Each scope of the table is one of mink's, with the runs of code that name it, and each variable is an entry of the scope it is declared in, so a name declared again in an inner block is told from the outer one. A block's code is a `DW_TAG_lexical_block`, and an inlining's a `DW_TAG_inlined_subroutine` of the callee's abstract entry, at the call's file and line where the call states them. The blocks and variables a copy names as origins are entries of that abstract entry, which a function that was inlined away has too.

A global the debug table describes is a `DW_TAG_variable` at the unit's scope, of its name, type, `DW_AT_external` (set unless its binding is local) and its declaration's file and line. One the module defines is located at its address, `DW_OP_addrx`. A thread-local is located at its offset in its thread's block followed by `DW_OP_form_tls_address`, and one another unit defines is `DW_AT_declaration` with no location. How a thread-local's offset is written is mink's, a row of the format's lowering (`DwarfInfo.tls`).

| format | thread-local offset |
|---|---|
| ELF | the first of `DTPOFF64` on a doubleword (R_X86_64_DTPOFF64, R_AARCH64_TLS_DTPREL64, R_RISCV_TLS_DTPREL64), i386's `DTPOFF32` (R_386_TLS_LDO_32) or `DTPOFF32_DYN` (R_RISCV_TLS_DTPREL32) on a word that the object's relocations write, as `DW_OP_const8u` or `DW_OP_const4u` |
| COFF | `SECREL32` on a word, the offset in the image's `.tls` |
| Mach-O | the address of the variable's TLV descriptor, a datum of an address's width |

A thread-local whose offset the row, or the object's relocations, state no form for is written with no `DW_AT_location`, which a debugger reads as unknown. A format whose lowering has no info row, wasm among them, gets no debug records.

### Salvage expressions

A salvage expression is a list of steps applied in order to the operand, made by `mirl.ir.module.expression` and shared by id like a binding list. The empty expression is the operand as it is. Each kind of step is a row of the step table in `mirl.ir.point`, which states its name, what argument it takes and how its result type follows from what it reads.

| step | argument | result |
|---|---|---|
| `add` | an integer constant of the type it reads | that type, the wrapping sum |
| `sub` | an integer constant of the type it reads | that type, the wrapping difference |
| `ext.u` | a wider integer type | that type, zero extended |
| `ext.s` | a wider integer type | that type, sign extended |
| `trunc` | a narrower integer type | that type, keeping the low bits |
| `at` | the type the memory holds | that type, what the memory at the pointer it reads holds |

`at` reads the variable where it lies, so it stands only where that memory holds the variable from the record's point until the next record of its bits, and it stands last. Salvage never makes one, since no instruction's result is described by an address. Selection reads a record at the address of a stack slot as the slot itself. Every step is one a DWARF location expression can state, `at` by ending the expression as an address (`mink.model.debug.Located`).

## Location kinds

Where a variable's value is, at a record's point or over a range of code below the IR, is one tag, `mirl.debug.location.Where`, named apart from the IR's source location `mirl.ir.debug.record.Location`, and every producer reads it. The tag lives above the IR, since its payloads are machine form and masc facts, and a record keeps its IR shape.

| kind | where the value is |
|---|---|
| `unavailable` | nowhere, since the value is gone. It is the first case, so a zeroed location names nothing |
| `register` | in a register, by masc's identity, which names a part of a wider register by the part's own row |
| `slot` | in memory at an offset (fixed bytes plus bytes per unit of one scale) from the frame base its family states |
| `local` | in the webassembly local of an index |
| `global` | in the global of the module a symbol names |
| `operand` | on the webassembly operand stack, at a depth from the top |
| `ssa` | the IR value of an id, which a family that keeps SSA ids names by its own |
| `constant` | a constant of the module |
| `pieces` | in parts, each a number of bits at its own location, in order from the variable's lowest bit. A piece is never pieces |

Each producer that reads a `Where` is a row of `mirl.debug.rows` that states the kinds it writes as a set, and `mirl.debug.producer.admit` refuses a location, or a piece of one, of a kind its producer does not state, naming that kind. `unavailable` is not a place but the absence of one, so every producer writes it, as optimised out, and no set states it. DWARF is the one row. mirl writes no CodeView, and the SPIR-V writer reads the records themselves, never a `Where`.

| producer | kinds |
|---|---|
| DWARF | `register`, `slot`, `constant`, `pieces`, and the webassembly `local` and `operand` |

A storage binding on an instruction's metadata is the `slot` kind by construction: the variable is in the storage the instruction addresses, which a producer lowers as its family states.

## On an instruction

An instruction's metadata record names the location it was built for, the innermost scope it stands in and its list of storage bindings. All three are optional. The code that stores an arriving parameter in the storage its variable is bound to is located in the function's header, no further than the declaration of the last parameter, which is how the line table tells it from the body and marks the prologue's end past it (doc/machine/emit.md). A copy of an instruction copies the record whole.

## What the verifier holds

Verifier rule 11, `debug`, requires that every location, scope and binding list named by an instruction's metadata is an entry of the module's debug table, that every function's description is one too, and that every global's debug binding is a variable of the table with no parameter position and in no scope. Rule 12, `binding`, requires that every value binding record stands before an instruction of its block, in the order of their points, names a variable of the debug table, and reads a value the body defines through an expression that applies to its type, and that the value dominates the record's point when the entry reaches its block.
