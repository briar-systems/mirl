[mirl](../../../README.md) / [target](../../README.md) / [register](../README.md) / [aarch64](README.md) / **rules**

# mirl.target.register.aarch64.rules

the aarch64 selection table: rules, constants and the classes that hold values

every instruction is a row of masc's catalog and every class a class of its
register file, each named by the handle masc publishes for it. a rule is an
ir pattern, a guard, an expansion and a cost. the extensions a row needs are
masc's admission of it, so an lse, cssc or sve rule is passed over on a build
without the extension and the rule after it in cost is chosen.

an integer or pointer is held in an x register and a word computes in its w
view, which the allocator names through the view of the x virtual. a narrow
integer's bits above its width are unspecified, so every reader that needs
them extends, and a condition is 0 or 1. a write of a w view zeroes the bits
above it and no rule reads those bits of a value of 32 bits or fewer but as
zeros, so such a value is spilled as its w view, a 32-bit ldr restoring it
(`rule.Hold.zeroing`). a comparison's result is 0 or 1 in
the whole register, as cset writes it, so its zero extension, and one of
that, is the value as it stands (mirl.machine.select.match.clean). a float
of either width and a vector are held in a v register, a scalar row naming
its s or d view. the flags are written and read within one expansion, never
held.

a load or store of a scalar, or of a vector of 4, 8 or 16 bytes, at a base
plus a register is one register-offset access, the register shifted by the
access's size where a shift by its log2 or a multiply by it forms the index,
so the shift or multiply is covered. it costs less than the access at a
computed address and more than the scaled form, and
an offset the immediate forms reach costs least.

a compare and exchange of two words is lse's casp on two pairs of the xp
class, an even x register and the next, and the exclusive pair's loop on a
build without lse. masc states xp in order of address, its first member at
the lower address (DDI 0487, CASP), which holds the low word on the
little-endian targets mirl names, so one parallel copy writes the expected
words into the members of one pair and one the desired words into the
other, and one takes the words found out of the first after the swap. a
big-endian target would take the members the other way round.

a cost is two for each instruction an expansion emits, with a multiply
counting three, a divide twelve and a loop twelve. it is less by one for
each instruction the pattern covers and by one when the rule takes its
constant operand as an immediate, so a rule that covers more costs less
than the rules for the pieces. a branch on a declassified condition, a
division's trap guard, costs less than cbnz on any condition, so the guard
is always a compare and a separate b.cond whose flags its declassify point
names, never a compare and branch on the value.

a rule that moves a value between the register files by fmov, whose timing
may depend on it, as a bitcast's or a bit count's, has one after it that
costs no less and moves it by dup and umov, whose timing does not, so the
second is taken only for a secret (`mirl.machine.select.quiet`). a float
operation, fcopysign's fmov among them, has none, and refuses a secret.

selection takes the first rule of a root that matches, by cost, so a rule
that covers a node competes with the root's rule alone and not with the sum
of the pieces. a node may match any of several opcodes (`Node.among`), as the comparisons a ccmp chains, whose
condition and flags a hook reads off the opcode matched. cbnz on a condition is charged for the compare and cset that
make the condition as well as its own cbnz and b, eight, so a branch that
covers its comparison, as cmp and b.cond, is taken wherever it matches.

a symbol is reached through mink's neutral aarch64 relocation kinds, which
every format maps, the hook of each address rule reading the format the
target names where elf and mach-o reach it differently.

Source: [`src/target/register/aarch64/rules.mach`](../../../../../src/target/register/aarch64/rules.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `TABLE` | `Table` | `Table{...}` |  |

