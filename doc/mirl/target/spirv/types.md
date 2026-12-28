[mirl](../../README.md) / [target](../README.md) / [spirv](README.md) / **types**

# mirl.target.spirv.types

the types, constants and global variables of a module

a scalar, vector, pointer or function type is declared once by its shape, as
spir-v allows no two of them alike, but the pointer a physical pointer is
stepped through, which is declared once more for each stride. an aggregate
is declared once for each layout it is held by: plainly, where its storage
class fixes no layout, or with the offsets and strides the target's data
layout gives it in a class that does, as a Uniform, PushConstant or
StorageBuffer block's, whose variable's own type is decorated as the Block
it is. a layout is named by its key, the class it is laid out in shifted up
two, whether it is laid out and whether it is a block, so the layout of a
member is its aggregate's without the block. a type that holds no aggregate
has one layout, whatever key it is asked for by.

an integer type is unsigned and its signedness is the instruction's, but
the Sampled Type of an image of signed texels, which is signed, an i1 is a
bool, and a union is held as its largest member, the first of those
alike, since logical addressing reinterprets no memory. a union that states
cases holds the payloads of a tag, which no access reads through one
another, so it is a structure of every member of it where its storage class
fixes no layout. the host places them at one byte, so in a layout it is the
integers every scalar of theirs is whole numbers of (`layout.held`), which
mirl.target.spirv.overlaid reads and writes each payload in. a width of an
integer or float that core spir-v does not hold needs its capability,
which the module then declares, and an 8- or 16-bit scalar in memory the
host shares needs the storage capability of its width and class. where the
build does not hold Int8 or Int16, mirl.legal.narrow carries every value of
the width in a 32-bit one, so the width is left only in memory and in what
moves a value to or from it: memory the host shares needs its storage
capability alone, and a member of an aggregate or memory no host shares
needs the width's own capability, which refuses the module without it.

a float format whose type core spir-v computes in through no instruction, and
binary16 where the build does not hold Float16, is the integer of its bits in
every value (mirl.legal.half) and in memory, which then needs what that
integer's does and is moved with every bit it holds (`as_bits`). the one it has
a type of its own in is a stage's interface, where a binary16 stays the float
the other side of the interface states and is reached by a width-only
conversion (`emitter.rewidened`). a format spir-v holds by an encoding of its
own is a float only as the operand of a handle that takes it (ENCODED).

a block, and what a physical pointer reaches, keeps the target's own
layout, the host's, and one that breaks the rules vulkan holds its class to
is refused, the stride a physical pointer is stepped by as an array's in a
block is. a pointer into PhysicalStorageBuffer is made by OpBitcast,
which the storage capabilities do not admit for an 8- or 16-bit type, so
one behind it needs the width's own capability as well. a storage block where the
selection has no StorageBuffer class is a Uniform one decorated BufferBlock.

Source: [`src/target/spirv/types.mach`](../../../../src/target/spirv/types.mach)

Uses types from [`mirl.target.record`](../record.md).

| Functions | |
| :--- | :--- |
| [`laid`](#laid) | the layout key of the storage class of a pointer, laid out where the class holds blocks or is memory a physical pointer reaches, the classes whose layout the host shares |
| [`blocked`](#blocked) | whether a storage class holds blocks: a uniform, push constant or storage buffer |
| [`guaranteed`](#guaranteed) | whether the target holds the fact `f`: its host states it of every module it runs, as vulkan 1.3 states zero-initialized workgroup memory and LocalSizeId, or the build declares it, as a device that enables scalarBlockLayout |
| [`vulkan_model`](#vulkan_model) | whether the module is written under the vulkan memory model, which it is where the build's selection holds the VulkanMemoryModel capability |
| [`scope_of`](#scope_of) | the scope an access through a pointer into a class makes its writes available or its reads visible at, none for an access that is private: under the vulkan memory model, Workgroup memory at the Workgroup scope and a coherent buffer's at the QueueFamily scope, and under GLSL450 none, where Coherent decorates the buffer instead |
| [`scoped`](#scoped) | what a memory scope the module states needs of its memory model: what the grammar's member of the value requires, so QueueFamily needs VulkanMemoryModel, which a module under GLSL450 does not hold, and under the vulkan model the Device scope needs VulkanMemoryModelDeviceScope (spir-v 2.16.1, universal validation rules) |
| [`ordered`](#ordered) | what memory semantics the module states need of its memory model: what the grammar's member of each bit set requires, so MakeAvailable, MakeVisible, Volatile and OutputMemory need VulkanMemoryModel, which a module under GLSL450 does not hold |
| [`written`](#written) | the storage class a class is written as: a StorageBuffer one where the selection meets no requirement of that class, as below spir-v 1.3 with no SPV_KHR_storage_buffer_storage_class, is a Uniform one whose block is decorated BufferBlock, as vulkan 1.0 binds a storage buffer |
| [`variable_key`](#variable_key) | the layout key of what a global variable of a class holds |
| [`member_key`](#member_key) | the layout of a member of an aggregate of a layout |
| [`held_words`](#held_words) | the array of words a wide integer is held in memory as: an integer wider than the target's widest arithmetic, which the wide legalisation splits into words of that width, low word first, and no spir-v type holds whole |
| [`holds_layout`](#holds_layout) | whether a type holds an aggregate, so its layout matters |
| [`norm`](#norm) | the key a type is laid out by: its own where it holds an aggregate, or a scalar of a width the build carries, which a plain layout holds in 32 bits and any other at its width, and plain where its layout does not matter |
| [`union_member`](#union_member) | the type a union is held as in a layout (`layout.held`), none for one whose members are held apart |
| [`member_of`](#member_of) | the type of a member of an aggregate or a lane of a vector |
| [`count_of`](#count_of) | the number of members of an aggregate or lanes of a vector, 0 for any other |
| [`bits_of`](#bits_of) | the bits of an integer or float type, of the lane of a vector, 0 for any other |
| [`as_bits`](#as_bits) | whether a type is a float a layout holds as the integer of its bits, or a vector of them: one of a format spir-v holds by an encoding of its own, and a binary16 the build holds no Float16 for, but in a stage's interface |
| [`floating`](#floating) | whether a layout holds a type as a float or a vector of floats, which one held as its bits (`as_bits`) is not |
| [`boolean`](#boolean) | whether a type is an i1 or a vector of them, a bool in spir-v |
| [`pointer`](#pointer) | whether a type is a pointer as logical addressing holds it: the variable or the part of one it was made by, which is no value of memory, a phi or a select |
| [`physical`](#physical) | whether a type is a physical pointer, an address into the PhysicalStorageBuffer class |
| [`address_type`](#address_type) | the type a physical pointer is held in as a value, in memory, across a phi and a call: its address as two 32-bit words, the low first, which OpBitcast makes a pointer of and back under PhysicalStorageBuffer64 |
| [`physical_key`](#physical_key) | the layout key of memory a physical pointer reaches, laid out as a storage buffer's |
| [`physical_align`](#physical_align) | the alignment an access through a physical pointer to a type states: the one the rules `reached` holds that memory to place the type at (`layout.block_align`), which every pointer to it a member or an element is reached by keeps where the pointer it is reached from keeps its own |
| [`physical_pointer`](#physical_pointer) | a PhysicalStorageBuffer pointer to a type laid out as memory a physical pointer reaches |
| [`physical_element`](#physical_element) | the PhysicalStorageBuffer pointer an OpPtrAccessChain steps across the elements of an array, sized or run-time: a pointer type of its own for each stride, as spir-v declares pointer types apart to decorate them apart (spir-v 2.8, "types and variables"), decorated with the stride the data layout gives the array |
| [`coherent_pointer`](#coherent_pointer) | a PhysicalStorageBuffer pointer to a structure of one member of `pointee` at offset 0, the member decorated Coherent, made once for each pointee |
| [`scalar_or_vector`](#scalar_or_vector) | whether a type is an integer, a float or a vector of either |
| [`lanes_of`](#lanes_of) | the lanes of a vector type, 1 for any other |
| [`void`](#void) | the void type, declared once |
| [`bool_type`](#bool_type) | the bool type, declared once |
| [`int_type`](#int_type) | an unsigned integer type of a width, which needs its capability past core's 32 where the build holds it |
| [`float_type`](#float_type) | a float type of a width, which needs its capability past core's 32 |
| [`handle_encoding`](#handle_encoding) | the FP Encoding of the format a handle is made of, none for a format spir-v holds by none and for any type but a handle |
| [`plain_value`](#plain_value) | whether a type is of a value that is neither a pointer nor a handle: a number, or an aggregate |
| [`vector_type`](#vector_type) | a vector type of an element type and a lane count, declared once by its shape |
| [`pointer_type`](#pointer_type) | a pointer into a storage class to a type |
| [`function_type`](#function_type) | a function type of a result type and parameter types |
| [`decorate`](#decorate) | a decoration of an id with no params |
| [`decorate_number`](#decorate_number) | a decoration of an id with one number as its param |
| [`type_of`](#type_of) | the id of an ir type in a layout, NONE where spir-v has no form of it, which is refused |
| [`signed_texels`](#signed_texels) | whether `ty` is an image, or a sampled image of an image, whose Sampled Type is a signed integer |
| [`coherent_image`](#coherent_image) | whether global `g` binds an image the program declares `"coherent"` |
| [`signed_texel`](#signed_texel) | the signed integer type of a width, the Sampled Type of an image of a signed format and the type its texels are accessed as |
| [`choosing`](#choosing) | need what choosing among an array of `ty` by an index that is no constant does, where `ty` comes down to a handle |
| [`made`](#made) | a scalar constant of a type by its bits, made once |
| [`uint`](#uint) | an unsigned 32 bit integer constant |
| [`boolean_constant`](#boolean_constant) | a bool constant |
| [`null`](#null) | the null of a type |
| [`splat`](#splat) | a constant of a scalar or vector type whose every lane is one value's bits |
| [`constant_of`](#constant_of) | the id of a constant of the module in a layout: a scalar by its bits, a zero as the null of its type, an aggregate of its members', a specialization constant once by its SpecId and the address of a global as the global's variable |
| [`workgroup_size`](#workgroup_size) | the WorkgroupSize built-in over the three dimensions at `dims`, each the id of a 32-bit constant or specialization constant: an OpSpecConstantComposite decorated as the built-in, which sizes every compute stage of the module in an environment that states no LocalSizeId (see guaranteed) |
| [`name`](#name) | a name of an id, as debuggers read it |
| [`value_name`](#value_name) | the name of the capability `value_capability` gives for a type in a layout, empty for none, as the target names it |
| [`carried_width`](#carried_width) | the width of a scalar or of the lanes of a vector of 8 or 16 bits whose own capability the build does not hold, 0 for any other |
| [`carried_member`](#carried_member) | the width of a member of aggregate `ty`, or of one of its members, that the build carries in a layout (`carried_width`), 0 for none, a union's being what the layout holds it as |
| [`width_name`](#width_name) | the name of the capability an integer of a width needs, as the target names it |
| [`carries`](#carries) | whether memory of storage class `class` holds a scalar of a width the build carries in its carrier, as the target's row of the class states (`capability.Space`) |
| [`imported`](#imported) | whether a global of a storage class is one another unit defines: a Private one with no initial value, as every other class declares its variables wherever they are used |
| [`zero_started`](#zero_started) | whether global `g` is a stage output that is or holds a scalar the build carries (`carried_width`), so no constant of its type can be formed, and that starts at zero, its initializer zero or absent, which the stage stores itself (manifest.md, finished-module targets) |
| [`carrying`](#carrying) | whether a type is or holds a scalar the build carries in a layout (`carried_width`), so no constant or null of it is formed there |
| [`variables`](#variables) | a variable for every global the module holds, in its storage class, decorated as its attributes state and named as its symbol is |
| [`struct_of`](#struct_of) | a structure of member types no ir type is, as an extended arithmetic instruction's result or a call's several results, made once by its members |
| [`pair_of`](#pair_of) | a structure of two members of one type |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `BLOCK` | `u32` | `2` | the decorations the family states by their spir-v values |
| `BUFFER_BLOCK` | `u32` | `3` |  |
| `ARRAY_STRIDE` | `u32` | `6` |  |
| `BUILT_IN` | `u32` | `11` |  |
| `COHERENT` | `u32` | `23` |  |
| `LOCATION` | `u32` | `30` |  |
| `COMPONENT` | `u32` | `31` |  |
| `BINDING` | `u32` | `33` |  |
| `DESCRIPTOR_SET` | `u32` | `34` |  |
| `OFFSET` | `u32` | `35` |  |
| `LINKAGE_ATTRIBUTES` | `u32` | `41` |  |
| `NO_CONTRACTION` | `u32` | `42` |  |
| `INPUT_ATTACHMENT` | `u32` | `43` |  |
| `SPEC_ID` | `u32` | `1` |  |
| `PLAIN` | `u32` | `0` | the plain layout, of a class that fixes none |
| `WORKGROUP_SCOPE` | `u32` | `2` | the memory scopes an access is made available or visible at |
| `QUEUE_FAMILY_SCOPE` | `u32` | `5` |  |

## Functions

### laid

```mach
pub fun laid(class: u32) u32
```

the layout key of the storage class of a pointer, laid out where the class
holds blocks or is memory a physical pointer reaches, the classes whose
layout the host shares. a stage's interface lays nothing out and keeps an integer
of a width the build carries at its width, which memory of a plain layout does not

### blocked

```mach
pub fun blocked(class: u32) bool
```

whether a storage class holds blocks: a uniform, push constant or storage buffer

### guaranteed

```mach
pub fun guaranteed(u: *Unit, f: *Fact) bool
```

whether the target holds the fact `f`: its host states it of every module it
runs, as vulkan 1.3 states zero-initialized workgroup memory and
LocalSizeId, or the build declares it, as a device that enables
scalarBlockLayout

### vulkan_model

```mach
pub fun vulkan_model(u: *Unit) bool
```

whether the module is written under the vulkan memory model, which it is
where the build's selection holds the VulkanMemoryModel capability

### scope_of

```mach
pub fun scope_of(u: *Unit, class: u32, coherent: bool) opt[u32]
```

the scope an access through a pointer into a class makes its writes
available or its reads visible at, none for an access that is private:
under the vulkan memory model, Workgroup memory at the Workgroup scope and a
coherent buffer's at the QueueFamily scope, and under GLSL450 none, where
Coherent decorates the buffer instead

### scoped

```mach
pub fun scoped(u: *Unit, scope: u64)
```

what a memory scope the module states needs of its memory model: what the
grammar's member of the value requires, so QueueFamily needs
VulkanMemoryModel, which a module under GLSL450 does not hold, and under the
vulkan model the Device scope needs VulkanMemoryModelDeviceScope (spir-v
2.16.1, universal validation rules). a value the enumeration has no member of
needs nothing here

### ordered

```mach
pub fun ordered(u: *Unit, semantics: u64)
```

what memory semantics the module states need of its memory model: what the
grammar's member of each bit set requires, so MakeAvailable, MakeVisible,
Volatile and OutputMemory need VulkanMemoryModel, which a module under
GLSL450 does not hold

### written

```mach
pub fun written(u: *Unit, class: u32) u32
```

the storage class a class is written as: a StorageBuffer one where the
selection meets no requirement of that class, as below spir-v 1.3 with no
SPV_KHR_storage_buffer_storage_class, is a Uniform one whose block is
decorated BufferBlock, as vulkan 1.0 binds a storage buffer

### variable_key

```mach
pub fun variable_key(class: u32) u32
```

the layout key of what a global variable of a class holds

### member_key

```mach
pub fun member_key(key: u32) u32
```

the layout of a member of an aggregate of a layout

### held_words

```mach
pub fun held_words(u: *Unit, ty: Type) opt[Type]
```

the array of words a wide integer is held in memory as: an integer wider than the target's widest arithmetic, which
the wide legalisation splits into words of that width, low word first, and no spir-v type holds whole. none for a
type that is no such integer

### holds_layout

```mach
pub fun holds_layout(u: *Unit, ty: Type) bool
```

whether a type holds an aggregate, so its layout matters

### norm

```mach
pub fun norm(u: *Unit, ty: Type, key: u32) u32
```

the key a type is laid out by: its own where it holds an aggregate, or a scalar of a width the build carries,
which a plain layout holds in 32 bits and any other at its width, and plain where its layout does not matter

### union_member

```mach
pub fun union_member(u: *Unit, ty: Type, key: u32) opt[Type]
```

the type a union is held as in a layout (`layout.held`), none for one whose members are held apart. a union's is the
one memory the host shares holds it as whatever the layout, so a value moved between two is of one type in both

| Parameter | |
| :--- | :--- |
| `u` | the unit |
| `ty` | the type |
| `key` | the layout |
| **returns** | the type, none for a type that is no such union |

### member_of

```mach
pub fun member_of(u: *Unit, ty: Type, index: u32) opt[Type]
```

the type of a member of an aggregate or a lane of a vector

### count_of

```mach
pub fun count_of(u: *Unit, ty: Type) u64
```

the number of members of an aggregate or lanes of a vector, 0 for any other

### bits_of

```mach
pub fun bits_of(u: *Unit, ty: Type) u32
```

the bits of an integer or float type, of the lane of a vector, 0 for any other

### as_bits

```mach
pub fun as_bits(u: *Unit, ty: Type, key: u32) bool
```

whether a type is a float a layout holds as the integer of its bits, or a vector of them: one of a format spir-v
holds by an encoding of its own, and a binary16 the build holds no Float16 for, but in a stage's interface. a
value is of the plain layout

| Parameter | |
| :--- | :--- |
| `u` | the unit |
| `ty` | the type |
| `key` | the layout |
| **returns** | whether the layout holds it as an integer |

### floating

```mach
pub fun floating(u: *Unit, ty: Type, key: u32) bool
```

whether a layout holds a type as a float or a vector of floats, which one held as its bits (`as_bits`) is not

| Parameter | |
| :--- | :--- |
| `u` | the unit |
| `ty` | the type |
| `key` | the layout |
| **returns** | whether it holds it as floats |

### boolean

```mach
pub fun boolean(u: *Unit, ty: Type) bool
```

whether a type is an i1 or a vector of them, a bool in spir-v

### pointer

```mach
pub fun pointer(u: *Unit, ty: Type) bool
```

whether a type is a pointer as logical addressing holds it: the variable or the part of one
it was made by, which is no value of memory, a phi or a select. a physical pointer is not one

### physical

```mach
pub fun physical(u: *Unit, ty: Type) bool
```

whether a type is a physical pointer, an address into the PhysicalStorageBuffer class

### address_type

```mach
pub fun address_type(u: *Unit) u32
```

the type a physical pointer is held in as a value, in memory, across a phi and a call: its
address as two 32-bit words, the low first, which OpBitcast makes a pointer of and back under
PhysicalStorageBuffer64. mirl's pointers name no pointee, and a pointer type of one fixed
pointee would hold no `nil`, since a PhysicalStorageBuffer pointer has no null constant, while
the words have one and need no capability of their own

### physical_key

```mach
pub fun physical_key() u32
```

the layout key of memory a physical pointer reaches, laid out as a storage buffer's

### physical_align

```mach
pub fun physical_align(u: *Unit, ty: Type) res[u64, mirl.target.record.Error]
```

the alignment an access through a physical pointer to a type states: the one the rules `reached`
holds that memory to place the type at (`layout.block_align`), which every pointer to it a member
or an element is reached by keeps where the pointer it is reached from keeps its own. a pointer
to a type the module makes of an address, a host's or one `ptr.add` makes, is held to it, as
GLSL's buffer references are to their alignment

### physical_pointer

```mach
pub fun physical_pointer(u: *Unit, pointee: Type, at: At) u32
```

a PhysicalStorageBuffer pointer to a type laid out as memory a physical pointer reaches. memory
a physical pointer reaches is a storage buffer's to the rules vulkan holds it to, so the pointee
is refused where its layout breaks them, at the access `at` that first reaches it. it states no
stride, which is an array's and stated by the pointer that steps across one (physical_element).
an 8- or 16-bit scalar in it needs the storage capability of its width and the width's own
capability as well, since the pointer to it is made with OpBitcast, and the storage capabilities
make a pointer to such a type only as the result of OpVariable or an access chain (spir-v
2.16.1, "data rules")

### physical_element

```mach
pub fun physical_element(u: *Unit, across: Type, at: At) u32
```

the PhysicalStorageBuffer pointer an OpPtrAccessChain steps across the elements of an array,
sized or run-time: a pointer type of its own for each stride, as spir-v declares pointer types
apart to decorate them apart (spir-v 2.8, "types and variables"), decorated with the stride
the data layout gives the array. the stride is held to the rules as an array's in a storage
block is, so the step is refused at the access `at` where it breaks them. elements of no size
are all at one address and its caller steps across none

### coherent_pointer

```mach
pub fun coherent_pointer(u: *Unit, pointee: Type) u32
```

a PhysicalStorageBuffer pointer to a structure of one member of `pointee` at offset 0, the
member decorated Coherent, made once for each pointee. under GLSL450 a coherent access through
a physical pointer bitcasts the address to it and reaches the pointee through the member, so
the decoration is on the chain the access is made through. the structure states its member's
offset, as a type a physical pointer reaches is laid out, and is no Block, as no structure a
physical pointer reaches is. NONE where the pointee has no type of spir-v

### scalar_or_vector

```mach
pub fun scalar_or_vector(u: *Unit, ty: Type) bool
```

whether a type is an integer, a float or a vector of either

### lanes_of

```mach
pub fun lanes_of(u: *Unit, ty: Type) u32
```

the lanes of a vector type, 1 for any other

### void

```mach
pub fun void(u: *Unit) u32
```

the void type, declared once

| Parameter | |
| :--- | :--- |
| `u` | the unit |
| **returns** | its id |

### bool_type

```mach
pub fun bool_type(u: *Unit) u32
```

the bool type, declared once

| Parameter | |
| :--- | :--- |
| `u` | the unit |
| **returns** | its id |

### int_type

```mach
pub fun int_type(u: *Unit, width: u32) u32
```

an unsigned integer type of a width, which needs its capability past core's
32 where the build holds it. a build that does not hold the width carries
its values, and memory the host shares states what it needs (shared_storage)

### float_type

```mach
pub fun float_type(u: *Unit, width: u32) u32
```

a float type of a width, which needs its capability past core's 32. a
build that does not hold Float16 holds the type only in a stage's interface
(`as_bits`), which states what it needs (shared_storage), and in the
width-only conversions that reach one (`emitter.rewidened`)

### handle_encoding

```mach
pub fun handle_encoding(u: *Unit, ty: Type) opt[u32]
```

the FP Encoding of the format a handle is made of, none for a format spir-v holds by none and for any type but a handle

### plain_value

```mach
pub fun plain_value(u: *Unit, ty: Type) bool
```

whether a type is of a value that is neither a pointer nor a handle: a number, or an aggregate

### vector_type

```mach
pub fun vector_type(u: *Unit, element: u32, lanes: u32) u32
```

a vector type of an element type and a lane count, declared once by its shape

| Parameter | |
| :--- | :--- |
| `u` | the unit |
| `element` | the id of the element type |
| `lanes` | the lane count |
| **returns** | its id |

### pointer_type

```mach
pub fun pointer_type(u: *Unit, class: u32, pointee: u32) u32
```

a pointer into a storage class to a type

### function_type

```mach
pub fun function_type(u: *Unit, result: u32, params: *u32, n: usize) u32
```

a function type of a result type and parameter types

### decorate

```mach
pub fun decorate(u: *Unit, id: u32, decoration: u32)
```

a decoration of an id with no params

### decorate_number

```mach
pub fun decorate_number(u: *Unit, id: u32, decoration: u32, n: u64)
```

a decoration of an id with one number as its param

| Parameter | |
| :--- | :--- |
| `u` | the unit |
| `id` | the id decorated |
| `decoration` | the decoration's spir-v value |
| `n` | the number |

### type_of

```mach
pub fun type_of(u: *Unit, ty: Type, key: u32) u32
```

the id of an ir type in a layout, NONE where spir-v has no form of it,
which is refused

### signed_texels

```mach
pub fun signed_texels(u: *Unit, ty: Type) bool
```

whether `ty` is an image, or a sampled image of an image, whose Sampled
Type is a signed integer

### coherent_image

```mach
pub fun coherent_image(u: *Unit, g: usize) bool
```

whether global `g` binds an image the program declares `"coherent"`

### signed_texel

```mach
pub fun signed_texel(u: *Unit, width: u32) u32
```

the signed integer type of a width, the Sampled Type of an image of a signed
format and the type its texels are accessed as

### choosing

```mach
pub fun choosing(u: *Unit, ty: Type, varies: bool)
```

need what choosing among an array of `ty` by an index that is no constant does, where `ty` comes down to a handle

| Parameter | |
| :--- | :--- |
| `u` | the unit |
| `ty` | the type of the element chosen |
| `varies` | the index may differ between the invocations that choose by it together |

### made

```mach
pub fun made(u: *Unit, type: u32, value: u64, words: u32) u32
```

a scalar constant of a type by its bits, made once

### uint

```mach
pub fun uint(u: *Unit, value: u64) u32
```

an unsigned 32 bit integer constant

### boolean_constant

```mach
pub fun boolean_constant(u: *Unit, value: bool) u32
```

a bool constant

### null

```mach
pub fun null(u: *Unit, type: u32) u32
```

the null of a type

### splat

```mach
pub fun splat(u: *Unit, ty: Type, value: u64) u32
```

a constant of a scalar or vector type whose every lane is one value's bits

### constant_of

```mach
pub fun constant_of(u: *Unit, c: Constant, key: u32) u32
```

the id of a constant of the module in a layout: a scalar by its bits, a
zero as the null of its type, an aggregate of its members', a specialization
constant once by its SpecId and the address of a global as the global's
variable. an aggregate that holds a specialization constant is a
specialization constant of its own, an OpSpecConstantComposite. an address
at an offset, or of a function, is no value logical addressing holds

### workgroup_size

```mach
pub fun workgroup_size(u: *Unit, dims: *u32) u32
```

the WorkgroupSize built-in over the three dimensions at `dims`, each the id
of a 32-bit constant or specialization constant: an
OpSpecConstantComposite decorated as the built-in, which sizes every compute
stage of the module in an environment that states no LocalSizeId (see
guaranteed). a module holds one, so its caller makes it once

### name

```mach
pub fun name(u: *Unit, id: u32, v: View)
```

a name of an id, as debuggers read it

### value_name

```mach
pub fun value_name(u: *Unit, ty: Type, key: u32) str
```

the name of the capability `value_capability` gives for a type in a layout, empty for none, as the target names it

### carried_width

```mach
pub fun carried_width(u: *Unit, ty: Type, key: u32) u32
```

the width of a scalar or of the lanes of a vector of 8 or 16 bits whose own capability the build does not hold, 0 for
any other. the build carries a value of one in 32 bits, and a layout that holds one at its width moves it alone,
through a width-only conversion

| Parameter | |
| :--- | :--- |
| `u` | the unit |
| `ty` | the type |
| `key` | the layout |
| **returns** | the width, 0 where the build holds the type the layout holds it as |

### carried_member

```mach
pub fun carried_member(u: *Unit, ty: Type, key: u32) u32
```

the width of a member of aggregate `ty`, or of one of its members, that the
build carries in a layout (`carried_width`), 0 for none, a union's being what the layout holds it as

### width_name

```mach
pub fun width_name(u: *Unit, width: u32) str
```

the name of the capability an integer of a width needs, as the target names it

### carries

```mach
pub fun carries(u: *Unit, class: u32) bool
```

whether memory of storage class `class` holds a scalar of a width the build carries in its carrier, as the
target's row of the class states (`capability.Space`)

### imported

```mach
pub fun imported(u: *Unit, g: usize) bool
```

whether a global of a storage class is one another unit defines: a
Private one with no initial value, as every other class declares its
variables wherever they are used

### zero_started

```mach
pub fun zero_started(u: *Unit, g: usize) bool
```

whether global `g` is a stage output that is or holds a scalar the build
carries (`carried_width`), so no constant of its type can be formed, and that
starts at zero, its initializer zero or absent, which the stage stores itself
(manifest.md, finished-module targets)

### carrying

```mach
pub fun carrying(u: *Unit, ty: Type, key: u32) bool
```

whether a type is or holds a scalar the build carries in a layout (`carried_width`), so no constant or null of it is
formed there

### variables

```mach
pub fun variables(u: *Unit)
```

a variable for every global the module holds, in its storage class, decorated as its
attributes state and named as its symbol is. a block's variable holds the
Block-decorated structure of its type. a variable of a resource class states its
descriptor set and binding. a global it does not hold states no type and needs nothing

### struct_of

```mach
pub fun struct_of(u: *Unit, members: *u32, n: usize) u32
```

a structure of member types no ir type is, as an extended arithmetic
instruction's result or a call's several results, made once by its members

### pair_of

```mach
pub fun pair_of(u: *Unit, member: u32) u32
```

a structure of two members of one type

