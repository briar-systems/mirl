[mirl](../README.md) / [legal](README.md) / **threadless**

# mirl.legal.threadless

thread-local globals made ordinary where one thread runs, and refused where
the target reaches them by an access no selection forms yet or its system
keeps no thread-local storage

a target whose address model reaches a thread-local model as `single`
states that one thread runs where its build does not meet the access's
condition, as webassembly with no threads states for every model. there a
thread-local global is the one instance its one thread sees, so the pass
makes it an ordinary global, placed and reached as any other. where the
build meets the condition threads run, and the target reaches no
thread-local variable yet, so the global is refused, named. a global the
model reaches as `absent`, on a system that keeps no thread-local storage,
as uefi, is refused named as well, before selection meets it. a thread-local
global made ordinary where one thread runs is refused, named with the
target, when it is exported, as no image exports a thread-local variable. a
global the model reaches through a call of the runtime's resolver, as
darwin's thunk, a tls descriptor's resolver or the general dynamic lookup,
is refused named with the function when a function that requires constant
time reaches it, as the constant-time check never reads the resolver's
code. the decision reads the target's statement, the build's selection and
each function's mode alone. the pass changes no code, so it keeps constant
time.

Source: [`src/legal/threadless.mach`](../../../src/legal/threadless.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `THREADLESS` | `Pass` | `Pass{...}` | the pass: it makes ordinary the thread-local globals one thread runs with and never touches an instruction or an edge |

