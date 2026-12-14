# Proofs

A versioning guard tests at run time that two runs of bytes share none, and enters a copy of a loop where they don't. A proof is the record of what that test established. It is written so the memory analysis (`mirl.pass.analysis.memory`) can answer from it, and every pass that asks `alias`, `conflicts`, `effect_of` or `invariant_load` gains without a change of its own: `forward`, `dse`, `licm`, `cse`, `carry`, `jam` and the vectoriser. This document is the contract between the passes that write proofs, the passes that copy, move or erase accesses, and the analysis that reads them. Where it and the code disagree, one of them is wrong.

Each clause carries its status. **holds** is true of the branch that lands #1169. **with #N** is the contract that issue's change lands.

## The record

| part | where | owner | status |
|---|---|---|---|
| proof table | `Body.proofs`, one `Proof{entry}` per proof, at most `MOST_PROOFS` (32) | the function's body | holds |
| sides | `Metadata.proved`, bit `2p` for the first side of proof `p` and `2p + 1` for the second | the access's metadata record | holds |
| scope | dominance of `entry` | the memory analysis, which reads the cache's dominance | holds |
| resolved sides | `Place.proved`, the sides of proofs in scope at the access | the memory analysis, per query | holds |

A proof states one fact: **two accesses on its two sides, each in a block its entry dominates, touch no byte in common.** It has one kind, `apart`. The vectoriser's `past` test states a lag, not apartness, and stays private to it, since no other reader needs a lag.

The sides live in the metadata record because the record is a value that every copy carries whole (`mirl.ir.metadata`). No side table is needed, so no pass that copies an instruction can leave a side table behind.

## The reader

The memory analysis is the only reader. When it forms the places of an instruction (`effect_of`), it keeps the sides whose proof's entry dominates the instruction's block and puts them on each place (`Place.proved`). `alias` then answers no for two places that stand on opposite sides of one proof (`metadata.opposed`). It reads nothing else from the proof, so `alias` stays constant time and never sees a block.

The memory analysis needs dominance (the `memory` row of the cache names it), so it drops whenever the graph changes. A proof whose entry is erased, or unreachable, holds nowhere, because nothing dominates through it.

Readers trust every side they see. No reader checks a back edge, a loop or a path. Soundness belongs to the writer.

## The writer's obligations

A pass that guards (jam, the loop overlap check of #1169's follow-up, a future one) writes a proof through one helper in `mirl.opt.overlap`, which builds the test and records the proof together, so the test and the claim cannot drift apart. with #1169's writers.

1. **Coverage.** A writer puts a side on an access only where the guard's runs cover every byte that access touches **on every trip of every loop that holds both the proof's entry and the access**. A guard inside an outer loop proves only that trip's runs unless its runs cover every outer trip. So the writer either hoists the guard to the outermost loop where its runs are invariant, or computes runs over every trip of the loops around the entry, as jam does for the outer loop it fuses. A guard that can do neither emits no sides. This is what lets readers trust a side without knowing about back edges.
2. **Completeness of a pair.** Two accesses are held apart only by a proof they stand on opposite sides of. A writer that wants a store held apart from a load tags both.
3. **Entry.** The entry is the block the guard's taken edge enters, and the fast copy is reached only through it. The writer adds the proof only once its blocks are final, after any `body.rewind` that could reuse a block id.
4. **Room.** A body holds at most 32 proofs. A writer that finds no room emits none and leaves the guard's copy unproven, which is sound.

## What other passes do with sides

| change | what happens to sides | status |
|---|---|---|
| copy within the function (`copy.region`, `builder.copy`): unroll copies, vector tails, unswitch versions | the copy keeps the sides. A copy inside the region is covered, since the proof covers every trip. A copy outside it is out of scope by dominance | holds |
| copy into another function (inlining) | the copy stands on no side, because a proof names its own body (`builder.copy`) | holds |
| moving an instruction (licm, hoist, sink) | the sides stay on it. Moved above the entry, it is out of scope by dominance. Moved within the region, it stays covered | holds |
| changing an access's address operand to an equal value (cse, strength reduction, `replace`) | the sides stay, since the access touches the same bytes | holds |
| merging two equal accesses (cse) | the kept one keeps its own sides. If it carries one the dropped one did not, the dropped one was dominated by it and so lies in scope too | holds |
| making a new access (builder) | none. A pass never invents a side | holds |
| widening, splitting or merging accesses into a new one (vectoriser wide accesses, legalisation merges) | the new access stands on no side, unless its pass proves every byte it touches lies in the runs its sources stood in, and then it may give it their common sides | holds as none: builder-made accesses carry none |
| erasing the entry block | the proof holds nowhere, as above. Its slot in the table stays until the body is dropped | holds |

## The verifier

A side must sit on an instruction whose row states a memory access, and must name a proof the body holds (`verify.secret.misproved`). holds.

## Text form

Proofs print in the IR text, so tests can state them: a `#[proofs(...)]` decorator on the function names each proof's entry block, and a `#[sides(...)]` decorator on an access lists its sides. with #1169.

## A second way to name a side

mach#5390's trusted alias promises would state apartness the author answers for, not a guard: a parameter, or a pointer held in a field, that no other access reaches for the call or the pointer's lifetime. Such a promise names its side by a root value, not by tags on accesses. Every access whose place has that root stands on the side, with the function's entry block as the proof's entry. The record grows by one field per proof, the root value of each side where a side is named that way, and the reader adds one clause: a place whose base is that root stands on the side. `alias` and the scope rule are unchanged.

This is documented and not built. The promises are parked (mach#5390), and the field promise is likely dropped, since the loop check covers its case soundly.
