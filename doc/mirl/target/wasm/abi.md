[mirl](../../README.md) / [target](../README.md) / [wasm](README.md) / **abi**

# mirl.target.wasm.abi

webassembly's basic c abi, at either address width

implemented to WebAssembly/tool-conventions' BasicCABI.md, "function
calling sequence". a call's values travel as the operands of wasm's own
call, one value type each, so every piece is an operand of the call form,
numbered in the order the call takes them. a scalar of at most 64 bits is
one piece, an 8 or 16-bit integer extended to an i32 by its signedness, and
a 128-bit integer argument two i64 pieces, low first. a singleton, an
aggregate that through its structures, unions and arrays holds one scalar
and is aligned no more than it, travels as that scalar, of its own type,
and one that holds one vector a v128 carries travels as that v128.
any other aggregate is passed by reference to a copy the caller makes, an
empty aggregate is no piece, and an aggregate result that is not one piece
is returned by reference through an address passed as the first operand,
which the callee does not hand back. the abi calls its vector types
unstable, states a 128-bit result direct, which a call of one result
cannot carry, and states no integer wider than 128 bits and no 16-bit
float, so those travel as the mirl-defined `BASIC_DEFINED` row says. which
vectors a v128 carries depends on the build, as simd128 is an extension, so
the row reads its selection. the
stack lives in linear memory, its pointer homed in the global
`__stack_pointer` and aligned to 16 bytes at a call. BasicCABI.md states
no tail call. a call that passes nothing in the argument area may be made
as one, which the code emitter does through the tail call proposal where
the build holds it. unnamed arguments are not carried yet.

Source: [`src/target/wasm/abi.mach`](../../../../src/target/wasm/abi.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `BASIC32` | `Convention` | `Convention{...}` | the basic c abi on wasm32, which differs from wasm64's in its pointers and the row of mink's catalog it is |
| `BASIC64` | `Convention` | `Convention{...}` | the basic c abi on wasm64 |
| `BASIC32_MACH` | `Convention` | `Convention{...}` | mach's own convention beside the basic c abi on wasm32 |
| `BASIC64_MACH` | `Convention` | `Convention{...}` | mach's own convention beside the basic c abi on wasm64 |

