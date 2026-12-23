[mirl](../README.md) / [legal](README.md) / **atomics**

# mirl.legal.atomics

atomic updates refused, named, on a build that cannot make them

a target states whether it reads, modifies and writes a word or narrower
atomically (`capability.Updates`). where every build does, or the build
meets the condition the target states, the pass does not apply. elsewhere,
as riscv without the A extension, a function's first compare and exchange or
operation of the atomic family on a value it reads is refused as unmade, with
the target's reason and condition, before
selection meets an operation no rule of the build matches. an atomic load,
store or fence is left as it is, since the target's plain accesses and
fences make them. the pass changes no code, so it keeps constant time.

Source: [`src/legal/atomics.mach`](../../../src/legal/atomics.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `ATOMICS` | `Pass` | `Pass{...}` | the lowering over each function, run where the target leaves an atomic unmet |

