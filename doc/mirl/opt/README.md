[mirl](../README.md) / **opt**

# mirl.opt

| Module | |
| :--- | :--- |
| [`algebraic`](algebraic.md) | algebraic simplification: an operation the identities of its opcode make redundant is replaced by what it gives |
| [`based`](based.md) | an address computed as an integer formed again as a step from a base |
| [`bypass`](bypass.md) | forwarder bypass: a block that only jumps on is bypassed by the edges that enter it, and a block one `br` alone enters is spliced into it |
| [`carry`](carry.md) | forward stored values across loop iterations (doc/analysis/carry.md) |
| [`coalesce`](coalesce.md) | the coalescing of narrow loads: adjacent narrow loads a function joins into one integer become one load of it |
| [`contract`](contract.md) | float contraction: a float add or subtract of a product becomes one fused multiply-add where the visited function permits float contraction |
| [`cse`](cse.md) | common subexpression elimination: a computation that repeats an earlier one is replaced by the earlier result |
| [`dce`](dce.md) | dead code removal: blocks the entry cannot reach, then every instruction and block parameter nothing live reads |
| [`defer`](defer.md) | load deferral: a load only one way out of a branch reads runs on that way alone |
| [`demanded`](demanded.md) | demanded bits: an operation that changes no bit any reader of its result reads becomes its operand |
| [`dse`](dse.md) | dead store elimination: a store whose bytes a later store of its block writes again, with nothing between that may read them, is removed, and so is one into a slot whose address never escapes that nothing reads on any path before a loop overwrites it in full, the slot's storage ends or the function returns |
| [`effects`](effects.md) | infer call effects from bodies and their direct call graph |
| [`ends`](ends.md) | whether a loop surely ends: every time it is entered, it leaves after some number of trips (doc/analysis/ends.md) |
| [`fields`](fields.md) | loop versioning for invariant field loads, the pass `FIELDS`: a loop that reloads what a record holds on every trip, since a store of it might land there, is entered on a test that the bytes its stores reach share none with the bytes it reads that way, and the loads the test holds apart run once ahead of it |
| [`fixed`](fixed.md) | reads of fixed globals: where an address lands in a global the program never writes, and the constant its initial value holds there |
| [`fold`](fold.md) | constant folding: an operation on constants becomes the constant it computes, a branch on a constant condition becomes a jump, and a block parameter every edge passes one value for, or the parameter itself, becomes that value: any constant, and a value that is no constant where two or more edges enter |
| [`forward`](forward.md) | load elimination past common subexpressions: a load of the bytes a store on its one way in just wrote is the value the store wrote |
| [`fusion`](fusion.md) | forward a private array between two consecutive counted loops (doc/analysis/fusion.md) |
| [`held`](held.md) | the accesses a pass holds as it walks, indexed by the base and offset of the place of each, so an access asks only those it may alias |
| [`hoist`](hoist.md) | constant hoisting: a constant the target makes again each time it is read, read inside a loop, is made once ahead of it and carried through the loop as a parameter of its header |
| [`idle`](idle.md) | idle loop removal: a loop that ends, has no effect and computes nothing read after it is entered no more, each edge into it going on to the block it leaves to (doc/analysis/idle.md) |
| [`ifconvert`](ifconvert.md) | if-conversion: a branch whose arms only compute values for the block they join becomes a `select` of each value |
| [`inline`](inline.md) | call selection and expansion |
| [`instance`](instance.md) | what a pass may ask of an instance and its row before it merges or moves it |
| [`jam`](jam.md) | unroll an outer loop and fuse the resulting inner loops (doc/analysis/jam.md) |
| [`lanes`](lanes.md) | the lane form, the pass `LANES`: a counted loop that reaches a slot (`alloca`) at an offset its stepping parameter moves, itself or through a table of constants it indexes, is copied as many times as make each such offset a constant, so the slot can leave memory, which splitting and promotion over the functions it changed then do (`mirl.opt.split`, `mirl.transform.promote`) |
| [`leave`](leave.md) | whether the stores of a place may leave a loop for its exits, each of which then stores what the last trip would have (doc/analysis/carry.md) |
| [`licm`](licm.md) | loop invariant code motion: a computation whose operands all stand outside a loop runs once before it instead of once per trip |
| [`logic`](logic.md) | three-input logic: a tree of and, or, xor and not over at most three distinct values becomes one `logic` whose truth immediate is the tree's truth table, where a vector unit the function's code meets packs `logic` at the tree's type |
| [`merge`](merge.md) | the merging of narrow stores: adjacent stores of integer constants a block makes one after another become the fewest stores of the widest integers that hold them |
| [`offer`](offer.md) | serialise and select available inline bodies |
| [`overflow`](overflow.md) |  |
| [`pack`](pack.md) | the packing of isomorphic operations of one block into vector operations (doc/analysis/pack.md) |
| [`product`](product.md) | the two halves of a product taken from one multiply |
| [`promote`](promote.md) | promote representable local slots, leaving other slots in memory |
| [`prune`](prune.md) | the end of functions nothing names: each function only its own object's references keep (`mirl.ir.linkage.object_kept`) that no reference of the unit names any more is erased (`module.erase_function`), before any later pass reads it |
| [`queue`](queue.md) | a queue of instructions to look at, each at most once at a time |
| [`reassociate`](reassociate.md) | float reassociation: a sequential float sum or product reduction becomes a reassociable one where the visited function permits float reassociation |
| [`recount`](recount.md) | loop recounting: a counted loop whose header compares a sum of its index with a bound compares the index itself |
| [`recurse`](recurse.md) | recursion of a function into itself: its direct calls of itself become jumps where they are its last act, and are expanded into it a bounded number of levels where they stay calls |
| [`reduce`](reduce.md) | reduction of a division or remainder by a constant to multiplies and shifts, and of an unsigned one by a value proved a power of two to a shift or a mask |
| [`remainder`](remainder.md) | a remainder whose quotient is made too read from that quotient |
| [`retype`](retype.md) | the typing of a load as its one reader reinterprets it: a `bitcast` of a load that nothing else reads becomes the load of the bitcast's type |
| [`reuse`](reuse.md) | reuse across trips: a call a loop's trip makes that an earlier trip already made, with the same arguments, reads the earlier trip's result instead of calling again |
| [`rotate`](rotate.md) | loop rotation: a loop that tests at its top tests once ahead of it, as a guard, and again at its bottom, so the block every trip begins with is the body and not the test |
| [`scopes`](scopes.md) | the debug scopes and variables of a copy of a function's code made at a call |
| [`sink`](sink.md) | address sinking: a constant step of an address that a load or store in another block reads is formed again in that block, so selection names it in the access's memory operand |
| [`split`](split.md) | scalar replacement of aggregates: a stack slot is taken apart into one slot per piece of it its accesses reach, which promotion then takes out of memory one by one |
| [`strength`](strength.md) | strength reduction: a product of a loop's stepping parameter by a value the loop does not change becomes a parameter of the loop's header that steps by the step times that value, so a trip adds where it multiplied |
| [`switch`](switch.md) | switch recognition: a chain of tests of one value against constants becomes one multi-way branch |
| [`tabulate`](tabulate.md) | tables of constants: a multi-way branch or a chain of tests whose every arm only hands one block constants becomes a load of the constants from a read-only table |
| [`thread`](thread.md) | jump threading: an edge into a block whose branch the edge's arguments or its facts decide goes straight to the target the branch takes for them |
| [`truth`](truth.md) | truths: the i1 an integer holds as its widening, read one way by every pass that makes or reads a select of them |
| [`unroll`](unroll.md) | loop unrolling, the pass `UNROLL`: an innermost loop that pays for it is copied, so a trip of the copied loop runs its body two or more times |
| [`unswitch`](unswitch.md) | loop unswitching: a loop that branches on a value defined outside it is copied once per way the branch can go, a branch ahead of the copies chooses the one that runs, and in each copy the branch becomes a jump along its own way |
| [`vectorise`](vectorise.md) | loop vectorisation, the pass `VECTORISE`: `visit` sweeps a function's loops, and each loop gets one attempt (`attempt`): the loop taken in a vector form (`mirl.opt.vectorise.loop.take`), or else a search extracted from it and taken (`mirl.opt.vectorise.search.extract`), and its outcome is reported once |
| [`walk`](walk.md) | pointer walking: accesses whose addresses a target cannot name in their memory operands read them from a pointer the loop steps instead |
| [`widen`](widen.md) | counter widening: a loop's stepping parameter whose readers extend it takes the type they extend it to |
| [`windows`](windows.md) | windows: the range of one integer that an unsigned compare against constants tests, read alike by the pass that folds compares and the one that joins the branches on them |

| Directory | |
| :--- | :--- |
| [`fields/`](fields/README.md) | loop versioning for invariant field loads, the pass `FIELDS`: a loop that reloads what a record holds on every trip, since a store of it might land there, is entered on a test that the bytes its stores reach share none with the bytes it reads that way, and the loads the test holds apart run once ahead of it |
| [`ifconvert/`](ifconvert/README.md) | if-conversion: a branch whose arms only compute values for the block they join becomes a `select` of each value |
| [`inline/`](inline/README.md) | call selection and expansion |
| [`pack/`](pack/README.md) | the packing of isomorphic operations of one block into vector operations (doc/analysis/pack.md) |
| [`split/`](split/README.md) | scalar replacement of aggregates: a stack slot is taken apart into one slot per piece of it its accesses reach, which promotion then takes out of memory one by one |
| [`unroll/`](unroll/README.md) | loop unrolling, the pass `UNROLL`: an innermost loop that pays for it is copied, so a trip of the copied loop runs its body two or more times |
| [`vectorise/`](vectorise/README.md) | loop vectorisation, the pass `VECTORISE`: `visit` sweeps a function's loops, and each loop gets one attempt (`attempt`): the loop taken in a vector form (`mirl.opt.vectorise.loop.take`), or else a search extracted from it and taken (`mirl.opt.vectorise.search.extract`), and its outcome is reported once |

