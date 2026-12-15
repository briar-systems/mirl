# Proofs

A proof is the record that two sets of accesses touch no byte in common. It has two sources. A versioning guard tests at run time that two runs of bytes share none, and enters a copy of a loop where they don't, and its proof records what that test established. A declaration's promise that a parameter is apart (`#[param(0, apart)]`, mach's `#[param("n", "apart")]`, mach#5390) states it as the author's word, and its proof records the promise for the call. It is written so the memory analysis (`mirl.pass.analysis.memory`) can answer from it, and every pass that asks `alias`, `conflicts`, `effect_of` or `invariant_load` gains without a change of its own: `forward`, `dse`, `licm`, `cse`, `carry`, `jam` and the vectoriser. This document is the contract between the passes that write proofs, the passes that copy, move or erase accesses, and the analysis that reads them. Where it and the code disagree, one of them is wrong.

Each clause carries its status. **holds** is true of main since #1169. **with mach#5390** is the contract that issue's change lands.

## The record

| part | where | owner | status |
|---|---|---|---|
| proof table | `Body.proofs`, one `Proof{entry, root}` per proof, at most `MOST_PROOFS` (32) | the function's body | holds, `root` with mach#5390 |
| tagged sides | `Metadata.proved`, bit `2p` for the first side of proof `p` and `2p + 1` for the second | the access's metadata record | holds |
| rooted sides | `Proof.root`, the position of the parameter a promise is of: an access through an address formed from it stands on the first side, and one through an address its walk holds apart from it on the second | the memory analysis, from the fresh analysis's walk | with mach#5390 |
| scope | dominance of `entry` | the memory analysis, which reads the cache's dominance | holds |
| resolved sides | `Place.proved`, the sides of proofs in scope at the access | the memory analysis, per query | holds |

A proof states one fact: **two accesses on its two sides, each in a block its entry dominates, touch no byte in common.** It has one kind, `apart`. A promise's proof states it of every pair where one of the two writes, since the promise lets two pointers read one byte. No reader draws anything from `no` for two reads: `conflicts` orders no pair that does not write, and `forward`, `dse` and `carry` ask of a write or ask for `must`. The vectoriser's `past` test states a lag, not apartness, and stays private to it, since no other reader needs a lag.

The sides live in the metadata record because the record is a value that every copy carries whole (`mirl.ir.metadata`). No side table is needed, so no pass that copies an instruction can leave a side table behind.

## The reader

The memory analysis is the only reader. When it forms the places of an instruction (`effect_of`), it keeps the tagged sides whose proof's entry dominates the instruction's block and puts them on each place (`Place.proved`). It adds each place's rooted sides by the place's own base, so the two places of a copy may stand on different sides: the first side of a promise's proof where the base is a value formed from the parameter (the fresh analysis's walk from it reached it: `ptr.add`, member and element addresses, and loads of exactly its bytes from a slot one store wrote it to), the second where the base is a value the walk holds apart from it (one defined where no use that lets the parameter out reaches), a slot or a fresh object, which the call made after the parameter was given, or a symbol, which the promise holds apart whatever is let out. A base no rule follows, or a value neither formed from the parameter nor apart from it, stands on neither. A promise's entry is the function's entry block, which dominates every block, so it holds for the whole call. with mach#5390. `alias` then answers no for two places that stand on opposite sides of one proof (`metadata.opposed`). It reads nothing else from the proof, so `alias` stays constant time and never sees a block.

The memory analysis needs dominance (the `memory` row of the cache names it), so it drops whenever the graph changes. A proof whose entry is erased, or unreachable, holds nowhere, because nothing dominates through it.

Readers trust every side they see. No reader checks a back edge, a loop or a path. Soundness belongs to the writer.

## The writer's obligations

A pass that guards (jam, the versioning of a loop on its record's fields in `mirl.opt.fields`, a future one) writes a proof through `mirl.opt.overlap`. It states each proof as a `Claim`: the runs of bytes on each side, as numbers its guard forms, and the accesses those runs cover. `overlap.test` builds the guard's condition from every claim's runs, and `overlap.prove` records each claim as a proof and puts its accesses on the proof's sides. Both read the one record, so the test and the claim cannot drift apart. holds, with jam and `mirl.opt.fields` as writers.

1. **Coverage.** A writer puts a side on an access only where the guard's runs cover every byte that access touches **on every trip of every loop that holds both the proof's entry and the access**. A guard inside an outer loop proves only that trip's runs unless its runs cover every outer trip. So the writer either hoists the guard to the outermost loop where its runs are invariant, or computes runs over every trip of the loops around the entry, as jam does for the outer loop it fuses. A guard that can do neither emits no sides. This is what lets readers trust a side without knowing about back edges.

   The loops that hold the entry but not the guard, as the loop a guard enters, are covered by the runs themselves: the guard forms them once before the loop runs, over every trip of it. For the loops that hold the guard as well, `overlap.prove` checks the claim and records it only where **the runs of one side are the same on every trip of the outermost loop that holds the guard**. A run is the same on every trip where every value it is formed from is a constant, or stands outside that loop, or is a pure operation of the guard on such values. A load the guard makes counts as standing inside it. Then the guard's test on any trip holds that side's one run apart from the other side's run of that trip, and an access of the other side on another trip stood in that trip's run, which that trip's guard tested against the same run. So the claim covers every pair of trips. This is the invariant half of the rule applied to one side, and it is what holds matrix_lu's fused product: its stored row changes with each outer row, and the arrays it is tested against are whole globals. holds.
2. **Completeness of a pair.** Two accesses are held apart only by a proof they stand on opposite sides of. A writer that wants a store held apart from a load tags both.
3. **Entry.** The entry is the block the guard's taken edge enters, and the fast copy is reached only through it. The writer adds the proof only once its blocks are final, after any `body.rewind` that could reuse a block id. An entry at a loop's header covers that loop only until rotation, which leaves the old header as the latch and so dominating none of the body; a writer whose proof must outlive rotation enters the loop through a block of its own, as `mirl.opt.fields` does.
4. **Room.** A body holds at most 32 proofs. A writer that finds no room emits none and leaves the guard's copy unproven, which is sound.

### A promise's writers

5. **The promise's row.** `mirl.promise.PROMISE` gives each parameter the declaration promises apart its proof, rooted at the parameter and entered at the entry block, ahead of every other row, and leaves a body that holds the proof already as it is. The verifier refuses a rooted proof entered anywhere else, of a parameter the declaration does not promise apart, or of one another proof is of already, and a tag on a side of one. with mach#5390.
6. **The inliner carries a promise only where it holds.** A promise holds for one call. A callee that promises a parameter apart and does not state `always` is never expanded, as a callee that promises its result fresh is not, so the promise stays with its own body. An `always` callee expanded at a call **no loop of the caller holds** carries each promise as a new proof of the caller, entered at the caller's entry block and named by tags: each copied access whose places all stand on one rooted side in the callee stands on that side of the new proof, and every other copy on none. Only the copies carry its tags, so the code after the call, and before it, stands on no side of it. A call in a loop carries nothing: each trip is another call, and the promise of one call says nothing of an access of another, so a reader asking about the loop would hold apart what the promise does not. The entry block stands in no loop, so rule 1 asks nothing more of it. A caller with no room for the proofs carries none. with mach#5390.

### A pass that versions without a proof

`mirl.opt.held` versions a loop on per-store checks and writes no proof. Its checks run inside the loop, ahead of each store that may touch a value it holds, and a check holds its store apart from those values only on the path past it. No block dominates both that path and the reloads at the top of the trip, which are the accesses a proof would have to cover, so no entry meets rule 3, and a proof entered at the fast loop's own entry would put the store that hits on a side it does not stand on, against rule 1. The pass reads the held values from its guard itself, so the fast loop has no reload left for a reader to hold apart. It is the guard that can neither hoist nor cover, and it emits no sides, as rule 1 asks. Its fallback, the unchanged loop and the tails of each trip, is marked as every versioning pass's is (`mirl.opt.overlap.fall_back`).

The checks rest on the rule mirl#1306 states for every guard: each reload a checked address or run is formed from is checked or proved untouched. A store's address is computed on its own trip, so no run of the store's is formed from a value read at entry. Each run a check tests is a root's bytes, its root formed in the guard from values outside the loop and held reloads, and a held reload any store may touch is itself checked at that store. A store that would change a root, a bound, or an offset some address is formed from therefore leaves before it writes, and a held reload no store may touch keeps its entry value on every trip by the alias analysis that cleared it. `test/example/held.mirl` runs the shape of mirl#1306, a bound reloaded through an address the outer parameter forms and an offset the store's address is formed from, with the store growing the bound and then moving the offset.

## A promise's check

A build that asks for run-time checks (`Ground.checks`, mach's debug profile) runs `mirl.promise.CHECK` right after the promise's row, so the check reads exactly the sides the reader gives an optimising build. For each rooted proof it keeps the span from the lowest byte to the byte past the highest accessed so far through an address on the first side, in two slots of the frame, widened ahead of each such access, and ahead of each write through an address on the second side it traps where the bytes written meet the span. The trap is a bare `unreachable`, as mach's index and payload checks are. A write ahead of the first access of a byte through the parameter is not caught, nothing a callee writes is checked, and an access of no byte count it can read is not checked. The check reads the addresses as numbers, which lets the parameter out from its first access, so an optimising build that checks gains nothing from the promise. A build that does not check inserts nothing. with mach#5390.

## What other passes do with sides

| change | what happens to sides | status |
|---|---|---|
| copy within the function (`copy.region`, `builder.copy`): unroll copies, vector tails, unswitch versions | the copy keeps the sides. A copy inside the region is covered, since the proof covers every trip. A copy outside it is out of scope by dominance | holds |
| copy into another function (inlining) | the copy stands on no side, because a proof names its own body (`builder.copy`), except a promise the inliner carries (rule 6) | holds, the carried promise with mach#5390 |
| moving an instruction (licm, hoist, sink) | the sides stay on it. Moved above the entry, it is out of scope by dominance. Moved within the region, it stays covered | holds |
| changing an access's address operand to an equal value (cse, strength reduction, `replace`) | the sides stay, since the access touches the same bytes | holds |
| merging two equal accesses (cse) | the kept one keeps its own sides. If it carries one the dropped one did not, the dropped one was dominated by it and so lies in scope too | holds |
| making a new access (builder) | none. A pass never invents a side | holds |
| widening, splitting or merging accesses into a new one (vectoriser wide accesses, legalisation merges) | the new access stands on no side, unless its pass proves every byte it touches lies in the runs its sources stood in, and then it may give it their common sides | holds as none: builder-made accesses carry none |
| erasing the entry block | the proof holds nowhere, as above. Its slot in the table stays until the body is dropped | holds |
| taking the entry block back (`body.rewind`) | the proof's entry becomes none, since a block made after the rewind may take the id | holds |

## The verifier

A side must sit on an instruction whose row states a memory access, and must name a proof the body holds that is no promise's (`verify.secret.misproved`). A rooted proof is entered at the entry block and is of a parameter the declaration promises apart, one proof to a parameter (`verify.secret.misentered`). holds, the rooted rules with mach#5390.

## Text form

Proofs print in the IR text, so tests can state them. holds.

- `#[proofs(fast, _, param(0), carried(), ...)]` on a function names each proof in the table's order: a guard's by its entry block, `_` for a proof that holds nowhere, its entry erased or taken back, `param(k)` for the proof of the promise of parameter `k`, and `carried()` for a promise an expansion carried, entered at the entry block. The list is read once the body's blocks are made, since it names blocks the body defines after it.
- `#[param(0, apart)]` on a function is the declaration's promise, which the proof of `param(0)` stands for.
- `#[sides(a0, b2)]` on an access lists its sides: `a` for a proof's first side and `b` for its second, then the proof's place in the table.
- The verifier refuses a proof entered at a block the body does not hold, a side of a proof the table does not hold or of a promise's, and a promise's proof its declaration does not make. The text comparison reads both, so a round trip through `mirl fmt` keeps them.
