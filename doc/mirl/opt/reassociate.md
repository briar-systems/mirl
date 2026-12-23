[mirl](../README.md) / [opt](README.md) / **reassociate**

# mirl.opt.reassociate

float reassociation: a sequential float sum or product reduction becomes
a reassociable one where the visited function permits float reassociation

a sequential reduction combines its lanes one after another from the first,
and a reassociable one in any order and grouping, so the rewrite is exactly
the liberty mirl.ir.relaxation.FLOAT_REASSOC grants: `+` and `*` treated
as associative, and nothing else. it rewrites only a function whose set holds
the member, the build's joined with its own (`mirl.ir.function.relaxations`). the reductions it
rewrites are the pairs `relaxation.regrouped` states, a sequential row and
its reassociable counterpart, and the minimum and maximum reductions have no
order to regroup. the ir has no subtraction or division reduction, which no
relaxation would admit. the vector legalisation reads the same pairs for a
reduction it legalises, so whether one is packed never waits on this pass,
which runs only when optimising. the rewrite keeps the operand, the type, the nan
rule and the secrecy of what it rewrites, and adds no branch, so it keeps
constant time.

Source: [`src/opt/reassociate.mach`](../../../src/opt/reassociate.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `REASSOCIATE` | `Pass` | `Pass{...}` | the pass: it puts one instruction in the slot of another and never touches an edge or a block |

