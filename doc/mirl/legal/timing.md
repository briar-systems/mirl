[mirl](../README.md) / [legal](README.md) / **timing**

# mirl.legal.timing

the timing mode a constant-time function switches on around its own code

a soft or hard function of a build whose set states a switch of a mode a
function switches (`mirl.ct.switching`, `masc.core.switch`), as aarch64's
dit=on, runs its code with the mode on and leaves it as it found it on
every exit. the entry reads the mode's state into a saved word
(`timing.read`) and, where the bits the switch's mask names are not the
ones it holds while the mode is on, switches it on (`timing.set`) and
remembers that it did, and each return restores the state from the saved
word (`timing.restore`) where the entry switched it on. a function entered
with the mode on, as a constant-time caller leaves it, switches nothing, so
a call between constant-time functions makes no toggle. a call of a callee
it does not trust (`mirl.ct.contract.trusted`), as one reached through a
value that states no declaration it keeps, may return with the mode off, so
the function switches it on again right after each such call returns, where the
mode is held: always where the build guarantees the mode, else where the entry
found it available. where the build does not admit the rows of the switch's set steps (`mirl.ct.Switching`),
the entry first reads std's availability byte (`mirl.ct.AVAILABLE`) and
reads and switches nothing where it is 0, so the function runs anyway,
without the mode. the byte is one per image and seen from no other: the
module defines it, weak, hidden and zero, where it names none, so a strong
definition in the image, as std's runtime holds, stands for it. the module
also holds the probe that sets it (`mirl.ct.PROBE`) where the target states
one (`mirl.target.axis.Probe`), as its system lets user code read what the
processor reports. where the target says so the image holds the probe first
in its table of load-time functions, whatever the image is: a shared object,
whose loader runs the table, and an executable or a library linked into one,
whose start may be another toolchain's, which runs the table and never sets
the byte. std's program start sets the byte itself, runs no table and never
runs the probe there. the three switch opcodes name the
mode's state value, and selection places each from the rows the set's
switch states, so mirl states none of the switch's instructions.

the switch's rows need what their set steps require in the selection they
are read under, so a function whose build does not admit it names the
extensions of its first way of meeting it among its extensions
(`FunctionData.extensions`), which widens what selection admits for it
alone. a hard function's guarantee is read off the build's selection, never
the function's (`mirl.ct.check`).

the entry block's instructions move to a block of their own, which takes
whether the entry switched the mode, the saved word and whether the mode is
held as its parameters, and the entry keeps only the reads that decide it.
each untrusted call ends its block, which reaches the rest of it through the
switch where the mode is held. each `ret` moves to a block of its own, which
the block it stood in reaches through the restore where the parameter is set. the reads, the switches and the branches are on
public values, so the pass keeps constant time. it runs before every other
legalisation of the register family, so the helpers delivered after it,
which a constant-time caller calls with the mode already on, switch
nothing. it runs before the session that compiles the module opens, so the
widened extensions and the declared byte are there when it does.

a state value an instruction's use of an operand may depend on, that the
target's system does not establish where a thread starts and that code
switches, is switched the same way by its own pass (`STATES`,
`mirl.ct.establishable`), as aarch64's nep=off, under which a one-source
scalar float instruction does not read its destination. only a function
some instruction of whose body may select a row whose operand roles differ
between the build's value and the switch's, read off the build's selection
table (`mirl.machine.timing.shifts`, `may_select`), switches it: the entry
saves the state, sets the value where the state is not at it, and each
return restores it where the entry set it, and each untrusted call is
followed by the set again from the saved word. the set needs no
availability, as the rows of every such switch are in the build's
selection. the function names the value among its extensions, so its code
is selected, encoded and walked under it, and its own switch is the one
write of the register the value is held in the walk admits. the pass runs
after the helpers and the bridges are delivered, so a constant-time helper
switches the value for its own code where that code needs it. a hard
function switches it as a soft one does: the state the code is checked
under is the function's own doing in either mode, decided when it is
compiled.

Source: [`src/legal/timing.mach`](../../../src/legal/timing.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `TIMING` | `Pass` | `Pass{...}` | the pass that switches the timing mode around a constant-time function's code |
| `STATES` | `Lowering` | `Lowering{...}` | the pass that switches a state value the system does not establish around the code that needs it |

