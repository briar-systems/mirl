[mirl](../../../README.md) / [machine](../../README.md) / [select](../README.md) / **engine**

# mirl.machine.select.engine

the selection engine: ir functions into the machine form by a target's table

The directory's root module is [`mirl.machine.select.engine`](../engine.md).

| Module | |
| :--- | :--- |
| [`api`](api.md) | what a caller of selection holds: the index of a target's table, the selector over it, what one selection gives back and every reason one is refused for |
| [`assemble`](assemble.md) | making an inline assembly item as one machine instruction: its operands offered to masc, the block masc parsed placed at registers, slots and constants, and its results given back after it |
| [`base`](base.md) | what every part of the selection engine stands on: its state's release, its refusals, its vectors and the register an ir value is held in |
| [`binding`](binding.md) | settling where each operand of an inline assembly item is bound: what masc is offered for it, whether the registers the block leaves free suffice, and how a result is given back after the block |
| [`blocks`](blocks.md) | emitting the plan of a block, one instruction after the other, and the edges that leave it |
| [`calling`](calling.md) | placing the values of calls, returns and the entry where the abi put them, and reading them from there |
| [`choose`](choose.md) | choosing how each instruction of a block is made |
| [`coalesce`](coalesce.md) | coalescing block parameters before an edge's parallel assignment is ordered |
| [`edges`](edges.md) | making the edges that leave a block: the parallel copies of their arguments, the blocks those need, and the landings an indirect jump arrives at |
| [`emit`](emit.md) | appending machine instructions to a block, and making what they name: the virtual register of a value, the frame slot of an alloca or a placed piece, and the implicit locations of a call |
| [`expansion`](expansion.md) | emitting a chosen rule: its guard, the registers its operands are read in, and its instructions |
| [`inputs`](inputs.md) | reading what a rule's references name in its match: a value, the bits of a constant, a width, or an address and the offset left to add to it |
| [`metadata`](metadata.md) | carrying what the ir states beside its instructions into the machine form, its variables' locations above all, and refusing the accesses and naked bodies the target cannot make as stated |
| [`model`](model.md) | the records a selection keeps while it stands on one function |
| [`pattern`](pattern.md) | matching a rule's pattern to the instructions of a block |
| [`score`](score.md) | choosing the rule for one instruction: the cheapest match, by the rule's cost and then the moves it brings, and the other forms of its cost allocation may take instead |
| [`slots`](slots.md) | making the loads, stores, addresses and markers of stack slots, each as a pseudo that names its slot |
| [`staging`](staging.md) | judging the instructions of an expansion before they are made: which hold a secret, how many bits of a temporary they read, and which has an encoding that ties no operand |
| [`switching`](switching.md) | making a timing switch opcode, which no rule of a table makes, as the steps masc's set states for it |
| [`unread`](unread.md) | finding the instructions whose results nothing reads, before any is chosen for, so no code is made for them |
| [`validate`](validate.md) | checking a target's table once, as its index is made: every rule, loop, case, jump and landing against the schema of `mirl.machine.select.rule` |

