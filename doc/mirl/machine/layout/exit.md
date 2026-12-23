[mirl](../../README.md) / [machine](../README.md) / [layout](README.md) / **exit**

# mirl.machine.layout.exit

how a block's instructions leave it, read from their rows' control

a jump to a block is an instruction whose row jumps directly and whose
target operand is a block. whether it is conditional is the row's or the
rule its operands meet, so nothing here names an opcode. a rule that tests
an operand naming no register yet leaves it undecided, which is refused.

Source: [`src/machine/layout/exit.mach`](../../../../src/machine/layout/exit.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Error`](#error) | `tag` | why a layout step reading how blocks leave was refused |
| [`Exit`](#exit) | `rec` | a jump to a block |

| Functions | |
| :--- | :--- |
| [`exit_of`](#exit_of) | how instruction `i` of `f` jumps to a block, none when it does not |
| [`returns`](#returns) | whether instruction `i` of `f` returns, unconditionally |

---

## Types

### Error

```mach
pub tag Error: u8 {
    alloc:     std.allocator.Error;
    undecided: Undecided;
}
```

why a layout step reading how blocks leave was refused

| Case | Payload | |
| :--- | :--- | :--- |
| `alloc` | `std.allocator.Error` | the allocator refused storage |
| `undecided` | `Undecided` | an instruction whose control turns on an operand that names no register |

### Exit

```mach
pub rec Exit {
    at:          u32;
    block:       Block;
    conditional: bool;
}
```

a jump to a block

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `u32` | the operand position that names the block |
| `block` | `Block` | the block |
| `conditional` | `bool` | it jumps only when a condition holds, else control falls to the next instruction |

## Functions

### exit_of

```mach
pub fun exit_of(f: *Function, i: Instruction) res[opt[Exit], Undecided]
```

how instruction `i` of `f` jumps to a block, none when it does not

### returns

```mach
pub fun returns(f: *Function, i: Instruction) res[bool, Undecided]
```

whether instruction `i` of `f` returns, unconditionally

