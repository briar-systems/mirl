[mirl](../README.md) / **transform**

# mirl.transform

| Module | |
| :--- | :--- |
| [`aggregate`](aggregate.md) | size limits for aggregate decomposition |
| [`demand`](demand.md) | the bits of an operand a reader's result takes, given the bits taken of that result |
| [`described`](described.md) | keeping a variable described when what held it goes |
| [`emit`](emit.md) | emit replacement instructions with the original source and value metadata |
| [`handover`](handover.md) | transfer of aggregate ownership through a slot |
| [`helper`](helper.md) | cost queries for helper expansion |
| [`moves`](moves.md) | select widths for copies and fills |
| [`narrow`](narrow.md) | available arithmetic widths and required promotions |
| [`number`](number.md) | convert between IR constants and fold values |
| [`overlap`](overlap.md) | emit overlap checks and publish only proofs that cover all iterations |
| [`packs`](packs.md) | what the target's vector units pack for a function: the questions the vector legalisation asks of each run it packs, asked ahead of it by a pass that forms a vector operation, so nothing it forms is split back into lanes |
| [`pool`](pool.md) | target decisions for pooled constants |
| [`preheader`](preheader.md) | collect incoming edges and form a single loop preheader |
| [`promote`](promote.md) | shared slot promotion and expansion cost (doc/analysis/promotion.md) |
| [`ranges`](ranges.md) | memory range ordering |
| [`reach`](reach.md) | the bytes an access of a nest of two loops may touch over every trip of the outer one, as a run a guard ahead of the nest tests (`mirl.transform.overlap`) |
| [`readers`](readers.md) | the functions of a module that read a constant |
| [`reduction`](reduction.md) | the reductions a loop may regroup: an operation combining a value it carries with one other value, whose partial results may be kept apart, each starting at the operation's identity, and combined once the loop is done |
| [`region`](region.md) | track cloned blocks and route live values through loop exits |
| [`rotate`](rotate.md) | native rotate support |
| [`scalar`](scalar.md) | a scalar taken as another scalar of the same bits: which types are, and the conversion between two |
| [`slots`](slots.md) | a stack slot a rewrite passes a value through |
| [`stepping`](stepping.md) | put a stepping parameter beside one a loop's header holds |
| [`trip`](trip.md) | trip bounds for increasing loops with a unit step |

