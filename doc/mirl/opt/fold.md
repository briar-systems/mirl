[mirl](../README.md) / [opt](README.md) / **fold**

# mirl.opt.fold

constant folding: an operation on constants becomes the constant it computes,
a branch on a constant condition becomes a jump, and a block parameter every
edge passes one value for, or the parameter itself, becomes that value: any
constant, and a value that is no constant where two or more edges enter

that value is defined on every path into the block, so it dominates the block
and stands wherever the parameter did. a chain of such parameters, one value
carried unchanged through each block of a run of joins, goes in one pass: a
removed parameter queues the blocks its readers branch to, whose edges then
pass the value it became.

a fold never makes a constant of a float format the build holds no row of, nor a vector of one:
the half precision legalisation computes such a format on its encoding and
makes a value of it only where the convention places one, from its encoding
reinterpreted, which a fold of that reinterpretation would undo into a
constant no rule materialises.

the pass never evaluates an opcode. every operation goes to the constant
folder, which answers with the results or refuses, and a refusal leaves the
instruction to run, so a trap happens at run time. a load of a global the
program never writes, at an offset fixed in the code, or a member an
`extract` takes of the aggregate such a load gave, is the constant the
global's initial value holds there (`mirl.opt.fixed`), which every read of
it at run time gives, as the field of a constant record an inlined call
reads. a `ptrtoint` of the null pointer, whose every bit is zero, is the
integer zero, so a test of a function pointer known to be null folds. a call
whose callee is the null pointer is undefined, so its block ends there in
`unreachable` and the call, with everything after it, goes with the blocks
the cut removes. an instruction that is
volatile or kept stays as it is. a secret folds as any other value: a value
every operand of which is a constant depends on no input, so the constant
that takes its place is public and the edit functions lower what reads it to
the secrecy its rows give (`mirl.ir.body.replace`). work
is queued by what it reads: a replaced value queues its users, and an edge
that changes queues its target's parameters, so the pass reaches a fixed
point without rescanning the function. the queue drains to empty before the
blocks the folded branches cut off are removed, all at once, so a round costs
one dominance and the parameters are judged after it, by the edges that can
run. the pass only removes work and adds no branch on a value, so it keeps
constant time: an `unreachable` that ends a block at a call through null
branches on nothing.

in a function that requires constant time the proof is the walk over the
emitted code, which trusts the access statements, the frame's extents, the
public ranges of slots and the callees' declarations. the pass changes none
of them: it makes no access, slot or call, an access whose operand becomes a
constant keeps the statement it had, which a public operand meets, and the
blocks a folded branch cuts off go with every access, slot use and call they
held. a branch it folds is on a constant, which no secret decides. a load it
folds is at a constant address of a global no byte of whose read is secret,
so it removes an access no secret places or decides.

Source: [`src/opt/fold.mach`](../../../src/opt/fold.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `FOLD` | `Pass` | `Pass{...}` | the pass: it can remove blocks and values |

