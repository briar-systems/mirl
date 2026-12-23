[mirl](../README.md) / [legal](README.md) / **bridge**

# mirl.legal.bridge

the thunks and checks a convention whose code shares an image with code of
another needs, as arm64ec's shares x64's

a target whose default row states a bridging ("understanding arm64ec abi
and assembly code") makes, before the abi legalisation places any call:
- for each function it defines that another object may call, or whose
  address it takes, the entry thunk of the function's signature, through
  which emulated code enters it: a function under the bridge's foreign row
  that takes the callee's address leading and calls it under the default
  row, its returns leaving as the foreign row's frame states
- for each function it declares and calls directly, the exit thunk of its
  signature and its guest exit thunk. the exit thunk is a function under the
  bridge's native row that takes the callee's address leading and calls the
  emulator's dispatch routine under the foreign row, the address leading
  again. the guest exit thunk stands in for the native code of the callee
  when the link finds none: it checks the callee, named as emulated code
  names it, and calls what the check hands back under the native row
- for each indirect call, a call of the check routine first, given the
  callee and the exit thunk of the call's signature, and then a call of
  what the check hands back under the native row, the address it hands
  back for an exit thunk leading

a thunk is named by its signature as the bridge spells it, so every object
that serves a signature makes the one thunk the link keeps, and every
integer and pointer of a word shares a thunk of one word. each thunk is a
merged definition and states, as a register attribute, every function it
serves, which the emitter hands to the object as its bridges.

what it refuses, naming the function: a signature no thunk of the bridge
serves where a thunk is needed, and an indirect variadic call, whose exit
thunk copies its stack words and is no thunk the pass makes yet. the pass
reads no value, so it keeps constant time.

Source: [`src/legal/bridge.mach`](../../../src/legal/bridge.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `BRIDGES` | `Pass` | `Pass{...}` | the lowering over the module, run where the build needs its bridges |

