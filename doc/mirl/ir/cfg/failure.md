[mirl](../../README.md) / [ir](../README.md) / [cfg](README.md) / **failure**

# mirl.ir.cfg.failure

why a graph edit or a copy was refused

Source: [`src/ir/cfg/failure.mach`](../../../../src/ir/cfg/failure.mach)

Uses types from [`mirl.build.failure`](../../build/failure.md), [`mirl.ir.module`](../module.md).

| Type | | |
| :--- | :--- | :--- |
| [`Error`](#error) | `tag` | why a graph edit or a copy was refused |

---

## Types

### Error

```mach
pub tag Error: u8 {
    ir:        mirl.ir.module.Error;
    build:     mirl.build.failure.Error;
    position:  u32;
    merge:     Block;
    undefined: Value;
}
```

why a graph edit or a copy was refused

| Case | Payload | |
| :--- | :--- | :--- |
| `ir` | `mirl.ir.module.Error` | the body refused an edit or a read |
| `build` | `mirl.build.failure.Error` | the builder refused a block or an instruction |
| `position` | `u32` | a position the block holds no instruction at |
| `merge` | `Block` | a block not entered by exactly one unconditional branch from another block |
| `undefined` | `Value` | a value defined in the region that is used where no copy of it can have been made first |

