[mirl](../../README.md) / [target](../README.md) / [spirv](README.md) / **module**

# mirl.target.spirv.module

a scheduled module as one spir-v module of mink's container

every global is a variable of the storage class its attributes state and
every function an OpFunction of the types its signature and its code
state, a pointer parameter pointing to what the function's own code reads
through it. a function with a stage is an entry point, its interface every
variable of an Input or Output class its call tree reaches, and from spir-v
1.4 every variable it reaches. a function or Private variable another
object may refer to is exported, link-once when it is weak, and one the
module only declares is imported where a function of it refers to it and
is no part of the module otherwise. an object is a unit of Linkage, which mink reads as a
relocatable, and an image declares no Linkage and links nothing, so mink
reads it as a finished module and an image that imports is refused. an
image, and an object the build states is closed, which nothing outside it
refers into, holds only what its entry points reach: the functions of
their call trees, the variables those name and those the initial value of
one of them names. nothing else states a type or needs a capability, as no
finished module made of it holds it.

the capabilities and extensions the module declares are what its
instructions require: for each requirement of a row or an enumerant one
names, the first way to meet it the build's selection holds, and Linkage
and the extension link-once linkage needs for an object, which no client
environment holds of a module it runs. a need the selection meets no way
of is refused, naming what the first way needs. the addressing model is
PhysicalStorageBuffer64 where the module holds a pointer into
PhysicalStorageBuffer and logical otherwise, and the memory model Vulkan
where the selection holds VulkanMemoryModel and GLSL450 otherwise, each
stated to masc's builder as the traits mink writes OpMemoryModel from and
each needing what its enumerant requires, and the version is the one the
selection names.

Source: [`src/target/spirv/module.mach`](../../../../src/target/spirv/module.mach)

| Functions | |
| :--- | :--- |
| [`compile`](#compile) | compile a scheduled module into mink's object of one spir-v module |

---

## Functions

### compile

```mach
pub fun compile(a: *std.allocator.Allocator, m: *Module, b: *Build, t: *Target, relocatable: bool, closed: bool, debugged: bool, relaxed: Relaxations, sink: opt[*Stats]) res[mink.model.object.Object, Error]
```

compile a scheduled module into mink's object of one spir-v module

| Parameter | |
| :--- | :--- |
| `a` | the allocator every stage and the object take |
| `m` | the module, scheduled |
| `b` | the build the family opened |
| `t` | the target |
| `relocatable` | write a relocatable unit of Linkage, else a finished module |
| `closed` | nothing outside the unit refers into it, so it holds only what its entry points reach |
| `debugged` | the build asks for debug information, so the module's source lines are stated |
| `relaxed` | the float relaxations the build permits every function |
| `sink` | where masc's layout and encode times and instruction count are kept, none for none |
| **returns** | the object, or why it was not made |

