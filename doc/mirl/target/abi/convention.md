[mirl](../../README.md) / [target](../README.md) / [abi](README.md) / **convention**

# mirl.target.abi.convention

the calling convention contract every convention fills

a convention is a row for one architecture, system and abi, as data: its
classifiers, the registers it passes, returns and preserves by masc's handles
and how much of each preserved one it keeps, its stack and where its stack
pointer lives, its indirect results, its variadic model, its half precision
rule, its register pairing, its stack packing and its tail call rule. a
target declares the rows it calls under, one the default and the others a
function type names by mink's psabi row, in a bridge role of mirl's own
where it shares an image with another convention's code. a row has no name
of its own: its spelling is its abi's. nothing reads a row's abi to decide
what to do: a
classifier reads the row it is called through and the register rows masc
states for the handles, resolved once against a selection. a row with no
register file, as wasm's and spir-v's, resolves with no selection and holds
no registers.

Source: [`src/target/abi/convention.mach`](../../../../src/target/abi/convention.mach)

Uses types from [`mirl.target.abi.piece`](piece.md), [`mirl.target.abi.view`](view.md).

| Type | | |
| :--- | :--- | :--- |
| [`By`](#by) | `tag` | how a call's statement passes one value |
| [`Value`](#value) | `rec` | one argument or result of a call, as a classifier reads it |
| [`Call`](#call) | `rec` | a call as its classifiers read it |
| [`Classifier`](#classifier) | `def` | a classifier: it reads the resolved row it is called through and the call, and adds to the assignment |
| [`Classifiers`](#classifiers) | `rec` | a row's classifiers |
| [`Tail`](#tail) | `def` | whether a call of this assignment may be made as a tail call under the resolved row it was classified through, which reads only the row and the assignment |
| [`Link`](#link) | `tag` | where a call leaves the address it returns to |
| [`Linked`](#linked) | `rec` | a frame record the frame pointer heads, by byte offsets from the canonical frame address, the stack pointer's value at the call |
| [`Record`](#record) | `tag` | what a kept frame pointer heads |
| [`Keeper`](#keeper) | `rec` | a frame pointer register |
| [`Pointer`](#pointer) | `tag` | the frame pointer a convention keeps |
| [`Home`](#home) | `tag` | where a stack's stack pointer lives |
| [`Page`](#page) | `rec` | a probe of every page of a large frame |
| [`Probe`](#probe) | `tag` | how a prologue takes its stack |
| [`Unwind`](#unwind) | `tag` | the unwind encoding a prologue's shape must suit |
| [`Prologue`](#prologue) | `rec` | the shape of a convention's prologues |
| [`Raise`](#raise) | `rec` | an alignment a build keeps at a call in place of its row's, where the build admits what it needs, as mach's own x86-64 rows keep 32 under avx so a function holding a ymm value in its frame needs no realignment |
| [`Frame`](#frame) | `rec` | a stack in memory |
| [`Stack`](#stack) | `tag` | the stack a convention passes and keeps |
| [`Carrier`](#carrier) | `tag` | what carries the address of a result that travels by reference |
| [`Returned`](#returned) | `tag` | where a callee hands back the address of a result that traveled by reference |
| [`Indirect`](#indirect) | `rec` | indirect results |
| [`Unnamed`](#unnamed) | `tag` | where unnamed arguments travel |
| [`Words`](#words) | `rec` | the x64 shaped placement of a variadic call's arguments, one word each |
| [`Count`](#count) | `tag` | a count the caller of a variadic function sets |
| [`Areas`](#areas) | `rec` | a va_list that is a record of save areas, as its specification states it |
| [`List`](#list) | `tag` | what the va_list a c function takes as a fixed parameter is, which a front end hands on as a token of its size and alignment |
| [`Variadic`](#variadic) | `rec` | the variadic model |
| [`Passage`](#passage) | `tag` | how a value travels where the convention's specification states no passing for it, a rule mirl defines |
| [`Defined`](#defined) | `rec` | the passings a convention's row defines for the values its specification states none for, each marked mirl-defined where it is not `stated` |
| [`Half`](#half) | `tag` | how a float of a 16-bit format travels |
| [`Narrow`](#narrow) | `tag` | how an integer narrower than 32 bits travels in a general register or a word-sized stack slot, not a naturally packed stack slot whose size is the value's own |
| [`Floats`](#floats) | `tag` | the floats a convention passes in float registers |
| [`Part`](#part) | `tag` | how much of a preserved register a callee keeps |
| [`Kept`](#kept) | `rec` | a register a callee preserves, which a callee that writes it saves at the width it keeps |
| [`Pairs`](#pairs) | `tag` | which argument register a two-word value starts at, for the values the row's classifier pairs, as risc-v's unnamed ones and the 16 byte aligned ones of aapcs64 |
| [`Packing`](#packing) | `tag` | how arguments are packed in the stack area |
| [`Adjusted`](#adjusted) | `tag` | the alignment a composite that states one for itself is passed at |
| [`Convention`](#convention) | `rec` | one calling convention |
| [`Lanes`](#lanes) | `rec` | lanes a vector register class holds runs of, and what the build states for it to hold them there |
| [`Run`](#run) | `rec` | a vector register class a row of mirl's own passes a vector in runs of |
| [`Thunk`](#thunk) | `tag` | the thunk of a signature a bridge makes |
| [`Namer`](#namer) | `def` | the name of the thunk of a signature, its results and then its parameters as nodes of one view, written to the end of a vector: true once written, false for a signature no thunk of the bridge serves |
| [`Worded`](#worded) | `def` | whether a parameter or result travels through a thunk as a whole word of a general register, so that every type of its spelling shares one thunk of one integer type, as every integer and pointer of at most 64 bits shares msvc's `i8` |
| [`Decorator`](#decorator) | `def` | the name native code reaches a symbol by, written to the end of a vector: true once written, false for a name that is native already |
| [`Bridging`](#bridging) | `rec` | how a convention's code shares one image with the code of another, as arm64ec's shares x64's ("understanding arm64ec abi and assembly code") |
| [`Unadmitted`](#unadmitted) | `tag` | why a convention's psABI row is not admitted on an architecture |
| [`Conventions`](#conventions) | `rec` | the rows a target's calls are made under |
| [`Declared`](#declared) | `tag` | the conventions a target declares its calls under |
| [`Bank`](#bank) | `rec` | the registers of one class in a list, in the order the list takes them |
| [`Banks`](#banks) | `rec` | a list of registers resolved and grouped by class |
| [`Unheld`](#unheld) | `rec` | a register a row names that the selection does not hold |
| [`Error`](#error) | `tag` | why a row did not resolve against a selection |
| [`Left`](#left) | `rec` | a register a call leaves undefined but for its low bits, as aapcs64's v8 keeps its low 64 and win64's ymm6 the 128 of xmm6 |
| [`Lost`](#lost) | `rec` | what a call leaves undefined |
| [`Registers`](#registers) | `rec` | a row's registers resolved against a selection of its register file |
| [`Resolved`](#resolved) | `rec` | a row resolved for a target, once per build |

| Functions | |
| :--- | :--- |
| [`exit_routine`](#exit_routine) | the global holding the routine a convention's returns leave through, none where they return |
| [`probe_helper`](#probe_helper) | the routine a convention's prologues call to probe a frame's pages, none where they call none |
| [`probe_page`](#probe_page) | how a convention's prologues touch a frame's pages, none where they do not |
| [`run_holds`](#run_holds) | whether a build holds the lanes of vector node `at_node` in runs of `run`: the first of the run's lanes matching the vector's, by kind and width, decides, by whether the build admits what it needs |
| [`brought_rows`](#brought_rows) | the rows a row brings beside it, its bridging's and its internal row, written to `out`, which holds `BROUGHT` |
| [`calling`](#calling) | the row a function type names a convention by |
| [`names`](#names) | whether a function type's convention names a row |
| [`abi_row`](#abi_row) | the psABI row of mink's catalog a convention is on an architecture |
| [`pick`](#pick) | the row a function type's convention picks: the default for none, and otherwise the default or the other row it names, none when the target states no row of it |
| [`position`](#position) | the position of the row a function type's convention picks among every row of a set, the default first and then the others in order, none when it picks none |
| [`stated_rows`](#stated_rows) | whether a set states every row and no two rows of one abi and role |
| [`kept_of`](#kept_of) | what a row keeps of a register it preserves, none for one it does not |
| [`outside`](#outside) | whether a call of a function of row `c` may lose what it relies on when code that knows only row `platform` runs between the caller and the function, as the routine a loader binds a lazily bound call by does |
| [`stated`](#stated) | whether a row states every field, consistently |
| [`requirements_within`](#requirements_within) | whether every requirement a row and the rows it brings beside it state names only atoms below `atoms`, as `mirl.target.capability.stated.conditions_within` tests a target's declarations |
| [`unresolved`](#unresolved) | the fact a row did not resolve on, for diagnostics |
| [`loses`](#loses) | whether a call leaves register `reg` undefined, in whole or but for its low bits (`left_of`) |
| [`left_of`](#left_of) | how many low bits of register `reg` a call keeps of those it leaves undefined, 0 for none of them |
| [`call_align`](#call_align) | the alignment the stack pointer keeps at a call under a resolved row: its frame's, or the widest raise its build admits, 0 for a row with no stack in memory |
| [`rest_align`](#rest_align) | the alignment the stack pointer keeps wherever it stands under a resolved row, a prologue's stops among them: its frame's, which no build raises, 0 for a row with no stack in memory |
| [`held`](#held) | a resolved row's registers, nil for a row with no register file |
| [`bank`](#bank-1) | the registers of the first bank of a kind, empty when the list has none |
| [`width`](#width) | the width in bits of a register through the selection, none when its scale is unfixed |
| [`resolve`](#resolve) | resolve a row for a target: a row with a register file through a context's view of that file, and a row with none with no selection at all |
| [`resolved_dnit`](#resolved_dnit) | give back a resolved row's storage |
| [`resolve_all`](#resolve_all) | every row of a set resolved for a target, the default first and then the others in order |
| [`widened`](#widened) | a build's resolved rows resolved again for code made under a wider selection, as a set of extensions past the build's opens |
| [`rows_dnit`](#rows_dnit) | give back what `resolve_all` made, through the allocator its rows came from |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `UNRAISED` | `Slice[Raise]` | `Slice[Raise]{...}` | a row whose stack alignment no build raises |
| `SPECIFIED` | `Defined` | `Defined{...}` | the row of a convention whose specification states every value |
| `BROUGHT` | `usize` | `4` | the most rows a row brings beside it |
| `ALONE` | `Slice[*Convention]` | `Slice[*Convention]{...}` | no rows beside the default |
| `NONE_LOST` | `Lost` | `Lost{...}` | a call that leaves nothing undefined |

## Types

### By

```mach
pub tag By: u8 {
    platform;
    reference;
}
```

how a call's statement passes one value

| Case | Payload | |
| :--- | :--- | :--- |
| `platform` |  | as the convention's own rules place it |
| `reference` |  | by reference to a copy the caller makes and owns, whatever the convention would do |

### Value

```mach
pub rec Value {
    node:      u32;
    named:     bool;
    by:        By;
    extension: Extension;
}
```

one argument or result of a call, as a classifier reads it

| Field | Type | |
| :--- | :--- | :--- |
| `node` | `u32` | its root in the call's view |
| `named` | `bool` | whether it is a named argument, true for every result |
| `by` | `By` | how the call's statement passes it |
| `extension` | `Extension` | how the signature extends it, which `classify` applies to the pieces a row fills as declared |

### Call

```mach
pub rec Call {
    view:      *mirl.target.abi.view.View;
    arguments: Slice[Value];
    results:   Slice[Value];
    variadic:  bool;
}
```

a call as its classifiers read it

| Field | Type | |
| :--- | :--- | :--- |
| `view` | `*mirl.target.abi.view.View` | the nodes of every value |
| `arguments` | `Slice[Value]` | the arguments, in order |
| `results` | `Slice[Value]` | the results, in order |
| `variadic` | `bool` | whether the call is of a variadic function, which it is where its statement names a first unnamed argument, even one past its last, so a row that places a variadic call's named arguments apart from another call's reads it |

### Classifier

```mach
pub def Classifier: fun(*Resolved, *Call, *Assignment) err[mirl.target.abi.piece.Error]
```

a classifier: it reads the resolved row it is called through and the call,
and adds to the assignment. the result classifier runs first and the
argument classifier after it, so the arguments see which results travel by
reference

### Classifiers

```mach
pub rec Classifiers {
    results:   Classifier;
    arguments: Classifier;
}
```

a row's classifiers

| Field | Type | |
| :--- | :--- | :--- |
| `results` | `Classifier` | the result classifier |
| `arguments` | `Classifier` | the argument classifier |

### Tail

```mach
pub def Tail: fun(*Resolved, *Assignment) bool
```

whether a call of this assignment may be made as a tail call under the
resolved row it was classified through, which reads only the row and the
assignment

### Link

```mach
pub tag Link: u8 {
    unstated;
    none;
    stack;
    register: masc.core.register.Id;
}
```

where a call leaves the address it returns to

| Case | Payload | |
| :--- | :--- | :--- |
| `none` |  | in no place code can reach, as wasm's call stack keeps it |
| `stack` |  | pushed by the call, one word below the canonical frame address, as x86-64 places it |
| `register` | `masc.core.register.Id` | in this register, as risc-v's ra and aarch64's x30 |

### Linked

```mach
pub rec Linked {
    pointer:  i64;
    previous: i64;
    link:     i64;
}
```

a frame record the frame pointer heads, by byte offsets from the canonical
frame address, the stack pointer's value at the call

| Field | Type | |
| :--- | :--- | :--- |
| `pointer` | `i64` | where the frame pointer points, as 0 on risc-v and -16 on x86-64 and aarch64 |
| `previous` | `i64` | where the caller's frame pointer is saved |
| `link` | `i64` | where the return address is saved, or was pushed |

### Record

```mach
pub tag Record: u8 {
    unstated;
    free;
    linked: Linked;
}
```

what a kept frame pointer heads

| Case | Payload | |
| :--- | :--- | :--- |
| `free` |  | no record, the frame pointer pointing where the frame chooses, as windows x64 lets it |
| `linked` | `Linked` | a frame record of the caller's frame pointer and the return address |

### Keeper

```mach
pub rec Keeper {
    register: masc.core.register.Id;
    record:   Record;
    always:   bool;
    base:     masc.core.register.Id;
}
```

a frame pointer register

| Field | Type | |
| :--- | :--- | :--- |
| `register` | `masc.core.register.Id` | the register |
| `record` | `Record` | what it heads |
| `always` | `bool` | whether every function keeps it, as darwin's arm64 does, rather than only the functions whose frame the stack pointer cannot address |
| `base` | `masc.core.register.Id` | the preserved register a frame that realigns its stack pointer and moves it otherwise holds the realigned stack pointer in, off which it addresses its locals |

### Pointer

```mach
pub tag Pointer: u8 {
    unstated;
    none;
    register: Keeper;
}
```

the frame pointer a convention keeps

| Case | Payload | |
| :--- | :--- | :--- |
| `none` |  | there is none, as on wasm, so no frame moves its stack pointer past a fixed size |
| `register` | `Keeper` | the register and its record |

### Home

```mach
pub tag Home: u8 {
    unstated;
    register: masc.core.register.Id;
    global:   str;
}
```

where a stack's stack pointer lives

| Case | Payload | |
| :--- | :--- | :--- |
| `register` | `masc.core.register.Id` | in this register, as risc-v's sp and x86-64's rsp |
| `global` | `str` | in the global of this symbol, as wasm's __stack_pointer |

### Page

```mach
pub rec Page {
    bytes:   u64;
    helper:  opt[str];
    routine: opt[Routine];
    takes:   masc.core.register.Id;
    changes: Slice[masc.core.register.Id];
}
```

a probe of every page of a large frame

| Field | Type | |
| :--- | :--- | :--- |
| `bytes` | `u64` | the most the stack pointer moves past an address the prologue last touched, a power of two, as the 4096 byte guard page of linux and windows |
| `helper` | `opt[str]` | the routine the prologue calls to probe, as windows' __chkstk, none where the prologue probes inline, as linux's stack clash probes |
| `routine` | `opt[Routine]` | the routine itself, which mirl writes and delivers under that name, so a link needs no C run time for it |
| `takes` | `masc.core.register.Id` | the register the routine takes the bytes in, rf.NONE with no routine |
| `changes` | `Slice[masc.core.register.Id]` | the registers the routine leaves changed, each with the rows lying within it. it keeps every other register and writes no memory, the stack pointer and the bytes register as the call found them |

### Probe

```mach
pub tag Probe: u8 {
    unstated;
    none;
    page: Page;
}
```

how a prologue takes its stack

| Case | Payload | |
| :--- | :--- | :--- |
| `none` |  | it moves the stack pointer by the whole frame at once, as risc-v |
| `page` | `Page` | it touches each page of a frame larger than one, in order |

### Unwind

```mach
pub tag Unwind: u8 {
    unstated;
    none;
    dwarf;
    seh;
    compact;
    seh_arm64;
}
```

the unwind encoding a prologue's shape must suit

| Case | Payload | |
| :--- | :--- | :--- |
| `none` |  | none, as wasm, whose call stack no unwinder walks, so a frame states no call frame rules |
| `dwarf` |  | call frame information, which states any shape, as risc-v |
| `seh` |  | windows' unwind codes, which state only saves and one stack and frame pointer move in a fixed order before the body, the frame pointer set at most 240 bytes above the stack pointer, a multiple of 16 |
| `compact` |  | compact unwind, which states a frame whose record is the first pair saved, as darwin's arm64 `stp fp, lr` |
| `seh_arm64` |  | windows' arm64 unwind codes, one per prologue instruction, which state saves at or above the stack pointer, allocations of fixed size and a frame pointer set at most 2040 bytes above the stack pointer, a multiple of 8 |

### Prologue

```mach
pub rec Prologue {
    probe:      Probe;
    pair_saves: bool;
    apart:      bool;
    unwind:     Unwind;
}
```

the shape of a convention's prologues

| Field | Type | |
| :--- | :--- | :--- |
| `probe` | `Probe` | how a prologue takes its stack |
| `pair_saves` | `bool` | whether registers are saved and restored in pairs, as aarch64's stp and ldp |
| `apart` | `bool` | whether the saves take a move of the stack pointer of their own before the locals take a second, as windows arm64's prologue, so a frame pointer set at the saves stays near the stack pointer and a probe routine called for the locals' move finds the link register saved. a row whose calls write a link register and whose prologue calls a probe routine moves apart |
| `unwind` | `Unwind` | the unwind encoding the shape must suit |

### Raise

```mach
pub rec Raise {
    align: u64;
    needs: masc.core.requirement.Requirement;
}
```

an alignment a build keeps at a call in place of its row's, where the build
admits what it needs, as mach's own x86-64 rows keep 32 under avx so a
function holding a ymm value in its frame needs no realignment

| Field | Type | |
| :--- | :--- | :--- |
| `align` | `u64` | the alignment, a power of two |
| `needs` | `masc.core.requirement.Requirement` | what the build must admit |

### Frame

```mach
pub rec Frame {
    align:        u64;
    raised:       Slice[Raise];
    red:          u64;
    shadow:       u64;
    link:         Link;
    pointer:      Pointer;
    pointer_home: Home;
    prologue:     Prologue;
    exit:         opt[str];
}
```

a stack in memory

| Field | Type | |
| :--- | :--- | :--- |
| `align` | `u64` | the alignment the stack pointer keeps at a call under every build, a power of two |
| `raised` | `Slice[Raise]` | the builds that keep a wider one (`call_align`) |
| `red` | `u64` | the bytes below the stack pointer a leaf may use |
| `shadow` | `u64` | the bytes the caller reserves above its arguments for the callee, as on windows x64 |
| `link` | `Link` | where a call leaves its return address |
| `pointer` | `Pointer` | the frame pointer |
| `pointer_home` | `Home` | where the stack pointer lives |
| `prologue` | `Prologue` | the shape of its prologues |
| `exit` | `opt[str]` | the global holding the routine a return leaves through in place of returning, past the epilogue, none for a plain return. an arm64ec entry thunk hands its caller back to the emulator through __os_arm64x_dispatch_ret, its link register holding the x64 return address (microsoft's "understanding arm64ec abi and assembly code", entry thunks) |

### Stack

```mach
pub tag Stack: u8 {
    unstated;
    none;
    memory: Frame;
}
```

the stack a convention passes and keeps

| Case | Payload | |
| :--- | :--- | :--- |
| `none` |  | there is no stack in memory, as on spir-v |
| `memory` | `Frame` | a stack in memory |

### Carrier

```mach
pub tag Carrier: u8 {
    unstated;
    none;
    first;
    register: masc.core.register.Id;
}
```

what carries the address of a result that travels by reference

| Case | Payload | |
| :--- | :--- | :--- |
| `none` |  | no result travels by reference, as on spir-v |
| `first` |  | an implicit first argument, placed as the first argument would be |
| `register` | `masc.core.register.Id` | this register, outside the argument registers, as aarch64's x8 |

### Returned

```mach
pub tag Returned: u8 {
    unstated;
    none;
    register: masc.core.register.Id;
}
```

where a callee hands back the address of a result that traveled by reference

| Case | Payload | |
| :--- | :--- | :--- |
| `none` |  | nowhere |
| `register` | `masc.core.register.Id` | this register, as system v x86-64's rax |

### Indirect

```mach
pub rec Indirect {
    carrier:  Carrier;
    returned: Returned;
}
```

indirect results

| Field | Type | |
| :--- | :--- | :--- |
| `carrier` | `Carrier` | what carries the address in |
| `returned` | `Returned` | where the callee hands it back |

### Unnamed

```mach
pub tag Unnamed: u8 {
    unstated;
    none;
    named;
    integer;
    stack;
    both;
    general;
    words: Words;
}
```

where unnamed arguments travel

| Case | Payload | |
| :--- | :--- | :--- |
| `none` |  | the convention has no unnamed arguments |
| `named` |  | as named ones of their types would |
| `integer` |  | by the integer rule alone, as on risc-v |
| `stack` |  | all on the stack, as apple's arm64 places them |
| `both` |  | as named ones, a float also copied to the integer register of its position, as windows x64 does |
| `general` |  | every argument of a variadic call, named or not, as words of one area whose first words the general argument registers hold, each at its alignment and no vector register taken, as windows arm64 places them |
| `words` | `Words` | every argument of a variadic call, named or not, as one word of its own, x64's, in the first general argument registers the row states and then in the stack's 8 byte slots, a float in its word and no vector register taken, and the callee handed the stack words' address and size in registers, as arm64ec places them |

### Words

```mach
pub rec Words {
    registers: u32;
    address:   masc.core.register.Id;
    size:      masc.core.register.Id;
}
```

the x64 shaped placement of a variadic call's arguments, one word each.
a composite of 1, 2, 4 or 8 bytes travels in its word, and any other
composite and any value wider than a word by reference to a copy, whose
address takes the word, as x64 passes them

| Field | Type | |
| :--- | :--- | :--- |
| `registers` | `u32` | how many of the row's general argument registers take the first words, the rest going on the stack |
| `address` | `masc.core.register.Id` | the register the caller sets to the address of the first stack word, the stack pointer at the call |
| `size` | `masc.core.register.Id` | the register the caller sets to the bytes of the stack words |

### Count

```mach
pub tag Count: u8 {
    unstated;
    none;
    register: masc.core.register.Id;
}
```

a count the caller of a variadic function sets

| Case | Payload | |
| :--- | :--- | :--- |
| `none` |  | there is none |
| `register` | `masc.core.register.Id` | this register holds how many vector registers carry arguments, named whole as an argument register is, as system v x86-64's rax, whose al the callee reads |

### Areas

```mach
pub rec Areas {
    size:  u64;
    align: u64;
}
```

a va_list that is a record of save areas, as its specification states it

| Field | Type | |
| :--- | :--- | :--- |
| `size` | `u64` | its bytes |
| `align` | `u64` | its alignment, a power of two |

### List

```mach
pub tag List: u8 {
    unstated;
    none;
    pointer;
    areas: Areas;
}
```

what the va_list a c function takes as a fixed parameter is, which a front
end hands on as a token of its size and alignment. nothing mirl compiles
reads one, since no function with a body is variadic

| Case | Payload | |
| :--- | :--- | :--- |
| `none` |  | the convention has no va_list |
| `pointer` |  | one pointer |
| `areas` | `Areas` | a record of separate save areas, one per register class, passed as the record itself, as aapcs64 keeps |

### Variadic

```mach
pub rec Variadic {
    unnamed: Unnamed;
    count:   Count;
    list:    List;
}
```

the variadic model

| Field | Type | |
| :--- | :--- | :--- |
| `unnamed` | `Unnamed` | where unnamed arguments travel |
| `count` | `Count` | the count a caller sets |
| `list` | `List` | the va_list of the convention |

### Passage

```mach
pub tag Passage: u8 {
    unstated;
    stated;
    reference;
    memory;
    direct;
    float;
    integer;
    lanes;
}
```

how a value travels where the convention's specification states no
passing for it, a rule mirl defines. no spec states it, so a spec that
later states the case replaces the one row that holds it

| Case | Payload | |
| :--- | :--- | :--- |
| `stated` |  | the specification states every such value, so no rule of mirl's applies |
| `reference` |  | by reference to a copy the caller makes, its address taking the place the row gives an address, and a result through the row's indirect result |
| `memory` |  | whole on the stack as an argument, and as a result by reference, as the row's own values in memory travel |
| `direct` |  | as the one value of its own the row's calls carry, by reference where none holds it |
| `float` |  | as the convention's floats of the next wider format it passes do |
| `integer` |  | as an integer of the value's bytes |
| `lanes` |  | as an integer of the value's bytes where its lanes are integers and as a float of them where they are floats |

### Defined

```mach
pub rec Defined {
    vectors: Passage;
    small:   Passage;
    wide:    Passage;
    halves:  Passage;
}
```

the passings a convention's row defines for the values its specification
states none for, each marked mirl-defined where it is not `stated`

| Field | Type | |
| :--- | :--- | :--- |
| `vectors` | `Passage` | a vector of a size the specification states no type of, but for one `small` holds |
| `small` | `Passage` | a vector of 1, 2 or 4 bytes, where the specification states no type of that size |
| `wide` | `Passage` | an integer wider than every integer the specification states |
| `halves` | `Passage` | a 16-bit float, where the specification states none |

### Half

```mach
pub tag Half: u8 {
    unstated;
    float;
    integer;
}
```

how a float of a 16-bit format travels

| Case | Payload | |
| :--- | :--- | :--- |
| `float` |  | as the convention's other floats do |
| `integer` |  | as an integer of its 16 bits |

### Narrow

```mach
pub tag Narrow: u8 {
    unstated;
    declared;
    undefined;
    offered;
}
```

how an integer narrower than 32 bits travels in a general register or a
word-sized stack slot, not a naturally packed stack slot whose size is the value's own

| Case | Payload | |
| :--- | :--- | :--- |
| `declared` |  | extended as the signature's signedness gives, as risc-v and darwinpcs have the caller extend it |
| `undefined` |  | the bits above it hold anything, as aapcs64 leaves them |
| `offered` |  | a caller extends an argument whose signature states an extension and leaves the bits of any other, and nothing that receives one relies on them, as the psabi leaves them to the two sides. a result's bits hold anything |

### Floats

```mach
pub tag Floats: u8 {
    unstated;
    none;
    widest: u32;
}
```

the floats a convention passes in float registers

| Case | Payload | |
| :--- | :--- | :--- |
| `none` |  | it passes no float in float registers |
| `widest` | `u32` | it passes a float this many bits wide or narrower there |

### Part

```mach
pub tag Part: u8 {
    unstated;
    whole;
    low: u32;
}
```

how much of a preserved register a callee keeps

| Case | Payload | |
| :--- | :--- | :--- |
| `whole` |  | all of it, at whatever width the selection gives the register |
| `low` | `u32` | its low this many bits, as risc-v keeps flen bits of a wider float register and aapcs64 the low 64 bits of v8 to v15. a call clobbers the rest, so where the selection's register is wider the register is preserved by a callee and clobbered for a caller |

### Kept

```mach
pub rec Kept {
    register: masc.core.register.Id;
    bits:     Part;
    natural:  u32;
}
```

a register a callee preserves, which a callee that writes it saves at the
width it keeps

| Field | Type | |
| :--- | :--- | :--- |
| `register` | `masc.core.register.Id` | the register |
| `bits` | `Part` | how much of it the callee keeps |
| `natural` | `u32` | the bits of it the architecture's own convention keeps, the width an unwind encoding restores of a save that states none, 0 where that is `bits`. a row keeping more, as aarch64's vector pcs keeps q8 whole where aapcs64 keeps its low 64 bits, states it, so its saves state their width |

### Pairs

```mach
pub tag Pairs: u8 {
    unstated;
    even;
    any;
}
```

which argument register a two-word value starts at, for the values the
row's classifier pairs, as risc-v's unnamed ones and the 16 byte aligned
ones of aapcs64

| Case | Payload | |
| :--- | :--- | :--- |
| `even` |  | an even numbered one, skipping an odd one left free |
| `any` |  | the next free one |

### Packing

```mach
pub tag Packing: u8 {
    unstated;
    slot;
    natural;
}
```

how arguments are packed in the stack area

| Case | Payload | |
| :--- | :--- | :--- |
| `slot` |  | each in its own slots of the row's word, as risc-v and system v place them |
| `natural` |  | each at its own alignment and size, a homogeneous aggregate among them, but any other composite, whose size is made whole words before it is placed, in slots, as darwin's arm64 packs them |

### Adjusted

```mach
pub tag Adjusted: u8 {
    stated;
    natural;
}
```

the alignment a composite that states one for itself is passed at. a
homogeneous aggregate passed on the stack is at its members' under either

| Case | Payload | |
| :--- | :--- | :--- |
| `stated` |  | the one it states, as every row but aapcs64's reads an argument's alignment |
| `natural` |  | its members', as aapcs64 passes a copy of it (rule b.6) |

### Convention

```mach
pub rec Convention {
    abi:         *mink.catalog.arch.Abi;
    role:        Role;
    requires:    masc.core.requirement.Requirement;
    file:        opt[*masc.core.register.File];
    classifiers: Classifiers;
    word:        Bits;
    floats:      Floats;
    passing:     Slice[masc.core.register.Id];
    returning:   Slice[masc.core.register.Id];
    preserved:   Slice[Kept];
    reserved:    Slice[masc.core.register.Id];
    stack:       Stack;
    indirect:    Indirect;
    variadic:    Variadic;
    half:        Half;
    defined:     Defined;
    narrow:      Narrow;
    pairs:       Pairs;
    packing:     Packing;
    tail:        Tail;
    descriptor:  opt[Slice[masc.core.register.Id]];
    leading:     opt[masc.core.register.Id];
    bridging:    opt[*Bridging];
    internal:    opt[*Convention];
    spread:      u32;
    runs:        Slice[Run];
    case:        opt[masc.core.register.Id];
    adjusted:    Adjusted;
}
```

one calling convention

| Field | Type | |
| :--- | :--- | :--- |
| `abi` | `*mink.catalog.arch.Abi` | the psABI row of mink's catalog it is, whose traits its objects state, as the float ABI of a risc-v object, and which a function type names it by. the row is mink's own, as `riscv.RISCV_LP64D`, and is admitted only on the architecture mink states it for, so ilp32e is a row of riscv32e alone |
| `role` | `Role` | the role it plays beside its abi's own row, own for every row but a bridge's |
| `requires` | `masc.core.requirement.Requirement` | what it needs of a baseline over the atoms of masc's catalog of the architecture's set, as lp64d needs D. no requirement holds over every baseline |
| `file` | `opt[*masc.core.register.File]` | the register file its registers are named in, none where there is none, as on spir-v and wasm |
| `classifiers` | `Classifiers` | its result and argument classifiers |
| `word` | `Bits` | the bits of one argument word, the width of its integer argument registers and of the stack slots it rounds to |
| `floats` | `Floats` | the floats it passes in float registers |
| `passing` | `Slice[masc.core.register.Id]` | the argument registers, each class in the order they are taken |
| `returning` | `Slice[masc.core.register.Id]` | the result registers, each class in the order they are taken |
| `preserved` | `Slice[Kept]` | the registers a callee preserves, and how much of each |
| `reserved` | `Slice[masc.core.register.Id]` | the registers no call clobbers and nothing allocates, those a selection does not hold left out where it resolves, as a float status register under a build with no float unit |
| `stack` | `Stack` | its stack |
| `indirect` | `Indirect` | its indirect results |
| `variadic` | `Variadic` | its variadic model |
| `half` | `Half` | how a 16-bit float travels |
| `defined` | `Defined` | the passings mirl defines for what its specification states no passing for |
| `narrow` | `Narrow` | how an integer narrower than 32 bits travels |
| `pairs` | `Pairs` | which register a two-word value its classifier pairs starts at |
| `packing` | `Packing` | how its stack arguments are packed |
| `tail` | `Tail` | its tail call rule |
| `descriptor` | `opt[Slice[masc.core.register.Id]]` | the registers a call to a thread-local descriptor's resolver leaves undefined, which keeps every other, none for a row that makes no such call |
| `leading` | `opt[masc.core.register.Id]` | the register the first argument travels in ahead of the row's placement of the rest, a word, as an arm64ec thunk takes the callee's address in x9, none for a row whose classifiers place every argument |
| `bridging` | `opt[*Bridging]` | how the row's code shares an image with code of another convention, none for a row whose code shares it with none |
| `internal` | `opt[*Convention]` | mach's own row beside this one, for calls no foreign code makes or takes, its frame this row's and its placement mirl's own, none for a row with none |
| `spread` | `u32` | the most words of registers one value travels in under a row of mirl's own, past which it travels in memory, 0 for a row whose specification places every value |
| `runs` | `Slice[Run]` | the vector register classes a row passes a vector whole in, widest first, none for a row with none: a row of mirl's own passes a vector in runs of them, and windows x64 returns an __m256 or __m512 in one |
| `case` | `opt[masc.core.register.Id]` | the flag a row of mirl's own returns the case of a tag of two cases in, its payload alone in the result registers, none for a row that keeps the case with the payload (doc/machine/convention.md) |
| `adjusted` | `Adjusted` | the alignment a composite that states its own is passed at |

### Lanes

```mach
pub rec Lanes {
    float: bool;
    bits:  u32;
    needs: masc.core.requirement.Requirement;
}
```

lanes a vector register class holds runs of, and what the build states for
it to hold them there

| Field | Type | |
| :--- | :--- | :--- |
| `float` | `bool` | whether the lanes are floats, integers and pointers otherwise |
| `bits` | `u32` | the width of each lane, 0 for every width of the kind |
| `needs` | `masc.core.requirement.Requirement` | what the build must state |

### Run

```mach
pub rec Run {
    class: u16;
    bytes: u64;
    lanes: Slice[Lanes];
}
```

a vector register class a row of mirl's own passes a vector in runs of. a
vector of a power of two of whole runs, at most the row's spread of them,
whose lanes the first class of the row holding them takes, travels in that
many next vector registers, each run in the class's view of one, so a
64-byte vector takes one register of 64 bytes, two of 32 or four of 16,
whichever is widest. any other vector is classified by its words

| Field | Type | |
| :--- | :--- | :--- |
| `class` | `u16` | the register class a run lies in, a view of the row's vector registers |
| `bytes` | `u64` | the bytes one run holds |
| `lanes` | `Slice[Lanes]` | the lanes the class holds runs of, the first match deciding |

### Thunk

```mach
pub tag Thunk: u8 {
    entry;
    exit;
}
```

the thunk of a signature a bridge makes

| Case | Payload | |
| :--- | :--- | :--- |
| `entry` |  | the thunk an emulated caller enters a native function through |
| `exit` |  | the thunk a native caller leaves for an emulated callee through |

### Namer

```mach
pub def Namer: fun(Thunk, *mirl.target.abi.view.View, Slice[u32], Slice[u32], *Vector[u8]) res[bool, std.allocator.Error]
```

the name of the thunk of a signature, its results and then its parameters
as nodes of one view, written to the end of a vector: true once written,
false for a signature no thunk of the bridge serves

### Worded

```mach
pub def Worded: fun(*mirl.target.abi.view.View, u32) bool
```

whether a parameter or result travels through a thunk as a whole word of a
general register, so that every type of its spelling shares one thunk of
one integer type, as every integer and pointer of at most 64 bits shares
msvc's `i8`

### Decorator

```mach
pub def Decorator: fun(View, *Vector[u8]) res[bool, std.allocator.Error]
```

the name native code reaches a symbol by, written to the end of a vector:
true once written, false for a name that is native already

### Bridging

```mach
pub rec Bridging {
    foreign:  *Convention;
    native:   *Convention;
    check:    *Convention;
    checker:  str;
    dispatch: str;
    name:     Namer;
    worded:   Worded;
    decorate: Decorator;
    guest:    Decorator;
}
```

how a convention's code shares one image with the code of another, as
arm64ec's shares x64's ("understanding arm64ec abi and assembly code"). an
emulated caller enters a native function through the entry thunk of its
signature, a native caller leaves for an emulated callee through the exit
thunk of the callee's, every indirect call is checked first, and native
code reaches a function by a name of its own, the name the other code
reaches it by standing in for it until the link finds that defined

| Field | Type | |
| :--- | :--- | :--- |
| `foreign` | `*Convention` | the row the other convention's code is reached under, in this row's registers, the callee's address leading. a target of the row states it, and the next two, beside its own |
| `native` | `*Convention` | this row with the callee's address leading, which a checked call and an exit thunk are made under |
| `check` | `*Convention` | the row of the call that checks an indirect callee |
| `checker` | `str` | the global holding the address of the routine that checks an indirect callee: given the callee and the exit thunk of its signature, it hands back what to call and the address the exit thunk leaves for |
| `dispatch` | `str` | the global holding the address of the routine an exit thunk leaves for the emulated callee through |
| `name` | `Namer` | the name of a signature's thunk |
| `worded` | `Worded` | which parameters and results a thunk widens to a word |
| `decorate` | `Decorator` | the name native code reaches a function by |
| `guest` | `Decorator` | the name of the thunk a native caller of a function the image may define in emulated code reaches it through, from the function's decorated name |

### Unadmitted

```mach
pub tag Unadmitted: u8 {
    unstated;
    arch: *mink.catalog.arch.Arch;
}
```

why a convention's psABI row is not admitted on an architecture

| Case | Payload | |
| :--- | :--- | :--- |
| `unstated` |  | the convention leaves its abi unstated |
| `arch` | `*mink.catalog.arch.Arch` | the row is for this other architecture |

### Conventions

```mach
pub rec Conventions {
    default: *Convention;
    rows:    Slice[*Convention];
}
```

the rows a target's calls are made under

| Field | Type | |
| :--- | :--- | :--- |
| `default` | `*Convention` | the row its tuple names, of every call and function whose type names none |
| `rows` | `Slice[*Convention]` | the other rows of its architecture whose requirements hold over its baseline, which a function type may name |

### Declared

```mach
pub tag Declared: u8 {
    unstated;
    uncarried: *mink.catalog.arch.Abi;
    rows:      Conventions;
}
```

the conventions a target declares its calls under

| Case | Payload | |
| :--- | :--- | :--- |
| `uncarried` | `*mink.catalog.arch.Abi` | the target's tuple names a member of its architecture's convention axis, this psabi row, that mirl has no row for yet, so its calls are refused |
| `rows` | `Conventions` | its rows |

### Bank

```mach
pub rec Bank {
    class: u16;
    kind:  masc.core.register.Kind;
    first: u32;
    count: u32;
}
```

the registers of one class in a list, in the order the list takes them

| Field | Type | |
| :--- | :--- | :--- |
| `class` | `u16` | the class's row in the register file |
| `kind` | `masc.core.register.Kind` | what its members hold |
| `first` | `u32` | its first register in the list's grouped registers |
| `count` | `u32` | how many it has |

### Banks

```mach
pub rec Banks {
    registers: Slice[masc.core.register.Id];
    banks:     Slice[Bank];
}
```

a list of registers resolved and grouped by class

| Field | Type | |
| :--- | :--- | :--- |
| `registers` | `Slice[masc.core.register.Id]` | the registers, each class's together in the list's order |
| `banks` | `Slice[Bank]` | one per class, in the order each class first appears |

### Unheld

```mach
pub rec Unheld {
    register: masc.core.register.Id;
    absent:   masc.core.register.Absent;
}
```

a register a row names that the selection does not hold

| Field | Type | |
| :--- | :--- | :--- |
| `register` | `masc.core.register.Id` | the row's register |
| `absent` | `masc.core.register.Absent` | why the selection refuses it |

### Error

```mach
pub tag Error: u8 {
    alloc: std.allocator.Error;
    unstated;
    file;
    register: Unheld;
    kinds:    u16;
    word:     masc.core.register.Id;
    floats:   masc.core.register.Id;
    coverage: masc.core.register.Id;
    kept:     masc.core.register.Id;
    home:     masc.core.register.Id;
}
```

why a row did not resolve against a selection

| Case | Payload | |
| :--- | :--- | :--- |
| `alloc` | `std.allocator.Error` | the allocator refused storage |
| `unstated` |  | the row leaves a field unstated or states it inconsistently |
| `file` |  | the row has a register file and the selection is of another one, or there is no selection to resolve it through |
| `register` | `Unheld` | a register the selection does not hold |
| `kinds` | `u16` | two classes of one kind in one list, by the second class's row |
| `word` | `masc.core.register.Id` | an integer argument register whose width is not the row's word |
| `floats` | `masc.core.register.Id` | a float argument register narrower than the widest float the row passes in one |
| `coverage` | `masc.core.register.Id` | a register sharing storage with a preserved or reserved one where neither lies within the other |
| `kept` | `masc.core.register.Id` | a preserved register the row keeps more bits of than the selection gives it |
| `home` | `masc.core.register.Id` | the register the row homes its stack pointer in, which masc does not flag the stack pointer |

### Left

```mach
pub rec Left {
    register: masc.core.register.Id;
    bits:     u64;
}
```

a register a call leaves undefined but for its low bits, as aapcs64's v8 keeps its low 64 and win64's ymm6 the 128 of
xmm6

| Field | Type | |
| :--- | :--- | :--- |
| `register` | `masc.core.register.Id` | the register |
| `bits` | `u64` | how many of its low bits hold after the call what they held before |

### Lost

```mach
pub rec Lost {
    registers: Slice[masc.core.register.Id];
    left:      Slice[Left];
}
```

what a call leaves undefined

| Field | Type | |
| :--- | :--- | :--- |
| `registers` | `Slice[masc.core.register.Id]` | the registers, sorted. a call keeps one it does not name, though it may share storage with one named |
| `left` | `Slice[Left]` | those of them whose low bits it keeps, sorted by register |

### Registers

```mach
pub rec Registers {
    context:    *masc.core.state.Context;
    passing:    Banks;
    returning:  Banks;
    preserved:  Slice[masc.core.register.Id];
    reserved:   Slice[masc.core.register.Id];
    clobbered:  Lost;
    carrier:    opt[masc.core.register.Id];
    returned:   opt[masc.core.register.Id];
    count:      opt[masc.core.register.Id];
    link:       opt[masc.core.register.Id];
    pointer:    opt[masc.core.register.Id];
    base:       opt[masc.core.register.Id];
    stack:      opt[masc.core.register.Id];
    descriptor: opt[Lost];
}
```

a row's registers resolved against a selection of its register file

| Field | Type | |
| :--- | :--- | :--- |
| `context` | `*masc.core.state.Context` | the context whose view of the row's file the row is resolved through, the build's or a wider one code is made under (`widened`), which must outlive it |
| `passing` | `Banks` | the argument registers |
| `returning` | `Banks` | the result registers |
| `preserved` | `Slice[masc.core.register.Id]` | every register a callee preserves, wholly or in part, sorted. a callee saves each it writes at the width the row keeps it |
| `reserved` | `Slice[masc.core.register.Id]` | the reserved registers, sorted |
| `clobbered` | `Lost` | what a call under the row leaves undefined: every register the selection holds but those within a preserved part, the reserved ones and masc's zero and program counter |
| `carrier` | `opt[masc.core.register.Id]` | the register carrying an indirect result's address, when the row names one |
| `returned` | `opt[masc.core.register.Id]` | the register a callee hands that address back in, when named |
| `count` | `opt[masc.core.register.Id]` | the register a variadic caller sets its count in, when named |
| `link` | `opt[masc.core.register.Id]` | the register a call leaves its return address in, when named |
| `pointer` | `opt[masc.core.register.Id]` | the frame pointer register, when the row has one |
| `base` | `opt[masc.core.register.Id]` | the base register beside it (`Keeper.base`), when the row has one |
| `stack` | `opt[masc.core.register.Id]` | the stack pointer register, when the row homes it in one |
| `descriptor` | `opt[Lost]` | the registers a call to a thread-local descriptor's resolver leaves undefined, none for a row that makes no such call |

### Resolved

```mach
pub rec Resolved {
    a:         *std.allocator.Allocator;
    row:       *Convention;
    registers: opt[Registers];
    context:   opt[*masc.core.state.Context];
}
```

a row resolved for a target, once per build

| Field | Type | |
| :--- | :--- | :--- |
| `a` | `*std.allocator.Allocator` | the allocator its storage came from |
| `row` | `*Convention` | the row |
| `registers` | `opt[Registers]` | its registers resolved against the build's selection, or a wider one code is made under (`widened`), none for a row with no register file, which resolves with no selection |
| `context` | `opt[*masc.core.state.Context]` | the build's selection, which a classifier reads where a value's passing depends on what the build holds, none for no selection |

## Functions

### exit_routine

```mach
pub fun exit_routine(c: *Convention) opt[str]
```

the global holding the routine a convention's returns leave through, none
where they return

### probe_helper

```mach
pub fun probe_helper(c: *Convention) opt[str]
```

the routine a convention's prologues call to probe a frame's pages, none
where they call none

### probe_page

```mach
pub fun probe_page(c: *Convention) opt[Page]
```

how a convention's prologues touch a frame's pages, none where they do not

### run_holds

```mach
pub fun run_holds(context: opt[*masc.core.state.Context], v: *mirl.target.abi.view.View, at_node: u32, run: *Run) bool
```

whether a build holds the lanes of vector node `at_node` in runs of `run`:
the first of the run's lanes matching the vector's, by kind and width,
decides, by whether the build admits what it needs

### brought_rows

```mach
pub fun brought_rows(c: *Convention, out: **Convention) usize
```

the rows a row brings beside it, its bridging's and its internal row,
written to `out`, which holds `BROUGHT`

### calling

```mach
pub fun calling(c: *Convention) Calling
```

the row a function type names a convention by

### names

```mach
pub fun names(c: *Convention, k: Calling) bool
```

whether a function type's convention names a row

### abi_row

```mach
pub fun abi_row(c: *Convention, arch: *mink.catalog.arch.Arch) res[*mink.catalog.arch.Abi, Unadmitted]
```

the psABI row of mink's catalog a convention is on an architecture

### pick

```mach
pub fun pick(c: *Conventions, k: opt[Calling]) opt[*Convention]
```

the row a function type's convention picks: the default for none, and
otherwise the default or the other row it names, none when the target
states no row of it

### position

```mach
pub fun position(c: *Conventions, k: opt[Calling]) opt[usize]
```

the position of the row a function type's convention picks among every row
of a set, the default first and then the others in order, none when it
picks none

### stated_rows

```mach
pub fun stated_rows(c: *Conventions) bool
```

whether a set states every row and no two rows of one abi and role

### kept_of

```mach
pub fun kept_of(c: *Convention, reg: masc.core.register.Id) opt[Kept]
```

what a row keeps of a register it preserves, none for one it does not

### outside

```mach
pub fun outside(c: *Convention, platform: *Convention) bool
```

whether a call of a function of row `c` may lose what it relies on when code that knows only row `platform` runs
between the caller and the function, as the routine a loader binds a lazily bound call by does

such code keeps every register `platform` hands a callee, so that the function gets its arguments, and every one a
callee of `platform` preserves. a register row `c` hands a callee beyond both, or one a caller of row `c` trusts its
callee to keep more of, is lost. a register is the same one only by its own id, so a view of another counts as lost

### stated

```mach
pub fun stated(c: *Convention) bool
```

whether a row states every field, consistently

### requirements_within

```mach
pub fun requirements_within(c: *Convention, atoms: u32) bool
```

whether every requirement a row and the rows it brings beside it state names
only atoms below `atoms`, as `mirl.target.capability.stated.conditions_within` tests
a target's declarations

| Parameter | |
| :--- | :--- |
| `c` | the row |
| `atoms` | the count of the catalog of the target's instruction set and its state values |

### unresolved

```mach
pub fun unresolved(u: Error) str
```

the fact a row did not resolve on, for diagnostics

### loses

```mach
pub fun loses(x: *Lost, reg: masc.core.register.Id) bool
```

whether a call leaves register `reg` undefined, in whole or but for its low bits (`left_of`)

### left_of

```mach
pub fun left_of(x: *Lost, reg: masc.core.register.Id) u64
```

how many low bits of register `reg` a call keeps of those it leaves undefined, 0 for none of them

### call_align

```mach
pub fun call_align(r: *Resolved) u64
```

the alignment the stack pointer keeps at a call under a resolved row: its
frame's, or the widest raise its build admits, 0 for a row with no stack
in memory

### rest_align

```mach
pub fun rest_align(r: *Resolved) u64
```

the alignment the stack pointer keeps wherever it stands under a resolved
row, a prologue's stops among them: its frame's, which no build raises, 0
for a row with no stack in memory

### held

```mach
pub fun held(r: *Resolved) *Registers
```

a resolved row's registers, nil for a row with no register file. a
register machine's build always holds them, as its open refuses a row
with none

### bank

```mach
pub fun bank(b: *Banks, kind: masc.core.register.Kind) Slice[masc.core.register.Id]
```

the registers of the first bank of a kind, empty when the list has none

### width

```mach
pub fun width(r: *Registers, reg: masc.core.register.Id) opt[u64]
```

the width in bits of a register through the selection, none when its scale
is unfixed

### resolve

```mach
pub fun resolve(a: *std.allocator.Allocator, row: *Convention, ctx: opt[*masc.core.state.Context]) res[Resolved, Error]
```

resolve a row for a target: a row with a register file through a context's
view of that file, and a row with none with no selection at all

| Parameter | |
| :--- | :--- |
| `a` | the allocator the resolution's storage comes from |
| `row` | the row |
| `ctx` | the build's context, which must outlive the result, none for a build with no selection |
| **returns** | the resolved row, or why it did not resolve |

### resolved_dnit

```mach
pub fun resolved_dnit(r: *Resolved)
```

give back a resolved row's storage

### resolve_all

```mach
pub fun resolve_all(a: *std.allocator.Allocator, rows: *Conventions, ctx: opt[*masc.core.state.Context]) res[Slice[Resolved], Error]
```

every row of a set resolved for a target, the default first and then the
others in order

| Parameter | |
| :--- | :--- |
| `a` | the allocator the storage comes from |
| `rows` | every row |
| `ctx` | the build's context, none for a build with no selection |
| **returns** | the resolved rows, given back with `rows_dnit`, or why one did not resolve, leaving nothing |

### widened

```mach
pub fun widened(a: *std.allocator.Allocator, built: Slice[Resolved], held: *masc.core.state.Context) res[Slice[Resolved], Error]
```

a build's resolved rows resolved again for code made under a wider selection,
as a set of extensions past the build's opens. each keeps the build's context,
which classifies values and raises alignment, so a caller and its callee
agree on both whatever each is made under, and takes its registers through
the wider view, so a call under it clobbers every register code made there
may hold, as avx's ymm over the build's xmm

| Parameter | |
| :--- | :--- |
| `a` | the allocator the storage comes from |
| `built` | the build's rows, as `resolve_all` made them |
| `held` | the wider context, which must outlive the result |
| **returns** | the rows in the build's order, given back with `rows_dnit`, or why one did not resolve, leaving nothing |

### rows_dnit

```mach
pub fun rows_dnit(s: Slice[Resolved])
```

give back what `resolve_all` made, through the allocator its rows came from

