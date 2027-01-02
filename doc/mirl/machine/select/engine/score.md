[mirl](../../../README.md) / [machine](../../README.md) / [select](../README.md) / [engine](README.md) / **score**

# mirl.machine.select.engine.score

choosing the rule for one instruction: the cheapest match, by the rule's cost and then the moves it brings, and the
other forms of its cost allocation may take instead

Source: [`src/machine/select/engine/score.mach`](../../../../../src/machine/select/engine/score.mach)

Uses types from [`mirl.ir.id`](../../../ir/id.md).

| Functions | |
| :--- | :--- |
| [`choose`](#choose) | the least cost rule for an instruction whose pattern matches and guard holds, a rule whose root names a form ahead of the rest, and the first in table order among rules of one cost (`candidates`) |

---

## Functions

### choose

```mach
pub fun choose(st: *State, i: mirl.ir.id.Instruction) res[Choice, *Error]
```

the least cost rule for an instruction whose pattern matches and guard
holds, a rule whose root names a form ahead of the rest, and the first in
table order among rules of one cost (`candidates`). a rule that leaks
gives way to the next that does not, and is taken where every rule leaks, so
the timing check refuses it at the instruction. a rule that covers an idle
node (`idle`) is costed as though it consumed it, a saving it does not make, so
it gives way to the later rules that cover exactly its other nodes (`rest_of`)
and make no more instructions in all (`Idle.bound`), weighed by their moves as
any other. a rule that costs moves
beyond its own (`moves_of`) waits for a later rule of its cost, and gives way
to one whose moves are fewer, counting those for the instructions one
consumes and the other leaves (`left`). where the first rule that costs no
moves is one tied row, every later form of its cost that costs none and covers
the same instructions is gathered beside it, its choice naming them
(`tie_form`), so allocation picks the one whose tie saves the copy to where the
result is wanted (`mirl.machine.tie`)

