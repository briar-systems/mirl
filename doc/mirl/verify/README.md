[mirl](../README.md) / **verify**

# mirl.verify

| Module | |
| :--- | :--- |
| [`body`](body.md) | the rules over the shape of each body: what it names, how its blocks end, and its edges |
| [`call`](call.md) | the rule on calls: a call states the signature its callee declares |
| [`control`](control.md) | the structured control rule: past legalisation on a target that declares structured control, every function is the tree of regions its structure analysis holds, and the tree keeps the rules of structured control |
| [`cursor`](cursor.md) | the walk the rules share: the bodies a run walks, the live blocks of a body, and the instructions a block lists, in their orders |
| [`debug`](debug.md) | the debug rule: every location, scope and binding an instruction carries names a live entry of the module's debug table, and every global's debug variable is one of its bindings, with no parameter position and in no scope, and every function's description one of its own |
| [`failure`](failure.md) | the verifier's refusals: the rule a module broke, where, and why |
| [`flow`](flow.md) | the ssa rule: every use is dominated by its definition, and the binding rule: every value binding record stands at a point of its block and reads a value that dominates that point |
| [`module`](module.md) | the rules over a module's own tables: its target, types, constants, globals, attributes, linkage and placement |
| [`secret`](secret.md) | the secrecy of memory: what a global states of its secret bytes, and what an access states it reads |
| [`storage`](storage.md) | the storage rule: every `slot.begin` and `slot.end` names an alloca of its function, on every path from the entry a slot's markers alternate, a begin where the slot is begun on no path and an end where it is begun on every path, and every access through a slot's address, and every use that lets it out, stands where the slot is begun on every path |
| [`table`](table.md) | the rule table and the verifier that walks it |
| [`typing`](typing.md) | the rules the opcode rows state: each instruction's typing and its results' secrecy |

