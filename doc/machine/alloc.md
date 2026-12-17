# Allocation

`mirl.machine.alloc` gives every virtual register of a selected machine function a location, and `mirl.machine.frame` lays out the frame the result needs. This document is the contract of the two together: which analyses they read and who owns each piece of state, which way data flows through them, what each stage takes and gives, and the axes the layer grows along. The parts are described in detail elsewhere: the frame in [frame.md](frame.md), storage and views in [storage.md](storage.md), groups in [constraint.md](constraint.md), the lowering of copies in [copy.md](copy.md), the scan that places each round in [scan.md](scan.md). This file states how they fit, and where it and they disagree, one of them is wrong.

Each clause carries its status. **holds** is true of main. **with #N** is the contract that issue's change lands, and the note beside it says what main does until then.

## The pipeline

A machine function goes through the layer once, in this order, as the `allocate` and `frame` steps of `STAGES` and the steps before them (emit.md). Each stage reads only what an earlier stage wrote and writes only its own output.

| stage | module | reads | writes | status |
|---|---|---|---|---|
| shape | `mirl.machine.shape` | the selected function's blocks and edges | `Shape`: graph, dominance, loops, linear order, loop depths, block frequency | holds |
| pairing, timing | `mirl.machine.pair`, `mirl.machine.timing` | function | function, pairs joined within a block | holds |
| constant sharing | `mirl.machine.constants` | function, `Shape` | function, constants shared and hoisted | holds |
| frame facts | `frame.scan.facts`, `lay.keeps_pointer`, `lay.keeps_base` | function, effects, request | `Facts`, and whether the frame pointer and base register are withheld | holds |
| allowed set | `allowed.of_build`, `allowed.unset` | build, convention, `Facts` answers | `Allowed`, the entry's unset locations | holds |
| allocation | `alloc.allocate`, then `mirl.machine.addressed` and `frame.share` | function, `Shape`, effects, `Allowed`, clobbers, `Sizes` | `Allocation`: located function, spill slots, shared slots, used locations, origins | holds |
| frame | `frame.lay`, `frame.scavenge`, `frame.finish` | `Allocation`, `Facts`, `Shape`, frame code | `Framed`: prologue, epilogues, call frame rules | holds, reading `Shape` with #748 |

What follows the frame (zeroing, cleaning, copy lowering, configuration, layout) is outside the layer and computes its own facts over the forms it changes.

Two loops go back, and both are bounded and carry a stated fact forward, never a back channel:

- **Rounds.** Allocation runs rounds until one settles. A round that does not settle adds decisions to the plan, and the plan only grows, so the rounds end (`alloc.plan`). holds.
- **Unkept.** The frame refuses `unkept` when it needs the frame pointer the allowed set gave away, and the function is allocated once more with the pointer withheld. That happens at most once (frame.md, "Emergency slots"). holds.

### Inside allocation

| step | module | reads | writes | status |
|---|---|---|---|---|
| plan | `alloc.plan` | input function, `Shape` | `Plan`: each value's ranges and their places, decisions only added | holds: modes, halves and loop ranges |
| form | `alloc.spill` | input, `Plan`, `Sizes` | the round's virtual form, with reloads, stores, remade values and copies inserted, each instruction's source | holds |
| liveness | `alloc.live` | form, effects, clobbers, `Shape` | `Live`: intervals, uses, holds, clobber marks | holds |
| scan | `alloc.scan` | form, `Live`, `Allowed` | `scan.Result`: a location per bundle, or what to add to the plan | holds |
| value map | `alloc.value` | form, assignment, the plan's reading of what each value is made again from | which copies, stores and reloads to drop | holds |
| rewrite | `alloc.rewrite` | form, assignment, drops | the located function | holds |
| check | `alloc.check`, `alloc.contents` | input, form, located function | a proof or a refusal | holds |
| slot sharing | `mirl.machine.addressed`, `frame.share` | located function | `Allocation.shared`, slots renamed | holds |

Slot sharing runs last, after the value map has decided its drops, so two slots merged there can leave a reload whose store goes back to the slot it came from, and nothing removes it (#1077 item 2). With #1077 the slot naming moves ahead of the drop decision: the form is rewritten without drops, `addressed` runs and the slots are shared on that, then the value map runs over the shared naming and the drops are made. `frame.share` then runs inside allocation, the checker still proves the result from the moves it holds, never from the plan or the sharing, and the constant-time slot marking keeps its order through the move.

## Analyses and their owners

Every analysis has one owner, which computes it and drops it, and a stated form it is valid for. A reader borrows it and never changes it.

| analysis | computed by | owner | valid for | readers | status |
|---|---|---|---|---|---|
| graph, dominance, loops | `mirl.ir.cfg` | `Shape` | blocks and edges of the selected function | constants, plan, live, value, frame save placement | holds, frame save placement with #748 |
| linear order, loop depths | `Shape` | `Shape` | as above | live, value, scan | holds |
| block frequency | `shape.weigh`, optimised compilations only | `Shape` | as above | the call boundary, later scan's weights and frame save placement | holds |
| effects | `mirl.machine.effects` | compile step | the selected function | live, frame facts | holds |
| events and touched locations | `live.Known` | allocation | the input function, forms mapped back through their sources | live, value | holds |
| liveness | `live.round` | allocation round | that round's form | scan, value | holds |
| slot liveness | `frame.share` | slot sharing | the located function | sharing alone | holds |
| what each value is made again from | `remade.of`, once per allocation | `Plan` | the input function | form, scan, value map | holds |
| value map | `alloc.value` | allocation | the settled form | rewrite | holds |
| checker liveness, contents | `alloc.check`, `alloc.contents` | the checker | the settled form and the located function | the checker alone | holds |
| scratch liveness | `live.compute` | frame scavenging | the located function | `scavenge.needed` | holds |

`Shape` is owned by the compile step's per-function record: made once right after selection, lent to every stage of the layer, and dropped after the frame. No stage of the layer adds or removes a block or an edge: pairing moves an instruction within its block, constant sharing moves instructions between existing blocks, allocation inserts instructions in blocks the input has and on edges as the edge's parallel copy, and the frame writes its prologue in the entry and an epilogue before each exit. The steps that do add blocks, the expansion of loops and the lowering of copies, run after the frame. So the shape the selected function has is the one every stage reads, and the first stage that changes edges (layout) computes its own. The checker and the liveness of the located function (`live.compute`, read by cleaning, configuration, copy lowering and frame scavenging) make a shape of their own from the function they are given.

The graph analyses themselves stay in `mirl.ir.cfg`, which the ir passes share. This layer reads them through their existing interface and changes none of it.

**The checker is the one deliberate exception to single ownership.** `check` computes the form's liveness again and `contents` proves every read by a rule of its own, never reading the value map, so a wrong rule of the allocator is a refusal and never a miscompile. The two share one reading of the input with the allocator, `remade.of`, and nothing else. Every member of this layer keeps that: a new kind of range or home is proved by the checker from the moves it inserts, not from the plan that chose them.

### Cost

Each analysis is linear in the function's instructions, blocks and edges, plus the size of what it answers, as a value's live blocks summed over values. A fact that is local to a block is computed per block. Then compile cost depends on how much code there is and not on how it is split into functions (#1054).

- **Linear order.** Each loop's blocks stand together from its header on, every other edge running forward. It is one walk of the loop forest, each loop's blocks placed in reverse postorder within it, linear in the blocks. The sort by depth-long keys it replaced measured 0.01% of mach's self-build.
- **Liveness.** A round's liveness is the sparse backward solve of `mirl.ir.cfg.flow` over per-block summaries, then one walk that builds intervals. A round after the first brings the per-block summaries up to date from what it changed (below, "Incremental rounds"), and solves and walks whole.
- **Rounds.** The plan only grows, and each round adds at least one decision. The rounds a function took are counted (`Allocation.rounds`), and a member that changes how decisions are added states its effect on that count. A round decides all it can on its own form. It walks even when it gives halves values of their own, leaving to the next round only the bundles those halves change. It tries each loop range of a value it spills as a trial bundle over the loop's positions, so a range no location takes is refused with the spill. A trial takes only a free location and never evicts, since it stands for a value the next round may not make. A range's trial is placed only once the trial around it has failed, so a nest of loops is decided inward in one round, not one round per level.

### Incremental rounds

A round after the first changes the plan by a few decisions, and most of the function's form, events and summaries stand as the round before had them. They are brought up to date from what the decisions changed, with the journal of doc/analysis/journal.md: one writer, an ordered journal of its changes, and a revision every derived structure answers for. Every decision is the one a whole rebuild makes, so the result is the same function, slot for slot.

**The writer is the plan.** Every decision is made through `alloc.plan`'s functions, and each appends what it changed to the plan's journal (`Plan.journal`, a `mirl.base.journal` of `plan.Decision`):

| entry | appended by | what changed |
|---|---|---|
| `spilled{v}` | `spill` | value `v` is carried in pieces |
| `cut{value, range, instruction}` | `cut`, `cut_range` | a call boundary: `v` cut whole, or a range's value of its own, at a call |
| `refused{r}` | `refuse` | range `r` is refused |
| `taken{r}` | `settle` | range `r` is now taken, or no longer |
| `given{i}` | `give` | an operand half of instruction `i` has a value of its own |

`reset` begins a new function and appends `whole`. The journal holds entries only while the form holds a build of the plan, and the form trims what it has read. The first round's form is the input itself (a bare plan), and the second round's form is built whole from it, so updates begin with the third (see "Round 2" below).

**The dirty part is a set of the input's blocks.** A block's form is a function of its own instructions and of the plan's decisions about the values and halves they name, so a decision reaches exactly the blocks that can name what it decides about. Every decision about value `v` (`spilled`, `cut`, `taken`, `refused`) dirties each block holding an instruction that names `v`, the preheader of each of `v`'s ranges, where its value of its own is reloaded, and the block of each call `v` or one of its ranges is cut at, where its stores and reloads stand. `given{i}` dirties the block of `i`. Which blocks name which value is read once per allocation, at the first update, in O(operands).

**The form** (`spill.update`) is built in two parts, and both keep the numbering a whole build gives:

- *The frame stays whole*: every input register and slot, the slot of each value not whole, the value of its own of each taken range, and the blocks. It is O(values + ranges + blocks), and it decides the numbering every block refers to.
- *Each block is a chunk*: the form's instructions, new registers, runs and clobbers a block makes are contiguous and in the order a build makes them, since a build walks the blocks in order and a piece never outlives its block. A dirty block is built again as a whole build would build it. A clean block's chunk is carried from the last form, its instructions moved with every register renamed in place by the step's map: an input register to itself, a range's value of its own to that range's new one, a block's own registers by the shift of the block's first, and a value's slot to its new slot. The new form takes over the last form's operand storage, and the last form is of no further use.

The update publishes what it changed for the readers after it (`spill.Delta`): the blocks built again, and the map from the last form's registers to this one's. A form built whole publishes `whole`.

**Liveness** (`live.round` given the delta) keeps, from the round before, each instruction's events, the blind reads, each block's locations written, defined and its read and written values (`gen`, `kill`). For a clean block they are carried, each value renamed by the map and each location moved past the registers added, and for a dirty block gathered as a first computation gathers them (from what the first round knows, `live.Known`). The reach of the locations, a forward problem over every block, is solved again only when a dirty block's locations written differ from the round before's or a location is touched for the first time. Inserted reloads, stores and copies of registers touch no location, so it rarely is. While the reach stands, a clean block's blind reads stand with it, and only the dirty blocks are walked for theirs. When it is solved again every blind read may change, so every block's `gen` and `kill` are gathered again too. A carried instruction that names a list keeps its events, and its first register's span is widened again, as gathering would.

**The solve, the walk and the uses stay whole.** Each was made incremental and measured against the whole computation on mach's macho/dump, inlining on, over the 20 liveness rounds of its 9 functions (callgrind, `live.round` inclusive). The whole computation costs 151.1M.

- *The solve.* Liveness is one backward problem per value, so only the values whose `gen` or `kill` a dirty block changed need solving again. Every other value's solution stands, renamed, and a value live round a loop is solved again whole wherever its rows changed, so a kept solution never holds it up. This is exact, and checked against the whole solve. It costs 153.5M, more than the whole solve. The whole solve is already sparse, one walk per value over the blocks it is live in, and the incremental one must still rebuild every block's live-out row and restrict every `gen` and `kill` row to the values that differ, which is the same order of work. In `describe`'s three updated rounds, 292, 502 and 12 values differed.
- *The walk and the uses.* The walk was split into blocks: each block opens what it holds out at its end and closes everything at its start, and the pieces are joined where a value is held across two blocks, which gives the whole walk's segments and holds. A clean block whose values live out are unchanged, or that names no value that differs, keeps its pieces, moved to its new positions and renamed. Uses were kept the same way. With the solve above this costs 162.2M to 163.4M. Keeping is cheap: 1.4M for every kept block over the rounds. Walking by blocks is not: closing at every block start emits a piece per value live through every block, so the block walk costs 37.6M where the whole walk costs 30.3M, and that loss falls on every round, including the whole ones. In `describe`'s updated rounds, only 22, 145 and 615 of its 768 blocks were clean with their values live out unchanged, since a spill changes its value's liveness through every block the value was live in. Kept uses (2.3M) and the rest computed (5.5M) together cost what the whole uses do (7.9M).

The reason is the representation. Positions are global, so a kept block must still be written out again at its new positions, and live-out rows, segments, holds and uses are rebuilt each round as whole tables that the scan reads whole. Every phase is therefore linear in the function each round, however little changed, and keeping a block saves only the difference between recomputing its entries and copying them. To make a round cost what it changed, intervals would have to be held per block at block-relative positions in a structure the scan reads and the update edits in place, with the scan's decisions made against it. That is a different allocator round, not an update of this one.

**Round 2** is built whole, though nothing makes that necessary. The first round's form is the input, and round 2's form could be carried from it block by block like any later round's. But the first round's decisions reach most of the function: on `describe` they dirty 460 of 768 blocks, 4,666 of 5,774 instructions. A whole build already copies an instruction no decision reaches through its fast path (`unchanged`, then `carried`), so carrying the remaining fifth from the input would save only the plan checks made for each of them. Liveness in round 2 already keeps every unrenamed instruction's events from what the first round knows (`live.Known`).

**The hardest case** is a round whose spills change liveness across a loop's back edge and whose reloads split ranges. Spilling `v`, live around a loop and read inside it, removes `v`'s interval everywhere, including blocks that never name it, and gives each run of reads in the loop a piece of its own. The blocks that name `v` are dirty and built again. The blocks that do not are clean, and their summaries hold no fact of `v`, since a block that never names a value neither reads nor writes it. The fact that changes there is `v`'s liveness through them, which only the backward solve carries, and the solve runs whole. So no summary depends on a fact outside its block, and nothing the update keeps can hold a stale fact of `v`. It is also why a kept walk helps so little: `v`'s segments change in every block it was live through.

**The scan stays whole.** A scan decision reads its bundle's whole life: its density over every position it covers, every bundle it meets and the claims of those not placed yet. A decision changes as soon as any bundle it meets changes, and an insertion anywhere inside a bundle's life changes its density. On mach's macho/dump `describe`, the function the expanded allocation cost comes from, the first instruction rounds 2 to 5 change stands at 0, 277, 264 and 1,767 of about 6,100, and the first bundle whose decision can change starts no later. Resuming the scan from there would save under a tenth of a round's scan, so it is not done: the scan stays whole for this reason, and the same representation limit as the walk's applies to it.

**Checking.** A debug build of mirl run with `--verify` checks every update: the form is built whole beside the update and compared instruction by instruction, register by register and table by table, and the liveness is computed whole from the same known events and compared, intervals, uses, holds, marks and events. A difference traps. A release build checks nothing.

## The allocation model

One mechanism decides where a value lives: a value's life is cut into **ranges** at **boundaries**, and each range is either in a register or at the value's **home**. Every special case the allocator has had is one boundary kind or one home kind of it.

### Ranges and boundaries

A range is a connected part of a value's live points that the scan places as one bundle. A boundary is a point or an edge where one range ends and the next begins. The kinds:

| boundary | where | stands for | status |
|---|---|---|---|
| whole | none, one range over the whole life | `spill.ORIGINAL` | holds |
| run | each run of reads in a block, the value at home between | `spill.PIECE` | holds |
| half | just before or after one operand's instruction | `spill.OWN`, a pinned or tied operand | holds |
| loop | the entry and exit edges of a loop, the value in a register inside | `spill.SPLIT`, at any loop level | holds |
| call | a store before the call sequence and a reload after it, or a reload alone for a loop range, whose home is current | `plan.CUT` and `plan.cut_range`, at a cold call | holds |
| join | the edges into a block, a parameter's range starting at the join, its transitions in each edge's parallel copy | identical exit copy blocks | with #1077 |

Moving between a register range and home is a **transition**. Entering a register range from home is a reload, or a remade value (below). Leaving one needs nothing when the home is current, and the home is kept current by a store at each write of the value. So a range that only reads the value, as a loop that never writes it, enters by a reload and leaves by nothing. That is what the loop range relies on, and it is the general rule.

When a round does not settle, the bundles it could not place are cut, not spilled whole. The cut is the cheapest boundary set that frees the points in conflict, costed by block frequency: a call boundary around a conflicting clobber mark, a loop boundary around the innermost loop holding the conflict, and runs as the last resort. A whole value is cut at its calls (`plan.cut`) when every call it is live across is in a block of frequency none, a stated cold one: it keeps one register, spills immediately before the call sequence and reloads after the call. The store precedes both instructions of a paired transfer so the relocation stays adjacent to its call. Where any of its calls is not cold it goes to pieces, since a static frequency cannot tell a rare call from a frequent one and a cut there trades reloads it cannot weigh for the copies a caller-saved location costs around the call. A value made again (a frame address or a constant formula) is never cut whole, its pieces make it as cheaply. A loop range's own value that a round cannot place is cut the same way before it is refused (`plan.cut_range`, #1330): when every call of its loop it is live across is cold, it is reloaded (or made again) just after each and needs no store before, since the loop never writes the value. It then lives in any register, a caller-saved one included, and its loop stays free of reloads. That covers a value read in a loop around a rarely taken growth call that also crosses a call outside the loop, which keeps it from a whole cut. A cut range the scan cannot place is refused as before. The scan treats a range's own value it may cut as it treats a whole one: it does not open a preserved register for it. A value's candidate loop ranges are every loop with a preheader that reads it and never writes it or names it tied, found once (`plan.find_ranges`). It holds the outermost not refused. A range the scan cannot place is refused, and the loops inside it are then tried, in the same round where their trials can tell. A range taken only once the range around it was refused has that one round: when it fails as well, the ranges inside it are refused with it (`plan.refuse_nest`), since the trials of the round before already gave them their chance, and trying them one level a round only added rounds (holds).

What may not be cut is stated by the class, never special-cased in the scan:

- A list's value of a span past one is never cut, since no move carries a list. holds (`scan.Error.grouped`).
- A value of a class whose policy never spills, as flags, has no home and is never at one. holds (`Request.unspilled`).
- A tuple's value is cut as one, its moves carrying the whole group. holds.

### Homes

A value has one home, fixed by the first decision that needs it. The kinds:

| home | what holds the value | status |
|---|---|---|
| spill slot | a slot made for the value, its class's size or the value's width | holds |
| formula | nothing: the value is a frame address or a constant, made again at each entry (`alloc.remade`) | holds |
| stored slot | a frame slot the input already stores the value to, which still holds it | with #820 |

A spill slot is the class's size, or the value's width where the class's `rule.Hold.narrow` says no rule reads above it. holds.

A formula is preferred to a slot, and a frame address to a constant. A stored slot is a home only where the slot holds the value at every reload: its address never leaves the registers, read on the virtual form as `mirl.machine.lifetime` reads it before allocation (`remade.frames`), and no write of the slot reaches the reload after the store. The contents proof tracks a frame slot as one place, filled only by a spill the allocator inserted: a store of the input to any byte of a slot clears the slot's contents and records nothing, so today it proves no reload from a stored slot. With #820 it records the value an input store writes whole, at the slot and offset it writes, and proves the reload from that, with no store or slot added.

Two invariants every home and transition keeps, for constant-time code:

- A frame address never passes through memory. It is only ever a formula. holds.
- A secret value's slot is secret, and a secret slot never shares with a public one. holds.

### The issues as instances

| issue | instance of | status |
|---|---|---|
| #1054 | `Shape` owned once, linear order and liveness linear, and a round after the first costing what it changed in its form and the per-block part of its liveness | holds. The scan stays whole, "Incremental rounds" states why |
| #1238 HuffEncode | a call boundary around the rarely taken `vector.reserve`. The boundary holds at cold calls. `vector.reserve` is not stated cold, and costing the cut by static frequency there made HuffEncode 3.7% slower, so it waits on a stated source marking the growth path | open, on a stated source |
| #1238 regex DFA, json scan | a loop boundary at the inner, call-free loop. Measured on the regex DFA: the inner loop has a preheader, and the outer loop's failed ranges were never tried inward | holds |
| #1330 LangArena DFS | a call boundary on a loop range: the values a push loop reads stay in registers, reloaded only after `vector.grow` | holds |
| #1333 binary_trees | a copy the fuse stage joins with the row beside it (a joining of `isa.Joinings`) costs nothing wherever its value lands, so it adds no weight to the copy hints of `scan.hinted`, and an add's result before a return keeps the register the loop gave it, joined with the return's copy into one `lea` | holds |
| #820 | a stored slot home | open |
| #1077 item 2 | slot naming before the value map | open |
| #1077 item 3 | a join boundary, and a call boundary letting a parameter keep its arguments' caller-saved register up to the call | open |
| #1077 item 4 | the class's extension statement, below | open |
| #748 | save placement, below | open |

## Growth axes

Each axis is a contract a new member fills in as data. The hardest member of each is named, and the contract is stated against it.

### Register files

A register target states, for its register file:

- **Locations**, numbered once from masc's file and any memory-backed classes the target supplies (`alloc.location`). Two locations share storage where masc's storage model says they do, so sub-registers, pairs, tuples and scalable registers need no case of their own. holds.
- **The allowed set**, from the calling convention, never a register masc gives a fixed role (`alloc.allowed`). holds.
- **Clobbers**, as a call's own row states them. A register a row keeps only in part, as aapcs64 keeps the low 64 bits of v8 to v15, is in the clobber set and its kept part is not, so a value lives across a call there only in the kept part (`convention.clobbers`). holds.
- **Per class**: whether its values may be at a home (`unspilled`), its spill slot's storage, fixed or scaled (`spill.Sizes`), and its moves. holds.
- **Per class, its extension.** What the target's rules assume of the bits above a narrow value in a register. Today that is the class row's one bit, `rule.Hold.narrow`: true where no rule reads above the value, so a load of exactly its bits restores it, and false otherwise, as for every integer row, so every integer is stored at its register's width (#1077 item 4). With #1077 the bit becomes a statement of nothing, zero, sign or nan-boxed, and a value narrower than its register is stored at its own width where the class's frame code states a load that gives back that extension. The contents proof holds a narrow reload to the same statement.

The hardest members:

- **RISC-V V.** A group of EMUL 2, 4 or 8 is one value of a tuple class (constraint.md). Its home is a slot whose size scales with the vector length, reached through `vlenb` (frame.md, "Scaled steps"). Its stores and reloads are whole-register `vs<n>r.v` and `vl<n>re8.v`, which read no configuration state, and the configure step runs after allocation and establishes whatever state the instructions around them need. So a transition never asks for a vtype, and a class whose home transitions would read configuration state is not one this contract admits. Where a target's rules assume a 32-bit value sign-extended in a 64-bit register, as RV64's word instructions leave it, its extension statement is sign, and a narrow reload is `lw`, never `lwu`.
- **AArch64.** SVE's z and p registers have scaled homes. Pair saves are a frame matter (`Code.pairs`), never the allocator's. A 128-bit value in v8 is not kept across a call that keeps d8, so it is cut at the call or placed elsewhere.
- **x86.** Sub-registers share storage, a write that keeps part of a register reads it too, and flags are never at home.
- **Windows x64.** Its shadow space and its xmm6 to xmm15 saves are the frame's. The allocator sees only a different allowed set and clobber set.
- **wasm and SPIR-V** do not reach this layer. wasm holds values on its operand stack or in typed locals it assigns by live range itself (`mirl.target.wasm.local`, over the ir's liveness), with no bound and so no home, and keeps its frame in linear memory (`mirl.target.wasm.code`). SPIR-V's values are ids, and its row is `Stack.none`. Both share only the ir level analyses of `mirl.ir.cfg` and `mirl.pass.analysis` with this layer. A future target with a bounded memory-backed class, as a stack machine's slots, enters through `Locations`' memory classes, which number cells today with no target using them.

### Boundary and home kinds

A new boundary kind or home kind states:

- where its boundaries stand, as points or edges of the input,
- the transitions it inserts, each a move, a store or reload of a home, or a formula of `remade`,
- its cost, from block frequency,
- and nothing for the checker: since every transition is a move or a formula, the contents proof proves it with the rules it has.

The hardest members are a scaled vector group, whose every transition is a whole-group move and whose home scales, a secret value, whose home must stay secret, and a frame address, which may only be a formula.

### Frame shapes

The frame's shape is the convention row's `Prologue` and the frame code, as frame.md states. With #748 it adds where the saves are placed.

- **Save placement** is a list of save points, each a block where the saves and frame setup run and the returns that restore. Every point dominates every use of a register it saves, every frame access, call and use of the frame pointer below it, sits in no loop its function's entry is outside of, and every return it reaches restores. The first member places at most one point, or leaves the saves at entry. The list keeps more than one a drop-in.
- **What may move the saves** is the unwind encoding's statement, not the frame's guess. `dwarf` describes a frame set up anywhere. `seh` and `seh_arm64` describe one prologue at entry, so their frames never move. `compact` describes a whole function, so a moved frame there goes to call frame information or stays at entry. `none` has no unwinder and may move. A function whose parameters are bound to slots for debug info keeps its setup at entry, so a breakpoint on its first line reads them.
- **Placement reads** `Shape`'s dominance, loops and frequency and the frame facts, and changes no block or edge. A point that needs a new block is not taken.

The hardest members are Windows x64, whose unwinder takes code only of a fixed prologue order, pushes first, and Windows arm64, whose epilogues are scopes of their own (frame.md, "The prologue's shape").

## Block frequency

Block frequency is an estimate per block that `Shape` holds, relative to the entry. It is made from sources, each stating what it knows, so a new source is added without a change to the readers:

- **Static**: a block's frequency is its predecessors' shares, each branch splitting its block's frequency evenly among its successors, and a loop's header taking its entering frequency times the loop's weight (`shape.weight` of one more level). The entry is `shape.ONCE`. holds.
- **Stated**: a block `mirl.machine.cold` finds cold, from a fault or a call of a function declared cold, has frequency none, and its share goes to its other successors. A `#[cold]` attribute on a branch (mach#5391) adds to it without a change here. holds.
- **Measured**, later: a profile's counts override both where it has them.

Readers ask only a block's frequency (`shape.often`) and never which source gave it. holds.

## Outside this layer

- **#1184**, a result promise carried onto an expanded result, is an ir level fact table shared with RFC #1169, read by the memory analysis and written by the inliner (`mirl.opt.inline`). Nothing in allocation or the frame reads or writes it, so it is left for a later lane.
- The incremental analyses of the ir passes are #1105. This layer's analyses are of the machine form and are owned here.
