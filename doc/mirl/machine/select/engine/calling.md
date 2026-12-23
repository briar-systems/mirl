[mirl](../../../README.md) / [machine](../../README.md) / [select](../README.md) / [engine](README.md) / **calling**

# mirl.machine.select.engine.calling

placing the values of calls, returns and the entry where the abi put them, and reading them from there

Source: [`src/machine/select/engine/calling.mach`](../../../../../src/machine/select/engine/calling.mach)

Uses types from [`mirl.ir.id`](../../../ir/id.md).

| Functions | |
| :--- | :--- |
| [`lower_placed`](#lower_placed) | lower a call or a return in piece form: its pieces to their places, the rule's form, the registers the transfer reads and writes, and the results out of their registers |
| [`enter`](#enter) | take an entry's parameters from their places, at the head of its block |
| [`sequence`](#sequence) | emit one parallel copy into block `b`, the moves in `st.moves` |

---

## Functions

### lower_placed

```mach
pub fun lower_placed(st: *State, b: u32, c: *Choice, r: *Rule, places: Slice[Placed], md: Metadata, declassifies: bool, jumps: bool) err[*Error]
```

lower a call or a return in piece form: its pieces to their places, the
rule's form, the registers the transfer reads and writes, and the results
out of their registers. a call that `jumps` is a tail call by a tail rule
(`tail_rule`), whose jump reads its arguments where the call would, and
which leaves the function with no results to take

### enter

```mach
pub fun enter(st: *State, b: u32) err[*Error]
```

take an entry's parameters from their places, at the head of its block

### sequence

```mach
pub fun sequence(st: *State, b: u32, user: mirl.ir.id.Instruction, md: Metadata) err[*Error]
```

emit one parallel copy into block `b`, the moves in `st.moves`

a destination is written only once no other move still reads it, and a
cycle is broken by saving one destination's value in a temporary first.
a constant reads no register, so constants are materialised last.

