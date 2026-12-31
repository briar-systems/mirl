# Forwarding a private array between loops

`mirl.opt.fusion` runs after idle loop removal and before vectorisation. Where one loop fills a private array of scalars or unpadded records field by field and the next reduces those fields in order, the reduction can take each stored value directly at the stores. Fusion forwards every matched consumer load to its producer field store, relocates the consumer's lane operations before the last producer store, and removes the stores and their producer-side address tree together. It splices the plain jumps along the producer's straight path back to the test, including those left by discharged bounds checks. That leaves the joined loop ready to serve as the reduction for an earlier producer. Each pair must pass the same checks. Dead code removal then takes the unused slot markers and allocation. The vectoriser sees a single loop and no dependence through the array.

## Which values reach the fold

`mirl.pass.analysis.overwrite.producer` proves that the first loop writes every byte of the slot on normal exit through one or more disjoint scalar field stores covering `[0, stride)` with no overlap or gap. Fusion also walks every address derived from the slot. Apart from direct lifetime markers on the slot, it accepts only address trees in the producer ending in matched field stores and address trees in the consumer ending in matched field loads. A fill that dead store elimination did not remove, a later read, an uninitialized field, a padded gap or an escaping address keeps the loops separate.

The producer exits directly into the consumer or through an empty jump. Both loops count from zero by one to the same fixed bound along plain straight paths. Each consumer load reads the same slot, stride, exact field offset and size, and exact scalar type as a producer field store, with no other exit or read. Only the final accumulator can be used outside the consumer. Thus every field read on trip `i` sees exactly the bits written to that field on trip `i`, including when integer arithmetic wraps.

## Which operations move

In either loop a lane can combine with another lane value, an integer constant or a public scalar defined outside that loop. A scalar from outside the consumer is already available at the producer stores. No value defined by the producer can be used outside it, and the optional jump between loops defines nothing. Only the use moves, not the instruction that computed the scalar.

The producer still reads its inputs in order. What moves ahead of later reads is a short chain of total, nontrapping same-width integer operations (`add`, `sub`, `mul`, `and`, `or`, `xor`, `min`, `max`, `shl`, `shr.u`, `shr.s`, `not`, `neg`) ending in a regroupable reduction update. These have no visible effect if a later producer read traps. The accumulator starts with the same constant and updates in the same order. The pass adds it to the producer header, forwards each consumer load to its matched producer field store, moves the consumer chain before the last producer store, removes the stores and their producer address tree and bypasses the old consumer. It reads the loop analyses again before considering another pair.

The pass declines kept or volatile accesses and secret values. Debug records and bindings never decide: the edits move each record with its value, or leave its variable without a location. It skips functions requiring constant time.

## When to join

The cost check asks for at least one unit-stride input stream (up to four loads), a short producer and a common native vector width for the lane type that divides the trip count. It requires packed splats and a packed reduction. At that width it prices every remaining producer and consumer operation (using target shift forms for invariant shift counts) without the array stores and reloads, and requires the joined packed cost to beat the joined scalar cost. This is an estimate, not a commitment by the vectoriser to select that width.
