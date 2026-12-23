[mirl](../../README.md) / [target](../README.md) / [wasm](README.md) / **error**

# mirl.target.wasm.error

why the webassembly back end refused a scheduled module

Source: [`src/target/wasm/error.mach`](../../../../src/target/wasm/error.mach)

Uses types from [`mirl.ct`](../../ct.md), [`mirl.ir.module`](../../ir/module.md), [`mirl.legal.abi.passage`](../../legal/abi/passage.md), [`mirl.pass.refusal`](../../pass/refusal.md), [`mirl.target.data`](../data.md), [`mirl.target.record`](../record.md).

| Type | | |
| :--- | :--- | :--- |
| [`At`](#at) | `rec` | an instruction of a function |
| [`Refused`](#refused) | `def` | what of an inline assembly block was refused: its text, which masc did not read, a name it binds to what wasm's form of a block cannot take, what it does, which a block may not, or the selection its head names, which was not read under its function |
| [`Assembly`](#assembly) | `rec` | an inline assembly block refused |
| [`Encoding`](#encoding) | `rec` | what masc refused of a function's code |
| [`Unheld`](#unheld) | `rec` | a vector a unit of the target admits that no value type of wasm holds |
| [`Unserved`](#unserved) | `rec` | a row a unit of the target states that simd128 has no one instruction for at its lane type (`mirl.target.wasm.select.lanewise`) |
| [`Unformed`](#unformed) | `rec` | a form row of the target the code emitter writes no one instruction for, or a form it writes at a width the target states no row of (`mirl.target.wasm.select.formed`) |
| [`Error`](#error) | `tag` | why a module was not compiled |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `TEXT` | `Refused` | `0` |  |
| `OPERAND` | `Refused` | `1` |  |
| `DEED` | `Refused` | `2` |  |
| `HEAD` | `Refused` | `3` |  |

## Types

### At

```mach
pub rec At {
    function:    Function;
    instruction: Instruction;
    location:    opt[Location];
}
```

an instruction of a function

| Field | Type | |
| :--- | :--- | :--- |
| `function` | `Function` | the function |
| `instruction` | `Instruction` | the instruction |
| `location` | `opt[Location]` | the source location it was built for, none for none |

### Refused

```mach
pub def Refused: u8
```

what of an inline assembly block was refused: its text, which masc did not read, a name it binds to what wasm's form
of a block cannot take, what it does, which a block may not, or the selection its head names, which was not read
under its function

### Assembly

```mach
pub rec Assembly {
    at:      At;
    what:    Refused;
    message: str;
}
```

an inline assembly block refused

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `At` | the block |
| `what` | `Refused` | what of it |
| `message` | `str` | why: masc's words for its text, or what wasm's form of a block does not admit |

### Encoding

```mach
pub rec Encoding {
    function: Function;
    message:  str;
}
```

what masc refused of a function's code

| Field | Type | |
| :--- | :--- | :--- |
| `function` | `Function` | the function, or the module's own expressions where it is past the module's functions |
| `message` | `str` | masc's words |

### Unheld

```mach
pub rec Unheld {
    lane:  LaneType;
    lanes: u32;
}
```

a vector a unit of the target admits that no value type of wasm holds

| Field | Type | |
| :--- | :--- | :--- |
| `lane` | `LaneType` | its lane type |
| `lanes` | `u32` | its lane count |

### Unserved

```mach
pub rec Unserved {
    opcode: Opcode;
    lane:   LaneType;
}
```

a row a unit of the target states that simd128 has no one instruction for
at its lane type (`mirl.target.wasm.select.lanewise`)

| Field | Type | |
| :--- | :--- | :--- |
| `opcode` | `Opcode` | the row's operation |
| `lane` | `LaneType` | the lane type it reads |

### Unformed

```mach
pub rec Unformed {
    form:  Form;
    width: u32;
}
```

a form row of the target the code emitter writes no one instruction for, or a form it writes at a width the
target states no row of (`mirl.target.wasm.select.formed`)

| Field | Type | |
| :--- | :--- | :--- |
| `form` | `Form` | the form |
| `width` | `u32` | the width |

### Error

```mach
pub tag Error: u8 {
    alloc:        std.allocator.Error;
    ir:           mirl.ir.module.Error;
    layout:       mirl.target.record.Error;
    analysis:     mirl.pass.refusal.Error;
    placement:    mirl.legal.abi.passage.Error;
    unvalued:     Type;
    unselected:   At;
    assembly:     Assembly;
    invariant:    At;
    offset:       Function;
    width:        Global;
    unstructured: Function;
    timing:       mirl.ct.Refused;
    unfollowed:   mirl.ct.Unfollowed;
    unguaranteed: mirl.ct.Unguaranteed;
    image:        mirl.target.data.Error;
    encoding:     Encoding;
    object:       Fail;
    unheld:       Unheld;
    unserved:     Unserved;
    unformed:     Unformed;
}
```

why a module was not compiled

| Case | Payload | |
| :--- | :--- | :--- |
| `alloc` | `std.allocator.Error` | the allocator refused storage |
| `ir` | `mirl.ir.module.Error` | the module refused a read |
| `layout` | `mirl.target.record.Error` | the data layout gave a type no extent |
| `analysis` | `mirl.pass.refusal.Error` | a function's structure or liveness was not read |
| `placement` | `mirl.legal.abi.passage.Error` | a signature was not placed |
| `unvalued` | `Type` | a value of this type, which no value type of wasm holds |
| `unselected` | `At` | an instruction wasm has no form of, which is one of: a float operation of a held format wasm has no instruction for and neither the float legalisation nor a helper stands in for, an overflow form of a 64-bit product, as wasm has no product of two 64-bit operands wider than 64 bits, and a target op, as the wasm family states no op set |
| `assembly` | `Assembly` | an inline assembly block whose text masc refused or that does what a block may not (mirl.target.wasm.assembly) |
| `invariant` | `At` | an instruction in a shape no verified module brings to the back end once wasm's legalisations ran: an immediate or a placement the verifier or the abi legalisation states otherwise, a bitcast between types of different sizes, a narrow or wide integer operation the narrow or wide legalisation rewrites, an operation a legalisation always lowers (mirl.target.wasm.code's `lowered`), or one whose result stays on the stack and is pushed twice |
| `offset` | `Function` | an address of this function at an offset, which a table slot has none |
| `width` | `Global` | an address in this global's initial value of a width no relocation of an object writes |
| `unstructured` | `Function` | a function whose graph the structure analysis lays out in no regions its code can follow |
| `timing` | `mirl.ct.Refused` | a constant-time function the walk of its code found a secret in where none may be, at the byte of its body it was found at |
| `unfollowed` | `mirl.ct.Unfollowed` | a constant-time function whose code the walk could not follow on a set that classifies its rows |
| `unguaranteed` | `mirl.ct.Unguaranteed` | a hard constant-time function, which wasm's timing, never guaranteed, cannot hold |
| `image` | `mirl.target.data.Error` | a global's initial value was not laid out |
| `encoding` | `Encoding` | masc refused an instruction or a definition |
| `object` | `Fail` | mink refused a record of the object |
| `unheld` | `Unheld` | a unit of the target admits a vector no value type of wasm holds, which the vector legalisation would keep whole, found when the build is opened |
| `unserved` | `Unserved` | a unit of the target states a row the code emitter writes no one instruction for, found when the build is opened |
| `unformed` | `Unformed` | the target's form rows and the forms the code emitter writes differ, found when the build is opened |

