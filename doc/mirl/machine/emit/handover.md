[mirl](../../README.md) / [machine](../README.md) / [emit](README.md) / **handover**

# mirl.machine.emit.handover

emission of the laid out machine form into masc, which encodes it into a
mink object

this is the last stage of a register machine. a function's blocks and
instructions are handed to masc's instruction-level api in memory, one
instruction at a time by the row it is and the operands it has, into the
text section of one builder, and the builder hands back the object. mirl
never encodes a byte and never writes an object file. the machine form text
is the one text hand-over: a function read from it is the same function and
emits the same object, and masc's listing of the result is for debugging.

an instruction is handed over in the row selection chose for it, or in the
first short form of that row the set's record states whose fixed registers
allocation gave it and whose requirement the view admits, as x86's
accumulator forms. selection chose the row before any register was known,
and masc's reader takes the short form for the text of the long one, so the
object reads back from its listing only in the short form.

an instruction written alone goes through masc's trusted path: the stages
before this one chose its row and values, so nothing is asked of them again
and a wrong one is mirl's bug. a checked build reads each against its row
here, and a sequence, whose forms its relocations fix, always is.

a block is an anonymous label of the builder, and a function is a named one
exposed as a function symbol of its linkage, in the section it states or,
when it states none, the one nameless text section, at the larger of the
target's function alignment and its own, sized by its range: an anonymous
label placed after its last instruction, before any padding that follows,
which masc measures it to once it has laid the section out. a global with an
initial value is a named label exposed as a data symbol of its linkage and
size, in the section it states or, when it states none, a nameless section
of the kind its facts pick, which mink names as the format names a section
of that kind, at its alignment, and its initial value is its bytes and a
datum for each address in it. a global only its own object may name
(`linkage.object_kept`) that states no section is defined only once
something emitted names it, so one every use of which was folded, or a
pooled constant selection took in as an immediate, emits nothing. each
function and each global that states no section is an item the linker keeps
exactly while something it keeps refers to it: a nameless section of its
own, opened apart, or, where the format's files are cut at their symbols, an
atom of the one nameless section of its kind, which every section of the
object is cut into at finish. a function's jump tables are an item of their
own the same way. a section a symbol states is one section per name, one
item. an instruction another names as a partner is a label of its own, so a
pc-relative low part's relocation names its high part. an operand that names
a symbol or a partner takes the fixup kind the set binds its relocation kind
to, and a fixup whose relocation covers the instructions after it is written
with them as one sequence, as the set's spans state. alignment and fill come
from the target's code declaration.

a jump table is laid out after its function, in the read-only section of
the kind a constant holding addresses is placed in under the target's
relocation model, at its entries' alignment: its label, which the jump's
address names as a partner, then one absolute datum of the pointer's width
per block it names, the block's label. the table emits nothing in the code,
whose last instruction is the jump through it.

an inline assembly block is handed to masc whole, each of its operands at
the location allocation gave it, and masc encodes it at the builder's
cursor as the assembler encodes the same text. a symbol its text names is
the builder's label of that name, and once every unit is emitted, before any
global, each such label nothing placed or exposed is the module's symbol
of that name when it has one, else an undefined symbol of the object with
default binding, as an ir declaration is.

a function that requires constant time is a constant-time range of masc's
builder, begun at its label and ended after its last instruction, which
mink's object keeps in the order emitted for the walk of its bytes and the
note the linker reads. what the walk judges by that the bytes do not show,
as where a value is declassified, which callee a call trusts and what an
access states it reads, is kept as each instruction or sequence is written
(`mirl.machine.emit.evidence`) and stated at its place in the finished
object.

a function whose architecture masc states a starting frame for is a frame
of masc's builder, begun at its label and ended after its last instruction,
and each call frame fact the frame stage stated, a rule or an epilogue
scope's mark, is handed to masc in order at its instruction: before it, or
after it for a fact that follows it. a
build that asks for debug information (`mirl.target.options.Options.debug`),
of a module whose debug table states a source file, hands masc its files once and
each change of source location along the laid out code as a location before
the instruction it begins at, an instruction with no location stated as
line 0, never as a neighbour's. the object masc makes then states the debug
records from the variable ranges of each function, at labels placed before
the instructions they begin and end at, and from the runs of code of each
debug scope, which mink lowers to the format's debugging information. a build
that does not ask for it states none, whatever locations the module carries,
so the locations a front end keeps for remarks never reach the object.

a function or global its linkage marks exported is a directive of mink's
object, an export about the symbol the object holds for it, exporting it by
that symbol's name, added once the object is made. mink says whether it is
code or data from the symbol's kind, and no attribute of a pe export is
stated.

the finished object states which of its symbols' addresses are significant,
as code may compare them: every symbol but a section's and a function of the
module only ever called directly, whose address the module takes nowhere as
a value (`mirl.pass.analysis.entered`), so a link may fold its code with
equal code.
a function its loader runs at start, one inline assembly names and one an
arm64ec bridge pairs keep a significant address, as the initialisers'
table, the text and the thunk map hold it where the analysis does not look.

Source: [`src/machine/emit/handover.mach`](../../../../src/machine/emit/handover.mach)

Uses types from [`mirl.debug.records`](../../debug/records.md), [`mirl.ir.debug.record`](../../ir/debug/record.md), [`mirl.ir.id`](../../ir/id.md), [`mirl.ir.module`](../../ir/module.md), [`mirl.machine.emit.timed`](timed.md), [`mirl.target.abi.call`](../../target/abi/call.md), [`mirl.target.record`](../../target/record.md), [`mirl.target.vector`](../../target/vector.md).

| Type | | |
| :--- | :--- | :--- |
| [`Unit`](#unit) | `rec` | one function to hand over |
| [`Encoded`](#encoded) | `rec` | an inline assembly block masc refused to encode with its operands placed |
| [`Valued`](#valued) | `rec` | a global whose initial value the module refused a read of |
| [`Sized`](#sized) | `rec` | a global the data layout gives its type or a part of its initial value no extent |
| [`Unmapped`](#unmapped) | `rec` | a relocation the object's format does not map for the architecture, as masc refuses it |
| [`Unlisted`](#unlisted) | `rec` | what masc refused to list of the object, and the function or global it is about |
| [`Unexported`](#unexported) | `rec` | a function or global the module marks exported that the object does not export |
| [`Error`](#error) | `tag` | why the object was not made |

| Functions | |
| :--- | :--- |
| [`abi_of`](#abi_of) | the psABI row of mink's catalog the convention is for architecture `arch`, whose traits masc's builder states for the object |
| [`emit`](#emit) | hand the functions and globals of a module over to masc and take the object it makes |

---

## Types

### Unit

```mach
pub rec Unit {
    function: mirl.ir.id.Function;
    context:  *masc.core.state.Context;
    code:     *Function;
    laid:     *Laid;
    facts:    Slice[Fact];
    ranges:   *Ranges;
}
```

one function to hand over

| Field | Type | |
| :--- | :--- | :--- |
| `function` | `mirl.ir.id.Function` | the symbol of the module it is the code of |
| `context` | `*masc.core.state.Context` | the context its code was made under, the build's or the one its extensions past the build's open, which it is handed over under |
| `code` | `*Function` | the function, allocated, framed and laid out |
| `laid` | `*Laid` | the order its blocks are emitted in |
| `facts` | `Slice[Fact]` | the call frame facts of its frame, at its instructions |
| `ranges` | `*Ranges` | where its variables are over its code, nil for nowhere |

### Encoded

```mach
pub rec Encoded {
    at:      At;
    message: str;
}
```

an inline assembly block masc refused to encode with its operands placed

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `At` | the block |
| `message` | `str` | masc's reason |

### Valued

```mach
pub rec Valued {
    global: mirl.ir.id.Global;
    error:  mirl.ir.module.Error;
}
```

a global whose initial value the module refused a read of

| Field | Type | |
| :--- | :--- | :--- |
| `global` | `mirl.ir.id.Global` | the global |
| `error` | `mirl.ir.module.Error` | the module's refusal |

### Sized

```mach
pub rec Sized {
    global: mirl.ir.id.Global;
    error:  mirl.target.record.Error;
}
```

a global the data layout gives its type or a part of its initial value no
extent

| Field | Type | |
| :--- | :--- | :--- |
| `global` | `mirl.ir.id.Global` | the global |
| `error` | `mirl.target.record.Error` | the layout's refusal |

### Unmapped

```mach
pub rec Unmapped {
    symbol:   opt[mirl.ir.id.Symbol];
    holder:   opt[mirl.ir.id.Symbol];
    location: opt[mirl.ir.debug.record.Location];
    refusal:  masc.build.refusal.Refusal;
}
```

a relocation the object's format does not map for the architecture, as masc refuses it

| Field | Type | |
| :--- | :--- | :--- |
| `symbol` | `opt[mirl.ir.id.Symbol]` | the function or global it aims at, none for a label the module does not name, as a block or a marker |
| `holder` | `opt[mirl.ir.id.Symbol]` | the function or global whose bytes it stands in, none for bytes no symbol of the module comes before |
| `location` | `opt[mirl.ir.debug.record.Location]` | the source location of the code it stands in, none for a global, for code built for none, and for code outside an inline assembly block in a build that states no lines |
| `refusal` | `masc.build.refusal.Refusal` | masc's refusal, whose object failure names the relocation kind and the format |

### Unlisted

```mach
pub rec Unlisted {
    symbol:  opt[mirl.ir.id.Symbol];
    refusal: masc.emit.listing.Refusal;
}
```

what masc refused to list of the object, and the function or global it is about

| Field | Type | |
| :--- | :--- | :--- |
| `symbol` | `opt[mirl.ir.id.Symbol]` | the function or global the refusal's label names, or else the one placed last at or before where it was found in its section, none for a refusal of the object as a whole or of a place no symbol of the module comes before |
| `refusal` | `masc.emit.listing.Refusal` | masc's refusal, whose message names the construct the listing has no form of |

### Unexported

```mach
pub rec Unexported {
    symbol:  mirl.ir.id.Symbol;
    failure: opt[Fail];
}
```

a function or global the module marks exported that the object does not export

| Field | Type | |
| :--- | :--- | :--- |
| `symbol` | `mirl.ir.id.Symbol` | the function or global |
| `failure` | `opt[Fail]` | mink's refusal of the export directive, none when the object holds no symbol of it |

### Error

```mach
pub tag Error: u8 {
    alloc:      std.allocator.Error;
    symbol:     mirl.ir.module.Error;
    convention: mirl.target.abi.call.Error;
    abi;
    fill;
    builder:    masc.build.refusal.Refusal;
    unmapped:   Unmapped;
    section:    mirl.ir.id.Symbol;
    dialect:    *Format;
    listing:    Unlisted;
    debug:      mirl.debug.records.Error;
    lowering:   Fail;
    export:     Unexported;
    pseudo:     At;
    unplaced:   At;
    cell:       At;
    shape:      At;
    unbound:    At;
    ambiguous:  At;
    label:      At;
    span:       At;
    fact:       At;
    table:      At;
    inline:     Encoded;
    contents:   Valued;
    model:      mirl.ir.id.Global;
    layout:     Sized;
    width:      mirl.ir.id.Global;
    declassify: At;
    init:       mirl.ir.id.Function;
    unlabelled: mirl.ir.id.Function;
    widest:     mirl.target.vector.Error;
}
```

why the object was not made

| Case | Payload | |
| :--- | :--- | :--- |
| `alloc` | `std.allocator.Error` | the allocator refused storage |
| `symbol` | `mirl.ir.module.Error` | a unit or an operand names a symbol the module does not have |
| `convention` | `mirl.target.abi.call.Error` | the target's calling convention is not stated, so the psABI row its objects follow is not |
| `abi` |  | the convention leaves its psABI row unstated, or names one mink's catalog has not for the architecture |
| `fill` |  | the target's code fill is not one byte repeated, which masc's alignment takes, or is none where code is aligned |
| `builder` | `masc.build.refusal.Refusal` | masc refused |
| `unmapped` | `Unmapped` | the object's format maps no relocation of a kind the object needs |
| `section` | `mirl.ir.id.Symbol` | a function or global names a section another function or global names with another kind |
| `dialect` | `*Format` | masc states no assembly dialect of the format, which the listing is written in |
| `listing` | `Unlisted` | masc refused to list the object it made, naming the construct and the symbol it is about |
| `debug` | `mirl.debug.records.Error` | the module's debug records were not stated on the object |
| `lowering` | `Fail` | mink states no registration of the object's format, whose lowering the debug records are stated for |
| `export` | `Unexported` | the object refused to export a function or global the module marks exported |
| `pseudo` | `At` | an instruction holding a pseudo-instruction or loop no stage expanded, which encodes to nothing |
| `unplaced` | `At` | an operand naming a virtual register or a frame slot, which allocation and the frame replace |
| `cell` | `At` | an operand naming a location of a memory-backed class, which no register machine holds in an object |
| `shape` | `At` | an operand of a kind its position does not take, an id position given anything but a system register, or lists holding more members than an instruction keeps room for |
| `unbound` | `At` | an operand of a relocation kind the set binds no fixup kind to |
| `ambiguous` | `At` | an operand of a relocation kind the set binds several fixup kinds to, none the operand's own |
| `label` | `At` | a label two instructions hold, or inside a sequence, or a partner naming a label no instruction holds |
| `span` | `At` | a relocation covering more instructions than the block has after it |
| `fact` | `At` | a call frame fact at no instruction, or at one layout took out of a block it kept |
| `table` | `At` | a jump table on a target that states no address model or no pointer, so neither its section nor its entries' width is stated |
| `inline` | `Encoded` | masc refused to encode an inline assembly block with its operands placed, or a statement of one as the object was laid out |
| `contents` | `Valued` | the module refused a read of a global's initial value |
| `model` | `mirl.ir.id.Global` | a global whose initial value holds an address on a target that states no address model |
| `layout` | `Sized` | the data layout gives a global's type or a part of its initial value no extent |
| `width` | `mirl.ir.id.Global` | an address in a global's initial value is wider than any datum masc relocates |
| `declassify` | `At` | a declassifying instruction of a function that requires constant time that leaves no declassify point of its own: one that writes no register or extent a point names, is written in a sequence, or encodes to no byte |
| `init` | `mirl.ir.id.Function` | a function the loader runs at load on a target whose architecture states no pointer width, so its table entry's width is not stated |
| `unlabelled` | `mirl.ir.id.Function` | a label the emission made at an instruction of the function has no place in the finished object |
| `widest` | `mirl.target.vector.Error` | the widest vector unit the build meets, which a global is placed at past its own alignment, could not be read |

## Functions

### abi_of

```mach
pub fun abi_of(c: *Convention, arch: *mink.catalog.arch.Arch) res[*mink.catalog.arch.Abi, Error]
```

the psABI row of mink's catalog the convention is for architecture `arch`, whose traits masc's builder states for
the object

| Parameter | |
| :--- | :--- |
| `c` | the convention |
| `arch` | the architecture |
| **returns** | the row, or the refusal where the convention names none for the architecture |

### emit

```mach
pub fun emit(a: *std.allocator.Allocator, m: *Module, opened: *Build, t: *Target, units: Slice[Unit], modes: Slice[masc.core.mode.Setting], shorts: Shorts, listing: opt[*std.collections.vector.Vector[u8]], marks: opt[*mirl.machine.emit.timed.Marks], sink: opt[*Stats], name: str, unwind: bool, debug: bool, guarded: Slice[*Axis], addressed: *Entered) res[mink.model.object.Object, Error]
```

hand the functions and globals of a module over to masc and take the object it makes

| Parameter | |
| :--- | :--- |
| `a` | the allocator the object and everything made on the way take, the object's the caller's |
| `m` | the module, whose globals it defines and whose symbols the functions' operands name |
| `opened` | the target's build |
| `t` | the target, whose code declaration the alignment and fill come from, and whose layout and addresses place the globals |
| `units` | the functions, each allocated, framed and laid out |
| `modes` | the settings of the set's assembler modes the code is written under, every other mode at its initial value |
| `shorts` | the rows an instruction is handed over in once its registers are allocated, in place of its own |
| `listing` | where masc's listing of the object is appended in the set's default syntax, none for no listing |
| `marks` | where the declassify points and call sites of the code are appended, each at its place in the object, none for no walk |
| `sink` | where masc's layout and encode times and instruction count are kept, none for none |
| `name` | the object's name, no other object's in a link it is linked in |
| `unwind` | the build keeps unwind tables, so the object states its functions' frames |
| `debug` | the build asks for debug information, so a module whose debug table states a source file states its lines and debug records |
| `guarded` | the property axes every function of the object honours, as the gnu property note's bti or ibt bit, each stated set where the object's format encodes it (`mirl.machine.select.landing`) |
| `addressed` | which functions code may reach through their address (`signify`) |
| **returns** | mink's object in memory, or why it was not made, leaving nothing |

