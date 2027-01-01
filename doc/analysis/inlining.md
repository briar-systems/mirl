# Inlining

inlining within a unit: a direct call of a function of the unit is replaced by a copy of the callee's body

## The rule

expanding a call saves the call every time it runs, and adds the callee's code once. so a copy is made where the runs
the call is expected to have, times what one run of it gives back, are at least the instructions the copy adds
(`pays`). a callee that states `always` is copied whatever it adds, and one that states `never` is not (`mirl.ir.function.Inlining`).

- **What a run gives back** is one number, GIVES, 12 instructions: the call, the moves of what it passes, the return, the
  registers saved around it, and what the caller then works out once. it was counted as the instructions a program no
  longer ran over the calls it no longer made, which gave 12 in the mach compiler, 15 in LangArena, 10 in a document
  renderer and 7 in an interpreter. it is not scaled by the size of the call. a call passing more does give back more,
  but the size of the call already comes off what the copy adds, and scaling this too favours calls with many
  arguments, which stand mostly where errors are reported, over the small helpers loops call most.
- **What a copy adds** is the callee's size less the call's (`adds`). the callee's size is as the target emits it
  (`emitted`): as splitting and promotion leave it (`mirl.transform.promote.size`), less the slot it hands its result
  over in, each address an access folds and each aggregate step that makes no code. where that does not pay but a
  third of the callee would, the copy is made in a scratch function and cleaned up, and the callee is sized as it
  becomes (`sized`), since a small helper over memory often shrinks by that much. the size of the call is the call, a
  move of each scalar it passes and the registers it makes the caller save (`cost`).
- **The runs expected of a call** are estimated before any expansion (`mirl.opt.inline.runs`). each function's blocks are
  weighed from its graph alone by the rules the register allocation reads too (`mirl.ir.cfg.frequency`): a loop runs 8
  times, a branch goes either way as often, and a path to a fault or a call of a cold function is not taken. each
  function is entered once for the callers the unit cannot see, and as often again as the calls of it in the unit
  run, so the count is carried down the call graph. the cube root of that count is what the rule expects. the count
  puts calls in the right order but multiplies a guess at every loop, branch and call it passes, and over four
  programs counted as they ran, the real runs rose by about the cube root of it. no call is expected to run more than
  4 times (`MOST`), as often as one in a loop under a loop.

so a call run once for each entry of the unit is expanded where its copy adds up to 12 instructions, one in a loop where it
adds up to 24, and one in a loop of a function called from a loop where it adds up to 48, and nothing else asks how
deep a call stands or how small a callee is.

the bound on the runs is what bounds a unit's growth. code copied into a function is copied again wherever that function
is, and a count that rose at every level of a chain of calls would pay for ever larger copies, so the chain would grow by
a factor at each. with the bound no call adds more than 48 instructions as the rule sizes them, however deep it stands. a
call a copy brings along was decided in the callee and is not asked of again (`reasked`), so the calls a unit was written
with are all that add, and it grows at most in proportion to them. a callee that states `always` is outside this, as it
is copied whatever it adds.

where direct calls are all that names a unit function (`linkage.unit`, `mirl.pass.analysis.named`), copies at every one of
them leave nothing naming it, and the erasure of unit functions (`mirl.opt.prune`) takes its body. so the copies are
also made where the runs expected of all its calls together pay for what the copies add beyond that body
(`whole_calls`). that is decided once for the callee and holds for every call of it (`everywhere`), as the body goes
only if no call is left. with one such call the copies add nothing, and it is expanded at any size. a function in a
recursion is left out, as its copies call it again. a callee other units may name keeps its body whatever this unit
does.

the walk down the call graph takes each recursion as one function, entered as often as calls from outside it enter any of
its members. the calls inside it carry nothing on, so the walk ends on every graph. the counts are sums that stop
at one most, so they do not overflow and do not depend on the order functions stand in.

the functions are expanded into bottom up over the unit's call graph (`mirl.pass.analysis.calls`), so a callee is expanded
into before any caller copies it, its size counts the copies it took in, and the copy is of the callee as its own calls
left it. a call within a recursion is never expanded, and a call through an unknown pointer or to another unit is no edge
of the graph.

## What keeps a call

these hold whatever the runs of a call would pay for. a call stays
a call where the callee states `never`, or where its parameter proofs cannot be preserved at an ordinary call
(`promised`, doc/analysis/proofs.md, rule 6), where it is cold and does not state `always`
(`FunctionData.cold`, so the call stays for layout to place apart, whatever its size or its runs), where the callee states vectorisation either way or the caller states it never (`FunctionData.vectorising`, so neither the
statement nor a loop it governs moves across the call), where the callee is branching (`FunctionData.branching`, whose
statement a caller would lose, while a branching caller takes in a callee and keeps its branches too), where caller and callee are in one strongly connected group (a recursion, which is
never expanded), where the call is kept or volatile, where the callee's function names an extension the caller's
does not, where a copy would take a float relaxation from the caller and the callee does not state `always` (below), where its entry is already placed, where it makes a slot outside its entry block or of a size an operand
gives, where the call's arguments are not one per entry parameter of the parameter's type and no more secret, where a
return passes a secret the call's result does not hold, and where an argument is a pointer whose passing the row of
its address space states is not free (`mirl.target.capability.Passing`), read for a whole object or a parameter
passed on and for any other pointer apart (`whole`). such a call states a requirement or a refusal of passing, as
SPIR-V's call of part of a Workgroup variable needs VariablePointers, which the expansion would hide, so whether a
module is accepted and what it needs never follow the rule or the build's optimisation. a replaceable callee, one with
no body here and one reached through an unknown pointer are no direct call the unit follows and stay calls, a call through a
function type marked constant time among them: the declaration it states its callee keeps (`Metadata.stated`) names
no body to copy.

## Calls through a value

an ordinary call through the result of `func.addr` can name the function directly (`name_callback`), even where
it stays a call. the function must be one the unit follows, the call's type must match its signature including
convention and extensions, and the address must not also be an argument. a kept, volatile, secret or stated call
and a call in or of a constant-time function keep their form. one address may feed several calls and remain in
use elsewhere, so only calls naming their callee themselves before the walk count against its references for
`whole_calls` (`calls.counted`).

before building the graph, `fixed_callbacks` also asks of entry parameters called in a unit function whose
references are all known. every outside reference must be a call naming the function and passing the same
`func.addr` target for the parameter, with at least one such call. every reference in its own body must be a
call forwarding the parameter unchanged. the count includes those own references (`named.body_names`) beside
the outside ones (`named.of`), so taking its own address, even just once, keeps the function out. a target must
be one the unit follows. only the uses as callees are named, under the same checks as a formed address. the
parameter and the other uses stay. the walk collects the inputs once, not through chains of other parameters.
where it names any call, the reference counts are taken anew. the graph and recursive groups then see the new
edges, including any that close a recursion.

## Extensions, relaxations and warnings

a function's selection is the build's widened by the extensions its function names (`mirl.target.widening`, whose
table is made from those names alone), so a callee whose names are all among the caller's stands on a selection the
caller's holds, and its copy is legalised and selected under one that admits everything it was written for.

a function may take the float relaxations of the build and its own. where the caller may take one the callee may not,
the copy must not be computed under it. `mirl.ir.relaxation` states, a row each, the operations whose result a
relaxation's liberty covers, and a callee holding none of them for that relaxation is expanded as if it held the
relaxation, the caller keeping its own. an op of the target's own counts as one where it gives anything but integers and
pointers, since nothing here states what it computes. a callee that holds one is expanded only where it states
`always`, and the caller then gives that relaxation up (`surrendered`).

a function's own expansions leave in it a call of a callee that states `always` where the callee names an extension the
function does not. a copy of the function stands in a caller that may name it, so each call naming an `always` callee a
copy brings is asked of again there, by the rules above, in rounds until a round's copies bring none. so an `always`
function reaches a final caller that names its extensions through any run of functions that name none, and is never
placed in one that does not. a call within a recursion is not asked of again, so each round's calls stand strictly
further down the call graph and the rounds end. a call of any other callee is decided once, in the function that holds
it, whatever kept it there: that function's size counts it as the one call its copies bring, so the sizes bound what an
expansion adds within the walk, and only what states `always` adds code past them.

a copy may give a call through a parameter a known address. that edge was not in the graph and may close a
recursion. where a copy reveals such an edge, one further walk rebuilds the graph, groups, sizes, runs and
counts before deciding calls through formed addresses. it does not reconsider ordinary calls, and a callback
revealed by a copy in this second walk starts no further walk.

a call left of a callee that states `always` is given to the client as a warning
(`mirl.target.warning.Unexpanded`), with the rule that keeps it: a recursion, an extension the caller does not name, a
statement on either function's loops or branches, constant time, a kept or volatile call, a body that cannot be copied
or what the call passes. the driver keeps one only where the call still stands once the schedule has run
(`mirl.pass.driver`), so none is given for a call a later pass found never runs, one in a function erased since every
call of it was expanded (`mirl.opt.prune`), or one in another module's body. a recursion is warned of in its own
functions and not in each copy of one, which holds the recursion's call by its nature.

## The copy

the expansion splits the call's block after the call (`body.split_block`): the instructions after it go to a new block
whose parameters take the call's results. every reachable block of the callee is copied in reverse postorder with its
parameters, the entry's taking the call's arguments it carries by a branch in the call's place, each return becomes a
branch to the new block passing what it returns, and each slot of the callee is made at the head of the caller's entry
block. each copied instruction keeps the rest of its metadata record whole, and in a module that describes its
source the copies stand under a site of the debug table naming the call and the callee, with each scope and variable of
the callee they name made again under it (`mirl.opt.scopes`, doc/ir/debug.md).

a call hands its result over once, and so does its copy. where every return of the callee hands back whole the
slot it built its result in and the call's one result is stored whole into memory the callee cannot name, the
judgement the abi legalisation builds a result returned by reference in place by (`mirl.transform.handover`), the copy
builds the result in the store's destination: the slot is not made, its address is the destination's, its markers
are not copied, as the destination's own govern its storage, a load of it a return alone reads is not copied, the
returns pass nothing and the store goes. so an aggregate the callee builds is never moved from its slot to the
destination, whether promotion takes the destination apart or it stays in memory. where the result is stored whole
so but into memory the callee may name, the slot is kept and each return copies it to the destination with one
`mem.copy` ahead of its branch to the block after the call, in place of the store, as the call's copy of a result
returned by reference does, so the result never travels as a value through that block's parameter, one register per
word. a constant-time expansion keeps its slots, as its frame statements are copied whole, and so does a secret
result. a variable the slot holds is bound to nothing in the copy.

a call hands an aggregate argument over once too, the mirror of its result (`mirl.transform.handover`, `taken`). where
the caller loads the argument in the call's block, with nothing writing its memory before the call, for that call
alone, and the callee stores the parameter whole into a stack slot in its entry as its one use, the copy does not
carry the aggregate as a value: the load goes. where the callee only reads the slot otherwise, and the memory the
argument was loaded from cannot be written while the copy runs, the copy reads that memory in the slot's place: the
slot, its markers and the store are not copied, so no copy is made. the memory cannot be written when it is a slot
of the caller's no other route reaches, or the callee writes no memory but its own slots and calls nothing that
writes any. otherwise the slot is kept and the store is one `mem.copy` of that memory, made where the store stood,
with nothing ahead of it writing any memory but the callee's own slots, so the copy costs the one block copy the
call's copy by reference costs, moved as the aggregate legalisation moves every constant copy, never one register
per word. so a callee that writes its parameter writes its own copy, and a caller's write of the argument's memory
while the copy runs, through any route, never changes what the callee reads. every other parameter that is not
secret is its argument itself, which stands before the copy as the branch is the only edge into its entry, so the
entry takes no parameter for it and no aggregate travels through one. a constant-time expansion and a secret
parameter keep the entry's parameter and the store, as they keep the result's slot, and so does an argument formed
from the slot the copy builds its result in.

a callee's markers of where a slot's storage begins and ends (`slot.begin`, `slot.end`) are copied with its body, so
they name the slots made at the head of the caller's entry block, and each path through the copy begins and ends
them as it did through the callee. a return of the callee ends nothing, as its frame goes with it, but the copy's
frame is the caller's and a copy in a loop runs again: so each return's branch to the new block is preceded by an
end of every slot the callee leaves begun there on every path (`mirl.ir.cfg.storage`), and the copy leaves every
slot as it found it, unbegun, which is the alternation the storage rule holds on every trip.

every other slot of the callee lasts the copy: one the callee states no markers of, and one some return leaves begun
on one path and not another, as at the one exit a front end's returns share, whose markers the copy cannot keep and
does not copy. such a slot's storage lies within the callee's frame, which lasts from the entry, where every slot is
made, to a return, so no path through the callee reaches its slot outside that span. the copy states that span: a
begin where it copies the slot, in the copy of the entry block, which every path through the copy runs first and in
which the slot is made before any use of it, and an end before each return's branch to the new block, beside the
ends of the marked slots. so the copy's storage lasts no less than the callee's did on any path, and no longer than
the copy runs, and slots of two copies that do not overlap, or of the copy and the caller, can share. a copy in a
loop finds each such slot unbegun on every trip: no edge leads to an entry block, so a run of the copy passes the
begin once, and every path from it to the new block passes one end. a path that never leaves the copy, by a trap or
an endless loop, ends nothing and reaches no later begin.

a callee's body may be an available copy of another module's definition (`FunctionData.available`), read as any
other. calls are expanded into it as into any caller, bottom up, so a copy of another module's helper reaches its
callers with the helpers it calls already expanded, as that module's own inliner would leave it. the `available`
legalisation drops every available body right after this pass.

the pass never erases a function. a callee no call reaches any more is left to dead code removal and to the link's
collection of unused sections, so every function marked constant time is still emitted and walked as its own body,
and a marked body can never leave the walk by being expanded away (design 5, rule 6's record for stage b4 holds by
construction).

constant time (design 5): a constant-time callee is expanded only into a constant-time caller whose call the two
declarations alone make trusted (`mirl.ct.contract.standing`), and a callee not marked constant time is never
expanded into a constant-time caller (rule 6). the copy keeps every secrecy bit, every kept and volatile statement and
every frame extent of its source, since each instruction is copied with its record and each block parameter with
its declaration, so the caller's walk seeds what the callee's walk seeded. after expanding a constant-time callee the
pass checks it of every copy and refuses a copy that lost one (`refusal.Error.copied`). no branch, address or
callee is made from a value, an argument passes to a parameter of the callee's declared secrecy and a result to one
holding the call result's, so rules 1 and 2 hold, a kept or volatile access is copied, never moved or merged (rule 3),
and the pass runs on open ir before any timing row exists (rule 4).

cost per walk: one scan of every body for its direct calls, one count of what names each function, one walk of the call
graph, one more scan of each function that calls with its blocks weighed (`mirl.opt.inline.runs`), a size measure of each
callee, a copy and a cleanup of each one that may pay only cleaned, and per expansion the callee's instructions and records copied, its dominance read and the moved
part of the caller's block given its new block, then for a callee with no loop its loops read and each block the
expansion made that one `br` alone enters spliced (`joined`).
