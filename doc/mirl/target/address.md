[mirl](../README.md) / [target](README.md) / **address**

# mirl.target.address

how code on a target reaches an address: the relocation model, how far an
address may lie, how each thread-local model of the ir is reached, and the
code models a target offers a build to pick among

selection reads these and nothing else to choose the sequence that forms an
address, so a target states its model once and every address follows it. a
code model is a build's choice, never a part of the target's tuple. one that
bounds only where an image may lie calls no differently, so objects of two
such code models of one target link into one image. pic builds an object for a
shared object, which an executable's objects need not be. the tuple names the
target and the build picks how far its addresses reach and what image they are
for.

Source: [`src/target/address.mach`](../../../src/target/address.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Relocation`](#relocation) | `tag` | how code reaches the address of a symbol |
| [`Preemption`](#preemption) | `tag` | which symbols the image defines a definition in another image may preempt, so code reaches them as it reaches a symbol another image defines |
| [`Span`](#span) | `tag` | how far an address a model reaches may lie from what it is formed against: address zero for one reached absolutely and the code for one reached by its distance |
| [`Access`](#access) | `tag` | how a thread-local variable is reached |
| [`Threads`](#threads) | `rec` | how each thread-local model of the ir is reached, one row per model |
| [`Model`](#model) | `rec` | a target's address model |
| [`Offer`](#offer) | `tag` | what a target makes of a code model a build picks |
| [`Code`](#code) | `rec` | what mirl makes of one code model of mink's catalog for a target |
| [`Addresses`](#addresses) | `tag` | what a target states of its addresses |
| [`Reach`](#reach) | `tag` | how code reaches the address of one symbol under a model |

| Functions | |
| :--- | :--- |
| [`access`](#access-1) | how a model reaches a thread-local variable of an ir model |
| [`conditions_pass`](#conditions_pass) | whether every condition a target states of its addresses passes a test, as `stated.missing` tests those of its declarations |
| [`preemptible`](#preemptible) | whether a symbol may resolve to a definition in another image at load, under a model |
| [`reach`](#reach-1) | how a model reaches a symbol: absolutely under static, and under any other model through the global offset table when the symbol is preemptible and by its distance from the code when it is not, which every symbol of an image and of a near model is |
| [`offsets`](#offsets) | whether a relocation of a kind states the offset of the address past its symbol in its addend, so `sym + k` is the place it computes for |
| [`loaded`](#loaded) | whether an initial value holds an address the loader relocates: any address in an image a model loads anywhere, preemptible or not, since the image's own base moves it too |
| [`placement`](#placement) | the kind of section a defined global is placed in when it names none |
| [`literal_key`](#literal_key) | the key a literal is placed by, whose bytes alone say what it is, so a link keeps one copy of equal ones and two equal literals may share an address: merged strings of element size `element` where its bytes are a run of characters of that size whose only zero one ends it, else merged constants of its size where that size is one the kind takes |

---

## Types

### Relocation

```mach
pub tag Relocation: u8 {
    static;
    pie;
    image;
    near;
}
```

how code reaches the address of a symbol

| Case | Payload | |
| :--- | :--- | :--- |
| `static` |  | by its absolute address, fixed at link time |
| `pie` |  | relative to the code, for an image a loader places anywhere and binds to other images, an executable or a shared object, where a preemptible symbol is reached through the global offset table |
| `image` |  | relative to the code, for an image the loader rebases, where every symbol resolves at link time and none is preempted, as a pe image's, which has no global offset table |
| `near` |  | relative to the code, for an image linked at its address that no loader moves, where every symbol resolves at link time and none is preempted, as the risc-v psabi's medany code model |

### Preemption

```mach
pub tag Preemption: u8 {
    none;
    exported;
    coalesced;
}
```

which symbols the image defines a definition in another image may preempt,
so code reaches them as it reaches a symbol another image defines

| Case | Payload | |
| :--- | :--- | :--- |
| `none` |  | none, as an executable keeps every symbol it defines, and an image whose loader binds no symbol of its own elsewhere, as a pe dll whose exports its own code reaches directly |
| `exported` |  | one of default visibility, as an elf shared object's (gabi, "symbol visibility"), whose loader binds a symbol to its first definition in load order. a protected or hidden one stays its own |
| `coalesced` |  | a weak definition of default visibility, as mach-o's two-level namespace binds every strong definition to the image that holds it and coalesces weak ones across images |

### Span

```mach
pub tag Span: u8 {
    whole;
    bits: u8;
}
```

how far an address a model reaches may lie from what it is formed against:
address zero for one reached absolutely and the code for one reached by its
distance. it tells apart two code models of one relocation model, as
aarch64's tiny and small, which reach the code within 1 MiB and 4 GiB

| Case | Payload | |
| :--- | :--- | :--- |
| `whole` |  | anywhere in the address space |
| `bits` | `u8` | within 2^bits bytes either side, as 31 for the 2 GiB a risc-v lui or auipc reaches, which is the whole space at xlen 32 |

### Access

```mach
pub tag Access: u8 {
    local_exec;
    initial_exec;
    general_dynamic;
    descriptor;
    variable;
    indexed;
    single: Condition;
    absent;
}
```

how a thread-local variable is reached

| Case | Payload | |
| :--- | :--- | :--- |
| `local_exec` |  | at an offset from the thread pointer fixed at link time |
| `initial_exec` |  | at an offset from the thread pointer the global offset table holds, fixed at load |
| `general_dynamic` |  | through the runtime's lookup of its module and offset |
| `descriptor` |  | through a descriptor the runtime resolves and calls |
| `variable` |  | through a thunk per variable the runtime binds, as darwin's thread-local variables are |
| `indexed` |  | through the thread's table of module blocks, at the index the runtime gives the module, as windows' tls index is |
| `single` | `Condition` | one thread runs where the build does not meet the condition, so the variable is an ordinary one, as on a webassembly target with no threads. where the build meets it threads run, and the target reaches no thread-local variable yet |
| `absent` |  | the system keeps no thread-local storage, no thread pointer, block or index a variable could be reached through, as a uefi image's firmware sets up none, so the target reaches no thread-local variable |

### Threads

```mach
pub rec Threads {
    general_dynamic: Access;
    local_dynamic:   Access;
    initial_exec:    Access;
    local_exec:      Access;
    lookup:          str;
    index:           str;
}
```

how each thread-local model of the ir is reached, one row per model

| Field | Type | |
| :--- | :--- | :--- |
| `general_dynamic` | `Access` | a variable of any module |
| `local_dynamic` | `Access` | a variable of this module, loaded at any time |
| `initial_exec` | `Access` | a variable of a module loaded at start |
| `local_exec` | `Access` | a variable of the executable itself |
| `lookup` | `str` | the runtime function general dynamic access calls |
| `index` | `str` | the 32-bit cell the loader writes the module's index in the thread's table of module blocks, which indexed access reads, as windows' _tls_index. empty where no access reads one, and an indexed access then reaches no variable |

### Model

```mach
pub rec Model {
    relocation: Relocation;
    preemption: Preemption;
    span:       Span;
    threads:    Threads;
}
```

a target's address model

| Field | Type | |
| :--- | :--- | :--- |
| `relocation` | `Relocation` | how the address of a symbol is reached |
| `preemption` | `Preemption` | which symbols the image defines another image may preempt |
| `span` | `Span` | how far a reached address may lie from what it is formed against |
| `threads` | `Threads` | how a thread-local variable is reached |

### Offer

```mach
pub tag Offer: u8 {
    carried:  Model;
    declined: str;
}
```

what a target makes of a code model a build picks

| Case | Payload | |
| :--- | :--- | :--- |
| `carried` | `Model` | this address model |
| `declined` | `str` | a model the psabi names that mirl does not carry for the target, with why, naming the model and the target |

### Code

```mach
pub rec Code {
    model: opt[*CodeModel];
    offer: Offer;
}
```

what mirl makes of one code model of mink's catalog for a target. the names
and which one a target takes when it names none are mink's, so a row is
keyed by mink's row and never by a name

`pic` is the code model of a shared object on every system with them, the
system's model stating which of its symbols another image may preempt and
how a thread-local variable is reached from an image loaded after start

| Field | Type | |
| :--- | :--- | :--- |
| `model` | `opt[*CodeModel]` | mink's row, none for the one entry of a host that offers no code model at all |
| `offer` | `Offer` | the address model under it, or why mirl declines it |

### Addresses

```mach
pub tag Addresses: u8 {
    unstated;
    uncarried;
    model: Model;
}
```

what a target states of its addresses

| Case | Payload | |
| :--- | :--- | :--- |
| `unstated` |  | nothing, a defect of the row |
| `uncarried` |  | the target has no address model yet, so no address is selected |
| `model` | `Model` | this model |

### Reach

```mach
pub tag Reach: u8 {
    absolute;
    relative;
    table;
    thread: Access;
}
```

how code reaches the address of one symbol under a model

| Case | Payload | |
| :--- | :--- | :--- |
| `absolute` |  | by its absolute address |
| `relative` |  | by its distance from the code |
| `table` |  | through its entry in the global offset table |
| `thread` | `Access` | a thread-local variable, by this access |

## Functions

### access

```mach
pub fun access(m: *Model, tls: Tls) Access
```

how a model reaches a thread-local variable of an ir model

### conditions_pass

```mach
pub fun conditions_pass(a: Addresses, passes: Judgement, atoms: u32) bool
```

whether every condition a target states of its addresses passes a test, as
`stated.missing` tests those of its declarations

| Parameter | |
| :--- | :--- |
| `a` | what the target states of its addresses |
| `passes` | the test |
| `atoms` | the count of atoms it is given |

### preemptible

```mach
pub fun preemptible(m: *Model, l: Linkage, defined: bool) bool
```

whether a symbol may resolve to a definition in another image at load,
under a model

a local symbol resolves in its object, and a hidden or internal one in its
image. a symbol another module defines may be in another image unless it is
hidden or internal, and one the module defines is preempted as the model's
preemption states. an image, and an image built near, resolves every symbol
at link time, so none is preemptible.

| Parameter | |
| :--- | :--- |
| `m` | the model the code is built under |
| `l` | the symbol's linkage |
| `defined` | the module defines the symbol |

### reach

```mach
pub fun reach(m: *Model, defined: bool, l: Linkage, tls: opt[Tls]) Reach
```

how a model reaches a symbol: absolutely under static, and under any other
model through the global offset table when the symbol is preemptible and by
its distance from the code when it is not, which every symbol of an image
and of a near model is

| Parameter | |
| :--- | :--- |
| `m` | the model |
| `defined` | the module defines the symbol |
| `l` | the symbol's linkage |
| `tls` | how the ir reaches it when it is thread-local, none otherwise |

### offsets

```mach
pub fun offsets(k: *mink.model.reloc.Kind) bool
```

whether a relocation of a kind states the offset of the address past its
symbol in its addend, so `sym + k` is the place it computes for

a kind that loads its value from an entry the linker makes reaches the
entry of the symbol itself, so an addend names another entry or a place
past this one, never the symbol's address plus k, as a global offset table
slot does. a thread-local kind of the general dynamic, initial exec,
descriptor or darwin variable model names the variable's module, slot or
descriptor the same way. the local dynamic kinds are counted with them,
since its module reference states no offset and selection forms none of
its offsets. a local exec kind is the variable's own offset from the thread
pointer, and a windows kind its offset in its section, and both carry k as
any kind that reaches its symbol directly does. where a kind carries no
offset, selection takes the symbol at its start and adds k after the
address is formed.

### loaded

```mach
pub fun loaded(r: Relocation, held: Contents) bool
```

whether an initial value holds an address the loader relocates: any address
in an image a model loads anywhere, preemptible or not, since the image's
own base moves it too. an image linked at its address holds every address
as the link fixed it, however its code reaches them

| Parameter | |
| :--- | :--- |
| `r` | the relocation model the code is built for |
| `held` | what the initial value holds |

### placement

```mach
pub fun placement(constant: bool, tls: bool, held: Contents, relocated: bool) *mink.model.section.Kind
```

the kind of section a defined global is placed in when it names none

a thread-local global is thread-local data, zero filled when its initial
value is every bit zero and it is not constant. a constant is read-only
data, or data read-only once relocated when the loader relocates its
initial value. any other global is data, zero filled when its initial value
is every bit zero.

| Parameter | |
| :--- | :--- |
| `constant` | the program never writes it |
| `tls` | it is thread-local |
| `held` | what its initial value holds |
| `relocated` | the loader relocates its initial value, as `loaded` answers |

### literal_key

```mach
pub fun literal_key(placed: *mink.model.section.Kind, held: Contents, bytes: *u8, size: u64, element: u64, align: u64) opt[mink.model.section.Key]
```

the key a literal is placed by, whose bytes alone say what it is, so a link keeps one copy of equal ones and two
equal literals may share an address: merged strings of element size `element` where its bytes are a run of
characters of that size whose only zero one ends it, else merged constants of its size where that size is one the
kind takes. either holds only where its alignment is at most the element size, so an entry lies at an alignment it
allows wherever its section holds it. none for a literal that holds an address, whose bytes do not say what it
refers to, or for one that is not read-only data

| Parameter | |
| :--- | :--- |
| `placed` | the kind `placement` gives it |
| `held` | what its initial value holds |
| `bytes` | its bytes, nil when every bit is zero |
| `size` | its size in bytes |
| `element` | the size of its characters, an array's integer element, zero for none |
| `align` | the alignment it is placed at |

