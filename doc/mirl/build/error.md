[mirl](../README.md) / [build](README.md) / **error**

# mirl.build.error

why a builder refused a call, the level below the failure that names what
it was building

Source: [`src/build/error.mach`](../../../src/build/error.mach)

Uses types from [`mirl.ir.module`](../ir/module.md).

| Type | | |
| :--- | :--- | :--- |
| [`Error`](#error) | `tag` | why a builder refused a call |

---

## Types

### Error

```mach
pub tag Error: u8 {
    ir: mirl.ir.module.Error;
    function;
    terminated: Block;
    position:   u32;
    terminator;
    result: u32;
    unplaced;
}
```

why a builder refused a call

| Case | Payload | |
| :--- | :--- | :--- |
| `ir` | `mirl.ir.module.Error` | the module or the function's body refused it |
| `function` |  | an instruction, block or constant value asked for with no function entered |
| `terminated` | `Block` | building at the end of a block that already ends in a terminator |
| `position` | `u32` | building just past this instruction, its block's terminator |
| `terminator` |  | a terminator where it cannot end its block, or a replacement that does not end its block exactly when the one it replaces did |
| `result` | `u32` | a result position the instruction does not have |
| `unplaced` |  | a binding asked for with the cursor in no block, so at no point |

