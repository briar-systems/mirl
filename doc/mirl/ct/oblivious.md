[mirl](../README.md) / [ct](README.md) / **oblivious**

# mirl.ct.oblivious

the ir's oblivious check: what a constant-time function may do with a secret

a function that requires constant time branches on no secret, calls through
no secret address, forms no address or length of a memory access from a
secret, masks no memory access with one, stores no secret into memory it
states public, copies or fills no secret over a length known only when it
runs, and returns no secret in a result its declaration states public.
the check reads the secrecy of every value as the ir marks it, carried
through every row that propagates secrecy and every edge. a `declassify`
propagates none: its result is public for every purpose, so what it feeds is
checked as the public value the author declared it, a division's trap test
included. these are the secrecy facts, which `facts` gives of any function
and `public` answers of a value, so a pass that may choose a faster form for
public operands asks here. selection asks what the walk of the code can tell
(`told`), which is less where an access states nothing.

which instruction's timing depends on its operands is masc's to state, so
the latency of an instruction is the machine form's question, never this
check's. a refusal is masc's one record (`mirl.ct.Refused`), at the
instruction and the operand that holds the secret.

Source: [`src/ct/oblivious.mach`](../../../src/ct/oblivious.mach)

Uses types from [`mirl.ct`](../ct.md).

| Type | | |
| :--- | :--- | :--- |
| [`Facts`](#facts) | `rec` | the secrecy facts of one function: whether each value may hold a secret |

| Functions | |
| :--- | :--- |
| [`dnit`](#dnit) | give back what `facts` made |
| [`public`](#public) | whether the facts prove `v` public, so its value depends on no secret |
| [`operands_public`](#operands_public) | whether the facts prove every operand of instruction `i` of `b`, the body they are the facts of, public |
| [`facts`](#facts-1) | the secrecy facts of function `f`: the ir's marks, passed on through every row that propagates secrecy and every edge, to a fixed point |
| [`told`](#told) | the secrecy facts of function `f` as the walk of its code can tell them: those `facts` gives, with what is read from memory taken as secret where the access states nothing (`mirl.ct.contract`), and what an inline block gives, whose reads state nothing either |
| [`unbounded`](#unbounded) | the operand holding the length of copy or fill `d` of body `b` where it moves a secret, as it states or as a fill of a secret byte does, its length is known only when it runs and it is not kept: such a run goes to a helper that stores through a pointer stating nothing, which constant-time code may not, so the helpers legalisation refuses it before it asks for the helper and this check where the target copies or fills in place, so every target refuses it |
| [`check`](#check) | the oblivious check of function `f`, which requires constant time |
| [`module_check`](#module_check) | the oblivious check of every function of `m` with a body that requires constant time |
| [`requires`](#requires) | the first function of module `m` with a body that requires constant time, none when it holds none |

---

## Types

### Facts

```mach
pub rec Facts {
    secret: std.collections.vector.Vector[bool];
}
```

the secrecy facts of one function: whether each value may hold a secret

| Field | Type | |
| :--- | :--- | :--- |
| `secret` | `std.collections.vector.Vector[bool]` | per value, whether it may hold a secret, the ir's mark carried through what propagates it |

## Functions

### dnit

```mach
pub fun dnit(x: *Facts)
```

give back what `facts` made

### public

```mach
pub fun public(x: *Facts, v: Value) bool
```

whether the facts prove `v` public, so its value depends on no secret

### operands_public

```mach
pub fun operands_public(x: *Facts, b: *Body, i: Instruction) bool
```

whether the facts prove every operand of instruction `i` of `b`, the body they are the facts of, public

### facts

```mach
pub fun facts(a: *std.allocator.Allocator, m: *Module, f: Function) res[Facts, std.allocator.Error]
```

the secrecy facts of function `f`: the ir's marks, passed on through every row that propagates secrecy and every
edge, to a fixed point. a `declassify` propagates none, so its result is public

### told

```mach
pub fun told(a: *std.allocator.Allocator, m: *Module, f: Function) res[Facts, std.allocator.Error]
```

the secrecy facts of function `f` as the walk of its code can tell them: those `facts` gives, with what is read from
memory taken as secret where the access states nothing (`mirl.ct.contract`), and what an inline block gives, whose
reads state nothing either. so what these prove public the walk takes as public, and code that is chosen by them is
never refused for a value the ir alone calls public

| Parameter | |
| :--- | :--- |
| `a` | the allocator they come from |
| `m` | the module |
| `f` | a function of it with a body |
| **returns** | the facts, given back with `dnit`, or why no storage held them |

### unbounded

```mach
pub fun unbounded(m: *Module, b: *Body, row: *Row, d: *InstructionData, x: *Facts) opt[u32]
```

the operand holding the length of copy or fill `d` of body `b` where it moves a secret, as it states or as a fill of
a secret byte does, its length is known only when it runs and it is not kept: such a run goes to a helper that
stores through a pointer stating nothing, which constant-time code may not, so the helpers legalisation refuses it
before it asks for the helper and this check where the target copies or fills in place, so every target refuses
it. a kept fill, as `$zeroize` is, is a loop of its own stores where the target has no instruction for it, and never
a helper. none for any other

### check

```mach
pub fun check(a: *std.allocator.Allocator, m: *Module, f: Function) res[opt[mirl.ct.Refused], std.allocator.Error]
```

the oblivious check of function `f`, which requires constant time

| Parameter | |
| :--- | :--- |
| **returns** | the first secret it holds where it may hold none, none when it holds none, or why the facts had no storage |

### module_check

```mach
pub fun module_check(a: *std.allocator.Allocator, m: *Module) res[opt[mirl.ct.Refused], std.allocator.Error]
```

the oblivious check of every function of `m` with a body that requires constant time

| Parameter | |
| :--- | :--- |
| **returns** | the first refusal, none when none is refused, or why the facts had no storage |

### requires

```mach
pub fun requires(m: *Module) opt[Function]
```

the first function of module `m` with a body that requires constant time, none when it holds none

