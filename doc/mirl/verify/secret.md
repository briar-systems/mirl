[mirl](../README.md) / [verify](README.md) / **secret**

# mirl.verify.secret

the secrecy of memory: what a global states of its secret bytes, and what an access states it reads

a global's secret ranges lie within its storage, and an instruction that
reads memory and gives results states secret ones wherever the bytes it reads
may share one with a secret range of the global its address is formed from,
unless the access states itself public, so a front end reads a secret global
into a public value only through `declassify` or an access it states public
from its types. an access that states its secrecy (`opcode_row.states_access`,
a store, `opcode_row.states_write`, and a copy, `opcode_row.states_copy`,
of both what it reads and what it writes) states it secret with its secret mark
or public with the public flag, from the type of the pointer it reads or
writes through, and states neither where it does not know. the public flag stands on no other row, never beside a secret
result, and an access stated public reads and writes no secret operand, so
what it states holds of the memory and its results. an address the ir does
not place is not held here, and the walk of a constant-time function's code
takes what each access states as its seed and holds the rest. an alloca
stated public states the storage it makes holds no secret, as the type of
what the front end keeps there holds none, which the walk takes as a typed
frame extent of the slot selection makes for it.

Source: [`src/verify/secret.mach`](../../../src/verify/secret.mach)

| Functions | |
| :--- | :--- |
| [`globals`](#globals) | every secret range of a global and of a function's parameter lies within its storage, every entry parameter is as secret as its declaration, every access states its secrecy rightly or not at all, and every read of a global's secret bytes that states no secrecy of its own gives a secret result |

---

## Functions

### globals

```mach
pub fun globals(run: *Run) err[Error]
```

every secret range of a global and of a function's parameter lies within its storage, every entry parameter is as
secret as its declaration, every access states its secrecy rightly or not at all, and every read of a global's
secret bytes that states no secrecy of its own gives a secret result

