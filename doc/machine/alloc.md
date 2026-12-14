# Allocation

`mirl.machine.alloc` gives every virtual register of a selected machine function a location, and `mirl.machine.frame` lays out the frame the result needs. This document is the contract of the two together: which analyses they read and who owns each piece of state, which way data flows through them, what each stage takes and gives, and the axes the layer grows along. The parts are described in detail elsewhere: the frame in [frame.md](frame.md), storage and views in [storage.md](storage.md), groups in [constraint.md](constraint.md), the lowering of copies in [copy.md](copy.md). This file states how they fit, and where it and they disagree, one of them is wrong.

Each clause carries its status. **holds** is true of main. **with #N** is the contract that issue's change lands, and the note beside it says what main does until then.

## The pipeline

A machine function goes through the layer once, in this order. Each stage reads only what an earlier stage wrote and writes only its own output.

| stage | module | reads | writes | status |
|---|---|---|---|---|
| shape | `mirl.machine.shape` | the selected function's blocks and edges | `Shape`: graph, dominance, loops, linear order, block frequency | with #1054 |
| constant sharing | `mirl.machine.constants` | function, `Shape` | function, constants shared and hoisted | holds, reads its own dominance until #1054 |
| frame facts | `frame.scan.facts`, `lay.keeps_pointer`, `lay.keeps_base` | function, effects, request | `Facts`, and whether the frame pointer and base register are withheld | holds |
| allowed set | `allowed.of_build`, `allowed.unset` | build, convention, `Facts` answers | `Allowed`, the entry's unset locations | holds |
| allocation | `alloc.allocate` | function, `Shape`, effects, `Allowed`, clobbers, `Sizes` | `Allocation`: located function, spill slots, used locations, origins | holds |
| slot sharing | `mirl.machine.addressed`, `frame.share` | located function | `Allocation.shared`, slots renamed | holds, after the drops until #1077 |
| frame | `frame.lay`, `frame.scavenge`, `frame.finish` | `Allocation`, `Facts`, `Shape`, frame code | `Framed`: prologue, epilogues, call frame rules | holds |

What follows the frame (zeroing, cleaning, copy lowering, configuration, layout) is outside the layer and computes its own facts over the forms it changes.

Two loops go back, and both are bounded and carry a stated fact forward, never a back channel:

- **Rounds.** Allocation runs rounds until one settles. A round that does not settle adds decisions to the plan, and the plan only grows, so the rounds end (`alloc.plan`). holds.
- **Unkept.** The frame refuses `unkept` when it needs the frame pointer the allowed set gave away, and the function is allocated once more with the pointer withheld. That happens at most once (frame.md, "Emergency slots"). holds.

### Inside allocation

| step | module | reads | writes |
|---|---|---|---|
| plan | `alloc.plan` | input function, `Shape` | `Plan`: each value's ranges and their places, decisions only added |
| form | `alloc.spill` | input, `Plan`, `Sizes` | the round's virtual form, with reloads, stores, remade values and copies inserted, each instruction's source |
| liveness | `alloc.live` | form, effects, clobbers, `Shape` | `Live`: intervals, uses, holds, clobber marks |
| scan | `alloc.scan` | form, `Live`, `Allowed` | `scan.Result`: a location per bundle, or what to add to the plan |
| slot naming | `frame.share` | form under its assignment | final slot of every spill and local |
| value map | `alloc.value` | form, assignment, final slots | which copies, stores and reloads to drop |
| rewrite | `alloc.rewrite` | form, assignment, drops | the located function |
| check | `alloc.check`, `alloc.contents` | input, form, located function | a proof or a refusal |

Slot naming runs before the value map with #1077: the value map then sees two slots merged by sharing as one place, so a reload whose store goes back to the slot it came from is a move of a place to itself and is dropped. Until then sharing runs on the located function after the drops are decided, and those stores stay (#1077 item 2).

## Analyses and their owners

Every analysis has one owner, which computes it and drops it, and a stated form it is valid for. A reader borrows it and never changes it.

| analysis | computed by | owner | valid for | readers | status |
|---|---|---|---|---|---|
| graph, dominance, loops | `mirl.ir.cfg` | `Shape` | blocks and edges of the selected function | constants, plan, live, value, frame save placement | with #1054 |
| linear order | `Shape` | `Shape` | as above | live, value, scan | with #1054 |
| block frequency | `Shape` | `Shape` | as above | plan's costs, scan's weights, frame save placement | with #1238 |
| effects | `mirl.machine.effects` | compile step | the selected function | live, frame facts | holds |
| events and touched locations | `live.Known` | allocation | the input function, forms mapped back through their sources | live, value | holds |
| liveness | `live.round` | allocation round | that round's form | scan, value | holds |
| slot liveness | `frame.share` | slot sharing | the located function | sharing alone | holds |
| value map | `alloc.value` | allocation | the settled form | rewrite | holds |
| checker liveness, contents | `alloc.check`, `alloc.contents` | the checker | the settled form and the located function | the checker alone | holds |
| scratch liveness | `live.compute` | frame scavenging | the located function | `scavenge.needed` | holds |

`Shape` is made once per machine function right after selection, and lent to every stage of the layer. No stage of the layer adds or removes a block or an edge: allocation inserts instructions in blocks the input has, the frame writes its prologue in the entry and an epilogue before each exit, and constant sharing moves instructions between existing blocks. So the shape the selected function has is the one every stage reads, and the first stage that changes edges (layout) computes its own. Today the same dominance and loops are computed separately in `constants`, in `plan.find_splits` and in `live.shape`, within one function's allocation. With #1054 they are `Shape`'s, computed once.

The graph analyses themselves stay in `mirl.ir.cfg`, which the ir passes share. This layer reads them through their existing interface and changes none of it.

**The checker is the one deliberate exception to single ownership.** `check` computes the form's liveness again and `contents` proves every read by a rule of its own, never reading the value map, so a wrong rule of the allocator is a refusal and never a miscompile. The two share one reading of the input with the allocator, `remade.of`, and nothing else. Every member of this layer keeps that: a new kind of range or home is proved by the checker from the moves it inserts, not from the plan that chose them.

### Cost

Each analysis is linear in the function's instructions, blocks and edges, plus the size of what it answers, as a value's live blocks summed over values. A fact that is local to a block is computed per block. Then compile cost depends on how much code there is and not on how it is split into functions (#1054).

- **Linear order.** Each loop's blocks stand together from its header on, every other edge running forward. Today `live.nest` sorts the blocks by a key of their enclosing headers' ranks, as long as the block's loop depth, so the order costs blocks times depth times a logarithm. With #1054 it is one walk of the loop forest, each loop's blocks placed in reverse postorder within it, linear in the blocks.
- **Liveness.** A round's liveness is the sparse backward solve of `mirl.ir.cfg.flow` over per-block summaries, then one walk that builds intervals. With #1054 a round reuses the summary of every block whose instructions it left as the round before had them, since a round's new decisions insert into the blocks the changed values live in and no others.
- **Rounds.** The plan only grows, and each round adds at least one decision. The rounds a function took are counted (`Allocation.rounds`), and a member that changes how decisions are added states its effect on that count.

## The allocation model

One mechanism decides where a value lives: a value's life is cut into **ranges** at **boundaries**, and each range is either in a register or at the value's **home**. Every special case the allocator has had is one boundary kind or one home kind of it.

### Ranges and boundaries

A range is a connected part of a value's live points that the scan places as one bundle. A boundary is a point or an edge where one range ends and the next begins. The kinds:

| boundary | where | stands for | status |
|---|---|---|---|
| whole | none, one range over the whole life | `spill.ORIGINAL` | holds |
| run | each run of reads in a block, the value at home between | `spill.PIECE` | holds |
| half | just before or after one operand's instruction | `spill.OWN`, a pinned or tied operand | holds |
| loop | the entry and exit edges of a loop, the value in a register inside | `spill.SPLIT`, at the outermost loop only | holds, any loop level with #1238 |
| call | just before and just after a call, the value at home across it | the cold call reloads | with #1238 |
| join | the edges into a block, a parameter's range starting at the join | identical exit copy blocks | with #1077 |

Moving between a register range and home is a **transition**. Entering a register range from home is a reload, or a remade value (below). Leaving one needs nothing when the home is current, and the home is kept current by a store at each write of the value. So a range that only reads the value, as a loop that never writes it, enters by a reload and leaves by nothing. That is what today's loop split relies on, and it is the general rule.

When a round does not settle, the bundles it could not place are cut, not spilled whole. The cut is the cheapest boundary set that frees the points in conflict, costed by block frequency: a call boundary around a conflicting clobber mark, a loop boundary around the innermost loop holding the conflict, and runs as the last resort. A loop cut that the scan cannot place is tried again at the next loop inward, not dropped for good as `plan.unsplit` does today (with #1238).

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

A formula is preferred to a slot, and a frame address to a constant. A stored slot is a home only where the slot holds the value at every reload: its address never leaves the registers (`mirl.machine.addressed`), and no write of the slot reaches the reload after the store. The contents proof already tracks slots as places, so it proves a reload from a stored slot as it proves one from a spill slot, and no store or slot is added.

Two invariants every home and transition keeps, for constant-time code:

- A frame address never passes through memory. It is only ever a formula. holds.
- A secret value's slot is secret, and a secret slot never shares with a public one. holds.

### The issues as instances

| issue | instance of | status |
|---|---|---|
| #1054 | `Shape` owned once, linear order and liveness linear | open |
| #1238 HuffEncode | a call boundary around the rarely taken `vector.reserve` | open |
| #1238 regex DFA, json scan | a loop boundary at the inner, call-free loop, tried inward when the outer loop's split fails | open |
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
- **Clobbers**, as a call's own row states them. holds. A register a row keeps only in part, as aapcs64 keeps the low 64 bits of v8 to v15, keeps a value across a call only where the value lies in that part (`convention.Kept`).
- **Per class**: whether its values may be at a home (`unspilled`), its spill slot's storage, fixed or scaled (`spill.Sizes`), and its moves. holds.
- **Per class, its extension.** What the target's rules assume of the bits above a narrow value in a register: nothing, zero or sign. A value narrower than its register is stored at its own width only where the class's frame code states a load that gives back that extension. The contents proof holds a narrow reload to the same statement. Until then every integer is stored at its register's width (#1077 item 4).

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

## Outside this layer

- **#1184**, a result promise carried onto an expanded result, is an ir level fact table shared with RFC #1169, read by the memory analysis and written by the inliner (`mirl.opt.inline`). Nothing in allocation or the frame reads or writes it, so it is left for a later lane.
- The incremental analyses of the ir passes are #1105. This layer's analyses are of the machine form and are owned here.
