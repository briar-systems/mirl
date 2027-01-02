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
| low parts | `mirl.machine.lowpart` | function, `Isa.lowparts`, the module's layout | function, low halves of addresses folded into accesses | holds |
| frame facts | `frame.scan.facts`, `lay.keeps_pointer`, `lay.keeps_base` | function, effects, request | `Facts`, and whether the frame pointer and base register are withheld | holds |
| allowed set | `allowed.of_build`, `allowed.unset` | build, convention, `Facts` answers | `Allowed`, the entry's unset locations | holds |
| allocation | `alloc.allocate`, then `mirl.machine.addressed` and `frame.share` | function, `Shape`, effects, `Allowed`, clobbers, `Sizes` | `Allocation`: located function, spill slots, shared slots, used locations, origins | holds |
| frame | `frame.lay`, `frame.scavenge`, `frame.finish` | `Allocation`, `Facts`, `Shape`, frame code | `Framed`: prologue, epilogues, call frame rules | holds, reading `Shape` with #748 |

What follows the frame (zeroing, cleaning, copy lowering, configuration, layout) is outside the layer and computes its own facts over the forms it changes.

Two loops go back, and both are bounded and carry a stated fact forward, never a back channel:

- **Rounds.** Allocation runs rounds until one settles. A round that does not settle adds decisions to the plan, and the plan only grows, so the rounds end (`alloc.plan`). A round that placed every value and gives up a preserved register its values do not earn starts the plan over with what it decided of those values, which stands from then on, so the starts end too (`plan.restart`). holds.
- **Unkept.** The frame refuses `unkept` when it needs the frame pointer or base register the allowed set gave away, for a slot the allocation or the scavenger added, and the function is allocated once more with it withheld. That happens at most once (frame.md). holds.

### Inside allocation

| step | module | reads | writes | status |
|---|---|---|---|---|
| plan | `alloc.plan` | input function, `Shape` | `Plan`: each value's ranges and their places, decisions only added | holds: modes, halves and loop ranges |
| form | `alloc.spill` | input, `Plan`, `Sizes` | the round's virtual form, with reloads, stores, remade values and copies inserted, each instruction's source | holds |
| liveness | `alloc.live` | form, effects, clobbers, `Shape` | `Live`: intervals, uses, holds, clobber marks | holds |
| scan | `alloc.scan` | form, `Live`, `Allowed` | `scan.Result`: a location per bundle, or what to add to the plan | holds |
| value map | `alloc.value` | form, assignment, the plan's reading of what each value is made again from | which copies, stores and reloads to drop, a store no reload kept reads among them | holds |
| rewrite | `alloc.rewrite` | form, assignment, drops | the located function | holds |
| check | `alloc.check`, `alloc.contents` | input, form, located function, the input's frame reading | a proof or a refusal | holds |
| slot sharing | `mirl.machine.addressed`, `frame.share`, `frame.returned` | located function | `Allocation.shared`, slots renamed, copies of a slot to itself left out | holds |

Slot sharing runs last, on the located function, after the contents proof. Moving the slot naming ahead of the drop decision would move it ahead of the proof too, and since #820 the proof reads the input's frames itself (`stored.frames`): which roots keep their address in the registers, and the root each register holds the address of, so it knows which bytes a write reaches and which slots any write of memory may change. After sharing, one slot's storage stands for several roots of the input, a scoped local whose address leaves the registers among them. The proof could then hold a value in that slot only by the sharing's own reading of when each member is live: either it takes the groups from `frame.share`, a decision it must prove and never read, or it treats a group with a member that lets its address out as letting it out, which refuses every reload from a spill slot shared with a scoped local, the commonest group sharing makes.

So a copy between two homes, a reload and the spill of its register right after it, as a block's edges make for each value carried round a loop in memory, is settled by sharing itself (#1077 item 2). A slot joins the group of a slot such a copy moves its value to or from before any other that admits it, and a copy whose two slots then share storage writes back the bytes it read, so its spill is left out, and its reload too where every path writes the whole register again before reading any part of it (`frame.returned`). The footprint reads the index and segment of a frame address even before placement. An unresolved address register or a split tie stops the search. A later load from a slot narrower than its destination ends the search with a whole write only where the admitted frame code guarantees one (`frame.code.Width.fills`). For example, loading four bytes into an x86-64 integer register clears its high half, but loading two bytes into an XMM register by `pinsrw` keeps the other bytes. Neither decision depends on the value in the slot. The two instructions suffice for the spill, and the register reads and writes along the paths suffice for the reload.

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
| frame reading: slot bytes, kept roots, the root each register's address is of | `stored.frames`, once per optimised allocation | `Plan` | the input function | homes, value map | holds |
| homes in stored slots | `stored.homes`, once per optimised allocation | `Plan` | the input function | form | holds |
| value map | `alloc.value` | allocation | the settled form | rewrite | holds |
| checker liveness, contents | `alloc.check`, `alloc.contents` | the checker | the settled form and the located function | the checker alone | holds |
| scratch liveness | `live.compute` | frame scavenging | the located function | `scavenge.needed` | holds |

`Shape` is owned by the compile step's per-function record: made once right after selection, lent to every stage of the layer, and dropped after the frame. No stage of the layer adds or removes a block or an edge: pairing moves an instruction within its block, constant sharing moves instructions between existing blocks, low part folding rewrites accesses and takes instructions out of their blocks, allocation inserts instructions in blocks the input has and on edges as the edge's parallel copy, and the frame writes its prologue in the entry and an epilogue before each exit. The steps that do add blocks, the expansion of loops and the lowering of copies, run after the frame. So the shape the selected function has is the one every stage reads, and the first stage that changes edges (layout) computes its own. The checker and the liveness of the located function (`live.compute`, read by cleaning, configuration, copy lowering and frame scavenging) make a shape of their own from the function they are given.

The graph analyses themselves stay in `mirl.ir.cfg`, which the ir passes share. This layer reads them through their existing interface and changes none of it.

**The checker is the one deliberate exception to single ownership.** `check` computes the form's liveness again and `contents` proves every read by a rule of its own, never reading the value map or the homes the plan chose, so a wrong rule of the allocator is a refusal and never a miscompile. The two share two readings of the input with the allocator, `remade.of` and `stored.frames`, each computed again by the proof from the input, and the target's statement of each value's bits (`function.Width`, below), and nothing else. Their rules of what a copy carries are stated apart, and in different terms, since a rule written twice is one rule: a wrong width rule once stood in both, and the proof passed the miscompile (#1456). The map decides at each copy, yes or no, whether its two places hold one value. The proof counts how many low bits of a value each place holds, by the storage the emitted move names, takes a copy left out as writing nothing, and refuses only at a read whose place holds fewer bits than the value's readers read, so a copy wrongly left out or a move too narrow is refused by what it did and not by a second telling of when it is allowed. What a call leaves undefined it reads from the convention's own list (`convention.Lost`), by the instruction of the input, and weighs the low bits a call keeps against the bits each place holds. It asks neither the clobber masks nor `live.clobbered`, which the scan and the map decide by, so a mistake there is refused (#1777). Every member of this layer keeps that: a new kind of range or home is proved by the checker from the moves it inserts, not from the plan that chose them.

The contents proof is one pass, as strict for the reads as for the dropped copies: at a block's start a place holds of a value the fewest bits it holds of it at the end of any predecessor reached (#1077 item 6). A second pass once proved the reads alone, holding a value at a join where each predecessor held it or wrote it on no path, for a zeroing `pxor v, v` or `pcmpeqd v, v` reading a register it wrote last time round a loop and AArch64's `scvtf` reading its destination under FPCR.NEP. Neither reaches the proof any more: liveness takes a self-constant operation as reading nothing (`live.self_constant`), and a destination masc states read only under `nep=on` as written alone, since that read merges the register's bits above the result and none of the value (`instruction.stated_role`, isa/aarch64.md). Liveness once kept that old destination live, so a conversion in a loop read its own value from the last turn, which no location holds on the way in, and the strict pass refused it (#1430). A read of storage no path to it writes is still proved, as the first insert into a vector reads its other lanes.

### Cost

Each analysis is linear in the function's instructions, blocks and edges, plus the size of what it answers, as a value's live blocks summed over values. A fact that is local to a block is computed per block. Then compile cost depends on how much code there is and not on how it is split into functions (#1054).

- **Linear order.** Each loop's blocks stand together from its header on, every other edge running forward. It is one walk of the loop forest, each loop's blocks placed in reverse postorder within it, linear in the blocks. The sort by depth-long keys it replaced measured 0.01% of mach's self-build.
- **Liveness.** A round's liveness is the sparse backward solve of `mirl.ir.cfg.flow` over per-block summaries, then one walk that builds intervals. Every round computes it whole, so a function that needs several rounds pays its whole size in each. A round that costs only what its new decisions changed is #1105's.
- **Rounds.** The plan only grows, and each round adds at least one decision. What stands over a start only grows as well, and each start adds to it. The rounds a function took are counted (`Allocation.rounds`), and a member that changes how decisions are added states its effect on that count. A round decides all it can on its own form. It walks even when it gives halves values of their own, leaving to the next round only the bundles those halves change. It tries each loop range of a value it spills as a trial bundle over the loop's positions, so a range no location takes is refused with the spill. A trial takes only a free location and never evicts, since it stands for a value the next round may not make. A range's trial is placed only once the trial around it has failed, so a nest of loops is decided inward in one round, not one round per level.

## The allocation model

One mechanism decides where a value lives: a value's life is cut into **ranges** at **boundaries**, and each range is either in a register or at the value's **home**. Every special case the allocator has had is one boundary kind or one home kind of it.

### Ranges and boundaries

A range is a connected part of a value's live points that the scan places as one bundle. A boundary is a point or an edge where one range ends and the next begins. The kinds:

| boundary | where | stands for | status |
|---|---|---|---|
| whole | none, one range over the whole life | `spill.ORIGINAL` | holds |
| run | each run of reads in a block, the value at home between | `spill.PIECE` | holds |
| written | from a write to the first instruction in its block that reads it, stored at the write | `spill.WRITTEN` | holds |
| half | just before or after one operand's instruction | `spill.OWN`, a pinned or tied operand | holds |
| loop | the entry and exit edges of a loop, the value in a register inside | `spill.SPLIT`, at any loop level | holds |
| call | a store before the call sequence and a reload after it, or a reload alone for a loop range, whose home is current | `plan.CUT` and `plan.cut_range`, at a cold call | holds |
| join | the edges into a block, a parameter's range starting at the join, its transitions in each edge's parallel copy | identical exit copy blocks | stays, #1077 item 3 |

Moving between a register range and home is a **transition**. Entering a register range from home is a reload, or a remade value (below). Leaving one needs nothing when the home is current, and the home is kept current by a store at each write of the value. So a range that only reads the value, as a loop that never writes it, enters by a reload and leaves by nothing. That is what the loop range relies on, and it is the general rule.

A write in an optimised compilation keeps the value in its register up to the first instruction after it in its block that reads it (`spill.WRITTEN`), so a value stored and read at once is not loaded back. A clobber beyond a row ends it, as a call does. The value is at home from the store on, so the range weighs only the one reload it saves (`cost.KEPT`). Where a round finds no register for it, the write is given a value of its own (`plan.give`), which ends at the store, and the other pieces of its bundle are left to the next round. Each write is refused so at most once, so the rounds still end. It is also what leaves a store with no reader: once the value map leaves out every reload of a slot the allocator made, it leaves out the slot's stores too (`value.unread`). The contents proof takes a move the allocator inserted and left out as writing nothing, so a read that needed it is refused.

When a round does not settle, the bundles it could not place are cut, not spilled whole. The cut is the cheapest boundary set that frees the points in conflict, costed by block frequency: a call boundary around a conflicting clobber mark, a loop boundary around the innermost loop holding the conflict, and runs as the last resort. A whole value is cut at its calls (`plan.cut`) when every call it is live across is in a block of frequency none, a stated cold one: it keeps one register, spills immediately before the call sequence and reloads after the call. The store precedes both instructions of a paired transfer so the relocation stays adjacent to its call. Where any of its calls is not cold it goes to pieces, since a static frequency cannot tell a rare call from a frequent one and a cut there trades reloads it cannot weigh for the copies a caller-saved location costs around the call. A value made again (a frame address or a constant formula) is never cut whole, its pieces make it as cheaply. A loop range's own value that a round cannot place is cut the same way before it is refused (`plan.cut_range`, #1330): when every call of its loop it is live across is cold, it is reloaded (or made again) just after each and needs no store before, since the loop never writes the value. It then lives in any register, a caller-saved one included, and its loop stays free of reloads. That covers a value read in a loop around a rarely taken growth call that also crosses a call outside the loop, which keeps it from a whole cut. A cut range the scan cannot place is refused as before. The scan treats a range's own value it may cut as it treats a whole one: it does not open a preserved register for it. A value's candidate loop ranges are every loop with a preheader that reads it and never writes it or names it tied, found once (`plan.find_ranges`). It holds the outermost not refused. A range the scan cannot place is refused, and the loops inside it are then tried, in the same round where their trials can tell. A range taken only once the range around it was refused has that one round: when it fails as well, the ranges inside it are refused with it (`plan.refuse_nest`), since the trials of the round before already gave them their chance, and trying them one level a round only added rounds (holds).

Identical copy blocks on exit edges (#1077 item 3) stay. They come where a block parameter is placed before its arguments, as on a zero-trip edge, or lives across a call and so cannot take its arguments' caller-saved register, and each edge then copies the arguments into the parameter's register in a block of its own. Of the two fixes, the split at the join is the one that fits: it is a boundary kind of this model, which the plan records, the form inserts as the parameter's transition in each edge's parallel copy, the scan places as a range of its own starting at the join with each edge's arguments as hints, and the checker proves as moves. A re-placement after the scan would change locations the round already settled, outside the rounds and the plan, so neither a later round nor the checker would see it as a decision, and the value map and the rewrite would read an assignment no stage owns. The split still needs the scan to cost a join range against the copies it saves on each edge, block frequency weighing each edge, and that costing is a change of the scan of its own.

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
| stored slot | a frame slot the input already stores the value to, which still holds it | holds |

A spill slot is the class's size, or the bits a spill of the value keeps (`spill.kept_bits`) where the frame code carries the class at exactly them: the value's width where the class's `rule.Hold.narrow` says no rule reads above it, the bits a copy of it moves where the class's `rule.Hold.zeroing` says a write of them zeroes the bits above and no rule reads those bits but as zeros, or the bits whose sign every value of no more bits is held extended from, where the class's `rule.Hold.signing` says so (#1077 item 4). holds.

A formula is preferred to a slot, and a frame address to a constant. What one costs each time it is made is read from the target's selection table: the cost of the constant rule whose expansion is the instruction that forms it, a memory access where the instruction loads it, and a move for a frame address (`cost.making`). So under pressure an x86 `mov` of 32 bits is given up before a `movabs`. A constant of several instructions, as AArch64's `movz` and `movk`, is no formula and is stored and reloaded. A stored slot is a home only where the slot holds the value at every reload (`alloc.stored`). Its root keeps its address in the registers: the input names it only as a marker, a copy's location, a slot address or the frame base of an access, and every register holding its address, read on the virtual form as `mirl.machine.lifetime` reads it before allocation (`remade.frames`), is read only as the base of an access or moved to another register holding it. One instruction writes the value whole, and the first plain store of it after that write in the same block, a copy or spill of the input into a slot or a row store at a slot and displacement by the frame code's own store row, writes it at the size a spill of it takes, with no clobber between. On every path to every other read of the value the store came after the last write of the value and of any byte it writes, a forward problem over the blocks. Such a value is reloaded from the store's slot, or from a slot within it at the store's displacement, and never stored by the allocator: the store of the input is its spill, and the write's piece serves the reads up to it. That piece cannot be cut before the store, so where a round holds no location for it the plan refuses the value its home (`plan.unhome`), a decision added like any other, and the next round spills it at its write. The value map and the contents proof hold a frame slot as the bytes of its root it covers: a write of any byte clears every slot sharing one, an instruction of the input writes the bytes of a kept root it states, a plain store of the input moves its register to the bytes it writes as a spill would, and a slot of the input whose root lets its address out holds nothing, since any write of memory may reach it. So the proof proves a reload from a stored slot with no store or slot added (#820). A value with a home costs its reloads alone when spilled, never a store (`cost.HOMED`): the scan weighs those reloads, its reads past the store or before the write, against the save and restore of a preserved register (`cost.save`), and where they cost no more it opens none for the bundle, carrying its members with a home in pieces and leaving the rest to the next round (`scan.place`). So `mirl.opt.forward` carries a stored value across every forward edge, into a block with other ways in where every edge carries it: the value lives across the blocks between in a register already open, or is loaded again from the very bytes the load read (holds).

Two invariants every home and transition keeps, for constant-time code:

- A frame address never passes through memory. It is only ever a formula. holds.
- A secret value's slot is secret, and a secret slot never shares with a public one. holds.

### The issues as instances

| issue | instance of | status |
|---|---|---|
| #1054 | `Shape` owned once, linear order and liveness linear | holds. A round costing only what it changed is #1105 |
| #1238 HuffEncode | a call boundary around the rarely taken `vector.reserve`. The boundary holds at cold calls. `vector.reserve` is not stated cold, and costing the cut by static frequency there made HuffEncode 3.7% slower, so it waits on a stated source marking the growth path | open, on a stated source |
| #1238 regex DFA, json scan | a loop boundary at the inner, call-free loop. Measured on the regex DFA: the inner loop has a preheader, and the outer loop's failed ranges were never tried inward | holds |
| #1330 LangArena DFS | a call boundary on a loop range: the values a push loop reads stay in registers, reloaded only after `vector.grow` | holds |
| #1333 binary_trees | a copy the fuse stage joins with the row beside it (a joining of `isa.Joinings`) costs nothing wherever its value lands, so it adds no weight to the copy hints of `scan.hinted`, and an add's result before a return keeps the register the loop gave it, joined with the return's copy into one `lea` | holds |
| #820 | a stored slot home, weighed by the scan at its reloads, and forwarding a stored value across a join | holds |
| #1077 item 2 | a copy between two homes that share storage, left out on the located function by sharing (above) | holds |
| #1077 item 3 | a join boundary, and a call boundary letting a parameter keep its arguments' caller-saved register up to the call (above) | stays, a scan change |
| #1077 item 4 | the class's extension statement, below | holds |
| #1077 item 6 | the contents proof's second, looser pass of the reads | holds: removed, below |
| #748 | save placement, below | open |

## Growth axes

Each axis is a contract a new member fills in as data. The hardest member of each is named, and the contract is stated against it.

### Register files

A register target states, for its register file:

- **Locations**, numbered once from masc's file and any memory-backed classes the target supplies (`alloc.location`). Two locations share storage where masc's storage model says they do, so sub-registers, pairs, tuples and scalable registers need no case of their own. holds.
- **The allowed set**, from the calling convention, never a register masc gives a fixed role (`alloc.allowed`). holds.
- **Clobbers**, as a call's own row states them. A register a row keeps only in part, as aapcs64 keeps the low 64 bits of v8 to v15, is in the clobber set with the bits it keeps (`convention.survives`), and a value read at no more bits than those lives across the call in it, as a double does in v8 and a 128-bit vector does not. A tuple keeps no low bits of its own. A function that requires constant time takes each such clobber whole. The allocation check holds every value to it (`check.unclobbered`). holds.
- **Per class**: whether its values may be at a home (`unspilled`), its spill slot's storage, fixed or scaled (`spill.Sizes`), and its moves. holds.
- **Per class, its extension.** What the target's rules assume of the bits above a narrow value in a register, which the class row states (`rule.Hold`) and a value's width carries (`function.Width`). `narrow`: no rule reads above the value, so a load of exactly its bits restores it, and the value spills at its width. `zeroing`: no rule reads the bits above a value of that many bits or fewer but as zeros, and a write of that many bits at the bottom of the register zeroes them, so a copy moves those bits and the value spills at them, its reload a write of them at the bottom of the register. `signing`: every value of that many bits or fewer is held with the top bit of those bits copied into every bit above, so the value spills at them and the frame code's load of them, extending their sign, gives back the register, while a copy moves the whole register. Anything else is no statement, and the value spills at its register's width. The frame code's load of a class at n bits writes the register's low n bits as an instruction of that width does, and extends them as the class's statement says: zeros for `zeroing`, their sign for `signing`. That pairing is the target's statement, held to no check. A value's width carries the bits a copy moves and the bits a spill keeps (`function.Width.copied`, `kept`), and the value map and the contents proof let a register hold a value at its copied bits and a frame slot at its kept bits, as they let a register of its class (#1077 item 4). Per target, holds:
  - **x86-64.** An integer is zero extended: a 32-bit write zeroes the upper half and no rule reads above an integer of 32 bits or fewer but as zeros (`zeroing` 32), so such an integer spills at 4 bytes and reloads with `mov r32`. A float or vector is narrow.
  - **AArch64.** A narrow integer's bits above its width are unspecified, every reader that needs them extending, and a condition is 0 or 1 in the whole register, which its zero extension reads as it stands. A W write zeroes the upper half, so no rule reads above an integer of 32 bits or fewer but as zeros (`zeroing` 32): such an integer spills at 4 bytes by `str w` and reloads by `ldr w`. There is no W move in the move table, so a copy still moves the X register. A float or vector is narrow.
  - **RISC-V.** Every integer is held sign extended from its top bit, as RV64's word instructions leave an i32 and a truncation's `sext` a narrower one, and a condition is 0 or 1, so the low word's sign extended is the whole register for any integer of 32 bits or fewer (`signing` 32): such an integer spills at 4 bytes by `sw` and reloads by `lw`, never `lwu`. A binary32 in an F register is nan-boxed and stays whole.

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

- **Static**: what `mirl.ir.cfg.frequency` reads off the graph, the one weighing the inliner and the back end share. A block's frequency is the shares its predecessors hand it, and a loop's header takes what enters the loop 8 times over. A branch splits its block's frequency evenly, but the ways out of the block's loop take an eighth of it between them, so what leaves a loop is what entered it. An even split there had counted the code after a loop four times as hot as the code before it. The entry is `frequency.ONCE`. holds.
- **Stated**: a block `mirl.machine.cold` finds cold, from a fault or a call of a function declared cold, has frequency none, and its share goes to its other successors. A `#[cold]` attribute on a branch (mach#5391) adds to it without a change here. holds.
- **Measured**, later: a profile's counts override both where it has them.

Readers ask only a block's frequency (`shape.often`) and never which source gave it. holds.

## Outside this layer

- **#1184**, a result promise carried onto an expanded result, is an ir level fact table shared with RFC #1169, read by the memory analysis and written by the inliner (`mirl.opt.inline`). Nothing in allocation or the frame reads or writes it, so it is left for a later lane.
- The incremental analyses of the ir passes are #1105. This layer's analyses are of the machine form and are owned here.
