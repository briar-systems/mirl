[mirl](../../../README.md) / [target](../../README.md) / [register](../README.md) / [riscv](README.md) / **rules**

# mirl.target.register.riscv.rules

the RISC-V selection table: rules, constants and the classes that hold values

every instruction is a row of masc's catalog and every class a class of its
register file, each named by the handle masc publishes for it. a rule is an
ir pattern, a guard, an expansion and a cost. nothing here names an
architecture: the width of the register and the extensions a row needs are
read from the target's declarations and masc's admission of the row.

a cost is two for each instruction an expansion emits, with a multiply
counting three and a divide twelve. it is less by one for each instruction
the pattern covers, which a rule of its own would have emitted, and by one
when the rule takes its constant operand as an immediate, which saves the
register that would hold it. so a rule that covers more costs less than the
rules for the pieces, and no choice rests on the order of rows.

a comparison's result is 0 or 1 in the whole register, as slt and the float
compares write it, so its zero extension, and one of that, is the value as
it stands (mirl.machine.select.match.clean). every other integer is held sign
extended from its top bit, as the word instructions leave an i32 and a
truncation's sext writes a narrower one, so a value of 32 bits or fewer is
spilled as its low word, which lw restores sign extended (`rule.Hold.signing`).

the vector rules, the v extension's, are in mirl.target.register.riscv.lanes,
each setting the vector length and vtype it runs at itself.

a call's return address and the argument and result registers of the
runtime call a thread-local access makes are read from the target's
convention row through a source, so no rule names x1 or x10.

a compare and exchange of two words is Zacas's amocas.d at rv32 and amocas.q
at rv64 on two pairs of the xp class, an even register and the next. masc
states the class in order of significance, the even register holding the
low word (zacas.adoc), so one parallel copy writes the expected words into
the members of one pair and one the desired words into the other, and one
takes the words found out of the first after the swap. the wide
legalisation makes one only under Zacas, which the rows require.

Source: [`src/target/register/riscv/rules.mach`](../../../../../src/target/register/riscv/rules.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `TABLE` | `Table` | `Table{...}` | riscv's selection table |

