[mirl](../README.md) / [legal](README.md) / **slots**

# mirl.legal.slots

slots of a pointer type taken out of memory where the build carries no
variable pointer, as spir-v's logical addressing without VariablePointers
holds no pointer in a Function variable

a pointer under logical addressing has no representation in memory, so a
slot that holds one is promoted to the values stored to it whatever the
build's optimisation setting, as spirv-opt's legalisation does for glslang's and
dxc's output. promotion here gives no load a pointer no store left, since no
pointer stands for none. the pointers it merges where paths join become block
parameters, which a merged pointer is as much as a variable one, and the
legalisation that follows (`mirl.legal.merges`) takes them out. a slot it
cannot take out is refused, named, with why it stays: its address escapes, a
kept or volatile access holds it, a load reads none, or a load would change
its secrecy. where the build carries variable pointers, as one
holding VariablePointers does (mirl.target.basis.variable), the slot may
stay and the pass does not apply. slots of any other type are left alone,
and so is a slot of a physical pointer, an address the build's model holds
in memory (spir-v's PhysicalStorageBuffer under PhysicalStorageBuffer64).

it changes no branch and no address, so it keeps constant time.

Source: [`src/legal/slots.mach`](../../../src/legal/slots.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `POINTER_SLOTS` | `Pass` | `Pass{...}` | the pass: it may take unreached blocks out of the graph |

