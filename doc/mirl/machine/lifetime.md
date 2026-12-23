[mirl](../README.md) / [machine](README.md) / **lifetime**

# mirl.machine.lifetime

the storage rule of the machine form, the ir's (`mirl.verify.storage`) where selection carries its markers

selection carries each `slot.begin` and `slot.end` as the `slot_begin` and `slot_end` pseudo-instructions of the
alloca's frame slot (`mirl.machine.pseudo`), and the lowering of copies drops them. they state where a slot's
storage lasts from selection until the sharing of frame slots, the allocate step's last act, merges slots whose
contents are never live at once and renames their markers with them (`mirl.machine.frame.share`). until then, on
every path from the entry a slot's markers alternate, a begin where the slot is begun on no path and an end where it
is begun on every path, and every access of a marked slot stands where the slot is begun on every path. a slot
within another (`function.Within`) is its bytes and lasts as that slot does. a slot counts only the markers of its
nearest marked owner, itself first, so a marked slot within a marked slot ignores the outer one's markers.

an access of a slot is an instruction naming it as an operand other than a marker and other than one that only forms
its address and touches nothing, as the slot address pseudo-instruction does and as a row does whose address operand
names no data (`mirl.machine.addressed.accesses`), x86's lea. so a copy, a spill or a reload naming it is one, and so
is an access of memory through an address whose base it is (`mirl.machine.operand.Address.frame`), while its address
may be formed anywhere, as the ir rule has it, a hoisted indexed address before the slot begins included. once the
function is allocated, an access through a register holding its address or a value derived from it
(`mirl.machine.addressed.reaches`) that surely holds it on every path into the access. a register holding it on some
paths only may hold something else on another, as an ir value that may carry two addresses, and is not checked.
before allocation an access through a virtual register is one of the slot whose address every write of the register
gives, as a slot address, a copy of another such register, or that register or slot plus a number and any index
(`remade.frames`), joined over its writes as the ir rule joins over a parameter's edges: the base of an address the
instruction accesses memory through, or a register its row states the base of an access. after allocation an address
is followed only while a register surely holds it: a copy, a spill, a call or anything else that lets it out of the
registers ends what the walk sees of it, as the ir rule sees an address only up to where it goes out. a slot no
marker names lasts the whole function, and a block the entry does not reach is not walked.

begun on some path and not begun on some path are two forward problems over the blocks (`mirl.ir.cfg.flow`), each
block giving the slots whose last marker in it begins or ends them. with s slots marked, b blocks, i instructions
and r reaches, the gathering is O(s + b + i + r), each problem O(s + b + i) and the edges each fact is into, and the
walk O(i + r) and the facts into each reached block.

Source: [`src/machine/lifetime.mach`](../../../src/machine/lifetime.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Finding`](#finding) | `rec` | a fact that does not hold |

| Functions | |
| :--- | :--- |
| [`check`](#check) | the storage rule over machine function `f`, as the module header states it |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `BEGUN` | `str` | `"a slot_begin where its slot may be begun already"` | the finding of a begin where its slot may be begun already |
| `UNBEGUN` | `str` | `"a slot_end where its slot may not be begun"` | the finding of an end where its slot may not be begun |
| `OUTSIDE` | `str` | `"an access of a slot where the slot may not be begun, on some path not yet begun or already ended"` | the finding of an access of a slot where it may not be begun |
| `WHOLE` | `u32` | `NONE` | the operand of a finding of the instruction as a whole |

## Types

### Finding

```mach
pub rec Finding {
    block:   u32;
    at:      Instruction;
    operand: u32;
    what:    str;
}
```

a fact that does not hold

| Field | Type | |
| :--- | :--- | :--- |
| `block` | `u32` | the block |
| `at` | `Instruction` | the instruction |
| `operand` | `u32` | the operand it is at, WHOLE for the instruction as a whole |
| `what` | `str` | the fact |

## Functions

### check

```mach
pub fun check(a: *std.allocator.Allocator, f: *Function) res[opt[Finding], std.allocator.Error]
```

the storage rule over machine function `f`, as the module header states it

| Parameter | |
| :--- | :--- |
| `a` | the allocator the rule works in |
| `f` | the function |
| **returns** | none where it holds, the first marker or access that does not, or the allocator's refusal |

