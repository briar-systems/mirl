[mirl](../README.md) / [machine](README.md) / **wider**

# mirl.machine.wider

the wider row an instruction is written in when its registers lie past its row's ranges

masc states for a row the row of the same instruction, operands and timing
that reaches registers past its ranges (`masc.core.row.Row.wider`), as x86's
evex form of a vex row reaches xmm16 to xmm31. selection writes the row
before allocation and cannot know the registers, so a row whose wider row
the build admits is judged by it wherever a register lies past its own
ranges (`mirl.machine.constraint`), the allocator may place a value there,
and the encoding stage writes the instruction in the wider row
(`mirl.machine.encode`). the wider row's own operands, its optional ones
between the row's (masc.core.row.narrow_of), are left absent. its
requirement is its own and may hold more than the row's, as avx-512vl with
avx-512bw, and its encoding is its own, as evex scales a displacement by
its access, so nothing reads an instruction's encoding before that stage.

nothing here names a set: the pairing is the set's rows, read as data.

Source: [`src/machine/wider.mach`](../../../src/machine/wider.mach)

| Functions | |
| :--- | :--- |
| [`held`](#held) | whether the build `ctx` admits the wider row of `r`, false for a row of none |
| [`position`](#position) | the position of the wider row of `r` that operand `p` of `r` takes, none for a row of none |
| [`values`](#values) | the values of an instruction of `r` at the positions of its wider row, written to `out`, which holds mo.MAX_OPERANDS, none at the wider row's own operands |
| [`operands`](#operands) | the operands of an instruction of `r` at the positions of its wider row, written to `out`, which holds mo.MAX_OPERANDS, absent at the wider row's own operands |

---

## Functions

### held

```mach
pub fun held(ctx: *masc.core.state.Context, r: *masc.core.row.Row) bool
```

whether the build `ctx` admits the wider row of `r`, false for a row of none

### position

```mach
pub fun position(r: *masc.core.row.Row, p: u32) opt[u32]
```

the position of the wider row of `r` that operand `p` of `r` takes, none for a row of none

### values

```mach
pub fun values(r: *masc.core.row.Row, given: masc.core.operand.Values, out: *masc.core.operand.Value) masc.core.operand.Values
```

the values of an instruction of `r` at the positions of its wider row, written to `out`, which holds
mo.MAX_OPERANDS, none at the wider row's own operands

### operands

```mach
pub fun operands(r: *masc.core.row.Row, given: Slice[Operand], out: *Operand) Slice[Operand]
```

the operands of an instruction of `r` at the positions of its wider row, written to `out`, which holds
mo.MAX_OPERANDS, absent at the wider row's own operands

