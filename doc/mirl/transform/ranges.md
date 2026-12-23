[mirl](../README.md) / [transform](README.md) / **ranges**

# mirl.transform.ranges

memory range ordering

Source: [`src/transform/ranges.mach`](../../../src/transform/ranges.mach)

| Functions | |
| :--- | :--- |
| [`contained`](#contained) | whether every use of an address reads or writes the memory it addresses, as a load's or a store's address, a copy's or a fill's, or the base of an address past it that does the same, or marks where a slot's storage begins or ends, so the address goes nowhere memory or a call could keep it |
| [`returned`](#returned) | whether an address is contained but for the returns that hand it back, as a result's carrier is to its caller once the function is done |
| [`writers`](#writers) | every instruction that writes the memory an address reaches through it or an address past it: a store to it, a copy or a fill into it, or a marker of its storage, which writes it as its effect |
| [`read_only`](#read_only) | whether every use of an address but `except` reads the memory it addresses and keeps no address: a load's address, a copy's source and never its destination, the operand of a marker of its storage, or the base of an address past it used the same way, so nothing but `except` writes that memory through it and no pointer to it is made |
| [`order`](#order) | the orders a copy may run in and still give its destination the bytes its source held before it, as its ascending and descending marks |

---

## Functions

### contained

```mach
pub fun contained(b: *Body, v: Value) bool
```

whether every use of an address reads or writes the memory it addresses, as
a load's or a store's address, a copy's or a fill's, or the base of an address
past it that does the same, or marks where a slot's storage begins or ends,
so the address goes nowhere memory or a call could keep it

### returned

```mach
pub fun returned(b: *Body, v: Value) bool
```

whether an address is contained but for the returns that hand it back, as a
result's carrier is to its caller once the function is done

### writers

```mach
pub fun writers(b: *Body, v: Value, out: *std.collections.vector.Vector[Instruction]) res[bool, std.allocator.Error]
```

every instruction that writes the memory an address reaches through it or an address past it: a store to it, a copy
or a fill into it, or a marker of its storage, which writes it as its effect. false, with `out` left partial, where
the address is not contained (`contained`), since then something else may write that memory too

### read_only

```mach
pub fun read_only(b: *Body, v: Value, except: Instruction) bool
```

whether every use of an address but `except` reads the memory it addresses
and keeps no address: a load's address, a copy's source and never its
destination, the operand of a marker of its storage, or the base of an
address past it used the same way, so nothing but `except` writes that memory
through it and no pointer to it is made

### order

```mach
pub fun order(m: *Module, b: *Body, l: *Layout, to: Value, from: Value, length: opt[u64]) Flags
```

the orders a copy may run in and still give its destination the bytes its
source held before it, as its ascending and descending marks

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `b` | the body the copy is in |
| `l` | the target's layout |
| `to` | the destination address |
| `from` | the source address |
| `length` | the bytes it copies, none where not constant |
| **returns** | flags holding only the orders found, every other flag clear |

