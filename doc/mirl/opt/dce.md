[mirl](../README.md) / [opt](README.md) / **dce**

# mirl.opt.dce

dead code removal: blocks the entry cannot reach, then every instruction and
block parameter nothing live reads

an instruction may go when its opcode row states no effect on it: it is not a
terminator, writes no memory, traps never and is not volatile, so a kept
store or fill always stays where it is reached. a plain load's stated fault
does not count where its address is a frame slot moved by constant steps and
the bytes it reads lie inside the slot's bytes (`within`), which no access
faults on. a call may go as well when
its callee's declaration states it writes nothing, never traps and always
returns (`FunctionData.effects`). a marker of where a slot's storage begins
or ends (`slot.begin`, `slot.end`) stays where something else that stays
reads the slot's address and goes with the slot otherwise, as it says nothing
of any other byte. liveness grows from every other instruction that stays,
and a branch argument is read only when the parameter it is passed for is, so
parameters that only feed each other go together. a value binding record
never keeps code alive, since reading a value is no use of it. a record
reading a result that goes is salvaged as a step over the instruction's
operand when a step row names its opcode, and otherwise becomes unavailable
at its point, never dropped. the pass adds no branch and never reads a
secret, so it keeps constant time.

Source: [`src/opt/dce.mach`](../../../src/opt/dce.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `DCE` | `Pass` | `Pass{...}` | the pass: it can remove blocks and values |

