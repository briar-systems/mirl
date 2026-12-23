[mirl](../README.md) / [opt](README.md) / **queue**

# mirl.opt.queue

a queue of instructions to look at, each at most once at a time

a pass that works from a fixed point queues what it reads and what a change
makes worth reading again, so it never rescans the function.

Source: [`src/opt/queue.mach`](../../../src/opt/queue.mach)

Uses types from [`mirl.pass.refusal`](../pass/refusal.md).

| Type | | |
| :--- | :--- | :--- |
| [`Queue`](#queue) | `rec` | the instructions waiting and whether each, by index, is waiting |

| Functions | |
| :--- | :--- |
| [`init`](#init) | an empty queue |
| [`dnit`](#dnit) | give back the storage of a queue |
| [`grow`](#grow) | extend a flag list with zeros to n entries |
| [`want`](#want) | queue an instruction unless it waits already |
| [`is_empty`](#is_empty) | whether no instruction waits |
| [`take`](#take) | take the instruction queued last, which the queue must hold |
| [`copy_uses`](#copy_uses) | copy the users of a value, which an edit about to be made rewrites |
| [`want_all`](#want_all) | queue every instruction of a list |

---

## Types

### Queue

```mach
pub rec Queue {
    ready:  std.collections.vector.Vector[Instruction];
    queued: std.collections.vector.Vector[u8];
}
```

the instructions waiting and whether each, by index, is waiting

## Functions

### init

```mach
pub fun init(a: *std.allocator.Allocator) Queue
```

an empty queue

| Parameter | |
| :--- | :--- |
| `a` | the allocator both lists grow in |
| **returns** | the queue, owned by the caller until `dnit` |

### dnit

```mach
pub fun dnit(q: *Queue)
```

give back the storage of a queue

| Parameter | |
| :--- | :--- |
| `q` | the queue, made by `init` |

### grow

```mach
pub fun grow(v: *std.collections.vector.Vector[u8], n: usize) err[mirl.pass.refusal.Error]
```

extend a flag list with zeros to n entries

### want

```mach
pub fun want(q: *Queue, i: Instruction) err[mirl.pass.refusal.Error]
```

queue an instruction unless it waits already

### is_empty

```mach
pub fun is_empty(q: *Queue) bool
```

whether no instruction waits

| Parameter | |
| :--- | :--- |
| `q` | the queue |
| **returns** | true when nothing is left to take |

### take

```mach
pub fun take(q: *Queue) Instruction
```

take the instruction queued last, which the queue must hold

### copy_uses

```mach
pub fun copy_uses(b: *Body, v: Value, out: *std.collections.vector.Vector[Instruction]) err[mirl.pass.refusal.Error]
```

copy the users of a value, which an edit about to be made rewrites

### want_all

```mach
pub fun want_all(q: *Queue, list: *std.collections.vector.Vector[Instruction]) err[mirl.pass.refusal.Error]
```

queue every instruction of a list

