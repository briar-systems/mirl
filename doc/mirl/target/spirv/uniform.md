[mirl](../../README.md) / [target](../README.md) / [spirv](README.md) / **uniform**

# mirl.target.spirv.uniform

which values of a module may differ between the invocations that reach them together

a value is dynamically uniform where every invocation of the invocation group that reads it reads the same one
(spir-v 1.6, 2.2.5). vulkan takes a descriptor chosen by any other index only where each use of it is NonUniform
(VUID-RuntimeSpirv-NonUniform-06274), so a value not shown uniform here is taken to differ.

a constant is uniform, a specialization constant and an address among them. a load is uniform at a uniform address in
memory no invocation writes, and an operation that reads no memory is uniform where its operands are. a parameter
is uniform where every value passed to it is and, for one of a block, no branch that differs parts the paths into it.
what a function returns is uniform where every value it returns is and no such branch parts the paths to its returns.

a branch whose condition differs parts the invocations until the merge of a region around it that every path out of
it passes. the paths part at each block two of its successors lead to. where the branch leads back to itself they part
at every block it leads to, since invocations then leave its loop on different turns.

Source: [`src/target/spirv/uniform.mach`](../../../../src/target/spirv/uniform.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Uniform`](#uniform) | `rec` | which values of a module differ |

| Functions | |
| :--- | :--- |
| [`described`](#described) | whether a type is a handle, or an array that comes down to one |
| [`of`](#of) | whether each value of a function may differ between the invocations that read it together |
| [`init`](#init) | the values of a module that may differ, looked for where a function of it chooses a descriptor by an index that is no constant |
| [`dnit`](#dnit) | give back the lists |

---

## Types

### Uniform

```mach
pub rec Uniform {
    a:       *std.allocator.Allocator;
    m:       *Module;
    cache:   *Cache;
    values:  std.collections.vector.Vector[usize];
    blocks:  std.collections.vector.Vector[usize];
    varied:  std.collections.vector.Vector[bool];
    parted:  std.collections.vector.Vector[bool];
    results: std.collections.vector.Vector[bool];
    changed: bool;
}
```

which values of a module differ

| Field | Type | |
| :--- | :--- | :--- |
| `a` | `*std.allocator.Allocator` | the allocator its lists take |
| `m` | `*Module` | the module |
| `cache` | `*Cache` | the analyses of its functions |
| `values` | `std.collections.vector.Vector[usize]` | where each function's values begin among `varied`, empty where nothing of the module asks |
| `blocks` | `std.collections.vector.Vector[usize]` | where each function's blocks begin among `parted` |
| `varied` | `std.collections.vector.Vector[bool]` | whether each value of each function may differ |
| `parted` | `std.collections.vector.Vector[bool]` | whether paths that differ join at each block of each function |
| `results` | `std.collections.vector.Vector[bool]` | whether what each function returns may differ |
| `changed` | `bool` | whether the last pass over the module learnt anything |

## Functions

### described

```mach
pub fun described(m: *Module, ty: Type) bool
```

whether a type is a handle, or an array that comes down to one

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `ty` | the type |
| **returns** | whether a descriptor binds one of it |

### of

```mach
pub fun of(u: *Uniform, f: Function) Slice[bool]
```

whether each value of a function may differ between the invocations that read it together

| Parameter | |
| :--- | :--- |
| `u` | the values of the module |
| `f` | the function |
| **returns** | one answer per value, empty where the module chooses no descriptor by a run-time index, which nothing asks of |

### init

```mach
pub fun init(a: *std.allocator.Allocator, m: *Module, cache: *Cache, closed: bool) res[Uniform, std.allocator.Error]
```

the values of a module that may differ, looked for where a function of it chooses a descriptor by an index that is no
constant

| Parameter | |
| :--- | :--- |
| `a` | the allocator its lists take |
| `m` | the module, scheduled |
| `cache` | the analyses of the module's functions |
| `closed` | nothing outside the module calls into it, so each value a function takes is one it passes |
| **returns** | the values |

### dnit

```mach
pub fun dnit(u: *Uniform)
```

give back the lists

