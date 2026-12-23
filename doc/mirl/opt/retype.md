[mirl](../README.md) / [opt](README.md) / **retype**

# mirl.opt.retype

the typing of a load as its one reader reinterprets it: a `bitcast` of a load that nothing else reads becomes the
load of the bitcast's type

a front end that reads a float's encoding from a table of integers, as a math library's table of exponents does,
loads the integer and reinterprets it, and selection then reads the load into an integer register and moves it to
a float one. the bytes are the same either way, so this pass types the load as the reinterpretation reads it and
the value lands in the register its reader takes.

a load is taken where its result has the bitcast as its one use and it is plain: not volatile, kept or coherent,
whose access each states the type it is made at. the two types read the same bytes: each is an integer of whole
bytes or a float in a format the function's selection holds a unit for, of the same bits, whose size in the load's
address space is exactly those bits and whose alignment there is the same, so a load of either reads the bytes the
other does, no padding, at the alignment the other states. a format no unit holds may still be kept as a value
where a convention passes it, as binary16 on x86-64 below its half precision units, while memory holds only its
encoding, so no load of it is made. a vector is left, since whether a unit loads one lane type where it loads
another is the unit's, which no row here states.

the load keeps its place, its operand, its alignment and its metadata: it is retyped where it stands, so it reads
what it read when it read it, and the bitcast's uses read it. the records that read the load keep reading it
through the same bits. it runs after the last rows that compare loads by their types, common subexpression
elimination and forwarding among them, so a load it retypes is one no merge was left to make. a target whose
addressing is logical types a place, not a load, so the pass applies where addressing is physical alone. it
changes the instruction a load selects, which the timing proof of a function that requires constant time has not
read, so every such function is skipped.

Source: [`src/opt/retype.mach`](../../../src/opt/retype.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `RETYPE` | `Pass` | `Pass{...}` | the pass: it retypes loads where they stand and erases bitcasts, never an edge |

