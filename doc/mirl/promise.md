[mirl](README.md) / **promise**

# mirl.promise

a parameter a function's declaration promises apart, mut or ref (`mirl.ir.function.Fact`, doc/analysis/proofs.md):
the row that records the promise as a proof of the body, and the row that checks it at run time

`PROMISE` gives each parameter the declaration promises apart, as a mut or ref parameter is too, a proof of the body,
its root the parameter, so the memory analysis reads the promise as it reads a guard's proof. it runs ahead of every
other row, a legalisation, so every build reads the one record, and a body that holds the proof already is left as
it is.

`CHECK` runs where the build asks for run-time checks (`Ground.checks`), right after it, and checks each promise
against what the memory analysis holds of it, so a program the check passes keeps every fact the analysis gives an
optimising build. for each proof it keeps the span from the lowest to the highest byte accessed so far through an
address on the proof's first side, in two slots of the frame, widened ahead of each such access, and ahead of each
write through an address on its second side it traps where the bytes written share one with that span. a write
ahead of the first access of a byte through the parameter is not caught, and nothing a callee writes is checked,
since its accesses stand on no side of this body's proofs. the check reads the addresses as numbers, so the analysis
holds the parameter let out from the first access on, and an optimising build that checks gains nothing from the
promise. a target whose addresses are not numbers is not checked.

a mut or ref parameter is checked further. on entry the call traps where it is nil. the bytes a ref parameter promises
are tested ahead of every write of the body that reaches past its private slots, whatever the write goes through, the
parameter itself included, and whether the body has read them yet or not. a write through the parameter past those
bytes is one the promise allows.
that the bytes a mut or ref parameter promises are readable or writable is not checked past nil

Source: [`src/promise.mach`](../../src/promise.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `PROMISE` | `Pass` | `Pass{...}` | the pass that lowers what a declaration promises of its pointers |
| `CHECK` | `Pass` | `Pass{...}` | the pass that adds the run-time checks of promises a build asks for |

