# Forwarding a private array between loops

`mirl.opt.fusion` runs after idle loop removal and before vectorisation. Where one loop fills a private array and the next reduces it, the reduction can take each value directly at the store. Fusion removes the store and its single-use address together. It splices the plain jumps along the producer's straight path back to the test, including those left by discharged bounds checks. That leaves the joined loop ready to serve as the reduction for an earlier producer. Each pair must pass the same checks. Dead code removal then takes the unused slot markers and allocation. The vectoriser sees a single loop and no dependence through the array.

## Which values reach the fold

`mirl.pass.analysis.overwrite.producer` proves that the first loop writes the whole slot on normal exit. Fusion also checks every use of the slot. Apart from lifetime markers it accepts only the two indexed addresses, each used by its one access. A fill that dead store elimination did not remove, a later read or an escaping address keeps the loops separate.

The producer exits directly into the consumer or through an empty jump. Both loops count from zero by one to the same fixed bound. The consumer reads the same element type at the same index, with no other exit or read. Only the final accumulator can be used outside it. Thus the value read on trip `i` is exactly the value written on trip `i`, including when integer arithmetic wraps.

## Which operations move

In either loop a lane can combine with an integer constant or a public scalar defined outside that loop. A scalar from outside the consumer is already available at the producer store. No value defined by the producer can be used outside it, and the optional jump between loops defines nothing. Only the use moves, not the instruction that computed the scalar.

The producer still reads its input in order. What moves ahead of later reads is a short chain of nontrapping integer operations and a reduction update. These have no visible effect if a later producer read traps. The accumulator starts with the same constant and updates in the same order. The pass adds it to the producer header, moves the chain to the store, removes the store and bypasses the old consumer. It reads the loop analyses again before considering another pair.

The pass declines kept or volatile accesses, secret values and debug bindings on the affected values. It skips functions requiring constant time.

## When to join

The cost check asks for a single input stream, a short producer and a common native vector width that divides the trip count. It requires packed splats and a packed reduction. At that width it prices each loop's remaining work separately, without the array store and reload. Both must still cost less packed than lane by lane. This is an estimate, not a commitment by the vectoriser to select that width.
