[mirl](../README.md) / [legal](README.md) / **merges**

# mirl.legal.merges

pointers and handles merged where paths join taken out, as spir-v's logical addressing without VariablePointers
chooses no pointer at run time and spir-v chooses no image or sampler at any

a logical pointer is a variable or an access chain into one, so a block parameter or a select of a pointer the
build's model holds no address for (`mirl.transform.promote.addressed`) has no representation unless the build carries
variable pointers (`mirl.target.basis.variable`). the optimiser merges pointers as it merges any value, as a store
past a loop that reuses the address the loop's test computed once unrolling copies that test, so this
legalisation, which runs once the optimiser is done, is the one owner of the rule.

a bound handle (`mirl.target.capability.handle.bound`) is an opaque object the shader interface binds, and an OpPhi
or an OpSelect gives none whatever pointers the build carries (spir-v 1.6, 2.16.1, universal validation rules), so a
merge of such handles is taken out the same way in every build. one is made by a load of the variable that binds it,
which nothing writes, so its load is one more step of its chain. what is said of a pointer below holds of a bound
handle.
a handle that is a value, as a cooperative matrix, is held in slots the program writes and may meet itself at a join,
so it is no merge here.

each merge is taken out by the first of these that holds:

- every pointer it takes is one value, or nothing reads it: the merge goes, its readers reading that value
- every pointer it takes is the same chain of steps (`ptr.member`, `ptr.index`, the `load` of a handle) from one
  root, differing only in indices: it carries each index that differs instead, as a parameter of the index's type
  where it is a parameter and a select of the indices where it is a select, and the chain is made again from the root
  where it stood. merges that pass one another's pointers on, as a parameter carried round a loop, are taken as one
  web. handles loaded from elements each named by a constant (`named_apart`) are taken so last, as an index chosen at
  run time asks more of the device than the program did
- a select whose pointers reach different variables or members, in a function that requires no constant time and
  on a public condition: its block branches on the condition to a block that takes the pointer as its parameter,
  which is then taken out as one
- a parameter whose pointers reach different variables or members, read within its block alone: the instructions
  of the block up to the last that reads it, or a pointer made from it, are copied onto each edge into the block
  but one, which keeps them, each copy reading the pointer its edge passes, and the rest of the block becomes a
  block of its own that each copy branches to, passing it what the rest reads of the copies

a merge none of them takes out is refused, named, with why it stays. its pointer, or one made from it, is read
past its block or passed on an edge, or pointers of different bases come round to it through a cycle or through
other merges, or the instructions that read it hold a call, a target op that reads no handle merged here, an
assembly block, a slot or another select of pointers, which are never copied onto each path, or it is a select no
branch may decide, in a function that requires constant time. a merge whose root is another merge waits for that one.

each round takes out the merges that stand alone, then one web, so every round leaves fewer merges than it found
and the walk ends. what it makes computes what the merges computed, each copy runs once on its path as the block
did, and a branch it makes decides on a public value of a function that requires no constant time, so it keeps
constant time.

Source: [`src/legal/merges.mach`](../../../src/legal/merges.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `POINTER_MERGES` | `Pass` | `Pass{...}` | the pass: it moves edges and takes unreached blocks out of the graph |

