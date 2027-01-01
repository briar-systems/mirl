[mirl](../../README.md) / [ir](../README.md) / [type](README.md) / **table**

# mirl.ir.type.table

the per-module type table: interning and the accessors every reader uses

each structurally distinct type has exactly one id, so two types are the
same type exactly when their ids are equal. no size, alignment or offset is
computed here: layout belongs to the target's data layout, which keeps what
it works out for each type on the table's sheets, so a type's layout lives
and dies with the type.

Source: [`src/ir/type/table.mach`](../../../../src/ir/type/table.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Type`](#type) | `def` | a type, as an id into the table that interned it |
| [`Kind`](#kind) | `tag` | the kinds of type |
| [`Integer`](#integer) | `rec` | a signless integer |
| [`Float`](#float) | `rec` | a float in a number format |
| [`Pointer`](#pointer) | `rec` | an opaque pointer |
| [`Vector`](#vector) | `rec` | a vector of lanes |
| [`Array`](#array) | `rec` | an array of elements, optionally at a stated stride |
| [`Runtime`](#runtime) | `rec` | an array whose element count the program sets at run time, which spir-v binds as the last member of a block |
| [`Structure`](#structure) | `rec` | an ordered list of members, optionally at stated offsets |
| [`Union`](#union) | `rec` | storage whose members overlap |
| [`Extension`](#extension) | `tag` | what a signature states of a parameter or result that its type does not say: how a narrow integer is extended to the width a convention passes it at, or that an aggregate is a tag of a number of cases |
| [`Function`](#function) | `rec` | a function signature |
| [`HandleOperand`](#handleoperand) | `tag` | one operand of a handle type, which the family that mints its kind reads by its position |
| [`Handle`](#handle) | `rec` | an opaque value a target declares |
| [`Shape`](#shape) | `tag` | the full description of a type, what `intern` takes and `shape` gives back |
| [`Error`](#error) | `tag` | why the table refused a request |
| [`Widths`](#widths) | `def` | the list of legal integer widths |
| [`Naming`](#naming) | `rec` | the names of a structure or union and of its members, owned by the table |
| [`Standing`](#standing) | `tag` | how a type stands on a sheet |
| [`Laid`](#laid) | `rec` | one type's row on a sheet |
| [`Sheet`](#sheet) | `rec` | the layout of a table's types under one set of a target's layout rules |
| [`Table`](#table) | `rec` | the type table of one module |

| Functions | |
| :--- | :--- |
| [`operand_type`](#operand_type) | the type a handle operand states, signed or not, none for a word |
| [`init`](#init) | create an empty table |
| [`dnit`](#dnit) | release every list, node and chain head the table holds |
| [`same`](#same) | whether two ids are the same type |
| [`plain`](#plain) | a signature that states no extension |
| [`extension`](#extension-1) | the extension at a position of a list, none past a list that states none |
| [`cases`](#cases) | the cases an extension states its value is a tag of, none where it states none |
| [`legal_width`](#legal_width) | whether a width is a legal integer width |
| [`narrower_width`](#narrower_width) | the widest legal integer width below `width`, zero where none is |
| [`intern`](#intern) | the id of a type, interning it when the table has not seen its structure |
| [`sheet`](#sheet-1) | the sheet of a table at an index below `SHEETS` |
| [`name`](#name) | give a structure or union a name and its members names, replacing any it had |
| [`naming`](#naming-1) | the names the text gives a type, none when it has none |
| [`shape`](#shape-1) | the full description of a type, as a copy |
| [`shape_at`](#shape_at) | the full description of a type, as itself |
| [`kind`](#kind-1) | the kind of a type |
| [`width`](#width) | the width in bits of an integer type |
| [`integer_bits`](#integer_bits) | the width in bits of an integer type, for a rule that reads any other type as having none |
| [`format`](#format) | the number format row of a float type |
| [`space`](#space) | the address space of a pointer type |
| [`element`](#element) | the element type of a vector, array or run-time array type |
| [`lanes`](#lanes) | the lane count of a vector type |
| [`count`](#count) | the element count of an array type |
| [`unsized`](#unsized) | whether a type holds a run-time array: one itself, or a structure whose last member holds one |
| [`members`](#members) | the members of a structure or union type, in order |
| [`signature`](#signature) | the signature of a function type |
| [`handle`](#handle-1) | a handle type's kind and operands, valid for the life of the table |
| [`handle_kind`](#handle_kind) | the name of a handle type's kind, valid for the life of the table |
| [`handled`](#handled) | whether a type is a handle a target declares, which no pass meets with another at a join: the invocations that hold a cooperative matrix together must have come to a phi of one the same way (SPV_KHR_cooperative_matrix) |
| [`cased`](#cased) | whether a shape is a union that states the cases of a tag |
| [`restate`](#restate) | restate the convention of every signature on another architecture, by its row's name and role, as a module given another target does |
| [`same_list`](#same_list) | whether two lists hold the same types in the same order |
| [`same_stride`](#same_stride) | whether two arrays state the same stride, or both state none |
| [`same_align`](#same_align) | whether two aggregates state the same alignment, or both state none |
| [`same_extensions`](#same_extensions) | whether two extension lists state the same extension at every position of the types they are for |
| [`same_operand`](#same_operand) | whether two handle operands are the same word or the same type, signed alike |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `DEFAULT_SPACE` | `u32` | `0` | the default address space, the one a bare `ptr` points into, which a call's values, a frame and a global are laid out in |
| `NO_OPERANDS` | `Slice[HandleOperand]` | `Slice[HandleOperand]{...}` | the operands of a handle of none |
| `WIDTHS` | `Widths` | `[8]u32{...}` | the legal integer widths, the same on every target |
| `SHEETS` | `usize` | `2` | one sheet for each set of rules a target can lay a type out by (`mirl.target.capability.Rules`) |

## Types

### Type

```mach
pub def Type: u32
```

a type, as an id into the table that interned it

### Kind

```mach
pub tag Kind: u8 {
    integer;
    float;
    pointer;
    vector;
    array;
    runtime;
    structure;
    union;
    function;
    handle;
}
```

the kinds of type

### Integer

```mach
pub rec Integer {
    width: u32;
}
```

a signless integer

| Field | Type | |
| :--- | :--- | :--- |
| `width` | `u32` | bits, one of the widths in `WIDTHS` |

### Float

```mach
pub rec Float {
    format: Format;
}
```

a float in a number format

| Field | Type | |
| :--- | :--- | :--- |
| `format` | `Format` | the row of the number format table |

### Pointer

```mach
pub rec Pointer {
    space: u32;
}
```

an opaque pointer

| Field | Type | |
| :--- | :--- | :--- |
| `space` | `u32` | the numbered address space it points into |

### Vector

```mach
pub rec Vector {
    lanes:   u32;
    element: Type;
}
```

a vector of lanes

| Field | Type | |
| :--- | :--- | :--- |
| `lanes` | `u32` | the lane count, at least one |
| `element` | `Type` | the lane type |

### Array

```mach
pub rec Array {
    count:   u64;
    element: Type;
    stride:  opt[u64];
}
```

an array of elements, optionally at a stated stride

| Field | Type | |
| :--- | :--- | :--- |
| `count` | `u64` | the element count |
| `element` | `Type` | the element type |
| `stride` | `opt[u64]` | the bytes from one element to the next, or none when the rules of the space it is laid out in place them |

### Runtime

```mach
pub rec Runtime {
    element: Type;
    stride:  opt[u64];
}
```

an array whose element count the program sets at run time, which spir-v
binds as the last member of a block. it holds no value and lays out at no
size, so it stands only as the last member of a structure

| Field | Type | |
| :--- | :--- | :--- |
| `element` | `Type` | the element type |
| `stride` | `opt[u64]` | the bytes from one element to the next, or none when the rules of the space it is laid out in place them |

### Structure

```mach
pub rec Structure {
    members: Slice[Type];
    offsets: opt[Slice[u64]];
    align:   opt[u64];
    packed:  bool;
}
```

an ordered list of members, optionally at stated offsets

| Field | Type | |
| :--- | :--- | :--- |
| `members` | `Slice[Type]` | the member types in order |
| `offsets` | `opt[Slice[u64]]` | the byte offset of each member, one to one with members, or none when the target's data layout places them |
| `align` | `opt[u64]` | the alignment it states, a power of two its own alignment is raised to when that is less, none for none |
| `packed` | `bool` | its members are placed with no padding, each at an alignment of one, and it is aligned at one unless it states an alignment |

### Union

```mach
pub rec Union {
    members: Slice[Type];
    align:   opt[u64];
    packed:  bool;
    cases:   Slice[u64];
}
```

storage whose members overlap

a union that states cases holds the payloads of a tag: it is a member of a
structure led by an integer, its discriminant, and holds a value of member
`i` exactly while the discriminant is case `i`. so no member is read as it
was written through another, and an address space may place them apart
(`mirl.target.capability.Rules`)

| Field | Type | |
| :--- | :--- | :--- |
| `members` | `Slice[Type]` | the member types in order |
| `align` | `opt[u64]` | the alignment it states, as a structure's |
| `packed` | `bool` | it is aligned at one unless it states an alignment |
| `cases` | `Slice[u64]` | the discriminant each member is held under, one to one with members, or empty for a union that is no tag's |

### Extension

```mach
pub tag Extension: u8 {
    none;
    sext;
    zext;
    cases: u32;
}
```

what a signature states of a parameter or result that its type does not
say: how a narrow integer is extended to the width a convention passes it
at, or that an aggregate is a tag of a number of cases

| Case | Payload | |
| :--- | :--- | :--- |
| `none` |  | the signature states nothing |
| `sext` |  | sign extended |
| `zext` |  | zero extended |
| `cases` | `u32` | a tag of this many cases, at least 2: a structure whose first member, an integer at offset 0, is its discriminant and holds one of 0 to the count less one, which a convention may place apart from the rest (doc/machine/convention.md) |

### Function

```mach
pub rec Function {
    params:     Slice[Type];
    results:    Slice[Type];
    param_ext:  Slice[Extension];
    result_ext: Slice[Extension];
    convention: opt[Calling];
    variadic:   bool;
}
```

a function signature

the extension lists are part of the type: signatures that differ in one
extension are different types. a list given to `intern` is empty, for no
extension anywhere, or one to one with its types, and one read back is
always one to one. the convention a signature names is part of it too:
a call through it and a function of it are made under that row of the
target's conventions, and none names the target's default row.

| Field | Type | |
| :--- | :--- | :--- |
| `params` | `Slice[Type]` | the parameter types in order |
| `results` | `Slice[Type]` | the result types in order |
| `param_ext` | `Slice[Extension]` | the extension of each parameter, one to one with params, or empty |
| `result_ext` | `Slice[Extension]` | the extension of each result, one to one with results, or empty |
| `convention` | `opt[Calling]` | the row it is called under, mink's psabi row in a role, none for the target's default, never read by the table |
| `variadic` | `bool` | it takes unnamed arguments after its parameters, as a C function declared with `...` does |

### HandleOperand

```mach
pub tag HandleOperand: u8 {
    word:   u32;
    typed:  Type;
    signed: Type;
}
```

one operand of a handle type, which the family that mints its kind reads
by its position

| Case | Payload | |
| :--- | :--- | :--- |
| `word` | `u32` | a number, as an image's dimension or a matrix's rows |
| `typed` | `Type` | a type, as an image's sampled type or a sampled image's image |
| `signed` | `Type` | an integer type whose values are signed, as the sampled type of an image whose texels the program holds as signed integers |

### Handle

```mach
pub rec Handle {
    kind:     View;
    operands: Slice[HandleOperand];
}
```

an opaque value a target declares

| Field | Type | |
| :--- | :--- | :--- |
| `kind` | `View` | the target's family-qualified name for it, such as `spirv.image`, compared by its bytes and never read by the table |
| `operands` | `Slice[HandleOperand]` | what the kind is made of, in the order its family's row states them, which the table compares and never reads |

### Shape

```mach
pub tag Shape: u8 {
    integer:   Integer;
    float:     Float;
    pointer:   Pointer;
    vector:    Vector;
    array:     Array;
    runtime:   Runtime;
    structure: Structure;
    union:     Union;
    function:  Function;
    handle:    Handle;
}
```

the full description of a type, what `intern` takes and `shape` gives back

a slice or name given to `intern` is copied, and one read back stays valid
for the life of the table.

### Error

```mach
pub tag Error: u8 {
    alloc:  std.allocator.Error;
    width:  u32;
    format: Format;
    lanes;
    offsets;
    align:   u64;
    unknown: Type;
    kind:    Kind;
    name;
    extends;
    extended: Type;
    cases;
    tagless: Type;
}
```

why the table refused a request

| Case | Payload | |
| :--- | :--- | :--- |
| `alloc` | `std.allocator.Error` | the allocator refused storage |
| `width` | `u32` | an integer width not in `WIDTHS` |
| `format` | `Format` | a format that names no row of the number format table |
| `lanes` |  | a vector of zero lanes |
| `offsets` |  | stated offsets that do not match the members one to one |
| `align` | `u64` | a stated alignment that is not a power of two |
| `unknown` | `Type` | an id this table did not give out |
| `kind` | `Kind` | the type is of this kind, not the one the read asked for |
| `name` |  | a handle whose kind is an empty name, or a naming of another member count than its type's |
| `extends` |  | an extension list that is not one to one with its types |
| `extended` | `Type` | an extension stated for a type it does not fit: a sign or zero extension of a type that is not an integer, or cases of one that is no structure led by an integer at offset 0, or fewer than 2 |
| `cases` |  | a union's cases that are not one to one with its members or state one value twice |
| `tagless` | `Type` | a union that states cases, held by anything but a structure after a first member that is an integer wide enough for each of them |

### Widths

```mach
pub def Widths: [8]u32
```

the list of legal integer widths

### Naming

```mach
pub rec Naming {
    name:    View;
    members: Slice[View];
}
```

the names of a structure or union and of its members, owned by the table

a name carries no meaning: equality and every pass ignore it, and the text
form prints a type by it.

| Field | Type | |
| :--- | :--- | :--- |
| `name` | `View` | the type's name |
| `members` | `Slice[View]` | one name per member, in order, empty where a member has none |

### Standing

```mach
pub tag Standing: u8 {
    placed;
    refused;
    open;
}
```

how a type stands on a sheet

| Case | Payload | |
| :--- | :--- | :--- |
| `placed` |  | it lays out, as its row states |
| `refused` |  | it does not lay out, and the layout says why when asked |
| `open` |  | its layout turns on the build, so it is worked out per build |

### Laid

```mach
pub rec Laid {
    size:     u64;
    align:    u64;
    first:    u32;
    standing: Standing;
}
```

one type's row on a sheet

| Field | Type | |
| :--- | :--- | :--- |
| `size` | `u64` | its size in bytes, when placed |
| `align` | `u64` | its alignment in bytes, when placed |
| `first` | `u32` | where the member offsets of a placed structure, or of a union whose members the rules place apart, start in the sheet's offsets, and where they would have for any other type |
| `standing` | `Standing` | how it stands |

### Sheet

```mach
pub rec Sheet {
    laid:    std.collections.vector.Vector[Laid];
    offsets: std.collections.vector.Vector[u64];
}
```

the layout of a table's types under one set of a target's layout rules

the target's data layout writes it, each type once and in id order, so
every row below `laid.len` is final.

| Field | Type | |
| :--- | :--- | :--- |
| `laid` | `std.collections.vector.Vector[Laid]` | the rows, indexed by type id |
| `offsets` | `std.collections.vector.Vector[u64]` | the member offsets of every placed structure, and of every union whose members the rules place apart, one run for each |

### Table

```mach
pub rec Table {
    a:      *std.allocator.Allocator;
    nodes:  std.collections.vector.Vector[Node];
    heads:  std.collections.map.Map[u64, Type];
    sheets: [SHEETS]Sheet;
}
```

the type table of one module

| Field | Type | |
| :--- | :--- | :--- |
| `a` | `*std.allocator.Allocator` | the allocator every node and list is taken from |
| `nodes` | `std.collections.vector.Vector[Node]` | the interned types, indexed by id |
| `heads` | `std.collections.map.Map[u64, Type]` | the first id in each chain of types whose structure hashes the same |
| `sheets` | `[SHEETS]Sheet` | the layout of the types under each set of rules |

## Functions

### operand_type

```mach
pub fun operand_type(o: HandleOperand) opt[Type]
```

the type a handle operand states, signed or not, none for a word

### init

```mach
pub fun init(a: *std.allocator.Allocator) Table
```

create an empty table

| Parameter | |
| :--- | :--- |
| `a` | the allocator the table takes its storage from |
| **returns** | the table, owning nothing until the first intern |

### dnit

```mach
pub fun dnit(t: *Table) err[std.allocator.Error]
```

release every list, node and chain head the table holds

| Parameter | |
| :--- | :--- |
| `t` | the table |
| **returns** | ok, or the allocator's refusal of the first release that failed |

### same

```mach
pub fun same(a: Type, b: Type) bool
```

whether two ids are the same type

### plain

```mach
pub fun plain(params: Slice[Type], results: Slice[Type]) Function
```

a signature that states no extension

### extension

```mach
pub fun extension(list: Slice[Extension], at: usize) Extension
```

the extension at a position of a list, none past a list that states none

### cases

```mach
pub fun cases(e: Extension) opt[u32]
```

the cases an extension states its value is a tag of, none where it states none

### legal_width

```mach
pub fun legal_width(width: u32) bool
```

whether a width is a legal integer width

### narrower_width

```mach
pub fun narrower_width(width: u32) u32
```

the widest legal integer width below `width`, zero where none is. half of a legal width need not be one, as half of 8 is
not, so a walk down the widths of integers steps by this

### intern

```mach
pub fun intern(t: *Table, shape: Shape) res[Type, Error]
```

the id of a type, interning it when the table has not seen its structure

| Parameter | |
| :--- | :--- |
| `t` | the table |
| `shape` | the type's description, whose slices are copied |
| **returns** | the one id for that structure, or why it was refused |

### sheet

```mach
pub fun sheet(t: *Table, at: usize) *Sheet
```

the sheet of a table at an index below `SHEETS`

### name

```mach
pub fun name(t: *Table, ty: Type, name: View, members: Slice[View]) err[Error]
```

give a structure or union a name and its members names, replacing any it had

the names are copied and carry no meaning, so two modules that differ in
them are the same module.

| Parameter | |
| :--- | :--- |
| `t` | the table |
| `ty` | a structure or union |
| `name` | its name |
| `members` | one name per member, or none to leave every member unnamed |
| **returns** | ok, or why it was refused |

### naming

```mach
pub fun naming(t: *Table, ty: Type) opt[Naming]
```

the names the text gives a type, none when it has none

### shape

```mach
pub fun shape(t: *Table, ty: Type) res[Shape, Error]
```

the full description of a type, as a copy

### shape_at

```mach
pub fun shape_at(t: *Table, ty: Type) res[*Shape, Error]
```

the full description of a type, as itself

the pointer is into the table's nodes, which an intern may move as they
grow, so it is valid only until the next intern of this table, by the
holder or anything it calls. a caller reads
what it needs before making any call that may intern, and copies the shape
with `shape` when it must keep it past one.

| Parameter | |
| :--- | :--- |
| `t` | the table |
| `ty` | the type |
| **returns** | its shape in the table, valid until the next intern |

### kind

```mach
pub fun kind(t: *Table, ty: Type) res[Kind, Error]
```

the kind of a type

### width

```mach
pub fun width(t: *Table, ty: Type) res[u32, Error]
```

the width in bits of an integer type

### integer_bits

```mach
pub fun integer_bits(t: *Table, ty: Type) u32
```

the width in bits of an integer type, for a rule that reads any other type as having none

| Parameter | |
| :--- | :--- |
| `t` | the table |
| `ty` | the type |
| **returns** | its width, zero for a type that is no integer |

### format

```mach
pub fun format(t: *Table, ty: Type) res[Format, Error]
```

the number format row of a float type

### space

```mach
pub fun space(t: *Table, ty: Type) res[u32, Error]
```

the address space of a pointer type

### element

```mach
pub fun element(t: *Table, ty: Type) res[Type, Error]
```

the element type of a vector, array or run-time array type

### lanes

```mach
pub fun lanes(t: *Table, ty: Type) res[u32, Error]
```

the lane count of a vector type

### count

```mach
pub fun count(t: *Table, ty: Type) res[u64, Error]
```

the element count of an array type

### unsized

```mach
pub fun unsized(t: *Table, ty: Type) bool
```

whether a type holds a run-time array: one itself, or a structure whose
last member holds one. such a type lays out at no fixed size and is never
a value

### members

```mach
pub fun members(t: *Table, ty: Type) res[Slice[Type], Error]
```

the members of a structure or union type, in order

### signature

```mach
pub fun signature(t: *Table, ty: Type) res[Function, Error]
```

the signature of a function type

### handle

```mach
pub fun handle(t: *Table, ty: Type) res[Handle, Error]
```

a handle type's kind and operands, valid for the life of the table

### handle_kind

```mach
pub fun handle_kind(t: *Table, ty: Type) res[View, Error]
```

the name of a handle type's kind, valid for the life of the table

### handled

```mach
pub fun handled(t: *Table, ty: Type) bool
```

whether a type is a handle a target declares, which no pass meets with
another at a join: the invocations that hold a cooperative matrix together
must have come to a phi of one the same way (SPV_KHR_cooperative_matrix)

### cased

```mach
pub fun cased(s: *Shape) bool
```

whether a shape is a union that states the cases of a tag

### restate

```mach
pub fun restate(t: *Table, arch: opt[*mink.catalog.arch.Arch]) opt[Calling]
```

restate the convention of every signature on another architecture, by its
row's name and role, as a module given another target does. every row is
restated or none is

| Parameter | |
| :--- | :--- |
| `t` | the table |
| `arch` | the architecture, none for one mink's catalog has no row of |
| **returns** | none when every row is restated, else the first row the architecture has none of, leaving the table as it was |

### same_list

```mach
pub fun same_list(a: Slice[Type], b: Slice[Type]) bool
```

whether two lists hold the same types in the same order

### same_stride

```mach
pub fun same_stride(a: opt[u64], b: opt[u64]) bool
```

whether two arrays state the same stride, or both state none

### same_align

```mach
pub fun same_align(a: opt[u64], b: opt[u64]) bool
```

whether two aggregates state the same alignment, or both state none

### same_extensions

```mach
pub fun same_extensions(types: Slice[Type], a: Slice[Extension], b: Slice[Extension]) bool
```

whether two extension lists state the same extension at every position of the types they are for

### same_operand

```mach
pub fun same_operand(a: HandleOperand, b: HandleOperand) bool
```

whether two handle operands are the same word or the same type, signed alike

