[mirl](../README.md) / [machine](README.md) / **pair**

# mirl.machine.pair

the pairing of two loads, or two stores, of adjacent memory at one base into one instruction

this runs on a selected function before allocation, so the pair's registers are still free to be given. two
instructions of one block whose rows a pairing names as its single access (`isa.Pairing`) pair where they name one
pair row, the same base and offsets one access apart, neither is volatile, as selection states a relaxed atomic too,
or coherent, two loads write two registers, and the earlier is no load writing its base. two stores may store one
register, as a line of zeroed units does. the later one is moved up to the earlier, so every instruction between them
must let it pass: a row, transferring no control, ordering no memory access, not volatile and touching no register
outside its operands, that names neither access's register, writes no base, and, for loads, writes no memory, and for
stores touches none. a row that orders is a fence or an ordered atomic (masc's `effect.Order`), whose order is with
other agents, so an access never crosses one even where the two touch different memory. a relaxed atomic load is
written in a plain load's row, which orders nothing, but two loads of one place still read its writes in their order,
so it never moves. the pair goes where the earlier stood, the register at the lower address first and the lower
offset its own, and only where masc admits the pair row with those operands, which holds the offset to what the pair
row encodes. the moved instruction's value binding records stand before the instruction that followed it.

nothing here names a row or an architecture: the pairs are the target's rows, read as data. a function that
requires constant time is not paired, so its checked code is the code it keeps. a secret access elsewhere pairs as
any other, since a pair's timing is the two accesses' and never their data's, and the pair is secret where either is.

Source: [`src/machine/pair.mach`](../../../src/machine/pair.mach)

| Functions | |
| :--- | :--- |
| [`pair`](#pair) | pair the loads and the stores of function `f` its target's pairings name |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `PAIR` | `Pass` | `Pass{...}` | the step's record, by which a build turns it on or off |

## Functions

### pair

```mach
pub fun pair(f: *Function, ps: Pairings) err[std.allocator.Error]
```

pair the loads and the stores of function `f` its target's pairings name

| Parameter | |
| :--- | :--- |
| `f` | the function, selected and not yet allocated |
| `ps` | the target's pairings |
| **returns** | ok, or the allocator's refusal |

