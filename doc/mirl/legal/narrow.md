[mirl](../README.md) / [legal](README.md) / **narrow**

# mirl.legal.narrow

narrow integer arithmetic widened to the widths a target computes at

a target declares the integer widths its arithmetic runs at, and an
operation at any other width is rewritten to run at the narrowest declared
width above it: its operands are extended, a constant one to the constant
extended, the same opcode runs at the wide width, and the result is
truncated back. a comparison has no result to
truncate, since its result is a condition.

a high multiply has no wide form of its own: its operands are extended as it
reads them, multiplied at the wide width, which is at least twice the narrow
one, and shifted down by the narrow width, so the low bits left are the high
half of the exact narrow product.

a condition is a width like any other here. it stays one bit where it is
read as a condition, by a branch or a select, which this pass does not
rewrite, and an operation on it is widened like one on eight bits, its
operand extended beside the condition and its result truncated back to one
bit for every reader. the one exception is an operation the algebra table
states is exact on single bits, which the target declares it selects on
them as they stand, and which the pass leaves.

a part of a named form the build computes on scalars as one at the root's
width (`mirl.target.basis.computes_form`) is left too, every interior part sole
and in the root's block (`mirl.ir.form.sole`), so the target's rule for the
form computes the whole of it at the narrow width, as an atomic.sub's neg
of eight bits is the byte subtract of an atomic.add. a part read anywhere
else is widened like any operation.

how an operand is extended is a fact of the operation, read from the algebra
table and the folder's comparison table: an operation that reads its operands
as signed extends them with their sign, one that reads them as unsigned
extends with zeros, and one whose low bits do not depend on the bits above
them (a sum, a product, a shift left) takes either, which here is the sign,
but for the and, the or and the exclusive or of truths, single bits, which
extend with zeros (`truth_extension`): a truth a compare gives already holds
0 or 1 on every target, so its widening costs nothing.
a shift count is always read as unsigned. the result at the narrow width is
then exact, and so are the rules that hold at it:

- a shift by the narrow width or more gives zero or the sign fill at the wide
  width too, since the count is not truncated, so the truncated result is the
  same. a shift right of one bit with its sign fills from bit 0.
- a division by zero traps at the wide width exactly when it does at the
  narrow one. the least value divided by minus one does not trap at the wide
  width, so an opcode whose row states that trap has its dividend replaced,
  when the narrow dividend is the least value and the divisor minus one, by
  the least value of the wide width, which traps there. the row states the
  operand positions, and the replacement is two selects, so the pass adds no
  branch and no operation on a condition. a checked division has its traps
  tested before it, so it needs no replacement and its wide division stays
  checked.

the counts, the byte swap and the overflow forms read the bits an extension
adds, so each is corrected from what the algebra table states of it:

- a population count reads its operand extended with zeros, which add no one
  bit.
- a leading zero count reads it extended with zeros and takes away the width
  difference, so a zero operand gives the narrow width.
- a trailing zero count reads it with every bit above the narrow width set,
  so a zero operand gives the narrow width.
- a byte swap swaps at the wide width and shifts right by the width
  difference, which brings the narrow bytes back down and drops every byte
  the extension added, so it reads its operand extended either way, which
  here is the sign. the wide width is the narrowest the target states a
  byte swap is computed at, which may be wider than its arithmetic's, as
  risc-v's rev8 reverses only a whole register.
- an overflow form reads its operands signed or unsigned as the table states,
  computes exactly at the wide width, and overflows at the narrow one when
  the narrow result extended back the same way is not the wide one. a sum and
  a difference are exact one bit wider and a product twice as wide, so a
  product of a width whose double the target does not compute at runs at the
  double width, which the wide integer splitting takes.

the pass adds no branch and reads no value to decide anything, so it keeps
constant time, and every instruction it makes reads as the one it replaces,
which carries the secrecy over: a result is secret exactly when it was.

an operand the operation reads only the narrow bits of, as a sum's, a
difference's, a product's, a bitwise operation's, a negation's or the value
a shift left moves, reads the wide value an earlier widened operation
truncated, since its low bits are the narrow value, so no truncation and
extension stand between two such operations.

what it leaves for another pass: a vector of narrow integers and a width above
the widest the target computes at, which the wide integer splitting takes.

a width the target holds only under a condition the build does not meet, as
spir-v's 8 bits without Int8, is carried: a vector of it is widened lane by
lane like a scalar, and then every value of the width, the function's
signature, its parameters, results, constants and stack slots included,
becomes the narrowest arithmetic width above it. a carrier holds the bits of
the width and leaves the bits above undefined, so an extension of it, a
conversion to a float and a minimum or maximum reduction first make it exact
at the width with a mask or a pair of shifts, a conversion from a float is
held to the width's bounds, and a truncation between two carried widths is
the value itself. memory nothing but the code that holds it sees holds the
width whole in its carrier: a stack slot, and in a space that carries
(`capability.Space`) a global every address of which is into such a space
at no offset, which `NARROW_GLOBALS` retypes after the functions, and the
object a parameter into such a space reaches whole. other memory and a
member of an aggregate keep the width in the ir: a load or extract reads it and extends it, and a
store or insert truncates to it. how such a member is held in the output is the back end's (`mirl.target.spirv.types`). an i1 moved through memory that holds a carried
width whole moves the byte it is held as, which that memory holds in the byte's
carrier, so its load truncates the carrier and its store extends to it. a fill's
byte, which its row holds to 8 bits, is truncated back the same way, a constant
one made the constant at 8 bits. an operand read as a number at its whole
width, a `ptr.index`'s index and a `ptr.add`'s offset read as signed and a
copy's or fill's length and a `switch`'s selector read as unsigned, is made
exact first, so the carrier's bits above the width reach no address, length
or branch. a reinterpretation through a carried width
regroups the bits by shifts at the carriers, lane 0 lowest, so it needs no
value of the width, and reaches a float of the width as a lane of a vector of
them as wide as the carrier. a float the build holds no unit for is only ever the
member of an aggregate value here, so a reinterpretation of one gives and takes the
width itself, as an integer member does. no branch is added and each value made
reads as the instruction it stands for.

Source: [`src/legal/narrow.mach`](../../../src/legal/narrow.mach)

| Functions | |
| :--- | :--- |
| [`widens`](#widens) | whether the pass rewrites an opcode when its integer operands are narrow |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NARROW` | `Pass` | `Pass{...}` | the pass: it adds and removes instructions and never touches the graph |
| `NARROW_GLOBALS` | `Pass` | `Pass{...}` | the pass that makes each global the build carries (`global_carried`) a global of its carrier, its initializer the carrier's constant of its bits, after every function's accesses to it were carried |

## Functions

### widens

```mach
pub fun widens(code: Opcode) bool
```

whether the pass rewrites an opcode when its integer operands are narrow

