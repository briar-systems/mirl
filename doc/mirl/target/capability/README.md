[mirl](../../README.md) / [target](../README.md) / **capability**

# mirl.target.capability

the capability declarations a target states and the pipeline reads

every declaration's zero case is unstated, so a row left zeroed reads as
incomplete and never as an answer. a list that may rightly be empty sits
under a case of its own, so an empty list is a stated answer.

the handle kinds a target mints and the instruction sets its target ops name
are declared in `mirl.target.capability.handle` and
`mirl.target.capability.opset`, and whether a target states every declaration
is `mirl.target.capability.stated`'s answer

The directory's root module is [`mirl.target.capability`](../capability.md).

| Module | |
| :--- | :--- |
| [`handle`](handle.md) | the handle kinds a target mints: what each operand of a kind is, how a handle of it is bound, the rules its word operands keep together, and what a target must state of them |
| [`opset`](opset.md) | the instruction sets a target op may name: a target's catalog of them as rows of masc's set, what the ir knows an op as, what a target op of a row declares of memory, and what a target must state of them |
| [`stated`](stated.md) | whether a target states its declarations: `missing` names the first one of `Capabilities` left unstated or stated inconsistently, `unlaid` the same of its layout facts, and `conditions_within` and `data_within` refuse a condition naming an atom the target's catalog lacks |

