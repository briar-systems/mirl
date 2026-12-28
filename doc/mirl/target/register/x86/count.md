[mirl](../../../README.md) / [target](../../README.md) / [register](../README.md) / [x86](README.md) / **count**

# mirl.target.register.x86.count

the x86-64 vector shifts and rotates by a count of one known integer in every lane, and avx-512's rotates

a vector shift whose count holds one known integer in every lane (`mirl.ir.uniform.bits`) is the shift's immediate
form. a count that is a load of a pooled constant (`mirl.legal.pool`) is the rule's second node, which it consumes,
so neither the load nor the constant is left, and its rules stand ahead of the ones of a count made any other way, a
splat the unoptimised build leaves or a loop's block parameter, which selection drops once nothing reads it: sse2's
psll, psrl and psra of an xmm register, written as their vex rows under avx (`mirl.target.register.x86.vex`), avx2's
of a ymm register and avx-512's evex rows of a zmm register, and of an xmm or ymm one where avx-512vl holds, which
serves the arithmetic shift of quadwords no other unit has. a shift by the lane's width or more gives zero, or the
sign fill of an arithmetic shift, as the ir states, so a count past 255, which the immediate cannot hold, is given as
255, the same shift. no constant is loaded and no count register is read. avx2, which has no arithmetic shift of
quadwords, shifts them logically by the immediate between two exclusive ors with the sign mask vpcmpgtq makes of the
value, as its rule by a count per lane does with vpsrlvq.

a count of words that is a splat of a scalar the build knows only as it runs, which `mirl.target.register.x86.lanes`'s
uniform_count reads, shifts a ymm register by an xmm one under avx2, the scalar moved to its low lane zero extended,
as sse2's rules of that file do an xmm register, where avx2 has no shift of words by a count per lane. the shift
reads the low quadword whole, so a count past the width gives zero or the sign fill, as the ir states. doublewords
and quadwords, and every lane under avx-512, take the shift by a count per lane of the broadcast, which costs less
by the table's measure.

avx-512f's rotates of doublewords and quadwords, vprolv and vprorv by a count in each lane and vprol and vpror by an
immediate, serve the rotate rows of the 512 bit unit (`mirl.target.register.x86.axes`), each taking its count modulo
the lane's width as the ir does, at 64 bytes in a zmm register and at 16 and 32 bytes in an xmm or ymm one under
avx-512vl, which the rows' condition states. an immediate is the count's low byte, which the instruction reduces the
same, since the width divides 256. the rules stand in x86's table (`mirl.target.register.x86.rules`).

Source: [`src/target/register/x86/count.mach`](../../../../../src/target/register/x86/count.mach)

| Functions | |
| :--- | :--- |
| [`known`](#known) | the root's count holds one known integer in every lane, which an immediate names |
| [`known_32`](#known_32) | the root reads a vector of 32 bytes whose count holds one known integer in every lane |
| [`known_64`](#known_64) | the root reads a vector of 64 bytes whose count holds one known integer in every lane |
| [`splat_32`](#splat_32) | the root reads a vector of 32 bytes whose count is one value in every lane, a splat of a scalar the rule moves to the low lane of an xmm register |
| [`shifted`](#shifted) | the immediate of a shift by the count every lane holds, 255 for any count past it, which shifts as far |
| [`turned`](#turned) | the immediate of a rotate by the count every lane holds: its low byte, which the instruction takes modulo the lane's width as the ir takes the count |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `N_SHL_LOADP0O1` | `[2]Node` | `[2]Node{...}` |  |
| `N_SHR_U_LOADP0O1` | `[2]Node` | `[2]Node{...}` |  |
| `N_SHR_S_LOADP0O1` | `[2]Node` | `[2]Node{...}` |  |
| `N_ROTL_LOADP0O1` | `[2]Node` | `[2]Node{...}` |  |
| `N_ROTR_LOADP0O1` | `[2]Node` | `[2]Node{...}` |  |
| `E_SHL_W16_IMM` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SHL_W32_IMM` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SHL_W64_IMM` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SHR_U_W16_IMM` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SHR_U_W32_IMM` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SHR_U_W64_IMM` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SHR_S_W16_IMM` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SHR_S_W32_IMM` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SHL_W16_IMM_32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SHL_W32_IMM_32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SHL_W64_IMM_32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SHR_U_W16_IMM_32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SHR_U_W32_IMM_32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SHR_U_W64_IMM_32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SHR_S_W16_IMM_32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SHR_S_W32_IMM_32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SHR_S_W64_IMM` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_ROTL_W32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_ROTL_W32_IMM` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_ROTL_W64` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_ROTL_W64_IMM` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_ROTR_W32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_ROTR_W32_IMM` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_ROTR_W64` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_ROTR_W64_IMM` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SHR_S_W64_IMM_32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_ROTL_W32_32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_ROTL_W32_IMM_32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_ROTL_W64_32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_ROTL_W64_IMM_32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_ROTR_W32_32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_ROTR_W32_IMM_32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_ROTR_W64_32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_ROTR_W64_IMM_32` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SHL_W16_IMM_64` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SHL_W32_IMM_64` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SHL_W64_IMM_64` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SHR_U_W16_IMM_64` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SHR_U_W32_IMM_64` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SHR_U_W64_IMM_64` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SHR_S_W16_IMM_64` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SHR_S_W32_IMM_64` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SHR_S_W64_IMM_64` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_ROTL_W32_64` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_ROTL_W32_IMM_64` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_ROTL_W64_64` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_ROTL_W64_IMM_64` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_ROTR_W32_64` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_ROTR_W32_IMM_64` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_ROTR_W64_64` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_ROTR_W64_IMM_64` | `[1]Emit` | `[1]Emit{...}` |  |
| `E_SHL_W16_SPLAT_32` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_SHR_U_W16_SPLAT_32` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_SHR_S_W16_SPLAT_32` | `[3]Emit` | `[3]Emit{...}` |  |
| `E_SHL_W16_LANE_32` | `[2]Emit` | `[2]Emit{...}` | the same count held as a vector, its low lane zero extended to the quadword the shift reads |
| `E_SHR_U_W16_LANE_32` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_SHR_S_W16_LANE_32` | `[2]Emit` | `[2]Emit{...}` |  |
| `E_SHR_S_W64_IMM_SIGN` | `[5]Emit` | `[5]Emit{...}` |  |
| `E_SHR_S_W64_IMM_SIGN_32` | `[5]Emit` | `[5]Emit{...}` |  |

## Functions

### known

```mach
pub fun known(mt: *Match) bool
```

the root's count holds one known integer in every lane, which an immediate names

### known_32

```mach
pub fun known_32(mt: *Match) bool
```

the root reads a vector of 32 bytes whose count holds one known integer in every lane

### known_64

```mach
pub fun known_64(mt: *Match) bool
```

the root reads a vector of 64 bytes whose count holds one known integer in every lane

### splat_32

```mach
pub fun splat_32(mt: *Match) bool
```

the root reads a vector of 32 bytes whose count is one value in every lane, a splat of a scalar the rule moves to
the low lane of an xmm register

### shifted

```mach
pub fun shifted(mt: *Match) opt[i64]
```

the immediate of a shift by the count every lane holds, 255 for any count past it, which shifts as far

### turned

```mach
pub fun turned(mt: *Match) opt[i64]
```

the immediate of a rotate by the count every lane holds: its low byte, which the instruction takes modulo the lane's
width as the ir takes the count

