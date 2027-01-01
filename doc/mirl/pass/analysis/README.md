[mirl](../../README.md) / [pass](../README.md) / **analysis**

# mirl.pass.analysis

the analysis registry: the analyses a pass may ask of a function

each analysis is a row, and its id is its position. an analysis reads only
the ones it needs through the cache, so a new analysis is a new row that
names what it needs, and the cache drops it whenever one of those drops.
each row states how it is brought up to date from the changes its body's
journal holds, the dirty part it derives from them, and how an update is
checked against a new compute (doc/analysis/journal.md).

The directory's root module is [`mirl.pass.analysis`](../analysis.md).

| Module | |
| :--- | :--- |
| [`arguments`](arguments.md) | inferred argument effects for direct calls before ABI placement |
| [`calls`](calls.md) | the call graph of a unit: the direct calls its functions make of functions the unit follows, and the strongly connected groups of that graph |
| [`dependence`](dependence.md) | affine access relations at the induction variable's width |
| [`edits`](edits.md) | which facts an analysis kept of a body still hold, by the blocks each was found from |
| [`entered`](entered.md) | the functions of a module an indirect branch may enter, whose entries begin with the target's entry landing under branch target identification (`mirl.machine.select.landing`) |
| [`fresh`](fresh.md) | fresh objects and parameter origins |
| [`induction`](induction.md) | inductions: the header parameters of each loop that step by a constant on every trip, and the loops a compare of one against a bound that does not change in the loop counts |
| [`live`](live.md) | liveness of ir values: which values are live into and out of each block |
| [`memory`](memory.md) | resolve memory accesses, alias relationships and scoped proofs (doc/analysis/memory.md) |
| [`named`](named.md) | what names each function of a unit: how many references to it the unit's code and initial values hold, so a pass knows which functions only the unit's own references keep (`mirl.ir.linkage.object_kept`) nothing names and which one call names alone |
| [`overwrite`](overwrite.md) | whole-slot overwrites by scalar loops (doc/analysis/memory.md) |
| [`power`](power.md) | powers of two: whether an integer value holds exactly one set bit where a block reads it |
| [`range`](range.md) | value ranges: the unsigned bounds of an integer value where a block reads it |
| [`read`](read.md) | what the analyses read of a function's values: a constant's number and the instruction that defines a value |
| [`slots`](slots.md) | the slots analysis: what each stack slot of a function is, the one rule every reader of a slot's facts takes |
| [`weight`](weight.md) | the work of the calls of a unit, in instructions: those of the body a call runs, each once, which a body that loops or calls on runs more than |

