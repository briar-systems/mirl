[mirl](../../README.md) / [machine](../README.md) / **select**

# mirl.machine.select

| Module | |
| :--- | :--- |
| [`candidates`](candidates.md) | the rules an instruction can match, found by what defines its operands and by the type of the value its rules' type tests most often read |
| [`datum`](datum.md) | the data a selection table's rules read from read-only data, and the globals that hold them |
| [`engine`](engine.md) | the selection engine: ir functions into the machine form by a target's table |
| [`form`](form.md) | the rules a table's address forms complete |
| [`landing`](landing.md) | the landings a target's table states where an indirect branch may arrive, and the properties of the code they give |
| [`match`](match.md) | what a rule matched, read by the engine and by a rule's hooks |
| [`quiet`](quiet.md) | whether a selection rule depends on a value of its match under a context of timing modes |
| [`reach`](reach.md) | the types a target reaches and the table check over them |
| [`rule`](rule.md) | the rule schema a target's selection table fills in |
| [`served`](served.md) | the row check: every operation a unit packs, and every form a target computes on scalars, is served by a rule |
| [`shuffle`](shuffle.md) | a shuffle as a register target's guards read it, of a match's root or one a legalisation is about to make |

| Directory | |
| :--- | :--- |
| [`engine/`](engine/README.md) | the selection engine: ir functions into the machine form by a target's table |

