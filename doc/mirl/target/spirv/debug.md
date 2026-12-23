[mirl](../../README.md) / [target](../README.md) / [spirv](README.md) / **debug**

# mirl.target.spirv.debug

where a module's code came from

a module whose ir names source files names each by an OpString and an
OpSource of it, and states them by
NonSemantic.Shader.DebugInfo.100 where the build holds the non-semantic
instructions, SPV_KHR_non_semantic_info or spir-v 1.6: a DebugSource per
file under one DebugCompilationUnit, the scope every block's code opens
and a DebugLine wherever an instruction's location changes. a build that
holds neither states the same lines by core spir-v's OpString and OpLine.

Source: [`src/target/spirv/debug.mach`](../../../../src/target/spirv/debug.mach)

| Functions | |
| :--- | :--- |
| [`open`](#open) | the strings and sources of a module's files, and how its lines are stated, where the build asks for debug information (`debug`) and the module names a file |
| [`scope`](#scope) | the scope a block's code opens, the compilation unit, and no line stated yet |
| [`line`](#line) | the line an instruction came from, where it is not the last one stated |

---

## Functions

### open

```mach
pub fun open(u: *Unit, debug: bool)
```

the strings and sources of a module's files, and how its lines are stated, where the build asks for debug
information (`debug`) and the module names a file. a build that does not ask states none

### scope

```mach
pub fun scope(e: *Emitter)
```

the scope a block's code opens, the compilation unit, and no line stated yet

### line

```mach
pub fun line(e: *Emitter, d: *InstructionData)
```

the line an instruction came from, where it is not the last one stated

