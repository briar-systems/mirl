[mirl](../../README.md) / [machine](../README.md) / [select](README.md) / **engine**

# mirl.machine.select.engine

the selection engine: ir functions into the machine form by a target's table

Source: [`src/machine/select/engine.mach`](../../../../src/machine/select/engine.mach)

Uses types from [`mirl.ir.id`](../../ir/id.md), [`mirl.machine.frame.code`](../frame/code.md).

| Functions | |
| :--- | :--- |
| [`select`](#select) | select an ir function into a new machine function |

---

## Functions

### select

```mach
pub fun select(s: *Selector, m: *Module, f: mirl.ir.id.Function, calls: *Calls, context: *masc.core.state.Context, own: *Registers, checked: bool, framing: *mirl.machine.frame.code.Admitted) res[Selected, Error]
```

select an ir function into a new machine function

| Parameter | |
| :--- | :--- |
| `s` | the selector |
| `m` | the module |
| `f` | the function, which has a body |
| `calls` | what its calls state to the allocator |
| `context` | the context it is selected under, which admits its rows and reads its inline assembly: the selector's, or one its extensions past the build's widen it to over the same register file, nil for a selection with none |
| `own` | the registers of the convention row the function is under, which its entry, returns and inline assembly read, nil for a selection with no convention row |
| `checked` | whether the machine function checks each instruction against its row as it is appended, as a checked compilation does |
| `framing` | the frame code bound to `context` |
| **returns** | the machine function and the clobbers of its calls, or why selection refused, with nothing left made |

## Forwards

| Name | Kind | From | |
| :--- | :--- | :--- | :--- |
| `Offence` | `rec` | [`mirl.machine.select.engine.api.Offence`](engine/api.md#offence) | a table that breaks the schema |
| `NO_NODES` | `val` | [`mirl.machine.select.engine.api.NO_NODES`](engine/api.md#constants) | what a table breaks, as `Offence.what` words it |
| `TOO_MANY` | `val` | [`mirl.machine.select.engine.api.TOO_MANY`](engine/api.md#constants) |  |
| `UNKNOWN_IR` | `val` | [`mirl.machine.select.engine.api.UNKNOWN_IR`](engine/api.md#constants) |  |
| `LATER_PARENT` | `val` | [`mirl.machine.select.engine.api.LATER_PARENT`](engine/api.md#constants) |  |
| `NO_OPERAND` | `val` | [`mirl.machine.select.engine.api.NO_OPERAND`](engine/api.md#constants) |  |
| `TWICE` | `val` | [`mirl.machine.select.engine.api.TWICE`](engine/api.md#constants) |  |
| `AMONG` | `val` | [`mirl.machine.select.engine.api.AMONG`](engine/api.md#constants) |  |
| `UNFORMED` | `val` | [`mirl.machine.select.engine.api.UNFORMED`](engine/api.md#constants) |  |
| `NO_EXPANSION` | `val` | [`mirl.machine.select.engine.api.NO_EXPANSION`](engine/api.md#constants) |  |
| `WIDE` | `val` | [`mirl.machine.select.engine.api.WIDE`](engine/api.md#constants) |  |
| `UNKNOWN_NODE` | `val` | [`mirl.machine.select.engine.api.UNKNOWN_NODE`](engine/api.md#constants) |  |
| `COVERED_VALUE` | `val` | [`mirl.machine.select.engine.api.COVERED_VALUE`](engine/api.md#constants) |  |
| `NO_SUBJECT` | `val` | [`mirl.machine.select.engine.api.NO_SUBJECT`](engine/api.md#constants) |  |
| `UNSTATED` | `val` | [`mirl.machine.select.engine.api.UNSTATED`](engine/api.md#constants) |  |
| `TEMPORARY` | `val` | [`mirl.machine.select.engine.api.TEMPORARY`](engine/api.md#constants) |  |
| `JUMP` | `val` | [`mirl.machine.select.engine.api.JUMP`](engine/api.md#constants) |  |
| `UNKNOWN_CLASS` | `val` | [`mirl.machine.select.engine.api.UNKNOWN_CLASS`](engine/api.md#constants) |  |
| `LATER_PARTNER` | `val` | [`mirl.machine.select.engine.api.LATER_PARTNER`](engine/api.md#constants) |  |
| `UNCARRIED` | `val` | [`mirl.machine.select.engine.api.UNCARRIED`](engine/api.md#constants) |  |
| `UNORDERED` | `val` | [`mirl.machine.select.engine.api.UNORDERED`](engine/api.md#constants) |  |
| `UNCONVENED` | `val` | [`mirl.machine.select.engine.api.UNCONVENED`](engine/api.md#constants) |  |
| `IMPLIED` | `val` | [`mirl.machine.select.engine.api.IMPLIED`](engine/api.md#constants) |  |
| `UNROWED` | `val` | [`mirl.machine.select.engine.api.UNROWED`](engine/api.md#constants) |  |
| `UNDESCRIBED` | `val` | [`mirl.machine.select.engine.api.UNDESCRIBED`](engine/api.md#constants) |  |
| `POLICY` | `val` | [`mirl.machine.select.engine.api.POLICY`](engine/api.md#constants) |  |
| `UNREAD_HOLD` | `val` | [`mirl.machine.select.engine.api.UNREAD_HOLD`](engine/api.md#constants) |  |
| `STATELESS` | `val` | [`mirl.machine.select.engine.api.STATELESS`](engine/api.md#constants) |  |
| `TWO_BASES` | `val` | [`mirl.machine.select.engine.api.TWO_BASES`](engine/api.md#constants) |  |
| `TWO_INDEXES` | `val` | [`mirl.machine.select.engine.api.TWO_INDEXES`](engine/api.md#constants) |  |
| `FRAMELESS` | `val` | [`mirl.machine.select.engine.api.FRAMELESS`](engine/api.md#constants) |  |
| `TWO_SYMBOLS` | `val` | [`mirl.machine.select.engine.api.TWO_SYMBOLS`](engine/api.md#constants) |  |
| `UNMADE` | `val` | [`mirl.machine.select.engine.api.UNMADE`](engine/api.md#constants) |  |
| `TABLELESS` | `val` | [`mirl.machine.select.engine.api.TABLELESS`](engine/api.md#constants) |  |
| `OFFSET_SYMBOL` | `val` | [`mirl.machine.select.engine.api.OFFSET_SYMBOL`](engine/api.md#constants) |  |
| `DATUM` | `val` | [`mirl.machine.select.engine.api.DATUM`](engine/api.md#constants) |  |
| `LANDING` | `val` | [`mirl.machine.select.engine.api.LANDING`](engine/api.md#constants) |  |
| `HOT` | `val` | [`mirl.machine.select.engine.api.HOT`](engine/api.md#constants) |  |
| `UNFRAMED` | `val` | [`mirl.machine.select.engine.api.UNFRAMED`](engine/api.md#constants) |  |
| `UNMARKED` | `val` | [`mirl.machine.select.engine.api.UNMARKED`](engine/api.md#constants) |  |
| `COPYING` | `val` | [`mirl.machine.select.engine.api.COPYING`](engine/api.md#constants) |  |
| `SPLIT_MARK` | `val` | [`mirl.machine.select.engine.api.SPLIT_MARK`](engine/api.md#constants) |  |
| `Breached` | `rec` | [`mirl.machine.select.engine.api.Breached`](engine/api.md#breached) | a rule whose loop breaks the constraint its body keeps |
| `Operation` | `tag` | [`mirl.machine.select.engine.api.Operation`](engine/api.md#operation) | what selection was asked to select |
| `Unmatched` | `rec` | [`mirl.machine.select.engine.api.Unmatched`](engine/api.md#unmatched) | an operation no rule matches, a missing rule or a missing legalisation |
| `Error` | `tag` | [`mirl.machine.select.engine.api.Error`](engine/api.md#error) | why selection refused |
| `refused_at` | `fun` | [`mirl.machine.select.engine.api.refused_at`](engine/api.md#refused_at) | the ir instruction a refusal names, none for one that names none |
| `Switched` | `rec` | [`mirl.machine.select.engine.api.Switched`](engine/api.md#switched) | a timing switch opcode selection refused to place |
| `Undecided` | `rec` | [`mirl.machine.select.engine.api.Undecided`](engine/api.md#undecided) | a machine instruction selection made whose transfer is undecided |
| `Assembled` | `rec` | [`mirl.machine.select.engine.api.Assembled`](engine/api.md#assembled) | an inline assembly item selection refused |
| `Calls` | `rec` | [`mirl.machine.select.engine.api.Calls`](engine/api.md#calls) | what call lowering states to the register allocator |
| `Selected` | `rec` | [`mirl.machine.select.engine.api.Selected`](engine/api.md#selected) | a selected function and the clobbers its calls state |
| `clobbers_of` | `fun` | [`mirl.machine.select.engine.api.clobbers_of`](engine/api.md#clobbers_of) | the clobbers a selected function's calls state |
| `selected_dnit` | `fun` | [`mirl.machine.select.engine.api.selected_dnit`](engine/api.md#selected_dnit) | give back a selected function |
| `Index` | `rec` | [`mirl.machine.select.engine.api.Index`](engine/api.md#index) | a table made ready for one target and instruction set, checked against the schema once per build and read by the selector of every module the build compiles |
| `Selector` | `rec` | [`mirl.machine.select.engine.api.Selector`](engine/api.md#selector) | the selection of one module over a build's index |
| `index` | `fun` | [`mirl.machine.select.engine.validate.index`](engine/validate.md#index) | make a record's table ready for a target, checking it against the schema, once per build |
| `index_dnit` | `fun` | [`mirl.machine.select.engine.validate.index_dnit`](engine/validate.md#index_dnit) | give back an index, once no selector over it is left |
| `init` | `fun` | [`mirl.machine.select.engine.api.init`](engine/api.md#init) | open the selection of one module over a build's index |
| `dnit` | `fun` | [`mirl.machine.select.engine.api.dnit`](engine/api.md#dnit) | give back what a selector holds of its own, leaving the index |

