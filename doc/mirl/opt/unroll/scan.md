[mirl](../../README.md) / [opt](../README.md) / [unroll](README.md) / **scan**

# mirl.opt.unroll.scan

the full form for a scan that leaves on the first occurrence of a byte in fixed data

Source: [`src/opt/unroll/scan.mach`](../../../../src/opt/unroll/scan.mach)

Uses types from [`mirl.transform.region`](../../transform/region.md).

| Functions | |
| :--- | :--- |
| [`scan_of`](#scan_of) | the full form where a header's ordinary byte load tells the first trip that leaves |

---

## Functions

### scan_of

```mach
pub fun scan_of(x: *mirl.transform.region.Run, l: *Loops, n: u32, exit: Block) res[opt[Spread], std.allocator.Error]
```

the full form where a header's ordinary byte load tells the first trip that leaves. no parameter needs
pinning: the copies pass their values on just as the latch did

| Parameter | |
| :--- | :--- |
| `x` | the run over the function, the loop marked |
| `l` | the function's loops |
| `n` | the loop |
| `exit` | its own exit block |
| **returns** | the plan, none where no first match is proved, or the allocator's refusal |

