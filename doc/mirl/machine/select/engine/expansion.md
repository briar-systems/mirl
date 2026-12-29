[mirl](../../../README.md) / [machine](../../README.md) / [select](../README.md) / [engine](README.md) / **expansion**

# mirl.machine.select.engine.expansion

emitting a chosen rule: its guard, the registers its operands are read in, and its instructions

a value is read in a register by one function, `source_of`, which makes a constant or an address where it is read and
gives any other value's own register.

Source: [`src/machine/select/engine/expansion.mach`](../../../../../src/machine/select/engine/expansion.mach)

Uses types from [`mirl.ir.id`](../../../ir/id.md).

| Functions | |
| :--- | :--- |
| [`guard`](#guard) | whether a rule's guard holds of a match: its type tests, its orderings, the extensions its rows and its loops' rows require with its sources, the offset its expansion leaves to add, its hook and its order, in that order |
| [`formed`](#formed) | whether `v` is formed where it is read instead of held in a register of its own: a constant, or a stack slot's address |
| [`materialise`](#materialise) | materialise a constant into register `dest` by the least cost constant rule whose guard holds, or form a stack slot's address there |
| [`source_of`](#source_of) | the virtual register a value is read in: the one it is held in, or for a value formed where it is read a fresh one it is formed in first (`formed`) |
| [`words_address`](#words_address) | a variadic call under a row whose unnamed arguments are x64's words hands its callee the address of its first stack word in the row's address register, as arm64ec's x4 ("variadic calling convention") |
| [`callee_stack`](#callee_stack) | what a call's row asks of the caller's frame, whatever row that frame is under: the alignment it keeps at the call, noted for the frame (`called`), so a caller of a row keeping 16 realigns to call one of mach's own rows keeping 32 under avx, and home space the callee may write above its return address, as windows x64's 32 bytes, reserved at the start of the outgoing area, so a caller of mach's own convention calling a win64 function keeps the space the callee owns |
| [`expand`](#expand) | emit a rule's expansion into a block |

---

## Functions

### guard

```mach
pub fun guard(st: *State, r: *Rule, mt: *Match) res[bool, *Error]
```

whether a rule's guard holds of a match: its type tests, its orderings, the
extensions its rows and its loops' rows require with its sources, the offset
its expansion leaves to add, its hook and its order, in that order

### formed

```mach
pub fun formed(st: *State, v: mirl.ir.id.Value) bool
```

whether `v` is formed where it is read instead of held in a register of its own: a
constant, or a stack slot's address

### materialise

```mach
pub fun materialise(st: *State, b: u32, v: mirl.ir.id.Value, dest: u32, user: mirl.ir.id.Instruction, md: Metadata) err[*Error]
```

materialise a constant into register `dest` by the least cost constant rule whose guard holds,
or form a stack slot's address there

### source_of

```mach
pub fun source_of(st: *State, b: u32, v: mirl.ir.id.Value, user: mirl.ir.id.Instruction, md: Metadata) res[u32, *Error]
```

the virtual register a value is read in: the one it is held in, or for a value formed where it is read a fresh one
it is formed in first (`formed`)

| Parameter | |
| :--- | :--- |
| `st` | the selection |
| `b` | the block the value is formed in |
| `v` | the value |
| `user` | the instruction reading it, which a refusal names |
| `md` | the metadata of what forms it |
| **returns** | the register, or why the value could not be formed |

### words_address

```mach
pub fun words_address(st: *State, b: u32, d: *InstructionData, md: Metadata) err[*Error]
```

a variadic call under a row whose unnamed arguments are x64's words hands
its callee the address of its first stack word in the row's address
register, as arm64ec's x4 ("variadic calling convention"). no value of the
ir names that address, so it is the address of the call's outgoing area at
its start, taken just before the call

### callee_stack

```mach
pub fun callee_stack(st: *State, d: *InstructionData) err[*Error]
```

what a call's row asks of the caller's frame, whatever row that frame is
under: the alignment it keeps at the call, noted for the frame (`called`),
so a caller of a row keeping 16 realigns to call one of mach's own rows
keeping 32 under avx, and home space the callee may write above its return
address, as windows x64's 32 bytes, reserved at the start of the outgoing
area, so a caller of mach's own convention calling a win64 function keeps
the space the callee owns

### expand

```mach
pub fun expand(st: *State, b: u32, r: *Rule, mt: *Match, dest: u32, md: Metadata, declassifies: bool) err[*Error]
```

emit a rule's expansion into a block

| Parameter | |
| :--- | :--- |
| `st` | the selection |
| `b` | the block |
| `r` | the rule, whose guard holds of the match |
| `mt` | the match |
| `dest` | the register a materialisation rule builds into, NONE for any other |
| `md` | what each instruction carries |
| `declassifies` | whether the instructions that write the root's results make them public |
| **returns** | ok, or why an operand could not be read or placed, some of the expansion then standing in the block |

