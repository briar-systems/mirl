[mirl](../README.md) / [pass](README.md) / **rows**

# mirl.pass.rows

the neutral schedule: the rows every target runs, one row per step, in order

a target-neutral pass joins the pipeline as one row here, its comment saying
why it sits where it does. the rows read the target and the selection alone.
every target runs the prefix and then its family's rows, which run every
legalisation over the build the family opened and run again the neutral
rows after the prefix where they read what the legalisations leave.

specialization constants a target holds no consumer of are made their
defaults first, so every pass after it reads them as the numbers they are.
the optimisations of open ir follow, before any legalisation adds to the ir
and before the timing rows exist: inlining first, so every pass after it
sees each expanded body joined to its caller and promotion runs once over
the joined body, then the end of every body another module defines, which
only the inliner reads and which runs whatever the setting, then the erasure
of every unit function nothing names any more, whatever the setting, so a
callee whose calls were all expanded costs no pass after it, then the
splitting of slots into one slot per
part their accesses reach, so promotion takes each part, then promotion, so
every pass after it sees
values in place of the memory the front end lowered locals to, then the
rewriting of a function's calls of itself into jumps and copies
(`mirl.opt.recurse`), which reads them as values with no slot left and
whose loops and copies every row after it then reads as any other, then
reassociation where the build permits it, ahead of every legalisation that
could take a sequential reduction apart in its order, then folding, since
promotion is what puts constants where the operations read them, then
algebraic simplification, which reads the constants folding left as the
elements of identities and gives the canonical forms every later row and
rule reads, a compare's constant on its right, a product by a power of two
as a shift and the unsigned division and signed conversion the value ranges
admit, then the reduction of divisions by constants to multiplies and
shifts, which reads the constants the two leave and the unsigned forms, then the
statement of each function's call effects,
which the memory analysis reads of every call, then common subexpression
elimination, which sees the simplified values, then the bypass of each block
that only jumps on, which takes the return blocks inlining left, so the
returns of an expanded call enter the block that continues the caller
themselves, then the forwarding of a stored value to a later load of its
bytes, which takes the loads common subexpression elimination leaves and
makes a load of a place every return stored a parameter of that block, which
jump threading reads, then the removal of a store a
later store of its block writes again before anything reads it, which the
forwarded loads leave, then the coalescing of adjacent narrow loads a
function joins into one integer into one load of it, which reads the loads
forwarding left and the constant offsets folding made, then dead code
removal, which takes the narrow loads and the joins coalescing replaced and
the dead stores, so the blocks the next two
rows read hold nothing the rows before left unread (a dead widening of a
test, a value folding replaced), then the bypass of each block that only
jumps on, so the edges that enter it pass its target what it passed, which
takes the return blocks inlining left and the jumps folding left of decided
branches, then the threading of an edge that passes a block the constant its
branch decides on straight to the branch's target, which reads the constants
the bypass made direct, then the reading of a table where every arm of a
chain of tests or a multi-way branch only hands one block constants
(`mirl.opt.tabulate`), ahead of the row that would make selects of some of
those arms, then the conversion of a branch whose arms only compute values for the block
they join into a select of each value, followed over the functions it changed by algebraic simplification, which
joins the compares of a `&&` or `||` it made into one, and dead code removal, then the removal of a mask that
changes no bit any reader of its result reads, then loop invariant code
motion, which moves what is left once per loop out of it, then the carrying
of a place a loop writes only by stores of exactly its bytes around the loop
as a value, which reads the addresses motion moved out, with store
forwarding and motion again over the functions it changed, since a carried
load no longer stands ahead of the loads after it in the header, then the
recounting of loops that test a sum of their index, which reads those bounds
too and leaves every row past it a test of the index alone, then the
widening of a loop's counter its accesses extend to an address's width, which
reads the bounds motion and carrying made values of the loop's outside, ahead
of every row that reads an access as a step of its counter, then the
unswitching of a loop that branches on a value defined outside it, which
reads the tests motion moved out and leaves a version of the loop per way
with folding, algebraic simplification and dead code removal over the
functions it changed, ahead of every row that reads a loop's body whole, then
the removal of each loop that ends, has no effect and computes nothing read
after it (`mirl.opt.idle`), as dead stores, carrying and unswitching leave
one, with dead code removal over the functions it changed, past the rows that
empty a loop and ahead of the rows that copy one, then the forwarding of a private array between consecutive
loops (`mirl.opt.fusion`), with dead code removal to take out its slot, ahead of the
vectorisation of a counted loop over arrays, which reads the loop as licm
left it and before unrolling copies its body, then the copying of a
counted loop as many times as make each offset into a slot it moves a
constant (`mirl.opt.lanes`, the lane form), with splitting and promotion
over the functions it changed, which take such a slot out of memory, then
the copying of each small innermost loop once, so a trip runs its body
twice, then the rotation
of each loop tested at its top into a guard and a test at its bottom, after
the two rows that read a loop tested at its top, with loop invariant code
motion and carrying again over the functions it changed, since the body is
then the header both take loads and traps from, then the stepping of a
pointer through each array a loop reads at addresses its target names in no
memory operand (`mirl.opt.walk`), after the rows that copy an index and the
last that move accesses by what they may touch, then the contraction of a
float add or subtract of a product into a fused multiply-add where the build
permits it, after vectorisation so a loop it would pack keeps the operations
a unit packs, and ahead of dead code removal, which takes the products it
leaves unread, then the forming of a tree of bitwise operations over at most
three values into one three-input logic where a unit packs it, after
vectorisation and contraction for the same reasons, then dead code
removal, then the bypass again, of the blocks dead code removal emptied,
then jump threading again, of the edges into a test that the guards and
exits rotation and unrolling made decide by their own tests,
then the recognition of a chain of tests of one value against
constants as a multi-way branch, which reads the chains the earlier rows left
with every dead widening of a test gone. folding runs again after algebraic simplification and common
subexpression elimination over the functions they changed, as each leaves
constants and decided branches. none runs after vectorisation, so a copy it makes keeps the length its code
computes and stays a packed loop (mirl#751), while a fill over a constant run states its length as a constant itself.
a typed address is folded to a byte offset
where addressing is physical, and a multi-way branch to a compare chain
where control is free and to a branch where it lists no case, after them and ahead of every family's
legalisations, which legalise the offset arithmetic and the compares they
make as any other. a family runs folding, simplification, the effects,
common subexpression elimination and dead code removal again over the legal
ir, rows that move no instruction, so none crosses a timing switch, and the
structurizer runs last, after every pass that reshapes the graph. the
carrying of a constant a loop reads through its header (`HOIST_ROW`) is no
row of the prefix: a register family runs it after its legalisations, which
make constants of their own, and no other family makes a constant at each
read. each
verifies after it runs when the run is checked.

the markers of where a slot's storage begins and ends (`slot.begin`,
`slot.end`) stand through every row here: each pass that orders accesses
reads them as writes of their slot (`mirl.pass.analysis.memory`), the passes
that remove, split or copy a slot do the same to its markers, and a family
whose frames never lay two slots in one storage erases them after the last
of its own rows that may make one (`mirl.legal.unscoped`)

Source: [`src/pass/rows.mach`](../../../src/pass/rows.mach)

| Functions | |
| :--- | :--- |
| [`prefix`](#prefix) | the rows ahead of every family's rows: the folding of specialization constants, which applies by the target's specialization alone, the optimisations of open ir, and the folding of typed addresses and multi-way branches, which read the target's addressing and control alone, every served target running them ahead of its family's rows |
| [`optimisations`](#optimisations) | every optimisation pass, which `mirl.pass.setting` numbers |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `SPECIALIZE_ROW` | `Row` | `Row{...}` | each neutral row, which a family's rows name to run it again among their own |
| `PROMISE_ROW` | `Row` | `Row{...}` |  |
| `CHECK_ROW` | `Row` | `Row{...}` |  |
| `PURE_ROW` | `Row` | `Row{...}` |  |
| `REUSE_ROW` | `Row` | `Row{...}` |  |
| `INLINE_ROW` | `Row` | `Row{...}` |  |
| `AVAILABLE_ROW` | `Row` | `Row{...}` |  |
| `PRUNE_ROW` | `Row` | `Row{...}` |  |
| `SPLIT_ROW` | `Row` | `Row{...}` |  |
| `PROMOTE_ROW` | `Row` | `Row{...}` |  |
| `ADDRESS_ROW` | `Row` | `Row{...}` |  |
| `CHAIN_ROW` | `Row` | `Row{...}` |  |
| `REASSOCIATE_ROW` | `Row` | `Row{...}` |  |
| `RECURSE_ROW` | `Row` | `Row{...}` |  |
| `CONTRACT_ROW` | `Row` | `Row{...}` |  |
| `LOGIC_ROW` | `Row` | `Row{...}` |  |
| `FOLD_ROW` | `Row` | `Row{...}` |  |
| `ALGEBRAIC_ROW` | `Row` | `Row{...}` |  |
| `REDUCE_ROW` | `Row` | `Row{...}` |  |
| `EFFECTS_ROW` | `Row` | `Row{...}` |  |
| `REMAINDER_ROW` | `Row` | `Row{...}` |  |
| `CSE_ROW` | `Row` | `Row{...}` |  |
| `FORWARD_ROW` | `Row` | `Row{...}` |  |
| `DSE_ROW` | `Row` | `Row{...}` |  |
| `COALESCE_ROW` | `Row` | `Row{...}` |  |
| `MERGE_ROW` | `Row` | `Row{...}` |  |
| `BYPASS_ROW` | `Row` | `Row{...}` |  |
| `THREAD_ROW` | `Row` | `Row{...}` |  |
| `TABULATE_ROW` | `Row` | `Row{...}` |  |
| `IFCONVERT_ROW` | `Row` | `Row{...}` |  |
| `DEMANDED_ROW` | `Row` | `Row{...}` |  |
| `CARRY_ROW` | `Row` | `Row{...}` |  |
| `LICM_ROW` | `Row` | `Row{...}` |  |
| `RECOUNT_ROW` | `Row` | `Row{...}` |  |
| `WIDEN_ROW` | `Row` | `Row{...}` |  |
| `UNSWITCH_ROW` | `Row` | `Row{...}` |  |
| `JAM_ROW` | `Row` | `Row{...}` |  |
| `IDLE_ROW` | `Row` | `Row{...}` |  |
| `FUSION_ROW` | `Row` | `Row{...}` |  |
| `VECTORISE_ROW` | `Row` | `Row{...}` |  |
| `OVERFLOW_ROW` | `Row` | `Row{...}` |  |
| `PACK_ROW` | `Row` | `Row{...}` |  |
| `HOIST_ROW` | `Row` | `Row{...}` |  |
| `STRENGTH_ROW` | `Row` | `Row{...}` |  |
| `LANES_ROW` | `Row` | `Row{...}` |  |
| `UNROLL_ROW` | `Row` | `Row{...}` |  |
| `ROTATE_ROW` | `Row` | `Row{...}` |  |
| `WALK_ROW` | `Row` | `Row{...}` |  |
| `FIELDS_ROW` | `Row` | `Row{...}` |  |
| `DCE_ROW` | `Row` | `Row{...}` |  |
| `SWITCH_ROW` | `Row` | `Row{...}` |  |
| `STRUCTURE_ROW` | `Row` | `Row{...}` |  |
| `FRESH_ROW` | `Row` | `Row{...}` |  |
| `RESPLIT_ROW` | `Row` | `Row{...}` | the splitting of slots a family runs past its legalisations, by their parts alone |
| `RETYPE_ROW` | `Row` | `Row{...}` | the typing of a load as its one reader reinterprets it, which a family runs past its last rows that compare loads by their types |
| `PRODUCT_ROW` | `Row` | `Row{...}` | the taking of both halves of a product from one multiply, which a family runs past its last common subexpression elimination, which makes the operands of the two halves one value |
| `MOVES_ROW` | `Row` | `Row{...}` | the joining of the word moves the aggregate and abi legalisations made of a record into vector ones, which a family runs once its slots are out of memory where they can be, since a slot read by words is one promotion takes apart |
| `REMERGE_ROW` | `Row` | `Row{...}` | the joining of a member and the padding the aggregate and abi legalisations zeroed beside it into one store, which a family runs where it runs the joining of their word moves |
| `BASED_ROW` | `Row` | `Row{...}` | the forming of an address computed as an integer as steps from a base, which a family runs over the legal ir past its last common subexpression elimination, ahead of dead code removal, which takes out the sums it replaced |
| `DEFER_ROW` | `Row` | `Row{...}` | the moving of a load to the one arm of a branch that reads it, which a family runs past its last rows that read a load where it stands: if-conversion, which converts no arm holding a load but one of a pair, invariant motion, packing and the last common subexpression elimination |
| `SINK_ROW` | `Row` | `Row{...}` | the forming of an address step again at each access of another block that reads it, which a family runs past its last common subexpression elimination, which would merge the copies back |

## Functions

### prefix

```mach
pub fun prefix() Slice[Row]
```

the rows ahead of every family's rows: the folding of specialization
constants, which applies by the target's specialization alone, the
optimisations of open ir, and the folding of typed addresses and multi-way
branches, which read the target's addressing and control alone, every served
target running them ahead of its family's rows

### optimisations

```mach
pub fun optimisations() Slice[*Pass]
```

every optimisation pass, which `mirl.pass.setting` numbers

