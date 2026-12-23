[mirl](../README.md) / [ct](README.md) / **contract**

# mirl.ct.contract

the contract a constant-time function is called under, from its declaration alone

a function's declaration states its mode (`mirl.ir.function.ConstantTime`)
and how much of each parameter is secret (`FunctionData.secrets`), both from
its source declaration, and a caller in any module declares it with the
same facts. the caller trusts the declaration and never reads the callee's
body, and the definition, wherever it is compiled, is held at its own walk
to what makes the declaration true:

- its secrets arrive where its signature says (`arrivals`): a piece of a
  parameter carries a secret exactly where the parameter's declared bytes it
  carries hold one, byte by byte (`piece_bytes`), so a piece carrying a
  secret member and a public one is public in the public one's bytes. the definition's entry seeds and the caller's accepted
  places both come from this one function, so they never differ. the address
  of a copy the caller passes by reference is public, and what the copy holds
  is memory the definition reads as any other it is given a pointer to.
- it takes every byte it reads outside its own frame and its module's
  globals as the access reading it states, and as secret where the access
  states nothing (`masc.walk`), so whatever memory a pointer it is given
  reaches, a secret there is never taken as public. what an access stated
  public reads is public by the type it reads through, which no secret is
  ever stored through (`ct.STORED`, and the source's welded pointers).

- its results leave a secret only where its signature says (`results`): at
  every return, a byte of a register holding a piece of the result the
  declaration states public holds no secret in any bit, those the convention
  leaves undefined past a piece public whole included, which the ir's oblivious check holds of
  a result public whole and the walk of the definition holds of every piece. a caller that trusts
  the callee takes each piece as public or secret as the declaration states
  it. a result returned by reference states its public bytes off the address
  the caller passes (`public_memory`): the walk of the definition holds that
  it puts no secret there at any return, and a caller that trusts it takes
  them as holding what they held before the call.
- a declaration that states its result follows its arguments (`follows`),
  as mirl's division and product helpers do, is one whose result is formed
  from its arguments alone: a caller that trusts it takes the result public
  where nothing it passes the arguments in holds a secret where the call
  starts, registers, stack places and copies passed by reference alike, and
  as `results` states where something does. the definition's text reads no
  memory and calls nothing (`mirl.legal.helper.deliver` refuses one that
  states it and does), so no secret reaches its result but through them.

a call trusts its callee (`trusted`) when the callee is declared constant
time, its definition is not one a definition elsewhere may replace, as a
`#[weak]` default, and a hard caller calls a hard callee or a soft one in a
build that guarantees every mode a soft function's code may be held under, so
a guarantee the build gives never rests on a callee that holds its timing
mode only where the processor has it. a callee reached through a value is
trusted only where the call states the declaration it keeps
(`Metadata.stated`), which the front end states only of a function type
marked constant time, whose values it lets hold only functions declared in
that mode or a stronger one with that signature. every other call is walked
under a model that accepts no secret at all, so a secret reaching such a
callee in a register, an argument the stack passes or memory it may reach is
refused.

Source: [`src/ct/contract.mach`](../../../src/ct/contract.mach)

Uses types from [`mirl.ct`](../ct.md), [`mirl.ir.id`](../ir/id.md).

| Type | | |
| :--- | :--- | :--- |
| [`Arrival`](#arrival) | `rec` | one place a piece of a function's arguments arrives at or of its results is left at, and whether a secret may be there |
| [`Carried`](#carried) | `rec` | memory a call of a callee whose result follows its arguments passes an argument or takes its result in |

| Functions | |
| :--- | :--- |
| [`trusted`](#trusted) | whether a call from `caller` may trust what `callee` declares: the callee is declared constant time, no definition elsewhere may replace its own, and a hard caller's callee is hard or soft in a build of `build` over `set` that guarantees every mode a soft function's code may be held under (`mct.soft_guaranteed`) |
| [`standing`](#standing) | whether the two declarations alone make a call from `caller` trust `callee`, with no fact of the build: the callee is declared constant time, no definition elsewhere may replace its own, and the caller is soft or the callee hard |
| [`declared_of`](#declared_of) | the declaration the ir call `d` of body `b` trusts its callee to keep: that of the function its callee names by its address, else the one it states for a callee it reaches through a value (`Metadata.stated`), none for a call that states none |
| [`piece_secret`](#piece_secret) | whether a piece of a parameter of secrecy `s` carries a secret byte: every piece of a parameter secret whole, and a piece of one secret in part where its bytes meet a secret range, or wherever it scales, as its bytes are not known |
| [`piece_bytes`](#piece_bytes) | the bytes of the register or slot a piece `p` of a value of secrecy `s` travels in that may hold a secret, bit k its k-th from its least significant: each byte of the piece a secret range covers, and where any does every byte past the piece, which the convention leaves undefined and a caller may leave a secret in |
| [`range_secret`](#range_secret) | whether `size` bytes at `offset` of a value secrecy `s` states hold a secret |
| [`arrivals`](#arrivals) | where the arguments of a call of `callee` arrive, into `out`, from its declared signature and secret parameters and the convention its signature names under the build's rows: one arrival per piece of each argument, the address of a copy passed by reference public |
| [`shared`](#shared) | the first piece of a parameter of `callee` passed by value that carries a secret byte and a public byte together in a register the walk holds whole, one of no general class, as a floating-point or vector register, which its walk seeds secret whole |
| [`address`](#address) | the place the address of `callee`'s result passed by reference arrives in, none for a result returned by value or a signature that does not classify under the build's rows |
| [`public_memory`](#public_memory) | the bytes of `callee`'s one result returned by reference its declaration states public, into `out`, as offsets and lengths off the address the caller passes, and the place that address arrives in |
| [`results`](#results) | where a call of `callee` leaves its results, into `out`, from its declared signature and secret result under the build's rows: one per piece of a result returned by value, secret where its declaration states a secret byte there |
| [`follows`](#follows) | where a call of `callee` passes what its result is formed from, where its declaration states the result follows its arguments (`FunctionData.follows`), so a call that trusts it takes the result public where none of that holds a secret where the call starts: the pieces of each argument by value, each in a register, an operand or at a stack place (`stacked`), and the copy of each argument passed by reference, off the place its address travels in (`addressed`) |
| [`pointers`](#pointers) | the places of the pointers a call of `callee` passes to storage its declaration states holds no secret (`FunctionData.pointers`), into `out`, one per such parameter passed by value in one piece, which the callee reads through as public, so its caller passes none of them to bytes it holds a secret in |

---

## Types

### Arrival

```mach
pub rec Arrival {
    place:  Place;
    length: u64;
    secret: bool;
    bytes:  u64;
}
```

one place a piece of a function's arguments arrives at or of its results is left at, and whether a secret may be
there

| Field | Type | |
| :--- | :--- | :--- |
| `place` | `Place` | where a piece travels |
| `length` | `u64` | the bytes it covers |
| `secret` | `bool` | whether the declaration states a secret byte there |
| `bytes` | `u64` | the bytes of where it travels that may hold a secret (`piece_bytes`) |

### Carried

```mach
pub rec Carried {
    place:  Place;
    length: u64;
}
```

memory a call of a callee whose result follows its arguments passes an argument or takes its result in

| Field | Type | |
| :--- | :--- | :--- |
| `place` | `Place` | the stack place the bytes are at, or the register or operand their address travels in |
| `length` | `u64` | how many bytes |

## Functions

### trusted

```mach
pub fun trusted(m: *Module, set: *masc.core.set.Set, build: *masc.core.state.Context, caller: mirl.ir.id.Function, callee: Declared) bool
```

whether a call from `caller` may trust what `callee` declares: the callee is declared constant time, no definition
elsewhere may replace its own, and a hard caller's callee is hard or soft in a build of `build` over `set` that
guarantees every mode a soft function's code may be held under (`mct.soft_guaranteed`)

### standing

```mach
pub fun standing(m: *Module, caller: mirl.ir.id.Function, callee: Declared) bool
```

whether the two declarations alone make a call from `caller` trust `callee`, with no fact of the build: the callee is
declared constant time, no definition elsewhere may replace its own, and the caller is soft or the callee hard. the
one trusted call this leaves out, a hard caller's call of a soft callee, rests on what the build guarantees
(`trusted`). the inliner reads this for a callee it names, as it runs where no build may be open

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `caller` | the calling function |
| `callee` | the declaration the call trusts its callee to keep, of the function it names or the one it states |
| **returns** | whether the call trusts it on the declarations alone |

### declared_of

```mach
pub fun declared_of(m: *Module, b: *Body, d: *InstructionData) opt[Declared]
```

the declaration the ir call `d` of body `b` trusts its callee to keep: that of the function its callee names by its
address, else the one it states for a callee it reaches through a value (`Metadata.stated`), none for a call that
states none

### piece_secret

```mach
pub fun piece_secret(s: Secrecy, p: Piece) bool
```

whether a piece of a parameter of secrecy `s` carries a secret byte: every piece of a parameter secret whole, and a
piece of one secret in part where its bytes meet a secret range, or wherever it scales, as its bytes are not known

### piece_bytes

```mach
pub fun piece_bytes(s: Secrecy, p: Piece) u64
```

the bytes of the register or slot a piece `p` of a value of secrecy `s` travels in that may hold a secret, bit k its
k-th from its least significant: each byte of the piece a secret range covers, and where any does every byte past
the piece, which the convention leaves undefined and a caller may leave a secret in. every byte of a piece that
scales or is 64 bytes or wider and holds a secret, and of a value secret whole

### range_secret

```mach
pub fun range_secret(s: Secrecy, offset: u64, size: u64) bool
```

whether `size` bytes at `offset` of a value secrecy `s` states hold a secret

### arrivals

```mach
pub fun arrivals(a: *std.allocator.Allocator, m: *Module, bd: *Build, l: *Layout, callee: Declared, out: *std.collections.vector.Vector[Arrival]) res[bool, std.allocator.Error]
```

where the arguments of a call of `callee` arrive, into `out`, from its declared signature and secret parameters and
the convention its signature names under the build's rows: one arrival per piece of each argument, the address of a
copy passed by reference public. false where the signature does not classify under them. the address of a result
passed by reference is public and is no argument

### shared

```mach
pub fun shared(a: *std.allocator.Allocator, m: *Module, bd: *Build, l: *Layout, callee: Declared) res[opt[mirl.ct.Shared], std.allocator.Error]
```

the first piece of a parameter of `callee` passed by value that carries a secret byte and a public byte together in a
register the walk holds whole, one of no general class, as a floating-point or vector register, which its walk seeds
secret whole. none where no piece does or the signature does not classify under the build's rows. a piece in a
general register or an argument slot is seeded byte by byte (`piece_bytes`)

### address

```mach
pub fun address(a: *std.allocator.Allocator, m: *Module, bd: *Build, l: *Layout, callee: Declared) res[opt[Place], std.allocator.Error]
```

the place the address of `callee`'s result passed by reference arrives in, none for a result returned by value or a
signature that does not classify under the build's rows. public, as the caller's own storage

### public_memory

```mach
pub fun public_memory(a: *std.allocator.Allocator, m: *Module, bd: *Build, l: *Layout, callee: Declared, out: *std.collections.vector.Vector[Range]) res[opt[Place], std.allocator.Error]
```

the bytes of `callee`'s one result returned by reference its declaration states public, into `out`, as offsets and
lengths off the address the caller passes, and the place that address arrives in. none for a result returned by
value, more than one result, a signature that does not classify under the build's rows, or a type of no known size.
the definition leaves no secret it puts there in those bytes at any return, and a caller that trusts it takes them as
holding no secret the callee put there

### results

```mach
pub fun results(a: *std.allocator.Allocator, m: *Module, bd: *Build, l: *Layout, callee: Declared, out: *std.collections.vector.Vector[Arrival]) res[bool, std.allocator.Error]
```

where a call of `callee` leaves its results, into `out`, from its declared signature and secret result under the
build's rows: one per piece of a result returned by value, secret where its declaration states a secret byte there.
a caller that trusts the callee takes each piece as its declaration states it, and the definition leaves no secret
in a piece it states public at any return. a result returned by reference states no piece here, its bytes being
`public_memory`'s. false where the signature does not classify under them

### follows

```mach
pub fun follows(a: *std.allocator.Allocator, m: *Module, bd: *Build, l: *Layout, callee: Declared, stacked: *std.collections.vector.Vector[Carried], addressed: *std.collections.vector.Vector[Carried], result: *opt[Carried]) res[bool, std.allocator.Error]
```

where a call of `callee` passes what its result is formed from, where its declaration states the result follows its
arguments (`FunctionData.follows`), so a call that trusts it takes the result public where none of that holds a
secret where the call starts: the pieces of each argument by value, each in a register, an operand or at a stack
place (`stacked`), and the copy of each argument passed by reference, off the place its address travels in
(`addressed`). `result` is set to its result returned by reference, off the place its address travels in, which the
callee leaves holding the result whole. false where the declaration does not state it, the signature does not
classify under the build's rows, or a piece scales, so the call takes the result as `results` states

### pointers

```mach
pub fun pointers(a: *std.allocator.Allocator, m: *Module, bd: *Build, l: *Layout, callee: Declared, out: *std.collections.vector.Vector[Place]) res[bool, std.allocator.Error]
```

the places of the pointers a call of `callee` passes to storage its declaration states holds no secret
(`FunctionData.pointers`), into `out`, one per such parameter passed by value in one piece, which the callee reads
through as public, so its caller passes none of them to bytes it holds a secret in. false where the signature does
not classify under the build's rows

