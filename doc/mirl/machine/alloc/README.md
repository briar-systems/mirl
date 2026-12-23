[mirl](../../README.md) / [machine](../README.md) / **alloc**

# mirl.machine.alloc

| Module | |
| :--- | :--- |
| [`allocate`](allocate.md) | linear scan register allocation of a machine function |
| [`allowed`](allowed.md) | the locations a target lets the allocator assign |
| [`check`](check.md) | the allocation checker: a proof that a rewritten function is its virtual form under an assignment that holds |
| [`contents`](contents.md) | the contents proof: every value an allocated form reads is in its place when it is read, by a rule of its own |
| [`live`](live.md) | liveness and the live intervals a register allocator reads |
| [`location`](location.md) | the locations an allocator assigns, numbered once per target, and the storage they share |
| [`plan`](plan.md) | what the rounds of allocation have decided about the input function |
| [`remade`](remade.md) | the values a function forms from a frame slot's address and constants alone, or from constants alone |
| [`rewrite`](rewrite.md) | the rewrite of a virtual form under an assignment: every virtual register an operand names becomes the location assigned to it, or the register of the view its position takes within that location, the first member of a tuple at a position admitting its members alone, and a member operand the register of that member of the tuple's location |
| [`scan`](scan.md) | the linear scan of one round of the allocator over the live intervals of its virtual form (`mirl.machine.alloc.allocate` runs the rounds): `run` gives each bundle of virtual registers a location, or reports what the next round's form must change, the spills and the halves given a value of their own |
| [`spill`](spill.md) | the virtual form one round allocates, built from the input function and the plan: the reload pieces, the spills and the copies that give an operand half a value of its own |
| [`stored`](stored.md) | the frame slots a function keeps its address in, the bytes of them its instructions write, and the values a store of the input leaves in one that still holds them wherever they are reloaded |
| [`value`](value.md) | the value map: the copies, spills and reloads of an allocated virtual form whose destination already holds what they move, which an optimised compilation leaves out |

| Directory | |
| :--- | :--- |
| [`scan/`](scan/README.md) | the linear scan of one round of the allocator over the live intervals of its virtual form (`mirl.machine.alloc.allocate` runs the rounds): `run` gives each bundle of virtual registers a location, or reports what the next round's form must change, the spills and the halves given a value of their own |

