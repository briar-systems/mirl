[mirl](../../README.md) / [machine](../README.md) / [frame](README.md) / **share**

# mirl.machine.frame.share

the sharing of frame slots whose contents are never live at once

after allocation, a local slot of fixed size whose address never leaves the
registers (`mirl.machine.addressed`) is read and written only where the
function names it: a spill writes a spill slot whole, a reload reads it,
and every other access reaches a slot through a register holding its
address, or names it as its address's base (`mirl.machine.frame.based`),
which reaches it as such a register does. a slot is live at a point when some path from there reaches such a
read or access before a spill writes it whole, which a backward dataflow
over the blocks solves (`mirl.ir.cfg.flow`). two slots interfere when one
is written whole while the other is live, or both are live where the
function starts, which holds for every slot live anywhere the other is,
since a slot no spill writes is live from the start. slots that do not
interfere share one slot: the first of them in slot order, which every slot
within a member follows, takes the largest size and the largest alignment of
the group, every operand, extent and record naming another names it instead,
and the others take no space, as a slot no operand names takes none.

in a function that requires constant time the members of a group are of one
size, one secrecy and the same public bytes, and all let their address out or
none does, so the walk of its code (`mirl.machine.emit.timed`) seeds and
checks the shared slot as it did each member: a secret slot never shares with
a public one, and a slot the walk states private, which it holds no callee or
inline block to reach, never with one they may write. in any other
function nothing past here reads a slot's secrecy, public bytes or markers,
and sizes may differ. that is sound because the storage is the largest
member's and a member's accesses reach only its own bytes, from the slot's
start: a larger member's bytes past a smaller one's are never touched by the
smaller, and while the smaller is live the larger holds nothing live, as the
two never interfere. the one access whose width is its slot's size is a
copy's (`mirl.machine.pseudo.copies`), so a slot a copy names joins only a
group of its own size. candidates are taken largest first, so the member a
group takes first is its largest, and each joins the closest group that
admits it, the first of its own size or else the smallest larger one. a slot
a copy moves its value to or from, a reload with the spill of its register
right after it, joins that slot's group before any other that admits it: the
copy then goes back to the slot it came from, and is left out
(`mirl.machine.frame.returned`). of one size they are taken in slot order.

a slot whose address leaves the registers is a candidate too when its
storage is scoped: the ir stated where it begins and ends (`slot.begin`,
`slot.end`), which selection carries as the `slot_begin` and `slot_end`
pseudo-instructions, and no access of it stands where its storage has
ended. such a slot lasts wherever it is begun on some path, a forward
dataflow over the blocks, and within a block, walked from its end, an end
makes it last before it and a begin makes it not, the begin then meeting
every slot that lasts there as a spill does. a spill into a scoped slot
meets every slot live there but neither begins nor ends it, since its
address may be read through anywhere it lasts. a slot within a scoped slot
follows it to its group's first. markers are neither reads nor writes of
their slot.

with s candidate slots, i instructions, b blocks and h the candidates live
or begun into or out of a block summed over the blocks, the gathering and
each block's sets are O(s + b + i), each dataflow O(s + b + i + h) and the
edges of each block a candidate holds into (`mirl.ir.cfg.flow`), the
interference O(i + h) plus one for each candidate live where a spill or a
begin meets it, and for g groups the grouping O(s log s) to take the
candidates largest first, O(s log g) to find where each one's size falls
among the groups, which are taken largest first too, a test for each copy
between two of them, and a test of each group tried before one admits it,
O(s g) at worst, over s s bits.

Source: [`src/machine/frame/share.mach`](../../../../src/machine/frame/share.mach)

Uses types from [`mirl.ir.global`](../../ir/global.md), [`mirl.machine.frame.code`](code.md).

| Functions | |
| :--- | :--- |
| [`share`](#share) | share the frame slots of an allocated function whose contents are never live at once, as the module header says |

---

## Functions

### share

```mach
pub fun share(a: *std.allocator.Allocator, f: *Function, bound: *mirl.machine.frame.code.Admitted, lists: Slice[Slice[mirl.ir.global.Range]], timed: bool, out: *std.collections.vector.Vector[Slot]) err[std.allocator.Error]
```

share the frame slots of an allocated function whose contents are never
live at once, as the module header says

| Parameter | |
| :--- | :--- |
| `a` | the allocator the sharing works in |
| `f` | the allocated function, every virtual register replaced by its location, whose slots and operands are rewritten in place |
| `bound` | the frame code of the allocated function |
| `lists` | the module's lists of public byte ranges, which its slots' statements name by id |
| `timed` | whether the function requires constant time, which holds a group's members to one size, one secrecy, the same public bytes and all letting their address out or none |
| `out` | filled with the slots that share another's storage, ascending, which nothing names any more and the frame lays out none of |
| **returns** | why there was no storage, the function then of no use |

