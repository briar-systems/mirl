[mirl](../README.md) / [machine](README.md) / **case**

# mirl.machine.case

the reading and setting of a tag's case in a flag once registers are allocated

mach's own convention returns the case of a tag of two cases in a flag
(doc/machine/convention.md), and selection moves it as any value: a return
sets the flag from the register its case is in, and a call's case is read
out of the flag into a register. this stage writes the two ends the way the
flag is used, from the patterns the set's case states (`rule.Case`), and
names no set.

a branch or a select on the register a read wrote, of a turn's row and after
the turn's test of it where it names one, is written as the turn's one on
the flag where the nearest instruction before the test, in its block, that
writes that register or the flag is the read, or a keep of the register
whose source the walk goes on with. the test goes, so what it writes is dead
after the branch, and nothing between the test and the branch touches it or
reads the register tested, or nothing changes. the read and the keeps go too
where nothing left reads what they write: no row between them and the
branch, nor the branch as it is written anew, as a `cmovb` of the register
the read wrote, and it is dead after the branch. the rows of the read before
its last go with it, each the nearest instruction before the next that
writes the register, as x86's zero stands ahead of the `add` whose carry its
`setb` reads. a turn whose test reads more of the register than the last row
writes, as `test eax, eax` after `setb al`, is taken only where they all
stand there, as the rest of the register is theirs. a turn that names no
test, as x86's store of the read register's byte turned into `setb` of the
byte in memory, is taken only where the read goes with it.

a copy into the flag of a register nothing reads after it, whose flag
reaches its block's return alone, and whose nearest write before it on
every path is a constant's row of that register or the
last row of a read of the flag into it, is dropped, each constant's row is
written as the case's row that sets the flag to the constant's bit 0, `on`
or `off`, as late as it may stand, at its block's end before a jump or
where the copy stood, so a zero the zeroing stage writes before it is the
`xor` that writes the flags, and each read goes where nothing reads what it
writes after it.
a path is the copy's block back to its start and, from there, each block
before it back from its end, on through blocks that write neither, at most
MOST blocks. nothing between a constant or a read and the copy may write
or read the register or write the flag, and nothing may read the flag
after a constant, so the flag holds from there on what the copy would have
set it to, and every block from a constant to the copy's goes to the next
alone, so the constant is the copy's alone. the case states that on, off
and copy leave the case's flag alike for one case, and only that flag: an
aarch64 `cmp w, #1` and `cmn wzr, wzr` leave zero apart, so a row of the
copy's shape whose flags a branch or a select reads is a test, not a copy,
and stays.

it runs after the frame, the copies and the loops and before the zeroing
stage (`mirl.machine.zero`), so a register's zero is still the move of
its constant, which writes no flag, and the epilogue stands between a
copy and its return.

Source: [`src/machine/case.mach`](../../../src/machine/case.mach)

| Functions | |
| :--- | :--- |
| [`settle`](#settle) | write the reads and sets of the cases of `cs` in function `f` as the flag is used |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `CASE` | `Pass` | `Pass{...}` | the step's record, by which a build turns it on or off |

## Functions

### settle

```mach
pub fun settle(a: *std.allocator.Allocator, f: *Function, ctx: *masc.core.state.Context, cs: Cases) err[std.allocator.Error]
```

write the reads and sets of the cases of `cs` in function `f` as the flag is used

| Parameter | |
| :--- | :--- |
| `a` | the allocator the rewriting takes and gives back |
| `f` | the allocated, framed function, its copies lowered and loops expanded, not yet zeroed |
| `ctx` | the context masc's footprints are asked under |
| `cs` | the set's cases |
| **returns** | ok, or the allocator's refusal, the function then holding the rewritings made so far |

