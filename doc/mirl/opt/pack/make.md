[mirl](../../README.md) / [opt](../README.md) / [pack](README.md) / **make**

# mirl.opt.pack.make

the vector form of a group and the erasure of what it stands for

Source: [`src/opt/pack/make.mach`](../../../../src/opt/pack/make.mach)

Uses types from [`mirl.pass.refusal`](../../pass/refusal.md).

| Functions | |
| :--- | :--- |
| [`vector_align`](#vector_align) | the alignment a vector access of the group states at the first lane's access |
| [`make`](#make) | make the vector of each load node ahead of `loaded` and of every other ahead of the group's last store, every node below another first, then the vector store of the root at the first store's address, and erase the stores and every instruction the group took that nothing reads any more |

---

## Functions

### vector_align

```mach
pub fun vector_align(w: *Work, first: Instruction, p: *Place) opt[u64]
```

the alignment a vector access of the group states at the first lane's access

| Parameter | |
| :--- | :--- |
| `w` | the visit, holding the group's lane type and count |
| `first` | the first lane's access |
| `p` | its place |
| **returns** | what it states or its place proves, at most the vector's size, none where that is below the vector's size and the target carries out no misaligned access |

### make

```mach
pub fun make(w: *Work, stores: *usize, seats: *std.collections.vector.Vector[Seat], ty: Type, loaded: Instruction, last: Instruction, load_align: *u64, store_align: u64) err[mirl.pass.refusal.Error]
```

make the vector of each load node ahead of `loaded` and of every other ahead of the group's last store, every node
below another first, then the vector store of the root at the first store's address, and erase the stores and every
instruction the group took that nothing reads any more

| Parameter | |
| :--- | :--- |
| `w` | the visit, holding the tree |
| `stores` | the seats of the group's stores, lane order |
| `seats` | the block's candidate stores, each store taken marked |
| `ty` | the vector type |
| `loaded` | where the group's loads move |
| `last` | the group's last store in the block |
| `load_align` | the alignment of each load node's vector load, by node |
| `store_align` | the alignment of the vector store |
| **returns** | ok, or why an edit was refused |

