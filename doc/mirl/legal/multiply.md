[mirl](../README.md) / [legal](README.md) / **multiply**

# mirl.legal.multiply

multiply forms: the high half of a product the target has no form for is built
from the multiplies it has

the ir states the high half of a product of two W bit operands as its own
operation, `mul.high.u`, `mul.high.s` and `mul.high.su`, the algebra table
saying how each reads its operands. a target that computes it at W, by a
multiply that gives the high half or the whole product, selects it as it
stands. a target declares those forms and the pass reads them. a front end
may also write the high half as the low W bits of the exact product shifted
down by W, the product being the multiply of the two operands extended to 2W
bits, each by sign or by zeros. where the target has a form for it the pass
writes the pattern as that form, and a target with a native multiply at 2W
selects the pattern as it stands. the instructions a rewritten pattern was
made of go where nothing else reads them.

where a target has neither, and multiplies natively at W, the pass builds the
high half from four multiplies of the half width pieces of the operands,
carried into the high half, the way a split product is built. an operand read
as signed takes the other operand away from the result when it is negative,
so the three signs a pair of operands makes are one construction. the widths
a target does not multiply natively are not this pass's: an integer wider than
the register is split by the wide integer legalisation, one narrower than
the arithmetic widths is widened by the narrow integer legalisation, and one
with no multiply calls a helper. a vector no unit multiplies is taken lane
by lane by the vector legalisation first.

the construction is shifts, masks, adds and multiplies, with no branch and no
memory access, so it keeps constant time, and its secrecy is that of the
instructions it is made of.

Source: [`src/legal/multiply.mach`](../../../src/legal/multiply.mach)

Uses types from [`mirl.pass.refusal`](../pass/refusal.md).

| Type | | |
| :--- | :--- | :--- |
| [`Parts`](#parts) | `rec` | the instructions a pattern of the high half is made of, above its truncation |
| [`High`](#high) | `rec` | the high half of a product |
| [`Found`](#found) | `rec` | the high half of a product, as a pattern is written |

| Functions | |
| :--- | :--- |
| [`high`](#high-1) | what a truncation is of, when it is the high half of a product of two extensions, as a front end may write a high multiply |
| [`signs_of`](#signs_of) | how a high half reads its operands, each read as signed when true |
| [`builds`](#builds) | whether the pass builds the high half of a product of two operands of a width, read as a sign says, from four multiplies at the width: the target has no form for it and multiplies at the width |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `MULTIPLY_FORMS` | `Pass` | `Pass{...}` | the pass: it adds instructions in front of the truncation it rebuilds and never touches an edge or a block |

## Types

### Parts

```mach
pub rec Parts {
    shift:   Instruction;
    product: Instruction;
    left:    Instruction;
    right:   Instruction;
}
```

the instructions a pattern of the high half is made of, above its truncation

| Field | Type | |
| :--- | :--- | :--- |
| `shift` | `Instruction` | the shift down of the product |
| `product` | `Instruction` | the multiply of the two extensions |
| `left` | `Instruction` | the extension of the first operand |
| `right` | `Instruction` | the extension of the second |

### High

```mach
pub rec High {
    lhs:   Value;
    rhs:   Value;
    lhs_s: bool;
    rhs_s: bool;
    lane:  Lane;
}
```

the high half of a product

| Field | Type | |
| :--- | :--- | :--- |
| `lhs` | `Value` | the first operand |
| `rhs` | `Value` | the second |
| `lhs_s` | `bool` | the first is read as signed |
| `rhs_s` | `bool` | the second is read as signed |
| `lane` | `Lane` | the integer the high half is |

### Found

```mach
pub rec Found {
    high:  High;
    parts: Parts;
}
```

the high half of a product, as a pattern is written

| Field | Type | |
| :--- | :--- | :--- |
| `high` | `High` | the high half, its operands before their extensions |
| `parts` | `Parts` | the instructions the pattern is made of |

## Functions

### high

```mach
pub fun high(s: *Site, t: *InstructionData) res[opt[Found], mirl.pass.refusal.Error]
```

what a truncation is of, when it is the high half of a product of two
extensions, as a front end may write a high multiply

| Parameter | |
| :--- | :--- |
| `s` | the function the truncation is in |
| `t` | the truncation |
| **returns** | the pattern, none when the truncation is not one, or why it could not be read |

### signs_of

```mach
pub fun signs_of(lhs_s: bool, rhs_s: bool) Sign
```

how a high half reads its operands, each read as signed when true

### builds

```mach
pub fun builds(a: *Arithmetic, width: u32, sign: Sign) bool
```

whether the pass builds the high half of a product of two operands of a
width, read as a sign says, from four multiplies at the width: the target
has no form for it and multiplies at the width

