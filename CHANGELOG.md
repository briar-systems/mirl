# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

Each release groups its entries under `Added`, `Changed`, `Deprecated`, `Removed`, `Fixed` and `Security`, and marks a breaking change inside the entry.

## [Unreleased]

## [0.37.0] - 2027-01-02

### Added

- The inner loops of a nest under `#[vectorise(uneven)]` may run different counts of trips and have several ways out (#1673). The lanes go round together until fewer than two are in, and a lane that has left keeps the values of the trip it left on. By cycles on a Ryzen 5800X3D, a mandelbrot kernel takes 0.30 of the scalar time on x86-64 and 0.16 on `x86-64-v3`. A nest of very few inner trips gets slower, by up to 1.8 times.
- A nest left scalar under that fact has a remark of its own (`Missed.nest`), and a shape refused for a call names the function called (`Stop.callee`). A nest that runs in lanes is told of as well (`Compiled.applied`, `driver.Options.applied`). `compile.optimise` takes the list for those as its last argument, and `driver.Options` states in `takes` whether the target reads a vector from memory in the operation that reads it.

### Changed

- A value made again, as a constant or a global's address, opens a register a call preserves where making it at its reads costs more than the save and restore (#1778). Where an inner loop runs only a trip or two, that can take the register from a value the loop around it reads more often, as nothing tells how seldom the inner one runs.
- A branch on a condition an earlier branch decided goes one way, also where a repeated load stood between the two (#1795). A store through a pointer now drops only the loads it may reach. With both changes a lookup in mach-std's `Map` takes 4 percent fewer instructions on x86-64, and mach-bench as a whole 0.06 percent fewer.

### Fixed

- A nest under `#[vectorise(uneven)]` with a call or a division that may keep the program from its later outer trips is not run in lanes where those trips' inner loops would run ahead of it (#1673). Such a program could hang where it should have stopped.

## [0.36.2] - 2027-01-02

### Changed

- A register a call preserves is saved only where the values in it save more than that costs (#1789). A value written once and read once across a call goes to the stack instead. mach's modules take 17,261 fewer instructions on x86-64 and 7,579 fewer on aarch64, with 5,905 and 4,821 more stack accesses.
- An instruction that only writes registers and flags is dropped where its registers still hold what it would write, a load included where nothing between may change the memory (#1775). A vector constant read twice is loaded once on aarch64 and RISC-V. On RISC-V the two instructions that form an address are shared as one constant, which makes some functions longer where registers run out (#1790).
- The `test` after `blsr`, `andn`, `blsi` and `blsmsk` is dropped where only the zero, sign and overflow flags are read (#1786).
- An `and` with the complement of a float comparison is the opposite comparison and an `and` again on x86-64, which holds no mask over it (#1779).
- The proof of the allocator's output reads which registers a call destroys from the convention, and no longer from the allocator's own list (#1777).

### Fixed

- A nest under `#[vectorise(uneven)]` whose inner loop can also be left from its last block gave a wrong result (#1796). It is not run in lanes any more.
- Two tests in a row that leave to one place, a public one and then a secret one, no longer fail to compile on aarch64 (#1791).
- Two vectors of conditions put together in order no longer fail to compile for `x86-64-v4` (#1766).

## [0.36.1] - 2027-01-02

### Changed

- A float or vector value stays in a register over a call where the call keeps the bits it needs (#1738). aapcs64 keeps the low 64 bits of `v8` to `v15`, win64 the low 128 of `ymm6` to `ymm15`, and such a register counted as lost whole. A loop's float constants stay there too, and where no register is kept the instruction that reads one takes it from memory.
- A load from a constant global that nothing outside the module can write is made once over a call, and leaves a loop that calls (#1757).
- A vector made of scalars that no unit builds whole is built from its two halves, in about half the instructions at 256 and 512 bits (#1761).
- A packed and-not is one instruction on x86, on aarch64 and on riscv64 with Zvkb, and aarch64 takes a packed or-not and a bit select in one as well (#1681).
- The allocator charges for making a constant again what the target states of its instruction, and no longer one move whatever it is (#1752). A 64-bit constant on x86-64 is kept over one of 32 bits.
- A stack frame is rounded up once, at its bottom (#1743). It was rounded twice, so a small function that calls could take 96 bytes at `x86-64-v3` where 64 are enough.

### Fixed

- On riscv64 an lp64f or lp64d function that calls one of a convention that keeps less of `fs0` to `fs11` saves them first, so its own caller's values stand (#1738).
- A constant vector of conditions that is not all zero no longer fails to compile for `x86-64-v4` (#1765).
- A constant-time function keeps an operation on a secret vector whole where the instruction for its width takes the same time for every value (#1770). The complement of 256 and 512 bits and some widenings were split into scalars.

## [0.36.0] - 2027-01-02

### Added

- `#[vectorise(uneven)]`, a fact a function may state, lets the vectoriser run the outer trips of its loop nests in lanes, each lane going round the whole inner loop (#1685). A float sum keeps the source's order in each lane. Every inner loop of a nest must still run one count of trips.
- The lanes of such a nest take turns at what they cannot run together (#1673). Code around the inner loop may branch, call, trap, store and carry values from trip to trip, and each lane runs it in the source's order.

### Changed

- A loop over `i1` elements is vectorised on every target, its lanes held as the bytes memory holds (#1745). Copies become block copies, and counts, selects and inversions run in lanes. Only AVX-512 had lanes for them. Runs of about 12 elements of the last three take about a tenth longer, as they pay for the tests ahead of the lanes and never reach them.
- A value takes a register from others only where giving those up costs less over the positions it needs (#1740). A loop with one value more than the registers its calls preserve keeps one value in memory, where it kept five.
- `jam` reads how far a nest's stores lie apart from the range of its counter as well, and so takes more nests (#1685, #1741).

### Fixed

- `jam` no longer fuses a nest whose stores meet once an address wraps (#1741). On a 32-bit target, or with a counter wider than the address, the program could compute something else.
- A vectorised loop keeps a division whose result nothing reads, so one by zero still stops the program (#1741).
- A function with inline assembly that needs most registers ahead of a 16-byte `cmpxchg` is no longer refused by the register allocator (#1754).

## [0.35.22] - 2027-01-02

### Changed

- A loop that calls through a function value is copied again where the functions it may reach are small (#1735). The work of such a call is that of the largest function of its signature whose address the module takes. Since 0.35.21 it was unknown, and the loop was never copied.
- Unrolling counts the values a pass holds across its calls against the registers those calls preserve, and keeps one sum where there is no register for one a copy (#1735).
- A function keeps its frame pointer for a spilled vector only where one is spilled (#1736). Under AVX-512 nearly every function with a vector lost `rbp` to it.

### Fixed

- A loop over `i1` elements no longer fails to compile for processors with AVX-512BW, as `x86-64-v4` selects (#1742).

## [0.35.21] - 2027-01-01

### Changed

- The inliner copies a callee where the runs its call is expected to have, at most 4, times the 12 instructions one run gives back, are at least the instructions the copy adds (#1707). It copied by fixed sizes. `doc/analysis/inlining.md` states the rule.
- Code after a loop is weighed by what entered the loop, and no longer as four times as hot (#1707). The estimate is `mirl.ir.cfg.frequency`.
- The full unrolling of a loop is weighed by the share of its work the copies save (#1705).
- A loop is versioned on the fields of its record only where the test lets something leave the loop (#1709).
- Accesses that share a pointer are told apart by their offsets from it also where its allocation is unknown, as behind an address of two varying terms (#1706).
- If-conversion counts the selects a join needs beside the instructions of both arms, and keeps the branch where they come to more than 12 (#1714).
- Splitting carries the cuts of a slot over a copy to the other slot, so a record copied between two slots comes apart in both (#1716).
- The text form writes the proof of a promise in a lowered body as `param(k, n)`, where the entry's parameter `n` is parameter `k` of the signature (#1722).

### Fixed

- A compare joined with its load from memory on x86-64 stays ahead of what may change that memory. An optimised build could compare with a later value (#1719).
- A volatile load of a constant global is no longer cleared, shared or moved out of a loop (#1719).
- An address whose offset is not known keeps its allocation. A caller could keep an old value of a local that a callee had changed (#1713).
- A `ref` parameter is held unwritten for the bytes it promises and not past them, in the optimiser and in the run-time check (#1721).
- The run-time check lets a copy or a fill of 0 bytes run (#1721).
- A promise stays with its own parameter once the ABI lowering has added or split parameters. It was read as another parameter's (#1722).
- A slot whose own bits are stored back at another type is promoted, where the pass failed (#1724).
- The allocator's value map marks the values of a place once, so a function with many records in a loop no longer takes minutes to compile (#1725).

## [0.35.20] - 2027-01-01

### Changed

- The unroller copies a loop where the share of its work the copies save is worth how far the loop grows, and no longer wherever it holds at most 32 instructions (#1683). In LangBench, sha256 takes 12% fewer instructions, fft 7% and raytrace 4%. lz77 is about 3% slower and quicksort 1%.
- mirl requires mink `^0.12.1` and masc `^0.11.1` (#1704). masc marks `esp`, `sp` and `spl` as the stack pointer, so mirl no longer counts one free register too many on x86 when it moves and packs code (briar-systems/masc#864).

## [0.35.19] - 2027-01-01

### Changed

- A store every trip of a loop makes to one address moves to the loop's exits where nothing in the loop can see it and the loop surely ends or the place is writable memory. Each way out must be behind a store of its own trip (#1669).
- Packing charges a group for each float or vector it puts out of the registers, and leaves the ones that cost more than they save (#1690).
- A function whose frame could not be laid out is refused with the reason (#1691).

### Fixed

- A function with a slot aligned past the stack is no longer refused when its registers run short. The allocator gave away the low half of the frame pointer (#1691).
- The debug record of a parameter stands behind the value rebuilt for it (#1693).
- A debug record after a copied loop no longer reads the value of one copy (#1694).

## [0.35.18] - 2026-12-31

### Added

- `Linkage.shared`, `#[shared]` in the text form, marks a merged definition the objects built with its own refer to and hold no copy of. Its object keeps it, and it is offered to their inliners (#1674).
- `Arithmetic.and_not` states where a target has a scalar and-not (#1668).

### Changed

- A plain load whose value nothing reads is dropped, and a load only one way out of a branch reads moves into that way. An optimised program may no longer fault on a load whose value it never uses. Volatile and atomic loads are unchanged (#1671).
- A loop that indexes a local array through a table of constants can take the array out of memory (#1672).
- Jump threading moves an edge past a branch on a truth an earlier branch tested (#1670).
- A bit select takes three operations where the target has no and-not, and a majority takes four (#1668).
- An exit test of several lane masks reduces them once, and x86 negates a packed float comparison in the comparison itself. Under `float-reassoc`, a float sum may round differently than before (#1673).
- Value ranges are kept across queries and edits (#1666), and the footprint of a placed instruction is kept by its function (#1667), so optimised builds take less work.

### Fixed

- A debug record of a value whose instruction moves down no longer reads it where it does not stand (#1680).

## [0.35.17] - 2026-12-31

### Changed

- Loop fusion now handles private array loops with invariant integer operands (#1632), chains of private arrays feeding one reduction (#1633), and private record arrays written and reduced field by field (#1634).
- Dead store elimination drops redundant stores to bytes already proved writable (#1630) and dead private copy stores while preserving source reads (#1636).
- Vector lowering reduces packed integer products by splats near powers of two to shifts and additions or subtractions (#1635) and hoists invariant vector splats once per vector level (#1638).
- Inlining can now inline promised helpers covered by caller promises (#1640) and resolve fixed callbacks forwarded through unit functions (#1641).

### Fixed

- Uniform-lane analysis now requires fixed public same-type loads so non-uniform loads are not misclassified as uniform (#1646).

## [0.35.16] - 2026-12-30

### Changed

- A short scan of fixed data can stop at the first matching byte without a loop (#1612). A counted copy can skip the overlap test when every byte it reads lies in immutable data (#1613).
- A loop that repeatedly uses two related array indices can advance them independently (#1615).
- The compiler can unroll a short loop over a table of constants to evaluate arithmetic on its floating-point fields at compile time (#1617).

### Fixed

- A loop that restored the original value could skip a write that should have faulted. The compiler now keeps the stores in the loop unless it can prove the destination stays writable (#1637).
- Moving a store to the loop exit could lose a write through a writable parameter if a later instruction trapped or a call never returned (#1639).

## [0.35.15] - 2026-12-30

### Added

- The `fusion` pass can replace two loops with one when the first fills a private array and the second reduces its elements in the same order. The new loop passes each integer straight to the reduction without storing the array (#1603).

### Changed

- A select with a known condition becomes the chosen arm, even when neither arm is constant (#1577).
- A search up to a variable limit can read a vector at a time when the whole prefix it might read is known to be readable (#1580).
- Loops that count packed flags or take the exclusive-or of their indices can work a byte at a time. This includes subranges, clear flags and shifted index fields (#1581, #1584).
- An indirect call whose target becomes known by inlining can itself be inlined (#1600).
- A loop that overwrites a whole slot can make an earlier fill redundant (#1601). A loop over a private array and an unrelated pointer no longer needs to test them for overlap, so it can write a returned array directly to the result (#1602).
- Adjacent byte loads from the same fresh allocation can become one word load (#1616).
- Loop parameters can share registers with the values passed to them before edge copies are ordered (#1579). A short latch can fall through to the loop header rather than jump a second time (#1582).
- After removing a spill back to the same slot, the compiler can also remove the reload if every path overwrites its register before reading it (#1583).

### Fixed

- Asking for debug information no longer changes which loop parameters share registers or which copies the loop entry shares with the latch. The debugger reports a value as unavailable if another parameter may have overwritten it or the two paths disagree (#1622, #1623).
- A speculative vector load could fault by relying on the alignment of a scalar load the loop skipped (#1586). A vectorised loop could form an address outside the address space by applying part of an index ahead of the loop (#1587).
- Moving a loop access could rely on a guard that had not run yet or form an invalid intermediate pointer even though the final address was valid (#1592, #1593).
- Register analysis could miss a physical register in an address that also used a frame slot or a virtual register (#1594).
- On allocation failure the back end could try to group incomplete lists instead of returning the error (#1589).
- A returned slot could require stronger alignment than the caller provides (#1607). Passing or returning an aggregate could assume the source was as aligned as the destination (#1608).

## [0.35.14] - 2026-12-29

### Added

- A loop that stays scalar around a constant inner loop, which later passes run out, has a remark. It had none (#1533).

### Changed

- mirl requires mink `^0.11.11` and masc `^0.10.10`.
- A function that requires its loops vectorised is refused over such a loop, where it passed silently (#1533).
- x86-64: a shuffle of secret lanes in a function that requires constant time takes vector instructions of guaranteed timing in any order, for integers and floats. Integers of some orders were moved lane by lane, and eight secret 32-bit integers on x86-64-v3 took 42.5 instructions on average and take 8.8 (#1534).
- A shuffle that is one of its operands whole and in order is that operand, and takes no instruction (#1574).

### Fixed

- x86-64 Linux and macOS: the first call of an imported function of mach's convention could lose the arguments passed in `r10` and `r11`, where the dynamic linker binds it on that call, as its resolver does not keep them. Such a call goes through the function's cell, which is bound at load (#1570).
- x86-64: a shuffle, a build or an insert of secret float lanes was refused in a function that requires constant time (#1534).
- A division of a value from a load that states nothing of its secrecy was refused in a function that requires constant time, though it compiled for a stated secret. It is taken as a secret, and calls the constant-time helper (#1574).

## [0.35.13] - 2026-12-28

### Added

- The remark of a loop left scalar names what stops it, and the instruction with its source place, in the new field `by` of `remark.Shape` (#1533).
- The pass `byte swaps`, which replaces a byte swap of 8-bit integers by its operand ahead of every family's legalisations (#1547).

### Changed

- mirl requires mink `^0.11.10` and masc `^0.10.9`.
- The vectoriser takes any operation the opcode table states as lanewise where the loop as a whole pays, by the measured length of each operation. New are square roots, roundings, minimums and maximums, `fcopysign`, `fma` and shifts (#1533).
- Shuffles in any order: the indices are read from read-only data, a shuffle no unit holds is split into shuffles of its halves, one vector named twice is one operand, and a build of lanes taken from one or two vectors is their shuffle. 16 words of a `ymm` register in a mixed order took 89 instructions on average on x86-64-v3 and take 13 (#1534).
- x86-64 rounds and bounds float lanes in `ymm` and `zmm` registers, where it took them lane by lane (#1534).
- RISC-V loads and stores a half in one instruction under Zfhmin or Zfbfmin (#1534).
- A load of a global at an index the ranges bound moves out of its loop (#1533), and a load of bytes a zero fill wrote is a zero (#1533).
- x86-64: a returned case and the overflow of an unsigned sum or difference are branched on in the carry flag at more places, without a copy to a register (#1561).
- In a function that requires constant time, a register of a rule's expansion that holds only constants is public. A secret build of lanes from one or two vectors is a shuffle there too (#1555).

### Fixed

- A byte swap of 8-bit integers did not compile on AArch64 (#1547).
- x86-64: minimums and maximums of 64-bit lanes, rotates and mask extensions did not compile for a target with AVX-512F and without VL or BW (#1533).
- RISC-V: a shuffle of secret lanes was refused in a function that requires constant time, although its indices are constants (#1555).
- SPIR-V: a select of a structure or of a cooperative matrix before version 1.4 was an invalid module. It is refused with the rule (briar-systems/masc#842).

## [0.35.12] - 2026-12-28

### Changed

- mirl requires mink `^0.11.7` and masc `^0.10.8`.
- A function that names extensions is offered to other modules, where a caller that names them all can expand it. Any other caller keeps the call, and one of an `inline(always)` function gives the `Unexpanded` warning (#1536).
- SPIR-V: a build that holds `DenormPreserve` states that mode at every float width it computes in, and then promotes a half in one instruction. With `RoundingModeRTE` it demotes in one too (#1535).
- SPIR-V: without `Float16`, a half is held as its 16 bits in private, workgroup, function and aggregate memory (#1535) and as a member of a structure, array or union value (#1542). `holding.unheld` no longer asks for the extension.
- SPIR-V: a refused operand or result of an instruction carries the rule masc quotes for it, in the new field `why` of `Error.signature` and `Error.result` (#1535).
- `fcopysign` is one of the operations of `mirl.target.capability.OPTIONAL`, which a target's rows state where it is native (#1542).

### Fixed

- SPIR-V: a subnormal could become zero where a half was loaded, stored or promoted, or an `f32` promoted (#1535), and in `fneg`, `fabs` and `fcopysign` of any float (#1542). A build without `DenormPreserve` now makes these of integers. A sign operation that was one instruction is three, and a promotion takes about ten more. A stage's inputs and outputs without `Float16` still go through a conversion that may lose one.
- SPIR-V: a remainder of halves with `Float16` and without `Int16` was an invalid module (#1542).
- x86-64: irregular vector shuffles that narrow their result, or whose half is widened, failed to compile with AVX2 (#1532).

## [0.35.11] - 2026-12-28

### Added

- The warning `Unexpanded` names a call of a function that states `inline(always)` and stays a call, with the rule that kept it (#1490). It is a new case of `mirl.target.warning.Warning`, which a front end has to read.
- A base type in the debug records can state a second name, the one debuggers know it by, as `base(float, 16, "__bf16")` (briar-systems/mink#878).
- The passes `idle`, which removes a loop that ends and does nothing (#1522), and `remerge`, which joins a member and the padding beside it into one store after the legalisations (#1501).

### Changed

- mirl requires mink `^0.11.6` and masc `^0.10.7`.
- A call of an `inline(always)` function is decided again in each function its caller is expanded into, so a helper that names extensions reaches a final caller that names them (#1490). A function with no operation a relaxation covers is expanded into a caller that holds the relaxation (#1474).
- Halves are computed packed in binary32 where the target converts them: F16C on x86-64, `fcvt` on AArch64 and Zfhmin on RISC-V (#1486, #1485). WebAssembly converts a pair of binary32 lanes in one instruction (#1513).
- The packer takes divides and square roots, and makes no vector load over bytes that narrower stores have just written (#1497).
- A loop over a record that folds away only through memory is vectorised, and a copied vector is stored once from its register (#1473, #1491).
- A dispatch loop whose arms each return to its head is no longer unrolled (#1466), and an extension nothing reads the top bits of makes no code (#1488).
- SPIR-V: `fdemote`, `itof.s` and `itof.u` round to nearest even on every device, and a build that holds `RoundingModeRTE` states that mode for sums, differences and products too (#1482).
- RISC-V moves a bfloat16 by the half moves under Zfbfmin alone (briar-systems/masc#823).

### Fixed

- Wrong code: store merging and dead store elimination moved or removed a write made before an instruction the program may stop at, as a division that traps or a call that never returns (#1501).
- SPIR-V: a cooperative matrix access without a stride or through a physical pointer, and an operation a bfloat16 matrix or scalar cannot take, are refused at the call with their reason (#1484, #1489).
- Loop invariant motion took a call given the address of a slot the loop marks out of the loop, which `--verify` refused (#1473).

## [0.35.10] - 2026-12-26

### Changed

- mirl requires mink `^0.11.5` and masc `^0.10.6`.

### Fixed

- A body has the same code with and without debug records, optimised or not (#1521). Passes read a record or a variable's storage as a use, so asking for debug information changed the instructions of an optimised build.
- A record passed by value and only read keeps its variable in the debugger, which reads it in the caller's memory (#1521).
- A variable in `rbx`, or on Windows in `xmm6` and up, stays in the debugger past the first call (#1521).
- A variable whose location DWARF cannot state is left out, where the debugger showed a wrong value (#1521).

## [0.35.9] - 2026-12-26

### Fixed

- Wrong code: on RISC-V a constant moved out of a loop could land between the `auipc` and the `jalr` of a call ahead of the loop, and the call went to a wrong address (#1516).
- Wrong code: a loop entered by the default edge of a switch that became a jump table could read a constant's register before it was set (#1516).
- A constant-time function on AArch64 that returns a large record with public bytes after its secret ones is no longer refused for leaving a secret in the public ones (#1517).

## [0.35.8] - 2026-12-25

### Changed

- A cast of binary32 lanes to binary64 is one instruction for each vector it gives, `cvtps2pd` on x86-64, `fcvtl` on AArch64 and `vfwcvt.f.f.v` on RISC-V, where it was one scalar conversion a lane. The vectoriser takes a loop that widens `f32` to `f64` (#1472).
- Taking the low half of a vector emits no shuffle or extract on AVX2, AVX-512, AArch64 and RISC-V, and RISC-V takes any other run of a vector's lanes by one `vslidedown.vi` where the run starts below lane 32 (#1472).

## [0.35.7] - 2026-12-25

### Changed

- mirl requires std `^11.10.0`, mink `^0.11.4` and masc `^0.10.5`.

## [0.35.6] - 2026-12-24

### Changed

- The vectoriser takes a loop that declassifies what it stores, as a cipher's xor of a secret key stream into public output does, where it left every such loop scalar. A loop that only copies and declassifies becomes a copy outside constant-time functions (#1507).
- mirl requires std `^11.6.0`, mink `^0.11.3` and masc `^0.10.4`.

### Fixed

- A constant-time function with a call or a declassify on a side a branch on constants never takes is no longer refused on riscv64 without optimisation (#1509).

## [0.35.5] - 2026-12-23

### Changed

- mirl requires std `^11.1.0`, mink `^0.11.2` and masc `^0.10.3`. The passes that share equal expressions and choose instructions find their entries through std's `Index`, and give the same code as before (#1504).

## [0.35.4] - 2026-12-23

### Added

- `mul.words.u` and `mul.words.s`, both halves of a product from one multiply, low word first. Only a pass makes one (#1499).
- The `product` pass, which makes one of a `mul` and the high multiply of the same operands in a block, where the target's multiply gives the full product in two registers. That is x86-64 at 64 bits (#1499).

### Changed

- A tagged result that holds a pointer or a float beside its case or an error stays in registers once its call is inlined, where it kept its whole slot in memory. A one-byte case stored there and read back as a word stalled each such call. `binary_trees` on mach-std 11 takes 9.3 ms, from 13.1 ms (#1498).

## [0.35.3] - 2026-12-23

### Fixed

- Jump threading no longer refuses a module with "a pass failed on the module 'thread'" and a value "which still has uses". An edge moved past slot markers goes through a block of its own, which read the parameters of the block the edge leaves, and that block could itself be passed and removed in the same run of the pass. The new block takes what it passes on as parameters.

## [0.35.2] - 2026-12-23

### Changed

- The released programs are built with mach 8.24.0. The source is that of 0.35.1.

## [0.35.1] - 2026-12-22

### Changed

- masc 0.10.1, whose constant-time walk no longer refuses correct AArch64 functions that return secret and public fields by reference and make a call.

### Fixed

- The same module now compiles to the same bytes on every host. Storing a large aggregate value read whether it is secret from a record of the function after the list that holds the records had moved, so what it read depended on the host's memory pages, and a host with 16 KiB pages, as Apple silicon has, could mark public words secret and leave a slot in memory that every other host promoted. The code was correct, and slower. The alignment of a loaded aggregate and the variable piece of a result returned in place were read the same way.
- `mirl.machine.function.carry` takes a record of the function it appends to, as its documentation says, even where the append moves that function's records.

## [0.35.0] - 2026-12-22

An audit of the back end. It fixes wrong code that released versions produce (under `Fixed`, each entry starting `Wrong code`), gives debug information block scopes, lets shaders use tags, takes many more loops into vectors, and changes the library API and the IR text. Some values now pass to and from C differently, so rebuild objects that exchange them. mirl takes mach-std `^11.0.0`, mink `^0.11.0` and masc `^0.10.0`, and a project that depends on mirl and on any of them moves with it.

### Breaking changes

- **Breaking:** failures are reports. `mirl.failure.compiled`, `scheduled`, `verified`, `offered` and the functions of `mirl.failure.word` answer a `mirl.failure.Report{class, subject, function, location}`, so read `report.class`. `mirl.failure.text.Class` is `mirl.failure.report.Class`, still forwarded as `mirl.failure.Class`, and its `refused` case holds a `Rule`. `mirl.pass.refusal.Error` gains `defect`, for a broken promise of mirl's own, and its `convention` holds an `Unpassed`. `mirl.target.abi.call.Error.refused` holds a `Refused{why, subject}`.
- **Breaking:** every per-type `starved` function is gone, with `mirl.failure.starved` and `mirl.failure.starved_of`. Call `mirl.base.fail.starved[TheErrorType](e)`.
- **Breaking:** the debug table holds a tree of scopes, each a lexical block or one inlined copy of a function.
  - `mirl.ir.debug.record.Site` is `record.Scope`. `record.Inlining{call, callee, parent}` is `record.Enclosure{parent, kind}`, where `kind` is `Enclosing.inlined{Inlining{callee, call, source}}` or `Enclosing.block{Lexical{opens, origin}}`, and `call` is optional.
  - `debug.place.site` is `place.scope`. `place.inlining(t, scope)` answers the innermost inlining at or around a scope, and `place.enclosure` reads one scope.
  - `Table.sites` is `Table.scopes`, `Error.site` is `Error.scope`, `Metadata.site` is `Metadata.scope`, `builder.site` is `builder.scope`, `remark.Subject.site` is `scope` and `debug.records.Run.site` is `scope`.
  - `remark.preferred(x, y)` is `remark.preferred(?m.debug, x, y)`, and `remark.own` is private.
  - `opt.inline.Sites`, `sites_dnit` and `rooted` are replaced by `mirl.opt.scopes`. `ir.text.printer.SITES` and `site_ref` are `SCOPES` and `scope_ref`, and `text.notes.SITE` is `notes.SCOPE`.
  - `Variable` gains `scope` and `origin`, and `FunctionData` gains `debug`. A literal that leaves them out still builds and means the function's own body and no description.
- **Breaking:** a union that holds the payloads of a tag states its cases (`Union.cases`). A front end that lowers a tag for a shader states them, steps into a payload with `ptr.member` and lays a constant of one out with one element per member. `opcode.rule.Class.structure` is `Class.membered`, `target.capability.Rules` gains `apart`, `pass.analysis.memory.Place` gains `space` and `target.spirv.emitter.Pointer` gains `over`. `mirl.target.spirv.error.Exposure` and `Exposed.how` are gone.
- **Breaking:** error types gain cases that an exhaustive match names: `ir.module.Error.payloads`, `ir.type.table.Error.cases` and `tagless`, `ir.debug.table.Error.routine`, and `target.spirv.error.Error.lone_payload` and `relaid`.
- **Breaking:** the IR text changed.
  - The debug block has `block s1 = at l4 in s0 from s2;`, `fun u0 = "name": t0 at l0 external;`, `site s0 = "callee" of u0 at l1 in s1;`, where `of`, `at` and `in` are each optional, and `var v0 = "x": t0 at l1 parameter 0 in s0 from v1;`. Types and functions print before scopes, and `#[debug(u0)]` on a function names its description.
  - A union states its cases as `uni T cases [0, 1] { ... }`.
  - A call that reaches its callee through a value keeps the callee's declaration, as a `stated` item and `#[stated(label)]` on the call.
  - A symbol named `zero`, `unspecified` or `spec` is written as a string, and `?a - ?b`, which the printer already wrote, is read.
  - Printed IR may hold the new opcodes `smin`, `smax`, `umin`, `umax`, `add.words` and `sub.words`, which only passes make.
- **Breaking:** declarations moved, with the same names and shapes unless noted.
  - `mirl.fold.algebra`'s types are in `mirl.ir.opcode.algebra`, and `mirl.fold.table`'s are in `mirl.ir.opcode.folding`. The queries stay.
  - `mirl.target.capability.{Default, Priority, Fused, InvalidProduct, Propagation, Nans}` are in `mirl.ir.type.format`.
  - `Fact`, `Judgement`, `missing`, `unlaid`, `conditions_within`, `data_within`, `stated_condition` and `slots_stated` are in `mirl.target.capability.stated`. The handle kinds and op sets have modules of their own and are still forwarded from `target.capability`.
  - From `mirl.ir.module`, `constant_dnit` is `mirl.ir.constant.dnit`, `same_constant`, `all_zero`, `specialized` and `specialization` are in `mirl.ir.constant.classify`, `stated_secrets` and `stated_result` are in `mirl.ir.global`, and `stated_pointers`, `stated_promises` and `promised_type` are in `mirl.ir.function`. `stated_promises` takes the type table where it took the module.
  - `mirl.opt.packs` is `mirl.transform.packs`. `mirl.legal.abi`'s placement query is in `mirl.legal.abi.passage`. `machine.emit.handover.At` and `NO_OPERAND` are in `machine.emit.site`.
- **Breaking:** removed, with what to write instead.
  - `mirl.ir.text.equal` and the `same_*` functions only it used have no replacement.
  - `opcode.table.pass_only(r)` and `switches(r)` are the row's fields `pass_only` and `switches`.
  - `base.slice.same_view` and `order_view` are std's `view_eq` and `view_compare`.
  - The `integer_bits` copies are `ir.type.table.integer_bits`, `aligned_at` is `transform.moves.aligned_at`, `capability.computes_in` is `capability.holds`, `quiet.admits_lane` is `opcode.rule.admits` and `alloc.live.marks_location` is `live.clobbered`.
  - `transform.region.refused` and `opt.fields.shape.{refused, kept}` are `pass.refusal.refused` and `pushed`.
  - Functions nothing called: `base.stats.lap`, `ct.probed`, `ir.debug.entry.same`, `ir.text.printer.target_line`, `target.capability.optional` and `reaches_high`, `target.register.machine.stated`, `cli.layout.grouped` and `verb_word`, `cli.source.parse`, `failure.text.placed`, `legal.vector.lanes.store_parts`, `machine.instruction.emits`, `machine.vstate.name_of` and `read` with its record `Read`, `pass.analysis.fresh.objects`, `pass.record.bare`, `structure.region.under` and `transform.aggregate.apart`.
  - `debug.rows.CODEVIEW` and `SPIRV` and `alloc.allowed.sorted` had no reader. `target.remark.apart` is private.
- **Breaking:** `failure.text.lead`, `failure.text.headline` and `target.basis.computes_form` lose the parameters that nothing read or that every caller gave the same value.
- **Breaking:** a target states more about itself, and is refused as incomplete without it: `Capabilities.displacement`, `Arithmetic.select`, `paired` and `chained`, and `Propagation.product`. `Build.table` holds a selection table where a family selects by one, the `POOL` and `STATES` rows are lowerings, and every condition a target declares is checked against the catalog. `machine.compile.Scope`, `Under` and `State` hold one `Bound` record in place of its six parts.

### Added

- DWARF states lexical blocks, the variables of each block and of each inlined copy of a function, and how each function's source declares it, so a debugger no longer shows an inlined function's variables as its caller's or confuses two variables of one name. A front end states the scopes and descriptions.
- SPIR-V: a tag such as `res` or `opt` works in a shader where its payloads differ in shape, as long as the GPU can express each one. A payload it cannot express is refused by the name of its type, and `mirl.spirv_holding` answers that before a module is built.
- SPIR-V: a build without `Int8` or `Int16` holds a narrow integer in a record or an array of a shader's own memory in 32 bits, where it was refused.
- A `naked` function may state `register.noreturn`, which ends a debugger's stack walk there in call frame information and compact unwind.
- New optimization passes: `widen`, `recount`, `walk`, `tabulate`, `remainder`, `based`, `moves` and `lowpart`. The back end steps `pair`, `constants`, `case`, `zero` and `fuse` are passes too, so `--pass NAME=off` turns any of them off to find which one broke a function.
- `add.words` and `sub.words` keep the carry of a two-word sum in the flags on x86-64 and AArch64, and `smin`, `smax`, `umin` and `umax` select a minimum or maximum as one operation.

### Changed

- The vectoriser takes loops with more than one store, loops over two element sizes that may overlap, selects such as a clamp, a threshold or an elementwise maximum, narrowing conversions, tests such as `i + 1 < n` and `i <= 1023`, and loops indexed by a 32-bit counter. A conditional minimum or maximum reduction is one instruction per step where a unit has it. A loop left scalar names the operation, dependence or width that stopped it.
- Loops: unroll-and-jam vectorises a matrix product nested under a third loop, strength reduction steps a stride that the loop does not change, loops read arrays through stepped pointers where a target's addressing is weak, and the remainder of a vector loop is no longer unrolled.
- Branches: cases that share a target test one bit mask, a comparison of a select between constants folds, chains that only hand on constants read a table, more chains become switches, and two clamping `if`s in a row become selects.
- A target without an instruction for a select, such as RISC-V without Zicond, keeps the branch.
- A value stored in a loop short of registers stays in its register for its next read. A quotient and a remainder of the same operands take one division. Small records move through vector registers. Addresses computed as integers fold into their accesses.
- x86-64: a select between two floats by comparing them stays in vector registers, as `minss`, `maxss` or a masked choice. `avx512f` alone rotates 512-bit lanes.
- AArch64: compare chains use `ccmp`, and more shifts, masks, extensions, multiply-adds and selects take one instruction. A load or store of a global takes the low half of its address, and register copies are `orr`.
- RISC-V: a load of a global takes the low part of its address, narrow loads extend by zeros where that is wanted, shifted constants build in one register, and allocation prefers registers that compressed instructions can name.
- Compile time no longer grows quadratically or worse with long blocks, deep loop nests, long `if` chains and the range queries under them, many stores or calls on one local, large debug tables, chains of shader pointer parameters, or many SPIR-V constants and types.
- The verifier refuses more of what a front end may not write: a placed entry or an opcode only a pass makes, a call stating another convention than its callee (which misplaced its arguments), an initial value holding a thread-local address through a subtraction, and an inline `imm` constraint that states a value.
- A result of several pointers may promise each of them `fresh`.
- The allocation checker tracks how many bits of a value each place holds, so it catches a copy that is too narrow.

### Fixed

- Wrong code, x86-64 and AArch64 at `-O`: a vectorised loop that stored an element and then loaded it in the same trip, such as `d[i] = a[i] + 1; s += b[i]` with `b` the same array as `d`, summed the old values.
- Wrong code, x86-64, AArch64 and RISC-V: in a function that does not require constant time, a `declassify` of an address or a comparison that another instruction computed again could read a register nothing had written.
- Wrong code, x86-64 at `-O`: a tag's case that was both tested and chosen by a select could be read from an unwritten register.
- Wrong code, x86-64 at every level: a value an expansion held wider than its type lost bits across a spill, in per-lane shifts of small vectors and in conversions of floats to unsigned integers.
- Wrong code, x86-64 and AArch64 at every level: widening the high half of a vector of 4 or 8 bytes read past it and gave zeros or other lanes.
- Wrong code, AArch64 at every level: widening half of a vector to lanes 4 or 8 times as wide gave wrong lanes.
- Wrong code, x86-64-v4: `and`, `or`, exclusive or and `not` of a condition vector of up to 8 lanes were selected as vector register instructions that named mask registers.
- Wrong code, every target at `-O`:
  - A pair of masked shifts joined by exclusive or or by addition became a rotate, which is wrong where the count is a multiple of the width.
  - A product stepped by strength reduction was wrong in a loop entered by two edges of one branch.
  - Unroll-and-jam tested a `fresh` pointer for overlap against an unrelated value, so it could jam a nest whose arrays alias.
  - After a `fresh` function was expanded in place, a pointer it chose between two fresh objects could be taken apart from both, so a load missed a store.
  - A vectorised loop with a negative constant bound ran about 2^32 trips where the counter is as wide as an address, as an `i32` on wasm32 with `simd128`.
- Wrong code, wasm: a call whose result was both branched on and passed to a block ran twice.
- Wrong code, AArch64 at `-O`: load and store pairing moved accesses across fences, acquire loads and relaxed atomic loads, and merged two volatile loads into one.
- Wrong code, x86-64 at `-O`, from IR text or the builder: volatile masked accesses could be merged into one or lose the flag.
- Wrong code, AArch64 and x86-64 at `-O`: a folded `fma` of infinity, zero and a quiet NaN, and on x86-64 a folded operation on two NaNs, gave another NaN than the instruction.
- Wrong code, every level, two-word `atomic.nand` on AArch64 and on x86-64 with `cx16`: only the low word was inverted.
- Wrong code, every level:
  - A `mem.copy` or `mem.fill` whose length was proven zero but was not a constant could take the wrong branch.
  - From IR text or the builder, a `ptr.add` count narrower than a pointer was not sign extended, and a narrow copy or fill length wrote outside its destination.
  - On wasm, from IR text, folding an offset into an access could make an access in bounds trap.
- Wrong code in calls to and from C:
  - x86-64 and AArch64: a C `bool` parameter or result was read as the whole register, so junk above its byte, which the convention allows, could make a false one true.
  - x86-64 System V: a narrow argument is now extended as its signature states. A front end states the extension.
  - x86-64 System V and AArch64: a vector of 1, 2 or 4 bytes passes in a register, where it went through memory.
  - RISC-V 64 and wasm32: a narrow integer member of a record received from C is extended before it is read. A wasm function taking a record of one `i1` is no longer refused.
  - AArch64, RISC-V 64 and Windows x64 at `-O`: one large value passed as two arguments by reference was one object, so a C or assembly callee writing one changed the other.
  - x86-64 builds whose registers are narrower than a 32 or 64 byte vector: on the stack it sits at a multiple of its size, under System V and Windows.
  - AArch64 on Apple platforms: small composites, short vectors and 16 byte aligned arguments are placed as Apple's convention states.
  - AArch64 Linux: a record with a raised alignment is passed at its members' alignment.
  - RISC-V ILP32E: an unnamed two-word value takes the next two registers.
  - wasm: a structure of one vector had a signature that did not match C's, which failed the link.
- Wrong code, SPIR-V:
  - At `-O`, an unrolled loop whose trip count differs between invocations ran one trip in different copies, so a subgroup operation met only some of them.
  - A barrier in a cycle entered at two blocks was copied, so invocations waited at different barriers.
  - Atomics and fences did not order all shared memory.
  - An image or a binding written through a block parameter, or by `mem.copy` or `mem.fill`, could be declared `NonWritable`, and writes the source forbids compiled.
  - An array of images indexed at run time lacked its capability and `NonUniform`, so a device could read another image. A build without the capability is now refused.
- SPIR-V: invalid modules for a constant built from a specialization constant, an image or sampler chosen by a branch, and a fragment input holding a union of integers.
- Debug information: `break` on a function stops after its parameters are stored. Optimized builds no longer give a variable a register or spill slot that holds something else, or a vectorised loop's variables their values from before it.
- A debug build for Windows x64, or a stack walk through it, now unwinds from the page probe routine and from epilogues. AArch64 frames past 4095 bytes state their frame address at each instruction.
- COFF: the initializer table and every other section that is read-only once relocated, such as `.CRT$XCU`, is stated read-only as the C runtime's are. Microsoft's linker keeps a writable one apart, so its initializers might never run.
- A function in a named section instantiated by two modules is defined once at link.
- A loop that accumulates into two block parameters no longer makes the compiler run out of memory, and a branch with two edges into one block no longer crashes it at `-O`.
- A function that states `vectorise(never)` still has its tail calls made into loops, so deep recursion does not overflow the stack. A promoted local no longer stops a tail call.
- Valid programs that were refused now compile: masks of more than 8 lanes on x86-64-v4, three-input logic under `avx512f` or `avx512bw` without `avx512vl`, values in `xmm16` and up, one-lane 64-bit vectors on AArch64, short vectors passed under RISC-V `v`, both halves of a vector below AVX, a narrow counter at `-O`, a wide division on RISC-V without M, a switch with no cases on wasm and SPIR-V, an inline block operand that is a far stack slot or a constant such as the width of `ubfx`, and `--verify` of a hoisted slot address.
- Constant-time functions that were refused now compile: a record stored whole from registers, secret `zmm` values on x86-64-v4, secret float bitcasts and bit counts on AArch64, public two-word atomics, and long vector runs on RISC-V with `zvl256b`. A soft constant-time function builds for Darwin AArch64.
- Optimized builds with debug information no longer fail in `dce` on dead vector operations.
- `mirl fmt --write` kept only the text before a NUL byte, and replaced a symlink with a file.
- IR text: a call of more than 64 arguments prints, and a debug piece past 32 bits or of no size is refused.
- Refusals say what was wrong and where, where the wasm and SPIR-V back ends said only that the module was not compiled. Running out of memory is reported as that, and a failure of mirl's own checks is an internal error rather than refused input. A refused target no longer prints freed memory, and a convention's refusal names the cause.
- Library: a body edit that fails for memory leaves the body unchanged, `body.relocate` refuses every terminator, and `builder.value` takes the callee declaration stated for it.

### Security

- A constant-time function accepted a secret mask on `load.masked` and `store.masked` on x86-64-v4, so which lanes were accessed depended on a secret.
- A constant-time function could share one stack slot between a private local and one handed to a callee, and then passed a branch on a secret.
- A jump out of an inline block in a constant-time function was not checked, so it could leave with a secret in a register.
- Linux AArch64: a static library or an object linked by another toolchain never ran the timing probe, so soft constant-time functions ran with `DIT` off.
- The check of which selection rules read a secret follows it through results and fixed registers.

## [0.34.11] - 2026-12-22

### Added

- `bf16`, bfloat16, is a float format beside `f16`: a sign, 8 exponent bits and 7 stored significand bits. Every target computes it in `f32` and rounds once to nearest with ties to even, subnormals kept, and calls a helper for its `fma`. Conventions pass it as `f16` (#1481).
- SPIR-V: `bf16` is held as a 16-bit integer, and is `OpTypeFloat 16 BFloat16KHR` as the component of a cooperative matrix, under `BFloat16CooperativeMatrixKHR` (#1481).
- AArch64: under `bf16`, `f32` narrows to `bf16` by `bfcvt`, and four lanes by `bfcvtn` (#1481).
- RISC-V: under `zfbfmin`, `f32` and `bf16` convert by `fcvt.bf16.s` and `fcvt.s.bf16` (#1481).
- A target's `mirl.target.capability.Conversion` row states the ways its instruction converts, `both` or `narrowing` (#1481).

### Fixed

- SPIR-V: in a build without `Float16`, a target operation such as `Sqrt` on an `f16` wrote an invalid module. It is refused (#1481).

## [0.34.10] - 2026-12-22

A shader that gains from a driver fusing a product and a sum must now state `float-contract`, or it may run slower.

### Added

- x86-64: under `f16c`, a conversion between `f16` and `f32` is `vcvtph2ps` or `vcvtps2ph`, for scalars and 2, 4 and 8 lanes, and 16 with AVX-512F, from and to memory where the value is loaded or stored. `x86-64-v3` and up include it. A target states the formats it converts by instruction in `mirl.target.capability.Conversions` (#1478).

### Changed

- x86-64: a vector cast to narrower integer lanes is packed for every pair of widths, where it was split into scalar code with a warning. `i64` to `i8` lanes below AVX2 stays scalar (#1470).
- `fneg`, `fabs` and `fcopysign` of an `f16` the target computes in a wider format are integer operations on its bits (#1478).
- AArch64: a multiply of 32-bit or 64-bit float lanes by a splat is `fmul`, `fmla` or `fmls` by element, with no `dup` where only such multiplies of the block read the splat. A vector `fma` of a negated factor is `fmls`. A splat of a loaded scalar whose address stands in a register is `ld1r` (#1464).
- Any node of a selection rule may name a form, where only the root could (#1464).
- SPIR-V: a conversion to `f16` is computed in integers, about 25 to 45 instructions where it was one `OpFConvert` (#1475).

### Fixed

- SPIR-V: a driver could fuse a product and a sum, or regroup them, in a function that does not permit it. The results of float arithmetic there are now decorated `NoContraction`. A function that permits `float-contract` is written as before (#1471).
- SPIR-V: a cooperative matrix load or store of workgroup memory or of a coherent buffer had no memory operands, so a barrier did not order it with the accesses of other invocations. It now carries the ones a plain access does. One that leaves out its stride there is refused, where an invalid module was written (#1476).
- SPIR-V: a conversion to `f16` rounded in the direction the driver chose, toward zero on some. It rounds to nearest with ties to even on every device (#1475).
- SPIR-V: code that follows a loop could be taken into it, a barrier or a call holding one included. Invocations that left the loop after different numbers of rounds then met at the barrier before they converged, which gave wrong results on a real driver. A loop left to one block now merges there, and one left to several takes in no block that holds a barrier, a group operation, a derivative or a call. It showed in unoptimized shaders, and optimized ones could have it too (#1483).
- x86-64: under `avx512_fp16`, a conversion between a scalar `f16` and a 32-bit integer was never selected, so `ffloor` and `fnearest` of an `f16` were refused (#1478).
- SPIR-V: a bit cast between `i16` and `f16` was refused in a build with `Float16` and without `Int16` (#1475).

## [0.34.9] - 2026-12-22

mirl takes masc 0.9.8.

### Added

- SPIR-V: a handle kind states whether its handles are bound by a descriptor or are values (`mirl.target.capability.Binding.value`, `valued`). A cooperative matrix is a value: a stack slot, a block parameter, a parameter and a result hold one, and a slot with no initial value is all zero (#1465).
- A refusal of a capability that an extension brings names that extension, in `Bounded.by` and `Unmet.by` and through `mirl.target.spirv.unit.beside_of` (#1465).

### Fixed

- SPIR-V: loop unswitching copied a loop holding a barrier for each way of a branch the loop does not change. Where the invocations of a workgroup took different ways, they waited at different barriers. A loop holding an instruction that invocations run together is now left whole (#1465).
- SPIR-V: a module declaring `CooperativeMatrixKHR` with `Shader` was written without `VulkanMemoryModel`, which the extension requires. It now declares it, or is refused naming it (#1465).

## [0.34.8] - 2026-12-22

### Changed

- A loop that dispatches through a jump table, as an interpreter's does, ends each arm in an indirect jump of its own, so the processor predicts what follows each arm apart. The run from the loop's header to the jump is copied into each arm that returns to it, up to 16 instructions, and every copy reads the one table (#1454).
- If-conversion leaves a branch alone where it chooses the address a table dispatch loads its case from. A `select` there hid the outcome of the test from the prediction of the jump after it (#1454).
- A test of a small unsigned range, up to eight values, joins a chain of tests as the cases it holds, so an arm of a few adjacent values stays in the one jump table (#1453).
- x86-64: a splat of a loaded scalar broadcasts from memory, at 16, 32 and 64 bytes, where it took a load and a register broadcast (#1462).

## [0.34.7] - 2026-12-21

### Fixed

- x86-64: an optimized function could read garbage in the upper half of a 64-bit value. A load of a 32-bit stack slot was dropped where its register already held a truncated integer stored there, although the load also clears the bits above it. Copies between registers were also credited with moving 64-bit values when written as 32-bit moves. `--verify` accepted both, and now refuses them. The first affects 0.34.0 to 0.34.6 and the second 0.33.0 to 0.34.6 (#1456).

## [0.34.6] - 2026-12-21

### Fixed

- A store of an address to that same address, as in `n.self = ?n.self`, could store whatever an unset register held. Selection folded the address into the store and lost count of the store also reading it as its value, so the code computing it was dropped. It gave no diagnostic, and `--verify` reported nothing. This affects every register target (briar-systems/mach#5492).
- A vector comparison read only by a mask extension that nothing reads was refused at `select` with "no rule matches", as when one lane is read of a comparison wider than the target's vectors. No code is now made for a value that only unread values read (briar-systems/mach#5488).

## [0.34.5] - 2026-12-20

### Fixed

- Carrying a place through a loop erased the loads it replaced before working out what each exit stores. Where a path stored back the value it had just loaded, the exit store was left reading an erased load, and select refused the function with "a value's definition was removed". This affects optimized builds, such as a loop adding `str_len` of a literal to a global (briar-systems/mach#5483).

## [0.34.4] - 2026-12-18

### Fixed

- x86-64: the binary16 load rule stated two tests over an array holding one, so validating the selection table read past that array. The native build happened to find a valid test there, and the wasm32 build found zeroes and refused every x86-64 target. This affects 0.31.0 to 0.34.3 (#1443).

## [0.34.3] - 2026-12-18

### Fixed

- aarch64: a returned two-case tag's case was copied into the carry flag with `cmp w, #1`, which reads all 32 bits of the register. The bits above the one-byte discriminant can be padding, and when they weren't zero a failure case returned as success. The copy now reads bit 0 alone, with `ubfx` then `cmp`, and is still removed where the case is a constant or comes straight from a call's flag. This affects code built with 0.34.0 to 0.34.2 (#1440).

## [0.34.2] - 2026-12-18

### Fixed

- A function under `#[extension]` that opens registers past the build's, such as avx2's `ymm`, avx512's `zmm` and `xmm16` to `xmm31`, or riscv V's vector registers, took its calls' clobber sets from the build's narrower view. The allocator kept values in those registers across calls, and the callee overwrote them. Each extension set now resolves the convention's registers under its own selection, while values are still passed and the stack aligned as the build does (#1436).

### Changed

- x86: an `and` or `xor` of two vector masks is itself a mask, so an any-lane test of it takes `pmovmskb` and `test` directly, two instructions fewer (#1436).

## [0.34.1] - 2026-12-17

### Fixed

- aarch64: masc marks a float conversion's destination as also read when FPCR.NEP is set. That read only keeps the register's bits above the result, but it was taken as a read of the value being written, so the allocation checker refused a conversion in a loop (#1430).
- A plain flag test such as `cmp w, #1` with `b.eq` was taken for a flag-return copy and rewritten as a carry-only set or clear, which inverted the branch. A copy is now rewritten only when nothing between it and the return reads or writes the flag (#1431).
- With 32-bit addresses, an element address at a 64-bit index was taken as a root of its own, held apart from the slot it indexes. Dead-store elimination dropped a fill that a later load read, and forwarding folded a load to a stale value. The index is now followed at the pointer's width, and an address that can't be followed has an unknown base, not a root (#1433).

## [0.34.0] - 2026-12-17

### Added

- A function result can state `cases N`. Under mach's own convention on x86-64 System V and AArch64, a two-case tag's case returns in the carry flag, with the payload alone in the result registers. A caller branches or selects on the flag directly, a tag passed straight on from a call compiles to `call` then `jae`, and on x86-64 a caller storing the case writes `setb` to memory. mach's self-build runs 1.38% fewer instructions and its `.text` is 28.5 KB smaller. The win64 own row, RISC-V, wasm and SPIR-V are excluded (#1217).

### Changed

- A value the input stores to a frame slot, including a field of a record slot, is reloaded from that slot where it would be spilled, with no second slot and no second store. Spilling such a value costs only its reloads, so the scan prefers it to a callee-saved register. A stored value now forwards across any edge, and across a join when every incoming edge carries it. mach's release binary is 101 KB smaller (#820).
- Integers of 32 bits or fewer spill in 4 bytes on x86-64, AArch64 and RISC-V. `doc/machine/alloc.md` states each target's extension rule (#1077).
- The allocation checker's contents proof is one strict pass. The looser second pass is removed (#1077).
- `and(ext.u(x), k)` folds to `ext.u(x)` when `k` keeps every bit of `x` (#1217).

### Fixed

- A frame address that in-place accesses use as a slot was also formed on its own at entry, with nothing reading it (#820).

## [0.33.0] - 2026-12-17

### Changed

- aarch64 pairs secret loads and stores into `ldp` and `stp` outside constant-time functions. No reason to skip them was recorded, and constant-time functions are already left out of pairing as a whole (#1415).
- Selection's quiet test asks `mirl.ct.latency` for each input that carries a value, the same per-row timing test the constant-time walk and `mirl.machine.timing` use. Value tracking stays separate per checker, and `doc/machine/select.md` gives the reason (#1178).
- Loops are rebuilt after a dominance change, on purpose. Local repair was built and measured, and it gained nothing at mach's function sizes. `doc/analysis/journal.md` records the numbers (#826).

### Fixed

- `thread` hoisted a deciding block's instructions into an immediate dominator that the moved edges no longer passed through. That left an edge argument whose definition did not dominate it, which the verifier caught in `std.io.runtime.wait` and `git.repository.open`. They now go to the nearest block above that dominates every moved edge. Hoisting above a definition they read is refused as a broken invariant (#1421).
- `pack` read memory facts after its own edits had made them stale. It now reads memory as of the pass's start (#1105).

## [0.32.1] - 2026-12-17

### Fixed

- A large copy or fill on wasm called the shared routine without any routine being delivered, so every wasm build refused it. The routine is now delivered by the same pass that calls it, so no target can have one without the other. With bulk memory in the build, wasm moves a copy or fill past the inline threshold with `memory.copy` or `memory.fill`, and below it keeps the inline loads and stores (#751).

### Changed

- In a constant-time function, a copy or fill with a secret length is refused even where one instruction could perform it (#751).

## [0.32.0] - 2026-12-17

### Added

- A target's hold row can state `zeroing`, the width of a write that zeroes every bit above it. x86 states 32, so an integer of 32 bits or fewer is copied with `mov r32, r32` and loses the REX.W byte. mach's compiler is 15.4 KB smaller (#1404).

### Changed

- A large copy or fill calls one shared routine per program, `__mirl_shared_copy64` or `__mirl_shared_fill64`, instead of expanding a loop or a string instruction at every site. Short copies and fills, and those in constant-time functions, stay in place. The routine moves four vectors a pass, paired on aarch64. On x86 it uses `rep movsb` from 1 KiB and `rep stosb` from 2 KiB, except where the destination sits within 64 bytes above the source modulo 4096. mach's compiler is 2.45% larger than with string instructions at every site, and compiling mirl takes 6.4% fewer cycles (#751).
- A loop keeps a local aggregate's fields in registers when its address goes only to calls that neither keep nor return it. It stores them before such a call and reloads them after. A pointer that's only compared no longer counts as escaping, and a call to an unseen callee leaks only the pointers passed to it. LangArena Graph::DFS runs 14% fewer instructions (#1337).
- Allocation reads what each value is rebuilt from once per allocation, not twice. Compiling mach runs 0.31% fewer instructions, with every object byte-identical (#1054).

## [0.31.1] - 2026-12-17

### Fixed

- The analysis cache grows its slots by whole rows. A function's row could be partly allocated, and bringing analyses up to date read past its end. mach built on 0.31.0 crashed compiling itself with 16 threads (#1408).

## [0.31.0] - 2026-12-17

### Added

- x86-64 builds with BMI2 select `rorx` for a 32-bit or 64-bit rotate by a constant whose flags nothing reads. It leaves its source intact and takes it from memory, so a rotated value read again needs no copy. SHA-256's `sigma0` drops from nine instructions to six (#1401).
- CI runs the IR corpus on every pull request (#1399).

### Changed

- Analyses are brought up to date from a journal of what each edit changed, not recomputed or dropped by hand. Dominance is repaired over the subtree an edit reaches, and the block order and frontiers are built only when a pass asks for them. A view read before an edit traps in debug builds, and a pass that means to read one across its own edits says so with `cache.pin`. Compiling mach's own source runs 3.9% fewer instructions (#1105, #826).

## [0.30.1] - 2026-12-17

0.30.0 was tagged on a commit still versioned 0.29.0 and never published. 0.30.1 is that release. mirl takes masc `^0.9.7`.

### Added

- AVX-512BW masks live in the k registers as values: compares write k, `select` blends by it, and mask logic is `kand`/`kor`/`kxor`/`knot`. A unit now states where its masks live (its own registers or a separate file) and how many bits each lane takes, which fits AVX-512, SVE predicates and RVV's v0. A mask crossing a call is an integer in a general register, as the psABI types `__mmask8` to `__mmask64` are (#1207).
- Two IR opcodes, `load.masked` and `store.masked`, access only the lanes their mask selects, so an inactive lane never faults. AVX-512 selects the evex masked moves and every other target expands them lane by lane (#1207).
- On AVX-512 builds the allocator offers xmm16 to xmm31 and ymm16 to ymm31 to any row whose evex twin the build supports, and the row is written as the twin where a register lands past 15 (#1207).
- f16 lanes under AVX-512FP16: scalar and vector arithmetic, fused multiply-add, compares, conversions and min and max on binary16 held natively (#1207).

### Changed

- The register scan asks a candidate location's constraints only where the answer can change the choice. Allocating mink's `macho/dump` with inlining costs 13% less, and every allocation decision is unchanged (#1054).

### Fixed

- Windows x64 returns a 256-bit or 512-bit vector in ymm0 or zmm0 where the build has the register, as MSVC and clang do. It went through a hidden pointer before (#1207).

## [0.29.0] - 2026-12-17

### Added

- The x86-64 AVX2 and AVX-512 units slide and shuffle across their whole width: a slide is `vperm2i128` and `vpalignr` on AVX2 or `valignd`/`valignq` on AVX-512, and a shuffle of doubleword or quadword lanes is `vpermd`/`vpermq` and `vpblendd` on AVX2 or `vpermt2d`/`vpermt2q` on AVX-512. Lane-crossing AVX2 shuffles run in 1.30G cycles, from 5.66G (#1207).
- An AVX-512F unit for builds without AVX-512BW, holding 64-byte doubleword, quadword and float vectors in zmm. Each lane row states how much of a unit's register it may fill, so bytes and words reach 256 bits there and extensions from them run at full width (#1207).
- The riscv V unit slides with `vslidedown`/`vslideup` and shuffles with `vrgather`, at every `zvl`. A rule may name a datum computed from the instruction it covers, placed in read-only data, which the shuffles use for their indices (#1383, #1392).

### Changed

- Selection counts the register a constant takes and the instructions a rival rule leaves to be selected on its own, so a constant read once outside a loop is folded into its use. LangArena Compress::ArithEncode runs 4.2% fewer instructions and Binarytrees::Arena 0.6% (#1368).
- Of a tied row's same-cost forms, allocation picks the one whose tied operand dies where the result is wanted, so an FMA or a two-operand operation needs no copy before it (#1283).
- A callee that promises a fresh result is inlined like any other call, and the promise follows its result through the inlined body (#1184).
- A test after any register or memory form of and, or, xor, add or sub reuses its flags, and so does a test at the start of a block with a single predecessor (#1384, #1388).

### Fixed

- SysV x86-64 passes 256-bit and 512-bit vectors and records wrapping one in ymm and zmm registers where the build has them, as psABI 3.2.3 says. They used to go on the stack in 8-byte pieces, which disagreed with C. Code that passes such a vector across a `#[symbol]`, `ext` or `#[export]` boundary must be rebuilt on both sides (#1207).
- `inttoptr` of an integer narrower than a pointer zero-extends it. x86-64 carried the register's upper bits into the address, and aarch64 and riscv refused it. `doc/ir.md` states both address conversions (#1381).

## [0.28.0] - 2026-12-17

mirl takes masc `^0.9.6`.

### Added

- A new IR opcode, `logic`, takes three operands of one integer or vector type and an 8-bit truth table: bit i of the result is bit `4a + 2b + c` of the table. Only mirl's passes create it. A new pass, `logic`, folds a tree of and, or, xor and not over at most three values into it where the target's vector unit packs it, and x86-64 selects it as `vpternlogd` under AVX-512F (and AVX-512VL at 256 and 128 bits). SHA-256's majority and sigma0 each become one instruction (#1362).
- A new pass, `sink`, forms a constant address step again in each other block whose loads or stores read it, where the target's address forms absorb the displacement, so the step is not held in a register across calls. LangArena Binarytrees::Arena runs 3.6% fewer instructions (#1365).
- A new machine step, `loopfit`, aligns each hot innermost loop, and the header block of every other hot loop, so it touches as few of the target's lines as its length allows, padding at most (S-1) mod line bytes through masc's span alignment. The line size is target data (64 on x86-64, none elsewhere) and `loopfit = false` turns it off. Loop speed no longer depends on where the code lands (#1364, #747).
- Vector shifts that turn a value round its width become rotates where the target has them, selected on x86-64 under AVX-512 as `vprold`/`vprolq` with an immediate or `vprolvd`/`vprorvd` per lane (#1361).
- The vectoriser carries the highest of several overlapping loads of one array across trips and builds the others from it with a new `slide` form, selected as `palignr`, `shufps` or `shufpd` on x86-64 and `ext` on aarch64. A three-point stencil compiles to clang's loop (#1345).

### Changed

- A vector shift by a count that is the same constant in every lane uses the immediate form on SSE2, AVX2 and AVX-512, and its pooled constant is no longer emitted. A 16-bit ymm shift by a run-time splat count uses the scalar-count form under AVX2 (#1361).
- A global only its own object may name is emitted only when something emitted names it, so folded or pooled constants leave no data behind. Unit globals that inlinable bodies name are widened to program-wide naming, as functions are (#1361, #1363).
- A chain of constant shifts of one kind folds into one shift, and a compare repeated with nothing between that changes its flags reuses the first one's flags (#1359).
- Layout keeps a loop with a single entry: tail duplication copies a header into a latch only when the copy enters the loop at one block at most, so a hot loop is laid out as one run. LangArena Brainfuck::Recursion runs faster than in mach 8.12.0 (#1364).

### Fixed

- SPIR-V: a physical pointer carried as a block argument has its address defined, where before the phi named an id nothing defined (#1375).
- SPIR-V: an i1 loaded or stored through a byte slot compiles, through the slot's integer type, also where the target has no 8-bit integers (#1376).
- aarch64 selects a conversion of a pointer to an integer narrower than 64 bits, so a bulk copy with a 32-bit length compiles (#1352).
- x86-64 widens a truncation to i1 without a self-move (#1298).
- The wasm emitter reads a shuffle's lane list from the immediate that holds it, so packed shuffles on simd128 compile (#1345).

## [0.27.0] - 2026-12-16

### Added

- A new pass, `pack`, packs isomorphic operations of one block on adjacent fields or elements of one object into vector operations, where the target's vector form costs fewer instructions. Float results are bit-identical. mach-bench `rec_update` runs in 14.2 us, from 18.6 us (#1342).
- A new pass, `overflow`, rewrites `lt.u(add(a, b), a)` into one `add.ov.u`, and selection treats the flag of the overflow-checked operations as a clean truth, so a carry costs no zero extension (#1344).
- A new machine step, `shrinkwrap`, moves a function's whole frame setup to the nearest block that needs it and runs at most once, so early returns touch no frame. It applies where the object writes call frame information, and a profile turns it off with `shrinkwrap = false`, listed under a new `Scope.machine` (#748).
- x86-64 selects `ADD(MUL(x, m*2^k), y)` with m in 3, 5 or 9 as a pair of `lea` instructions in place of `imul` and `add` (#1341).

### Changed

- Compares and branches fold by the facts the range analysis already has. `range.compared` answers whether a compare holds, fails or is open at a block or on an edge, from the operands' ranges and every dominating test of the same values. Jump threading moves an edge past a compare and branch its facts decide. Signed shifts, quotients and remainders of values that are never negative take the unsigned ranges, and a stack slot's address is never zero. mach-bench `binsearch` runs in 6.7 ms, from 8.6 ms (#1339, #1236, #1337).
- If-conversion joins a short-circuit chain of two branches into one branch on their and or or where the two compares test one window together, so the window rule makes them one compare. A front end's `||` that reaches its next test through a block parameter is left to if-conversion too. Window reading moves from `mirl.opt.algebraic` to `mirl.opt.windows` (#1340, #1354, #1356).
- A copy or fill of a length not known moves by classes of its length, in pieces of the target's own units, so no length of at least two moves a byte at a time (#1338).
- The allocator ties the operand that dies round a back edge, so a two-address operation in a loop needs no copy (#1343).
- The unroller is split by form (`mirl.opt.unroll.full`, `pair`, `chain`, `once`, `spread`) and the lane pass moves to `mirl.opt.lanes`. The allocator's scan and the field pass are split into their parts, and the vectoriser's driver reads as one attempt per loop. Generated code is unchanged (#1346).

## [0.26.0] - 2026-12-16

mirl takes masc `^0.9.5` and mink `^0.10.6`.

### Added

- A function's facts are one record read through one query. `pure` joins `apart` and `fresh` as a stated promise: calls of a pure function state no reads or writes, so common subexpression elimination merges equal ones, loop invariant motion hoists them, and the new `reuse` pass peels a loop's first trip so a pure call repeating an earlier trip's operands reads that trip's result. A defined function that states `pure` and writes memory is refused (`refusal.Error.impure`). `mut` and `ref` parameters imply `apart` and are faultless within their bytes, so a field of one stays in a register and stores once on every exit, and `--checks` traps on entry for a nil one and tests each write against each `ref`'s span. Float relaxations can be stated per function, joined with the build's (#1315).
- **Breaking:** remarks name their cause. Each is one record (`mirl.target.remark.Remark`) naming the optimization missed (`hoist`, `vectorise`, `divide`), its subject, and why: a missing fact with the access, value, entry parameter and instruction standing against it, a loop shape no pass handles, or the cost model's scalar and vector estimates. The vectoriser gives a remark for every innermost loop it leaves scalar. `FunctionData.scalar` becomes `vectorising` (`unstated`, `never`, `required`), written `#[vectorise(never|require)]`, and a function that requires vectorisation is refused with `Error.unvectorised` and the loop's remark when a loop stays scalar (#1314).
- An unsigned division or remainder by a value proved a power of two becomes a shift or a mask. The proof reads the divisor's definition or a test of it the range analysis narrows, such as `n & (n - 1) == 0` or `popcnt(n) == 1`, and a secret divisor keeps its division (#1312).
- A counted loop with a small constant trip bound and early exits is unrolled in full, each copy's step a constant and each early exit kept as a branch out. LangArena HuffDecode runs in 0.75 s, from 0.96 s (#1331).

### Changed

- A loop whose pointers, bound and fields are loaded from a record is versioned on one range test, and fields the loop updates stay in registers with one store on each exit. A carried place that does not move sinks its stores to the loop's exits (#1311).
- The vectoriser uses the full AVX2 width for float sum and product reductions and for integer min and max reductions, carries a reduction in four interleaved accumulators, and turns a conditional integer min or max into a reduction. Float min and max stay scalar, so their result for equal zeros and NaN is unchanged. A dot product under `float-reassoc` takes a third of the time, and a hand-written tally loop runs within 5% of C (#1313).
- If-conversion turns two arms that each load from one object at one base into one load of the selected address, so a tree walk's `n = n.left` or `n = n.right` takes no branch. Each path still loads only from the address it loaded from before (#1332).
- The allocator cuts a loop value at the loop's cold calls and reloads it after each, so it keeps its register on the hot path. A copy the fuse stage joins adds no weight to a register choice, so a recursive return folds its final add again (#1330, #1333).
- Scoped access proofs are shared by loop fusion and the vectoriser. Possible origins and argument effects are inferred through direct calls, and `apart` survives inlining at a single call site. The vectoriser weighs trip counts and widths, spills are priced by block frequency, cold returns are shrink-wrapped, and hot dispatch loops are aligned (#1310).
- One layout query, `mirl.target.layout.address_bits`, gives the width of an address in a space, in place of a dozen private copies (#1327).

### Fixed

- Loop fusion refuses its fused copy where a run's count of strides wraps the word, which let `src[k * m + j]` with a large `m` pass the overlap test and miscompile. A run whose length would pass half the word is refused as well (#1323, #1322).
- Versioning or sinking a loop no longer reads an analysis its own preheader had dropped. mirl crashed in `loops.within` optimizing mach's own source (#1324).
- The `fields` range test is formed at the address width of its space, not the loop counter's width. A loop counted by a 32-bit value compared only the low half of each address on x86-64 and was refused by selection on AArch64 (#1327).

## [0.25.0] - 2026-12-15

### Added

- A parameter promise. `#[param(0, apart)]` on a function states that the bytes reached through that pointer parameter are written by no other pointer, and none another pointer reaches are written through it, for each call. Loads and stores rooted at it are apart from everything else, the inliner carries the promise onto a call no loop holds when the callee states `always`, and `--checks` builds a run-time check that traps on a broken promise (mach#5390).
- The `fields` pass versions a loop that rereads a record's fields every trip on one guard that none of the loop's stores reach those fields, so the fast copy keeps them in registers. `Vector` fill and clear loops take a third fewer cycles (#1272).
- One record of what a versioning guard proved, read by forward, dead store elimination and loop invariant motion, with its writer rules in `doc/analysis/proofs.md`. Jam keeps its result through it (#1169).
- Remarks. A compilation that asks for them (`Options.remarks`, `--remarks`) returns each load that loop invariant motion or carry would have moved but for a store of the loop, naming the store, their locations and the parameter each address is reached from. Debug information is now decided by `Options.debug` (`--no-debug`), not by whether a module carries locations (#1280).
- The `retype` pass types a plain load whose one reader is a bit cast as that cast's type, so a float table read as integers loads straight into its register (#1276).

### Changed

- A load may move out of a loop past a plain load of the header that stays, since which memory fault fires first is not promised (#1291).
- x86-64 selects fused multiply-add in its 231, 213 and 132 forms, ties a result over a dying operand where an equal-cost form allows, and reads a loaded factor or addend from memory. mach-math's `exp` fast path is 36 instructions, from 44 (#1276).
- A stored value is forwarded to a load in the block a single `br` enters (#1277).
- Carry takes a store at a stepping address into the next trip's load of the element before it, and a select of 0 and 1 on a compare becomes the opposite compare. LangArena Levenshtein takes about a fifth fewer instructions (#1289, #1290).
- The allocator holds a value in a register across each loop it is only read in, deciding a nest inward in one round, and cuts a value around calls in stated cold blocks, weighed by block frequency (#1238).
- An allocation round decides more values, so the mach self-build takes 2.2% fewer instructions (#1054).
- The allocator ranks a call-preserved register the whole linked group can share above a free one a call clobbers for one of its members, so a value cut at a cold call stays in one register (#1238). Values every write gives the same constant, and a float zero, are made again after a call in place of a spill (#1278).
- x86-64 reads float sign masks for `fneg`, `fabs` and `fcopysign` from read-only data, scalar and packed at every width, through a datum a selection rule names (#1286).
- Jam fuses a nest whose stores sit at an offset the outer index forms, as `s[k*n+j]`, and one indexed by a narrow parameter (#1169).
- An offered body that names a merged definition, such as a generic instance, is offered, so `inline("always")` holds across modules (#1287). An indirect sibling tail call is a jump (#1288).

### Fixed

- The `fields` guard covers every reload the stored run is formed from, the count and the stores' bases among them, so a loop whose store grows its own bound no longer keeps a stale field (#1306).

## [0.24.2] - 2026-12-14

### Added

- Cold functions. `#[cold]` on a function or declaration marks it unlikely to run. Layout places a block that calls one, and every block only cold blocks reach or leave to, after the hot code, the inliner keeps a call to it unless it states `always`, and an object holds cold functions after the hot ones (mach#5391).
- The `lanes` pass copies a counted loop that reaches a stack slot at an offset its stepping parameter moves, as `h[i % 8]`, until each offset is a constant, so the slot is split and promoted. SHA-256 compression takes half the time (#1260).
- `doc/machine/alloc.md`, the contract of the allocation and frame layer (#1054).

### Changed

- The inliner joins a loop-free callee's expansion into its caller's block, so a result tested in a loop is tested in place (#1262).
- If-conversion sinks a store both arms make last to one address into their join, then converts the branch. LangArena GameOfLife's branch misses fall from 6.9M to 0.68M (#1261).
- Each function's shape (graph, dominance, loops, linear order) is computed once after selection and read by every later stage, and the allocator's claim check and range meet are no longer quadratic (#1054).
- The per-loop work of carry, region marking, region copying, unroll, jam and the induction analysis is linear in the loop, not in the function. On a function of 3,200 loop nests the optimiser takes 6.5 times fewer instructions (#1269).

## [0.24.1] - 2026-12-14

### Added

- The constant `unspecified`, which a plain `store` writes over bytes no read reaches. Legalisation erases the store, and promotion and the split carry nothing past it. A `slot.begin` likewise leaves its slot holding no defined value, so nothing a reused slot held is carried on. mach stores it over a tag before writing a case. mach's self-build takes 3.4% fewer instructions (#1257).

### Changed

- Loop rotation copies a header that loads its bound, and reads the loops and dominator tree once a round rather than once a rotation. A union is taken apart past bytes every member pads, and a member insert writes that padding zero, since a union's padding is not held by its value. LangArena Graph's sized-vector BFS takes 1.5% fewer instructions and DFS 3.7% fewer (#1248).
- A copy into or out of a physical register moves the bits its value holds, so v4 passes 16- and 32-byte vectors as `xmm` and `ymm` moves rather than whole `zmm` registers (#1251).

## [0.24.0] - 2026-12-14

masc 0.9.4 or newer is required. A consumer that pins masc itself, as mach does, takes masc 0.9.4 in the same change.

### Added

- x86-64 AVX-512, first slice. Under AVX-512BW, a 512-bit vector unit holds vectors of 4 to 64 bytes in `zmm` registers and states every operation AVX2's unit states, through EVEX rows over 64 bytes. EVEX rows can use all 32 vector registers, while VEX rows keep to the first 16. mach's own convention passes a `zmm` run first under AVX-512BW. AVX-512F alone states no 512-bit unit, so vectors there compute on AVX2's unit. Code for x86-64, v2 and v3 is byte-identical to 0.23. Nothing in this release has run on AVX-512 hardware, since encodings are checked against masc's tables and by disassembly. What remains is recorded on #1207.

### Fixed

- v4 no longer refuses a function holding 36 live 16-byte vectors (#959).

## [0.23.1] - 2026-12-14

### Added

- A function may state that its branches stay, `#[branching]` in the text form (`FunctionData.branching`). If-conversion converts nothing in such a function. Calls into it are expanded as usual and their branches stay too, while the function itself is never expanded into a caller, so the statement is never lost. mach's `#[ifconvert("never")]` lowers to it. LangArena Compress::ArithDecode with it on its decode function runs in 29% fewer cycles (#1216).

### Fixed

- A test of a function pointer known to be nil folds, so an inlined `if (f == nil)` guard drops its dead call arm. A call through the null pointer, which is undefined, ends its block in `unreachable`. Selection takes a call through any constant that is not a symbol's address as an indirect call on x86, aarch64 and riscv, rather than refusing it. Release builds that inlined such a guard at a known-nil site were refused at selection on every native target (#1247).

## [0.23.0] - 2026-12-13

masc 0.9.3 or newer is required. A consumer that pins masc itself, as mach does, must take masc 0.9.3 in the same change. With masc 0.9.2 the allocator trusts `rdi` and `rsi` across a string instruction, and the compiler it builds is wrong.

### Changed

- The allocator remembers that a register still holds a value after copying it out, so a parameter kept across a call is no longer copied into a preserved register and straight back. Selection forms a slot address plus a constant as one slot address, so the dead `lea` before slot stores is gone. mach-bench takes 0.32% fewer instructions, the self-build 0.36% fewer and the std build 0.49% fewer (#1077).
- An i1 in memory is a byte holding 0 or 1, stated in the IR reference, so a loaded truth counts as a sum (`movzx` and `add`, `ldrb` and `add`, `lbu` and `addw`) instead of a select chain. A narrow loop index is widened into a header parameter of its own, so it is no longer sign-extended every trip. LangArena Etc::GameOfLife takes 12% fewer instructions (#1237).
- The range analysis bounds a signed up-counter by the greatest value its bound takes read as signed, so a signed division or remainder by a power of two on it is a shift or an `and`. LangArena Hash::SHA256 takes 29.5% fewer instructions (#1236, in part).
- The range analysis counts a counter that starts again from a reset, and carries it through a loop nest by assumption. HuffEncode's shift guard is gone, and HuffEncode takes 7.7% fewer instructions. A block parameter's range found under no assumption is kept until the body is edited, so loop headers are not counted again. The self-build takes 0.91% fewer instructions (#1238, in part).
- A load of a global the program never writes folds to the constant its initial value holds, and a compare of a value with itself folds. An or of every lane of one vector reads as its `reduce.or`, so `pmovmskb`, `vptest`, `umaxp` and `vredor` fire from source code (#1239, mach-std#1289).

### Fixed

- The storage rule follows a slot's address stored into a slot of the function's own frame to where that frame slot lets it out, rather than refusing the store. mach builds with `--verify` under the release profile again. No shipped code was affected: the refused instructions only wrote an address down (#1234).

## [0.22.0] - 2026-12-13

### Added

- The machine storage rule follows a slot's address through virtual registers (a copy, or a register plus a constant) before allocation, and in a checked compilation the steps after frame slot sharing (frame, copies, configure, loops, zero, fuse, clean) are held to the allocated function's order through each instruction's origin (#845).

### Changed

- The own x86-64 rows pass and return 64-byte vectors in vector registers: two ymm under AVX and AVX2, four xmm on SSE2. Convention runs are data on each row (#1101).
- Under AVX the stack stays 32-byte aligned at mach-convention calls. Own functions no longer realign their frames, and a mach function handed to the platform realigns once in its `$platform` entry. mach-bench `cb_crossed` costs 47% more under AVX as a result (#1100).
- Aggregate legalisation takes a value apart exactly when the function's row carries it in registers (`call.reach`). An insert chain is built once in one slot or in place, and its public bytes are carried along the chain (#1103).
- The own rows' preserved registers are unchanged. Each row records the variants measured and why none paid (#1099).
- The inliner expands a unit function at every call while the growth stays within a budget, and reads calls made by a small member of a recursion as standing in a loop. LangArena Binarytrees::Arena takes 21% fewer instructions and ArithDecode 2.5% fewer, and the self-build gets cheaper (#1210).
- A carried function stays carried when a callee is expanded into it (#1202).
- The range analysis counts a loop that steps down, and lets a range wrap within one query. x86 tests a single bit with `bt`. HuffDecode takes 33% fewer instructions (#1215).
- Adjacent equality tests on consecutive constants fold to one range compare, cse keeps loads available across joins that write nothing, and a switch lowers its case runs as ranges. LangArena Maze::Generator takes 33% fewer instructions, and mach-bench `bytecode_vm` runs about 28% faster (#1214).
- On riscv a vector held in general registers moves to and from its unit lane by lane, not through a slot. A constant vector of one lane is pooled correctly (#1168).
- Register allocation looks up a class's storage in the target's sizes instead of rescanning the register file for each pair (#1212).

### Fixed

- A large value held in a slot of its own now states the public ranges it carries. A secret record with public members is no longer refused when it passes through one (#1197).
- wasm32 takes a constant-time function's private slots from the same addresses its call models read. mach-crypto builds for wasi-wasm32 in release again (#1227).
- `algebraic.zero` builds a zero of any type, so extracting an aggregate member of a zero aggregate is no longer refused. A partial debug binding record that a later piece overlaps keeps only the bits the later pieces leave (#1210).

## [0.21.8] - 2026-12-13

### Fixed

- The aggregates legalisation keeps every aggregate it pulls out of an ABI-placed parameter, not only the parameter's own leaves. A pulled leaf used by a later `insert` was read again through an uncached union member, and `union_extracted` rebuilt that member ahead of the words it converts, so the definition no longer dominated its use. The union-payload code #1174 emits in 0.21.6 made this common enough that a mach compiler built in release by a 0.21.6 or 0.21.7 compiler refused every build. The defect itself predates 0.21.6 (#1208).

### Changed

- `doc/select.md` names only `xor` and `or` as condition operations seen taking an immediate.

## [0.21.7] - 2026-12-13

### Fixed

- A selection rule's immediate for a condition is the 0 or 1 a register holds, not the constant sign extended from one bit. riscv selects `xor`, `or` and `eq` on a condition at its own width, so `xor(c, true)` became `xori -1`, a full not that left -1 or -2, and the branch on it always went one way. Optimised riscv64 and riscv32 builds miscompiled any condition negated or combined with a constant: mach-std failed 69 tests on riscv64 and 75 on riscv32 under mach 8.7.0, and passes all 779 with this fix. x86 and aarch64 widen a condition before these rules and were not affected (#1188).

## [0.21.6] - 2026-12-13

### Changed

- The split takes a tag's union payload apart in open ir, one band per member, so a returned `res` or `opt` leaves memory before legalisation. The inliner no longer counts aggregate extracts and inserts, which the aggregates legalisation removes, so `vector.push` sizes at 21 and expands inside loops. The fresh analysis allows a read of the union's other member that touches only bytes away from the promised pointer (#1174).

### Fixed

- A trapping inline block (`svc`, `ecall`, `syscall`) writes what its system's handler writes, stated per architecture and system as the target's `trap` set: `x0, x1` on linux-aarch64, `rax, rdx` with `rcx` and `r11` on linux-x86_64, `a0, a1` on linux risc-v, and the carry flag beside them on darwin. A system with no fixed handler convention counts every register written. The allocator kept values in the result register across a system call, so once inlining put two system calls in one function, std's `os.thread_priority` on linux-aarch64 called `getpriority(tid, tid)` (#1198).

## [0.21.5] - 2026-12-13

### Fixed

- Naming follows the offer. A module decides which bodies it offers for expansion first, `inline("always")` and size-based alike, then gives every unit function an offered body names a `program` name, transitively. A private helper, such as an `inline("never")` slow path, no longer drops its caller from the offer, so `inline("always")` holds across modules whatever the body calls. std's stack allocator's `allocate[T]` and `release` now expand into callers, and mach-bench's `binary_trees_stack` runs 12% fewer instructions (#1193).

## [0.21.4] - 2026-12-13

### Changed

- rotate takes a loop whose header values are read below a block where its exits meet, giving each such block a parameter fed per edge. A load that runs on every iteration then leaves the loop by LICM's header rule. LangArena's Graph::BFS loads its neighbour list once per loop entry and runs 6% fewer instructions (#1187).
- The inliner counts the register saves a crossing between conventions costs in the cost of a call. A small mach function called from its windows `$platform` entry is expanded, so the entry saves only the registers the body writes instead of xmm6 to xmm15, rsi and rdi (#1098).
- aarch64 builds a 64-bit constant from a zero or all-ones base and only the 16-bit chunks that differ from it (#1189).
- x86 reads a 256-bit reduction's low half through its xmm view instead of an identity `vextracti128` or `pshufd` (#1079).

### Fixed

- `win64.mach` passes eight integer arguments in rdi, rsi, rdx, rcx, r8, r9, r10 and r11, as `sysv64.mach` does, from one shared list. The windows stack probe keeps r10 and r11 (#1102).

## [0.21.3] - 2026-12-12

### Added

- A function declaration may promise facts of the pointers its result holds (`FunctionData.promises`). The first fact is `fresh`: the pointer is nil or addresses an object no pointer existing at return reaches. A promise names the member path from the result to the pointer, so `#[result(fresh, [1, 1])]` is the ok payload of a tag returned whole. The verifier refuses a promise on a signature without exactly one result, a path naming no pointer, or a duplicate. The new `fresh` analysis follows each promised pointer until it is captured, and the memory analysis holds an uncaptured fresh object apart from every slot, symbol, other fresh object and root. A promised callee stays a call unless it states `inline(always)`, so the fact reaches the call site (#1147).
- The `merge` pass: adjacent plain stores of integer constants at one base become the fewest stores of the widest integers up to the word (#1078).

### Changed

- dse erases a fill of known length, up to 64 bytes, once later stores and fills in its block have written every byte before any read (#1078).
- A frame slot store of zero on aarch64 and riscv reads the zero register instead of forming the zero. aarch64's frame code gains its xzr widths (#1078).

### Fixed

- Selection, the served check and the multiply timing classification behind `ct_mul` read one answer to whether a rule depends on a value. A constant-time integer reduction packed by riscv V is split into scalar lanes instead of refused (#858).
- `rows.prefix()` and each frame code's width table counted by hand and dropped their last entries. aarch64's v, z and p frame widths were cut. They are now array lengths (#1078).

## [0.21.2] - 2026-12-12

### Changed

- The inliner sizes a callee as the target will emit it. An address step a load or store names in its own operand counts as nothing, each target answering from its own address forms through the new `mirl.target.folding` contract. A callee called inside a loop, and sized near SMALL, is measured after a scratch cleanup (split, promote, fold, algebraic, cse, forward, dce, bypass) that schedule rows now state as `clean` rows. LangArena's Graph::DFS runs 15% fewer instructions (#1143).
- `jam` fuses a nest whose accesses nothing proves apart behind a runtime test of the byte ranges each access reaches, falling back to the unfused copy where any pair overlaps. The vectoriser's overlap test moves to the shared `mirl.opt.overlap`. mach-bench's `matrix_lu` runs 18% fewer instructions at baseline x86-64 and 14% fewer at x86-64-v3 (#1131).
- The late slot split takes apart a slot of words written by narrower stores, as shift-and-mask writes into each word, so a returned tag no longer goes through the stack and stalls each word reload on x86. A nested run of no power of two widens to the word span that holds it. Calls returning a result tag run 20% fewer instructions, and `parse_f64` 7% fewer (#1144, #1167).
- Promotion takes a slot stored and read at integers and floats of the same bits, so a result zeroed by integer words and read as floats stays in registers (#1148).
- x86's 256-bit units pack fma, so `contract` fuses 8-lane f32 and 4-lane f64 loop bodies to `vfmadd231ps` and `vfmadd231pd` (#1165).
- vectorise and unroll emit only the pieces a constant trip count runs: no peel, epilogue, tail or scalar remainder that the constants show never runs (#1170).

### Fixed

- riscv32 with V packs 64-bit lanes. A vector a unit holds whole stays whole, and its moves to and from the general registers carry each lane as two words. The binary64 roundings, min, max and the conversion to i64 build their constants in the vector unit, so they run on riscv32 too (#1154).
- x86 takes a ymm register's halves with `vextract` (#1140).

## [0.21.1] - 2026-12-12

### Changed

- A range test `x >= lo && x <= hi` becomes one unsigned compare `(x - lo) <=u (hi - lo)` for either signedness and strictness, and the reverse for a test outside a range. Two windows whose starts differ in one bit neither reaches become one window of `x & ~B`, so an ASCII letter test of either case is one subtract and one compare. if-conversion emits the and, or or exclusive or of truths directly through the new `mirl.opt.truth`, and an `||` of two `&&` now converts. Bound pairs that no value or every value meets fold to their constant. i1 logic widens with zeros, so x86 no longer makes `neg` pairs for it. mach-bench's `word_freq` tokenizer goes from two setcc and cmov ladders per character to one compare on x86, aarch64 and risc-v (#1130).
- x86 makes a constant fill or copy that fits eight units a line of stores at the widest unit the build selects, and keeps `rep stosb` and `rep movsb` for the loop the bulk legalisation would make. The string instructions' startup cost more than the stores for small buffers such as one std.format zeroes on every call (#1138).
- The risc-v V unit packs float floor, ceil, trunc, round to nearest and IEEE minimum and maximum for f32 and f64 lanes, as plain vector sequences with no mask register and no rounding mode change. Each matches the scalar result bit for bit, and NaN results are the canonical NaN. The f32 sequences also build on riscv32 (#1151).

## [0.21.0] - 2026-12-12

### Added

- The relaxation `float-contract` and the pass `contract`, which runs only under it. `a*b + c`, `c + a*b`, `a*b - c` and `c - a*b` become one fused multiply-add where the target computes fma as an instruction (x86-64 with FMA, aarch64, risc-v F and D, SPIR-V) and the product has no other reader. Secret and volatile values are left alone. A contracted subtraction may flip the sign of a NaN result, which IEEE 754 leaves unspecified. aarch64 forms `a*b - c` as one `fnmsub`. With the relaxation off every object is byte for byte what it was (#1134).
- Every vector unit packs float floor, ceil, trunc, round to nearest, IEEE minimum and maximum, copysign and fma for its float lanes: x86 (sse2 sequences, sse4.1 roundings, FMA), aarch64 neon, wasm simd128, and copysign on risc-v V. Each matches the scalar result bit for bit. Under `float-contract` a vectorised multiply-add contracts to `vfmadd231ps` or `fmla` (#1149).
- The optimisation pass `carry` keeps a place a loop writes only with its own whole stores in a register across the loop. The stores stay, and the loads go. It runs after `licm`, and `forward` and `licm` run again over what it changed. mach-bench's `json_parse` scan loops no longer load `ps.at`, `ps.data` or `ps.end` on each trip, and the scan loop now rotates. The preheader lookup `licm` used is in `mirl.opt.preheader` (#1129).

## [0.20.1] - 2026-12-12

### Changed

- The inliner measures a callee as splitting and promotion will leave it: a record slot reached only through member loads and stores counts as taken apart, and a jump into a block only it reaches counts as nothing. A callee no larger than its call, the call plus one move per scalar passed and returned, is expanded outside loops too. mach-bench's `ray_trace` falls from 37.1M to 27.0M instructions and LangArena's TextRaytracer runs about 2x faster (#1133).
- A float quotient by a constant power of two whose reciprocal is a normal number of its format becomes the product by that exact reciprocal, for every float format and vector. LangArena's Spectralnorm goes from 2.06 s to 1.17 s (#1139).
- A piece is offered to importers only where every unit function it names is offered too, so a large private helper behind a small `pub` function stays in its unit and is expanded there (#1135).

## [0.20.0] - 2026-12-12

### Added

- The optimisation pass `unswitch` copies a loop once for each way of a `cbr` or `switch` it holds whose operand comes from outside the loop and is not constant, secret or volatile. A dispatch block in front tests the value once, and each copy decides its tests for its own way. A loop and the loops it holds may grow by 128 instructions in all. The pass runs after `licm`, and `--pass unswitch=off` or mach's `[profile].passes.unswitch` turns it off. On a loop that tests an invariant mode on every trip, 500M trips go from 1.34 s to 0.76 s. The loop copy helpers that `unroll` used are in `mirl.opt.region` (#1104).
- `refusal.Error.unmade` refuses an instruction the build cannot make. It names the instruction, its place and the target's reason, plus the masc requirement a build would have to meet, if any. The atomics and wide legalisations refuse with it, where they used the untyped `reason` and mach reported `compiler.internal`. Examples are riscv with Zaamo alone, x86-64's two-word compare and exchange without cx16, and rv32 64-bit atomics without Zacas. `capability.required` reads a condition's requirement, and `wide.unpaired` returns an `Unpaired` (#1121).

### Changed

- The vectoriser's search filters on two tests of a loop's chain, the first and the last, where it tested the needle's first byte alone, so far fewer candidates leave the vector. An exit's condition may combine comparison masks with `and`, `or`, `xor` and `not`, and streams of one array at constant offsets share one origin. mach-bench's `str_search` goes from 1.39x to 0.34x of clang -O3 at x86-64-v3 (#1115).
- A block parameter that every edge passes one value to, or the parameter itself, becomes that value. A constant replaces it on any block. Any other value replaces it only on a join that two or more edges enter, and only when the value is as secret as the parameter. `mirl compile -O` on the repeated-segment input from #1109 takes 3.83e9 instructions at 4000 segments, where it took 383e9, and grows linearly (#1109).
- risc-v and aarch64 share a constant that an instruction forms from the zero register, and each step of a wide constant writes a scratch of its own, so `constants.share` takes both. An operand that is a constant zero in every bit is read from the zero register wherever its row's position admits it. aarch64's `csel` reads `xzr`, and risc-v's mask select forms its constant arm once (#1110).

### Fixed

- The vectoriser draws a search only when its test reads memory the trips step through. #1111's draw fired on nbody's triangular outer loop, which tests only its index. mach-bench's `nbody` is back to 0.19.1's code (#1127).

## [0.19.4] - 2026-12-12

### Changed

- The vectoriser draws a search out of a loop whose trips mostly only test and step, such as a byte search nested in a loop over start positions, and takes it through the early-exit path. mach-bench's `str_search` goes from 9.2x to 0.93x of its baseline (#1093).
- The register allocator orders blocks with each natural loop together from its header on, and the value map settles each loop before the blocks past its exits. The linear scan no longer grows as loops times function size, and compiling mink's `macho/dump` takes 3.7% fewer instructions, all of it in allocation (#1054).
- Release archives are named after their artifact: the executable ships as `mirl-<version>-<target>` and the static library as `libmirl-<version>-<target>`. The artifact keys are `mirl` and `libmirl`, and output paths are unchanged (#1116).

### Fixed

- A value stored whole in pieces (0.19.3, #1083) carries its store's flags on the stores alone. The shift and address arithmetic between them carried the public flag too, and the verifier refused them, so mach failed every optimized build that passed such a value under its own row (#1118).
- The example tools build from dep files, and the test fixtures are masc listings (#1114).

## [0.19.3] - 2026-12-11

### Fixed

- A value that arrives in registers under mach's own row and is stored whole has its pieces written at their offsets, and an integer piece writes only the bytes its members hold. The vectoriser's shape tests run before it straightens a loop, so a loop it can never take keeps its blocks and their order. std's release `.text` on linux-x86_64 is back to 7.17's size (577,695 bytes against 8.1.0's 627,689), and mach-bench's `fib` matches 7.17.1 instruction for instruction (#1083).
- if-conversion walks up from each conversion to the block's one predecessor, so a ladder of selects converts at any depth within the arm bound, and the register scan keeps a select's result out of a register a later copy claims. A three-way compare is branch-free on x86, aarch64 and riscv64, and the cb rows run about 2.5 times faster (#1094).

## [0.19.2] - 2026-12-11

### Added

- `target.assemble.machine_of` is public, so a consumer learns the family that serves an architecture's targets from `families.serving` without assembling one, as mach's `mach info targets` does to list the `--emit` views a target takes (#1095).

## [0.19.1] - 2026-12-11

### Fixed

- A tag or other aggregate wider than mach's own row carries in registers is built in place where a call's result by reference is stored. Before, forwarding read its case and payload out of the stored value, which took it apart word by word into its slot. That made mach 8.0's own binary 41% larger and its builds 20% slower than 7.17's (#1085).
- A local whose address escapes and whose storage `slot.begin` and `slot.end` scope no longer shares its frame storage with spills made while it is in use. A spill into such a slot ended its lifetime for the sharing, so earlier spills took its storage and overwrote it. In mach-quic at release, a `u64` passed by address read back stale (mach#5317) (#1088).
- mirl takes masc `^0.9.2`, whose `register.held_members` is a lookup. Selection asks it for every row it tries for an inline operand, and with masc 0.9.1 that count made mach compile 18% more slowly than with mirl 0.18 (#1086).

## [0.19.0] - 2026-12-11

### Changed

- **Breaking:** mirl takes masc `^0.9.1` and mink `^0.10.4`. masc 0.9 settles a chosen inline register operand at the part of its class an instruction admits, and its register constraint is a class with a range of members (`inline.Registers`). A project that depends on mirl and on masc moves masc to 0.9 with it. `mirl.machine.inline.Error` gains `narrow`, for a value wider than the part of the registers its operand is settled at (#878).

### Fixed

- Inline assembly naming a value in part of the register class that holds it builds. Two cases are covered: a `vec[4, f32]` in an xmm operand under avx, which is held in ymm, and an f32 in a legacy `movss` under avx512f, which is placed in xmm0 to xmm15. Where masc settles the part as a whole low view, such as a 32-bit integer in the 64-bit registers or xmm within ymm, the value is named through that view with no copy. Where the part is a subset of the members, the value is copied into a register of that part around the block, and the allocator holds the block's registers within it (#878).
- A vector of 16-bit elements by value under avx, such as `vec[16, f16]`, is carried in ymm0 as 64-bit lanes where it was refused as not carried in pieces. A vector register's piece of 16 bytes or any wider power of two is that many 64-bit lanes (#878).
- `doc/ir.md` states that `declassify` gives the bits of its type, and that what a register holds past them is no part of the value (#878).

## [0.18.1] - 2026-12-11

### Added

- Atomics of two words on every build that swaps two words: an i64 on riscv32 with Zacas, an i128 on x86-64 with cx16, and an i128 on every aarch64 build. A load is one compare and exchange of zero for zero, so it writes its location and faults on read-only memory, as gcc's and clang's 16-byte atomics do. A store and every read-modify-write loop on the swap from a plain load (`mirl.legal.swaps`). No native wide atomic load is assumed (#1039).
- RISC-V atomics on builds with only part of A. With Zalrsc alone, every read-modify-write is an lr/sc loop, including word add, exchange, and, or, xor, minimum and maximum. With Zaamo and Zacas but no Zalrsc, every byte and halfword operation is an `amocas.w` loop on its aligned word. The atomics legalisation now admits A, Zalrsc, or Zaamo with Zacas (#1039).

- A sibling call in tail position, whose arguments fit the caller's own incoming argument area and whose result is returned unchanged, is a jump on x86-64 (`jmp`), aarch64 (`b`) and riscv (`auipc` with `jalr x0`). The epilogue runs before the jump. The ir marks the call `tail` where the abi legalisation admits it (#1061).

### Changed

- mirl requires mach 8 (`mach = "^8"`). Dependencies are pinned in `mach.toml` by `pin`, as mach 8 reads them, in place of gitlinks, at masc 0.8.2, mink 0.10.3, std 10.8.3, yaml 0.1.1, deflate 0.1.3, zstd 0.1.1 and crypto 0.30.2. mach 7 users keep 0.18.0, since 7.17 skips a release whose range excludes it (mach#5311).

### Fixed

- Taking a set of blocks out of a function costs the set, not the function: `erase_unreached` marks the blocks by epoch, where it built a flag for every block on each call, which made bypassing many blocks quadratic (#1054).

## [0.18.0] - 2026-12-11

### Added

- Loops that leave early on a lanewise test vectorise. The vector loop computes each exit's comparison lanewise after its loads, and where any lane takes an exit it stores nothing of that vector and finishes in the scalar loop from that vector's first trip. A loop vectorises this way only where every load lies in a global holding every trip's bytes, so a loop through an unknown pointer stays scalar. A global declaration now states its definition's type, so a non-weak, non-TLS, unsectioned `ext var` counts as there to read, and LICM may hoist a constant-offset load inside one out of a loop. An `extract` reads through the `insert`s that built its aggregate, and a constant factor that fits the narrow lane forms a widening product (#985).

### Changed

- **Breaking:** a module's target statement states the extensions its build adds (`ext: [...]`), and a module whose statement names extensions other than its build's is refused. `mirl compile` on an emitted module now selects for the extensions it was built with (#1010).
- On x86, a float or vector zero is made in its register (`xorps`/`pxor`), and shared and hoisted like any other constant, where it was loaded from a pooled constant. A rotate by width less one is a rotate by one the other way (#1015, #1064).
- The constants pass drops a copy of a constant's register, so a widening product's sign extension of a splat hoists out of its loop on every register target (#1029).
- The compiler range admits mach 8: `mach = ">=7.17.0, <9"`.

### Fixed

- Loop jamming refuses an inner loop with an early exit. Since early-exit loops count as counted loops, jamming fused one and the fused loop stored what the source never stores. No release carried this (#1070).
- Threading a `cbr` edge past slot markers puts the edge through a block of its own, where it moved the markers onto the other edge's path (#830).

## [0.17.0] - 2026-12-11

### Added

- Each abi row gains an internal row in the new `mach` role, the convention mach-made code uses to call mach-made code, spelled `<abi>.mach` (`fun[sysv64.mach](...)`). One data-driven classifier places values: up to the row's spread of words travel in registers of their words' kinds (a tag's discriminant and payload included), each float takes its own float register, narrow integers extend as declared, and anything larger goes whole on the stack or by reference. Rows exist for sysv64, win64, the three aarch64 abis, all seven riscv rows and wasm basic. arm64ec and spirv have none. An entry between the two conventions is elided where both place the signature the same way. A call reserves its callee row's home space, and the verifier refuses a foreign-naming function under the role (#1013).
- Named forms (`mirl.ir.form`): a pattern of opcodes read from a root and its operands, which a target may compute whole. Capability rows are keyed by (opcode, form), selection rules match a form's parts, and a target states the scalar forms it computes as rows that are checked against its rules when its basis opens (#1024).

### Changed

- **Breaking:** `vsplat`, `atomic.sub`, `ext.low.u`, `ext.high.u`, `ext.low.s` and `ext.high.s` are removed as opcodes. They are the named forms `vbuild` of one value, `atomic.add` of a `neg`, and `ext.u`/`ext.s` of a half `vshuffle`. Every target's output is unchanged, except that two atomic subtracts sharing one negation on aarch64 and riscv take one extra instruction. `rotl`, `rotr` and the `mul.ext` family stay opcodes (#1024).
- **Breaking:** address significance is owned by masc's builder. mirl states it with `build.signify` and `build.addressed` before finish, so listings restate it exactly. Requires masc ^0.8.0 and mink ^0.10.0 (#1062).

### Fixed

- On COFF a moved weak symbol's default stayed address-significant, so an only-called function was never folded (#1062).
- On aarch64 ELF the `$d`/`$x` mapping symbols were marked address-significant (#1062).
- wasm seeded every result of a call to a secret function as secret, overriding the callee's declared public results, so the constant-time check refused correct code (#1013).

## [0.16.0] - 2026-12-10

### Added

- Every atomic selects at every ordering on every target, and a build that cannot carry one refuses it by name (#1025).
- A linkage states which code may name its symbol, `#[naming(program)]` or `#[naming(unit)]`, with `foreign` the default. A new `prune` pass erases unit functions nothing references, and the inliner expands a unit function at its one reference (#795).
- aarch64 pairs adjacent loads and stores into `ldp`/`stp`, packed copy steps move two vectors a trip, and a copy of known length gets a constant trip count on targets with no copy instruction (#1044).
- aarch64 add, subtract and compare take a shifted 12-bit immediate (#1034), stores take a register offset, and branches read a compare's flags directly (#994).
- A call is handed the slot a by-reference argument dies in, with no copy, when nothing reads the slot after the call on any path (#1043).
- Dead-code removal drops an unread load of a frame slot's bytes (#1042).
- Constants built from constants are shared and hoisted (#1041).

### Changed

- Breaking: `gt` and `ge` (integer and float) and the float compares that are the `not` of a kept one are removed, folded into `lt`, `le` and the kept compares with operands exchanged (#1024).
- Breaking: the wasm `threads` refusal is gone, since every atomic now selects (#1025).
- Lone-branch blocks are spliced into their predecessor, vector accesses state the alignment their base and offsets prove, and a load read only by an integer compare becomes its memory operand (#1002).
- A symbol's stepped constant offsets fold into one, and aarch64 shares symbol addresses (#989).
- An accumulator chain is regrouped so its parameter combines last (#1028), and aarch64 vector shifts by a known count use the immediate form (#1030).
- x86: a rotate by one takes the short D1/D0 form, a ymm zero is `vpxor xmm`, and fill bytes go straight into eax. Requires masc ^0.7.1 (#1049, #999).

### Fixed

- wasm numbered function symbols by function index, so after an erased function every call and address named the wrong symbol, refused or silently mislinked. Symbols are now numbered over the functions the object holds (#1057).

## [0.15.0] - 2026-12-10

### Added

- Unroll and jam (`jam`, between loop-invariant motion and vectorise): two trips of an outer loop around one counted loop run together, so each element the inner loop stores is loaded and stored once per two trips. Float order is kept. f32_matmul against `cc -O3` went from 1.30x to 1.02x at baseline and from 1.43x to 1.08x at x86-64-v3 (#981).
- Product-sum reductions and widening-multiply halves: `mul.ext.low/high.{u,s}` and `mul.sum.{u,s}`, selected as `pmaddwd`/`vpmaddwd` and even/odd `pmuldq` on x86, `smull2`/`smlal(2)` and `sdot`/`udot` on aarch64, and `vwmul`/`vwmacc` on riscv V. A counter truncated before a multiply vectorises as a narrow ramp. i32_madd at x86-64-v3 went from about 1.8x of C to 0.94x (#997).
- Literals whose bytes say what they are go into the formats' mergeable sections (ELF `.rodata.strN`/`.cstN`, Mach-O `__cstring`/`__literalN`, COFF select-any), so a link keeps one copy of equal literals across modules, and ELF merges tails. mach's release binary is 264 KB smaller (#996).
- Tail duplication: a block a lone unconditional jump reaches, up to `Isa.tail` instructions through its run of jumps, is copied in place of the jump in optimised code. tag_dispatch went from 1.22x of C to 1.11x (#983).
- doc/ir.md classifies every opcode family as source (a front end writes it) or lowered (only mirl's passes make it), and states the rule for adding an opcode (#1021).

### Changed

- The address form is factored out of the selection rules: each target states its address forms as a table, and the engine combines every memory rule with every form. x86 has 16 forms, aarch64 8 with pre- and post-index write-back, riscv64 base plus imm12, and wasm folds a constant offset into the memarg. x86's rules file went from 5657 to 3714 lines with #982's folds included (#1007).
- x86 folds a single-use load into the operation that reads it (legacy SSE only at a stated 16-byte alignment, VEX at any), unties VEX forms, commutes two-address forms and forms three-part `lea` (#982).
- The text form writes each attribute on its own line above what it marks. The parser reads both layouts (#1020).
- A difference of a constant is canonicalised to a sum of its negation, so offset folding sees one form (#988).
- Builds against masc 0.7.0 and mink 0.9.0. A vector constant is shared and re-formed only under the configuration state it was made in, read from masc's `held` registers, so riscv V shares `vmv.v.i` across blocks (#1017).

### Fixed

- riscv V: the configuration pass carries the state a block starts in from its predecessors, and a preheader sets a loop's state once, where `vsetivli` was re-issued inside loops and peeled trips (#995).

## [0.14.0] - 2026-12-10

### Added

- The `recurse` pass rewrites recursion: a self call whose result is returned becomes a loop, a self call combined by integer `add`, `mul`, `and`, `or` or `xor` becomes a loop carrying an accumulator, and a remaining self call is expanded into itself up to two levels. Mutual recursion, calls through a pointer, replaceable functions, constant-time functions and float, vector or secret combines are left alone (#749).
- AVX2 integer reductions at 8 to 64 bits, with a fallback to a narrower unit for a reduction that can't fill the widest one. The widening products `mul.ext.u` and `mul.ext.s` are new IR ops, with rows for x86 `pmuludq`/`pmuldq` and their VEX forms, aarch64 `umull`/`smull` and riscv V `vwmulu`/`vwmul`. A lanewise operation may read the loop index, which turns a counter-weighted loop into `vpmuldq` when the index fits in 32 bits (#978).
- A wide vector loop runs its rest at each narrower unit of the target's chain before the scalar loop, for the vectoriser and for copy and fill lowering alike. The chain is target data (`narrower_for`). Fills, copies that may run in either order and lanewise loops over disjoint objects end with one overlapping vector instead of a scalar tail (#984).
- A defined global at or above a target's threshold is placed at the widest vector unit the build selects. x86 states 32 bytes. A global marked `literal` (`#[literal]` in the text form) keeps exactly its own alignment (#980).
- A vector unit states its zero idiom as target data: neon `movi`, riscv V `vmv.v.i`, x86 `xorps`/`vpxor` (#986).

### Changed

- mirl builds on mink 0.8.0 and masc 0.6.0. A consumer pinning mirl pins those with it.
- A whole-slot zero fill counts as a store of zero, so a zeroed local vector is promoted to a register instead of being reloaded before every store (#986).
- A vectorised fill over a run with a constant start and bound gets a constant length, so it lowers to the target's fill instruction (`rep stosb` on x86). A copy keeps its computed length (#979).
- x86 selection folds an unrolled index's constant step into extending loads, byte-indexed addresses, stores, atomics and `lea` (#977).
- aarch64 materialises zero as one `movz` and all ones as one `movn`, and drops an address plus a zero offset (#986).

### Fixed

- A fill whose length is near 2^64, from a loop that never runs or an explicit negative length, hung the compiler (#979).
- The vectoriser gave a loop-index lane the flags of the load made before it, so a counter-weighted loop over a `#[public]` load left an invalid module under `--verify` (#1001).

## [0.13.0] - 2026-12-10

### Added

- Identical code folding support: every object states address significance. Each symbol is marked significant except section symbols and functions that are only ever called directly. Functions run at start-up, named by inline assembly, or paired by an arm64ec bridge stay significant. The `entered` analysis records functions whose address is taken as a value, so a linker folds called-only functions on every format (#231).
- Indirect branch landings under BTI and IBT. A `landing` record names the jumps, entries and guards, `entered` finds what an indirect branch may reach, and the object states the GNU property through masc (#415).
- `rotl` and `rotr` opcodes, recognised from shift-or pairs where the target rotates natively (#756).
- A frame slot as an address base, so an indexed access to a local is one address form on x86 (`[rsp + rax - 72]`), falling back to a separate address when the offset doesn't fit. aarch64 and riscv have no such form and don't opt in (#750).
- Widening sums and counts vectorise: the `ext.low`, `ext.high` and `ext.sum` forms, staged extension through halves, and unsigned compares from signed ones with flipped sign bits. Forms per target are `psadbw` and `punpck` on x86, `uaddlp` and `ushll` on aarch64, `vzext` on riscv V, and `extadd_pairwise` on wasm (#755).
- Counted loops are pair-unrolled, and the new `strength` pass reduces stride products (#757).
- The `narrow-globals` pass carries a narrow module value read through memory at 32 bits on vulkan-spirv without Int8 or Int16. The new error `exposed` names a narrow value the target can't carry (#753).
- The corpus validates every SPIR-V object and module it writes with spirv-val (#971).

### Changed

- mirl builds on mink 0.7.0 and masc 0.5.0. A consumer pinning mirl pins those with it.
- Constants are shared within a function and rematerialised rather than spilled. Register copies are pseudo-instructions. `Arithmetic.swap` swaps narrow integers natively on riscv (#758, #962).
- A physical pointer step stays in pointer form (#930).

### Fixed

- A SPIR-V resource variable without a descriptor set and binding is refused (`Rule.unbound`), where it reached the module unbound (#972).
- On x86-64 a displacement in [2^31, 2^32) was accepted by selection and refused by masc. The address check now takes the target's address width (#750).
- Under AVX a 16-byte rule copying into an xmm scratch failed with "the set states no move for a pair" (#755).

## [0.12.0] - 2026-12-10

### Added

- `mirl.opt.coalesce` (pass key `coalesce`) combines adjacent narrow loads that an `or` of shifted, zero-extended pieces assembles into one 16, 32 or 64-bit value into one wide load, with a byte swap for the mirrored order. It takes a misaligned wide load only where the target's address model carries one out and its hardware loads such an integer at any byte address as one access, and an aligned one everywhere. A target states both through the new `Capabilities.bytes` (`unaligned` and `swap`, each `none` or offered under a condition): x86-64 and aarch64 always, riscv under Zicclsm and under Zbb or Zbkb, wasm unaligned only. A write or ordered access between the loads keeps them narrow, and constant-time functions are skipped. Breaking: a target's `Capabilities` states `bytes` (#954).
- The x86 selector takes `shlx`, `shrx` and `sarx` for variable shifts where BMI2 is in the target, so a shift no longer pins `rcx`, and `blsr`, `blsi`, `blsmsk` and `andn` for their patterns where BMI1 is. `sarx` and the three `bls` forms are not data-independent in timing, so constant-time functions keep the base forms. `test/run.py` reads `# emits:` and `# never:` header lines that check a listing's mnemonics (#958).

### Fixed

- Loop invariant motion moves a read-only load past the header when a load already chosen to move reads every byte it reads at an alignment that holds of it, so a load unrolling copied after a mid-loop exit test leaves the loop with the copy in the header, where it stayed and reloaded on every trip (#953).
- A soft constant-time function returning a secret 128-bit value compiles for win64 at `x86-64-v3` and `x86-64-v4`, where the placed vectors pass refused it. A ymm register copy is `vmovdqa`, which Intel's data-independent timing list names, where `vmovaps` kept a constant-time function on an AVX build from holding any integer vector. The ABI legalisation asks whether a vector crossing a boundary is held whole under the function's constant-time requirement, as the vector legalisation does (#956).
- x86 at an AVX level no longer mixes VEX with legacy SSE or leaves the upper ymm state dirty, which cost up to 147x at `x86-64-v3`. A copy is named at the narrowest register that holds the value, so a 128-bit vector copies as xmm. A new `encode` stage rewrites each instruction to the first encoding the build admits from the set's table (`Isa.encodings`, 578 SSE rows to their VEX forms on x86), never to a weaker timing class in a constant-time function. A new `clean` stage writes the set's cleaning row (`Isa.cleaning`, `vzeroupper` on x86) before a call, a return, a jump out of the function or a legacy SSE row with no VEX form wherever the state may be dirty, and never where it would clear a live value. Breaking: an instruction set states `encodings` and `cleaning` (#957).
- At `x86-64-v4` the allocator offers an operand only the registers its row's encoding reaches, as masc states it, so a VEX row is never given ymm16 to ymm31 (#959).

## [0.11.0] - 2026-12-09

### Added

- `mirl.pass.relaxation.members` lists the float relaxations, each with the name a build gives it, and `mirl compile` lists them when it refuses a name `--float-relax` gives (#940).
- A build declares the facts its target's consumer states, as mink 0.6.0 lets a target declare a fact its host offers but cannot state of every module: Vulkan's `scalarBlockLayout` and `maintenance8`. `mirl compile` takes `--fact <name>` once for each, which narrows the module's own target statement as well as one `-t` names, and mink refuses a name the host does not offer or one declared twice. The SPIR-V back end asks mink's `target.states` of the resolved target, which holds a host fact or a declared one, so `maintenance8` is something a build can hold for the first time. Breaking: `assemble_coded` takes the facts as a new last parameter (#944).
- Where the target holds `scalarBlockLayout`, every block and the memory a physical pointer reaches are held to Vulkan's scalar alignment (`mirl.target.layout.Alignment.scalar`): a scalar at its size, a vector at its lane's, an array at its element's and a structure at its strictest member's, with no straddle rule. The physical `Aligned` operand follows it. A layout refused under the base or the extended alignment that the scalar alignment keeps names the fact, noting that a build declaring it for a device that enables it takes the layout as written (#944).
- `VectorRule.bounded` states the narrowest and widest widths the register rule would read from a target's vector registers, for a target that has none (#943).

### Changed

- Breaking: the slot splitting the register and WebAssembly families run after their legalisations is named `resplit`, where it was `placed split`, and `mirl.opt.split.PLACED_SPLIT` and `mirl.pass.rows.PLACED_SPLIT_ROW` are `RESPLIT` and `RESPLIT_ROW` (#940).
- Breaking: Vulkan's block rules are one set in `mirl.target.layout`, which no space lays a type out by: `Block` states the base or the extended alignment and relaxed layout, `block_align` answers the alignment they place a type at and `breaks` the first byte a layout breaks them at, a union aligned as the member it is held as (`held`) and a wide integer as its words (`words`). The SPIR-V block check, the physical pointee check and the physical `Aligned` operand all ask it. std140, std430 and scalar leave `mirl.target.layout.Rules`, which keeps `c` alone (#941).
- Breaking: SPIR-V lays a vector out as the hosts that share its memory do, `VectorRule.bounded` at 128 bits: a vector of 16 bytes or more aligns at 16 and is rounded up to it, and a narrower one aligns at its component, so `{ f32, f32x4 }` places its vector at 16 as x86-64, AArch64 and wasm32 do, where SPIR-V placed it at 4 and the std430 check refused the block. A record holding a vector of 16 bytes or more changes layout on SPIR-V (#943).
- Breaking: every pass reads an instruction's alignment through `mirl.ir.instruction.alignment`, which returns `u64`, in place of seven private copies whose fallbacks no instruction reached. `handover.lent` no longer takes a layout and `handover.stated_align` is gone. Every object the ir corpus emits is unchanged (#942).
- A layout refusal says where the layout holds a value and where the rules place it, `holds a value at byte 12 that std430 places at byte 16`. A refusal of mink's or masc's is carried whole in `assemble.Error.refused` and written in their words with the place and choices they name. A pointer slot the legalisation cannot take out of memory is refused naming the variable it holds (#944).
- mink is pinned at 0.6.0 and masc at 0.4.0 (#944).

### Fixed

- An access through a PhysicalStorageBuffer pointer states `Aligned` at the alignment Vulkan's block rules place its type at, where it stated the data layout's, so every vector access said its lane's alignment (`Aligned 4` for an `f32x4`) and drivers split it into scalar accesses (#939).
- A physical access states the larger of its own `align:` and the block rules' alignment, where it read no `align:`, so a front end that knows an address is more aligned raises the operand and one that states less does not lower it. A logical access states no `Aligned` (#942).
- The block check checks a union as the member it is held as and a wide integer's words at their stride, where it accepted a union whose held structure breaks the rules and an `i128` in a std140 uniform block, both of which spirv-val refuses. A union held as a vector takes relaxed layout's lane alignment (#941).
- The memory analysis gives no extent for an access through a pointer with no address, where an optimised SPIR-V build that left a logical pointer in a slot was refused in the effects pass before the pointer-slot legalisation could take it out or say why. Promotion tries a slot again once another's promotion frees its address, so which slots are taken out no longer depends on their order (#944).

## [0.10.1] - 2026-12-07

### Fixed

- The float truncation legalisation chooses a conversion's result by the one condition that the value converts, the conversion where it holds and the saturated integer where it does not, as the SPIR-V emitter's form did before 0.10.0. The form 0.10.0 made, a select for each bound laid over the conversion, gave the same values and measured 7% slower in a loop of conversions on an NVIDIA driver, 2% in a hash that converts twice a round (#933).

## [0.10.0] - 2026-12-07

### Added

- A target states the memory each address space reaches, `Space.memory`, and the memory analysis answers that two addresses in spaces of different memories never alias, whatever their bases, where a root against any other base may. SPIR-V states its classes: UniformConstant, Input, Output, Workgroup, Private, Function and PushConstant are each a memory of their own, and Uniform, StorageBuffer, Image and PhysicalStorageBuffer are one, since a buffer bound as a block is also reached by its address. A target that states none states one memory for all its spaces, as every other target does, and its output is unchanged (#913).
- A target states what a call's passing of a pointer into each address space costs, `Space.passing`: free, a requirement the build's selection must hold, or refused, stated for a whole object or a parameter passed on and for any other pointer apart (`mirl.target.capability.Passing`, read through `mirl.target.layout.passed`). SPIR-V states its classes there and its judgement of a call's pointer argument reads them in place of its own list: a whole UniformConstant, Function, Private or Workgroup variable or a parameter passes free and part of one is refused, part of a Workgroup variable needs VariablePointers, any StorageBuffer pointer VariablePointersStorageBuffer, and a PhysicalStorageBuffer pointer passes free. Every register and wasm target states free for every pointer (#917).
- An access flag `coherent` (`Flags.coherent`, `#[coherent]` in the text form) states that a load, store, copy or fill is not private to the agent that makes it. It orders nothing and keeps nothing, so every pass treats the access as before, and every pass that makes accesses out of one gives them the flag. SPIR-V under the Vulkan memory model gives a flagged access `NonPrivatePointer` with `MakePointerAvailable` or `MakePointerVisible` at the QueueFamily scope, beside `Aligned` through a physical pointer. Under GLSL450 a flagged access through a physical pointer goes by way of a structure of one member decorated `Coherent`, and one through a logical pointer decorates the storage buffer variable it reaches `Coherent`. Every other target's output is unchanged (#922).
- A target states what its conversion of a float to an integer gives past the integer's bounds and for a nan, `Arithmetic.truncation`: `saturates`, as the ir does, or `undefined`. The float truncation legalisation (`mirl.legal.truncation.TRUNCATION`), which every family runs right after the helpers, states the saturation in the ir where it is `undefined`, so the optimisations after it fold a bound a constant decides and share what two conversions of one value make. x86-64, AArch64, RISC-V and WebAssembly state `saturates`, and SPIR-V `undefined` (#912).
- A target op's row answers whether it may stand as a `target.op`, `mirl.target.capability.row_value`, read from masc's `effect.Purity` alone: only a row its set states pure is a value, and a row its set states nothing of is not. `mirl.target.capability.row_declaration` answers what a front end declares of a target op of a row: a `target.op` for a value, a `target.op.memory` of the reads and writes the row's accesses state for a row that is no value, accesses memory, orders nothing and transfers no control, and a `target.op.memory` that reads and writes for every other row, since a `target.op.memory` is never removed, merged or moved and what it declares only orders the accesses around it (#921).

### Changed

- The inliner expands a call that passes pointers where each is free to pass by the row of its address space, where it expanded no call passing a pointer on a target of logical addressing. On SPIR-V a call passing a whole Function, Private, Workgroup or UniformConstant variable, a parameter of the caller or a PhysicalStorageBuffer pointer is expanded by the size rule as any other call is, and a call whose passing needs a capability or is refused stays a call, so no module is accepted, refused or given a capability by whether the inliner ran. Every other target's output is unchanged (#917).
- SPIR-V writes `OpConvertFToS` and `OpConvertFToU` alone, where the emitter wrapped every conversion in four compares, an and and four selects after every pass. An unsigned conversion makes no compare or select for its lower bound beyond the one that decides whether the value converts (#912).
- Every family runs the multiply forms and the shift bounding ahead of its optimisations of legal ir, so the bounds of shifts of one count are shared and a bound a constant decides is folded, and runs the shift bounding again after them, which marks the shifts they made. The constant pool runs after the multiply forms (#912).
- `split` takes apart a slot that a whole load, store, fill or copy reaches beside loads and stores of its members, where it left every such slot whole. The slot is taken apart by its type: a whole load becomes a load of each piece built into the value by `insert`, a whole store a store of each piece taken out by `extract`, a fill of zero a zero store of each piece, and a copy a load and a store of each piece, the other address stepped to it by `ptr.member` and `ptr.index` on a logical target and by its offset on a physical one. A piece that is no scalar, pointer or vector, as an array no access reaches, is filled or copied as bytes, so promotion then takes the members out of memory. A whole load or store is taken apart only where its bytes are moved in word moves, and a part only fills and copies reach is one piece of its bytes where a copy of it is one bulk operation, by the bound the legalisations that move bytes through memory read (`mirl.legal.moves`), so a large record copied or loaded whole stays one bulk move. A slot is left whole where a fill or a copy in reaches a member whose type holds no bit of some byte while a load of one part reads it at another type, as an `i1` read as an `i8`. The register and WebAssembly families' run of the pass after their legalisations is its own optimisation, `placed split`, which takes apart only a slot whose every access is a load or a store of one part, as `split` did before. So that a parameter read at one member still costs one load, the abi legalisation reads a member taken out of a parameter rebuilt from memory by `extract` as a load of that member alone, as secret as the value it replaces and stated public where the declaration states its bytes public, and the aggregates legalisation loads from the slot it reads a placed value through only the leaves something reads. Every access a split makes of a coherent one is coherent (#920).
- Breaking: the verifier refuses a `target.op` whose row is no value, where it refused only one not declaring the memory its row accesses, so one naming a barrier, a group operation or a clock read, which passes were free to remove, hoist or merge, is refused. It also refuses a target op declaring less than reads and writes where `row_declaration` answers `opaque`, as an atomic load declaring only its read or an OpArrayLength declaring only `reads` (#921).

### Fixed

- The narrow legalisation keeps a fill's byte at 8 bits where the build carries 8-bit integers in a wider width, as SPIR-V does without Int8. It widened the byte with every other value of the width, which the fill's row refuses, so `--verify` refused every such module after `narrow`. A constant byte is the constant at 8 bits, and any other is truncated back as a store's value is (#928).
- The memory analysis locates an access through a pointer with no representation in memory, as every pointer into a logical SPIR-V class is. It followed an offset at the pointer's width and stopped where the pointer has none, so every such access landed at no known base, no pair of them was known to alias or not, and no load was forwarded, no dead store removed and no load hoisted across any write on SPIR-V. Such an address is followed as the position in its object that the layout of its space gives, at 64 bits (#914).

## [0.9.1] - 2026-12-04

### Fixed

- SPIR-V holds the stride a physical pointer is stepped by to std430, as it holds an array's in a storage block. A `ptr.index` across elements whose stride std430 does not keep, as a record of an `f32x4` and an `f32` at stride 20 where std430 places the next at 32, is refused at the step, where the module was emitted with `ArrayStride 20` and addressed every element after the first at the wrong byte. The stride is the one the data layout gives the array the instruction names, so a stride stated on that array is the one stepped by, where the pointee's size was used whatever the array stated. The pointer a step goes through is a pointer type of its own for each stride, and a physical pointer nothing steps carries no `ArrayStride` (#908).
- SPIR-V lowers a step through a physical pointer across elements of no size to the address it takes, where it emitted an `OpPtrAccessChain` through a pointer type with no `ArrayStride`, which Vulkan's validation refuses (#908).

## [0.9.0] - 2026-12-03

### Added

- A run-time array type, `Kind.runtime` and `Shape.runtime`: an element type and an optional stride but no count, spelled `[]T` or `[stride S]T` in the text format. It lays out as an array of no elements, `ptr.index` reaches its elements, and `table.unsized` says whether a type holds one. The verifier refuses one anywhere but a structure's last member and in a defined global with an initial value (rule 2), and as an operand, result or stack slot (rule 8). SPIR-V lowers it to `OpTypeRuntimeArray`, decorated with `ArrayStride` in a block, and a debug array of count 0 describes it (#904).

### Changed

- Breaking: an array of count 0 is only ever an empty array. SPIR-V no longer lowers one to `OpTypeRuntimeArray` as the last member of a block, and refuses it, since `OpTypeArray` needs a length of at least 1. A front end that spelled a run-time array as a count-0 array names the run-time array type instead (#904).

## [0.8.0] - 2026-12-01

### Added

- x86-64 selects `fmin`, `fmax`, `fminnum` and `fmaxnum` of binary32 and binary64, which it refused at selection before. Each is one branchless SSE2 sequence (`mirl.target.register.x86.bound`): `minss` or `maxss` (`sd`) of the operands, corrected by `cmpss` or `cmpsd` masks for equal operands of two zero signs, for an unordered pair under `fmin` and `fmax`, and for a NaN second operand under `fminnum` and `fmaxnum`. A vector of them goes lane by lane (#900).
- wasm32 computes `fminnum` and `fmaxnum`, which it refused before: each NaN operand replaced by the other with `select`, then `f32.min` or `f32.max` (`f64`) (#900).

### Changed

- `doc/ir.md` states that the float results it gives are exact on the CPU targets, and that on SPIR-V each float operation carries the precision the environment gives the instruction it becomes. The SPIR-V lowering is unchanged (#900).

## [0.7.2] - 2026-11-30

### Fixed

- On SPIR-V a fragment entry point that writes the `FragDepth` built-in did not state `DepthReplacing`, which Vulkan requires (VUID-FragDepth-FragDepth-04216). An entry point whose call tree reaches the Output variable of `FragDepth` now states it, unless its `modes` already do, and `FragDepth` exists in the fragment stage alone, so a vertex or compute stage that reaches it is refused with an interface refusal, as one reaching `FragCoord` is (#896).

## [0.7.1] - 2026-11-29

### Changed

- Requires mink `^0.4.0` and masc `^0.2.5`, and builds against mink 0.4.0 and masc 0.2.5, where 0.7.0 required mink `^0.3.0` and masc `^0.2.4` (#892).

## [0.7.0] - 2026-11-28

### Added

- Breaking: a target declares what its `unreachable` does, in `mirl.target.capability.Capabilities.unreachable`: `unstated`, `traps` or `undefined`. Every family in the tree states it. x86, aarch64, riscv and wasm trap, and SPIR-V is undefined, since the SPIR-V specification states that `OpUnreachable` is undefined behaviour if executed. A target that leaves it unstated is refused as incomplete, and `mirl.target.capability.traps` is the one accessor, refusing `unstated`. A `Capabilities` literal states the field. `doc/ir.md` says `unreachable` traps where the target declares it does (#886, #888).

### Changed

- On SPIR-V the division legalisation no longer tests for a zero divisor and branches to `unreachable`, which was undefined behaviour either way. mirl emits the division as it stands, untested, and SPIR-V does not define it for a zero divisor or for the signed overflow (#886, #888).

### Fixed

- On SPIR-V without Int8 or Int16, a narrow value carried in a wider one was used as an array index, a pointer offset, a copy or fill length, or a switch selector without being made exact, so a `u8` index of a value over 255 addressed the wrong element. Each is now made exact first, an index or offset sign-extended and a length or selector zero-extended. `doc/ir.md` states that an index and an offset are read signed at their own width and that a front end widens an unsigned one (#884).

## [0.6.0] - 2026-11-28

### Changed

#### Dependencies and the library contract

- The manifest requires mink `^0.3.0` and masc `^0.2.4`, and mirl builds against mink 0.3.0 and masc 0.2.4.
- Breaking: the stale-read rule of the constant-time checks is one schedule row, `fresh`, placed where each family's body is final: last for the register family and just ahead of the structurizer for wasm. `mirl.ct.fresh` returns `res[opt[Stale], A.Error]` in place of `res[opt[Error], A.Error]`, `mirl.ct.Error` and `mirl.target.wasm.error.Error` lose their `stale` variants, and `mirl.pass.refusal.Error` gains `stale: mirl.ct.Stale`, so a stale frame is refused by the schedule as `refusal.Error.stale` (#871).

#### What the optimizer does to code

- vectorise and fold run inside constant-time functions where the proof still holds. vectorise takes only its loop forms there, never the bulk form, and only a loop whose every branch reads public values, judged per target from the target's own timing rows. On aarch64 the vector reductions that read lane 0 now do so with `umov`, which the architecture lists as data-independent, where `fmov` is not (#850).
- A store no read reaches is removed across blocks for a slot whose address never escapes, bounded by the slot's lifetime, where dead store removal looked within a block (#818).
- A `declassify` outside a constant-time function is a plain copy and leaves no self-copy (#836).
- The structurizer states and checks, in every build, that it keeps every frame access a constant-time function makes, and refuses a dropped or added one (#871).

### Fixed

- On aarch64 `unreachable` lowers to `udf`, which ends execution, where `brk` let the constant-time walk follow a fallthrough out of every trap block and refuse valid functions. A tripped check on aarch64 now raises an illegal-instruction signal where it raised a trap signal (#870).
- On wasm a constant-time function with an early `ret` inside a loop is no longer refused as reading a slot no store reaches. The stale-read rule ran on the structured body, whose dispatch block holds a path no run takes (#871).
- Every same-size vector bitcast selects on x86 and aarch64, where some were refused at selection, such as a function taking `f32x16` by value under avx2 (#860).
- The allocator's dropped vector has one owner, the allocation pass, which sizes the dropped copies (#847).

## [0.5.1] - 2026-11-28

### Added

- mirl builds for `wasi-wasm32`, and a release carries the static library for it as `mirl-<version>-wasi-wasm32.tar.gz`. The cli and the opcode generator stay on the six hosted targets (#851).

### Changed

- The manifest requires masc `^0.2.3`, and mirl builds against masc 0.2.3.

### Fixed

- On x86-64 a scalar float held in a stack slot and then written to lane 0 of a float vector no longer comes out with the vector's other lanes zeroed. masc's table stated register-to-register `movss` and `movsd` as writing their whole destination, so the allocator could place the reload feeding the insert in the live vector's register. masc 0.2.3 states them as keeping the upper lanes. Every earlier mirl release has the defect, and 0.5.0 reached it in more code because it keeps more values live across calls (briar-systems/masc#723).
- A legalisation that changes a value's type, the carried widths of `narrow` and the f16 encodings of `half`, now changes the debug records that read the value with it, through `mirl.ir.body.retype`. A record left reading a value through an expression made for its old type made `-O --verify` refuse a valid SPIR-V program with an internal error. Generated code was never wrong (#853).

## [0.5.0] - 2026-11-27

### Added

- `mirl.machine.lifetime` checks a machine function's slot markers: they alternate on every path, and every instruction that names a marked slot, or reaches it through a register that surely holds its address, stands inside the slot's lifetime. `mirl.machine.verify.storage` runs it (#838).
- `mirl.ir.module.secret_in` is the one question a pass asks of a secret mark: the mark says secret and the function requires constant time (briar-systems/mach#5071).
- `mirl.legal.handover` gains `lent`, `stands_until`, `stands_across`, `own_before`, `unwritten`, `stored` and `stored_whole`, so the abi legalisation and the inliner judge a value handed over, in either direction, by one rule (#811, #829). `mirl.legal.overlap.writers` lists the writers of a contained slot (#829).
- `mirl.pass.analysis.MOVES` and `GATHERS` name the analyses an instruction move and a preheader gather keep (#822).
- `mirl.machine.pseudo.copies` says which pseudo-instructions are copies, and `mirl.base.slice.reset` sizes a vector to a length, clearing it first (#805, #838).

### Changed

#### The library contract

- Breaking: a use entry is a `mirl.ir.value.Use`, the instruction and the operand (`edge = OPERAND`) or edge argument that names the value, and a predecessor entry is a `mirl.ir.block.Predecessor`, the instruction and the edge. `BlockData.predecessors` holds `Predecessor`, `mirl.ir.body.uses` answers `Slice[Use]`, use lists live in their own pool `Body.uses`, and `mirl.ir.module.Error` gains `listed` and `preceded` (#844).
- Breaking: `mirl.ir.cfg.flow` takes each block's gen and kill as lists and answers each block's live sets as ascending lists. `Sets` is replaced by `Problem` and `Work`, and `backward` and `forward` take a work, a problem and the output lists and can fail on allocation. `mirl.pass.analysis.live.compute` no longer takes dominance (#801).
- Breaking: the facts of which slots escape, move and are touched are their own analysis, `mirl.pass.analysis.ADDRESSES` (`slots.Addresses`, `addresses_of`), and the analyses after it renumber with their `OF_` sets. `slots.compute`, `slots.of` and `memory.make` take the addresses, and `escaped`, `moved` and `touched` read them, answering yes for an instruction past what they cover. `slots.readable` and `slots.secret` are removed (#822, #826).
- Breaking: `mirl.machine.frame.share.share` takes whether the function requires constant time, and `mirl.machine.verify.function` takes whether the function's markers still state its slots' storage (#805, #838).

#### IR a front end builds, and the verifier

- Breaking: the verifier refuses a use of a marked slot's address where the slot may not be begun on some path, not yet begun or already ended. The uses checked are an operand of an instruction that reads or writes memory and a return, of the alloca or of any value derived from its address. Forming an address above the begin stays legal, and an access of no bytes counts as an access. `--verify` also checks the machine form from selection until frame sharing, and a refusal from a machine step names the step and the fact (#838).
- Use and predecessor lists are kept consistent by construction. Taking an entry out updates the one entry it moves through its own back-pointer, every build checks the entries an edit touches, and an inconsistent list refuses the compile with `listed` or `preceded` where it went on with wrong positions. The verifier checks that every entry is named back by its operand or edge and the other way round (#844).

#### What the optimizer does to code

- A `^` (secret) value is optimized as any other value outside a function that requires constant time. Marks, access statements, kept stores, `$zeroize` and the call contract are unchanged, and inside constant-time functions nothing changes. A public value that takes a secret one's place, as a fold of `xor(x, x)` does, lowers the secrecy of what it feeds, and a secret division outside constant time runs the target's divide (briar-systems/mach#5071).
- Frame slots of different sizes that are never live together share one storage outside constant-time functions. Slots are taken largest first, so a group never grows. A constant-time function keeps its rule of one size, one secrecy and the same public bytes, and its code is unchanged (#805).
- The slots the abi legalisation makes for one call are begun and ended inside the call's block, so they are live only for that call and share frame storage with other slots. A by-value stack argument is copied once, straight from the memory it was loaded from into the outgoing area, wherever that memory is proven unchanged until the call, including across blocks (#829).
- An expanded call hands its aggregate arguments and results over as the call does. An argument the callee only reads is read in place, one it may write is copied once with a `mem.copy`, and a result stored into memory the callee may name is copied out once at each return, where each crossed a block edge word by word. A release build of mach has 89% fewer word moves (#811).
- Store-to-load forwarding crosses block edges. A constant stored on every edge into a join reaches a load there, differing constants become a parameter of the join, a load leaves its bytes known like a store, a compare against a constant refines a value across that branch's edge, and a `mem.copy` between frame slots carries what its source held. Bypass and jump threading move slot markers out of the way, so the test of a case an expanded call's returns stored is threaded to the arm each return decides (#812, #823).
- On wasm the globals that name one section share one data segment, so the link keeps or drops them together as it does a section on ELF, COFF and Mach-O. A global that names no section keeps a segment of its own (#814).

#### Compile time

- The liveness the allocator, frame sharing, the slots analysis and hoisting read is solved fact by fact over lists, where every function filled tables of blocks by values. Its time follows the input and the solution, not the square of the function (#801).
- LICM keeps the ranges, the addresses and the memory analysis across the loops it edits, so a large function no longer solves the slots analysis again after every loop. A release build of mach takes about 3.5% fewer instructions (#822).

### Fixed

- Taking an instruction or an edge out that names one value in several operands or arguments, as the wide legalisation's split edges do, no longer leaves stale positions in the value's use list, which could stop a compile with an internal error under `--verify`, as in a constant-time 128-bit accumulator (#835).
- mirl builds again for a host whose `usize` is 32 bits, such as mach built for wasm32-wasi, where a wasm data segment offset was converted to `usize` before being passed as the `u64` it is (#841).
## [0.4.0] - 2026-11-27

### Added

- `mirl.ir.opcode.table.named` answers an operation's name with its opcode, read from the table's own row names, and the text parser looks an operation up through it (#788).
- `mirl.target.steps` is the one owner of the walk from an address to what it is formed from and of how far each step moves it (`past`, `from`, `former`, `root_of`, `moved_by`, `formed`, `add`, `gap`, `wrap`, `element_offset`), and `mirl.target.layout.address` answers a space's address size, none for a pointer with no representation in memory. `layout.pointer` reads it, with the same answers and errors as before (#803).
- `mirl.legal.handover` holds the rule by which a call's aggregate result is built in place, which the abi legalisation and the inliner both judge by (#794).
- `mirl.ir.cfg.rounds` visits the changed nodes of a graph in the order rounds over a block order would, and `mirl.ir.cfg.flow.forward` is the forward mirror of `flow.backward` (#793).
- `mirl.pass.analysis.memory.contained` says whether an access at a constant offset inside a global the module defines cannot fault (#784).

### Changed

#### Dependencies and the library contract

- The manifest requires mink `^0.2.0`, and mirl builds against mink 0.2.0 and masc 0.2.2.
- Breaking: `mirl.machine.alloc.remade.of` takes an allocator first, for its worklist, and replaces what `out` held in place of appending to it (#793).
- Breaking: `mirl.ct.global.secret_at` and `of_secret` are replaced by `reads_secret`, which takes the read's type and sizes the global in the space of the address that reaches it. `mirl.ct.global.size` is no longer public, and `mirl.ct.global.Reach` gains a `space` field (#803).
- Breaking: `mirl.legal.overlap.root_of` moves to `mirl.target.steps.root_of` (#803).
- Breaking: `mirl.machine.inline.Inline` has no `reads` field, since an asm block states no read beyond its operands (#782).
- Breaking: `mirl.pass.analysis.memory.Place` gains `starts`, the least and greatest offset the access may start at (#784).

#### IR a front end builds, and the verifier

- Breaking: an address's offsets are read as the machine adds them: an offset or index is signed at its own width, and an index times its stride and every sum of steps wraps at the width of the root's pointer. On a target with 32-bit pointers (riscv32, wasm32) this changes what the verifier, the constant-time walk, the slots analysis and the copy-overlap order see for a very large constant index or offset. A read that states no secrecy and reaches a global's secret bytes only once wrapped is now refused with `verify.secret` where it was accepted, and it is refused where it stands in the input, where `--verify` refused it after the address legalisation and blamed that pass. 64-bit targets are unchanged (#803).
- The verifier accepts a read the front end states `#[public]` even where its address reaches a global's secret bytes, taking the statement as the front end's word, and still refuses a read that states nothing and gives a public result. The verdict no longer depends on whether a pass such as `promote` exposed that the address came from the global, and the constant-time walk is unchanged (briar-systems/mach#5054).

#### What the optimizer does to code

- The inliner expands a callee under the small size at every call standing in a loop, where a call stands in a loop when it is inside a loop of its caller or its caller is carried into one. A function is carried when it is called from such a call and is small enough to be copied there, so a chain of small helpers a loop reaches is expanded at every level (#783).
- The inliner measures a callee by what its expansion costs: the size promotion leaves less the slot every return hands back whole and the loads of it only a return reads. The size rule, the cross-module offer and the carried-into-a-loop rule all decide on that measure (#804).
- An expanded call returning an aggregate builds its result in the destination the call's result is stored to, as the abi does for a call, where the result lived in two slots with a whole copy between them. The register and wasm families run `split` and `promote` again after the aggregates and vectors are taken apart, so a slot an aggregate went through is promoted leaf by leaf. A byte the callee never wrote now reads as the destination's old contents (#794).
- The alias analysis holds two accesses apart by the offsets the value ranges bound, and the range analysis recognises a counted loop in the shape rotation leaves. LICM moves a loop-invariant load whose place no group holds when no barrier touches it, and treats an access at a constant offset inside a defined, not replaceable, not thread-local and not placed global as one that cannot fault (#784).
- An expansion gives every copied slot whose markers it does not keep the copy's own extent, begun at the copy of the entry and ended at every return, so those slots share frame storage where they lasted the whole caller (#802).
- The back end's `alloc.remade`, `addressed`, `frame.share` and `alloc.value` passes read a function once or revisit only what changed, where they swept it until nothing changed. The code they produce is unchanged and a release build of mach takes about 10% fewer instructions (#793).

### Fixed

- An asm block is stated to read no register beyond its operands, so a data directive with a `writes` clause is no longer refused with "values no location holds and no split helps", and argument and callee-saved registers a block reads are no longer held live from the entry (#782).
- x86-64 and SPIR-V with `Int8` select a one-byte `bswap`, which x86-64 refused and SPIR-V left unselected.
- mirl builds for a host whose `usize` and pointers are 32 bits (#796).
- The alias analysis takes two accesses apart by an exact offset compare only when each ends below 2^(bits-1), since an access crossing it wraps onto the most negative offsets, and an access of no stated size is never held apart by offsets (#784).
- Frame sharing never lets a slot only markers name head a group, which dropped the storage of the group's other slots (#802).
- A check that an access lies within a slot, in selection, the bulk legalisation and the slots analysis, cannot wrap for an offset near 2^64, which took a load below a slot as an access of the slot in place.

## [0.3.4] - 2026-11-27

### Fixed

- A frame under `win64` or `aapcs64win` states its call frame rules as the unwind table of its object's format takes them. In an object whose format writes no Windows unwind codes, as a freestanding ELF image, it states every rule of its prologue and of its epilogues and marks neither a prologue's end nor an epilogue's scope, where it stated them as the codes take them whatever the format. `--emit asm` of such an object was refused as an internal error, and on x86-64 its `.eh_frame` held the body's frame address through every epilogue. The code of a function is unchanged, and so is every PE, Mach-O and other ELF object (#780).

## [0.3.3] - 2026-11-27

### Added

- `base.stats.Stats.progress` takes a `Progress` that follows a compilation as it runs: `opened` when a stage begins with how many functions it knows it will take, `grew` when it learns of more, `begun` and `finished` around each function, and `closed` when the stage is done. The neutral prefix, the register machine and the wasm and SPIR-V families call it (#768).

### Changed

- `mirl compile`, `mirl verify` and `mirl fmt` write mach 7.2.0's output language. A result on stdout says `built`, `verified`, `formatted`, `unchanged` or `failed` with its fields, and never shares stdout with output written there. `-v` logs each stage to stderr as it closes, `-vv` adds each function and the target's facts, warnings and errors are blocks with a blank line after each, and on a terminal a live line names the stage that runs (#768).

## [0.3.2] - 2026-11-26

### Changed

- The manifest requires masc `^0.2.0` (#773).

### Fixed

- The wasm back end states each imported function from names the object already holds, with masc's `import_named`, instead of passing a view of its name that interning the module `env` could move out from under it, which gave imports corrupted names (#773).

## [0.3.1] - 2026-11-26

### Fixed

- A SPIR-V build with logical addressing and no `VariablePointers` no longer refuses a pointer the optimiser merges where paths join, as cse and unroll do for a store past a loop. `legal.merges.POINTER_MERGES`, run in the spir-v family once the optimiser is done, takes out each block parameter or select of such a pointer. Where the pointers share one chain of steps from a root it carries the differing indices and rebuilds the address, a select of different bases becomes a branch, and a parameter of different bases has its block's reads copied onto each edge. One it cannot take out is refused as `pass.refusal.Error.merged`, which names why. Promotion no longer keeps a pointer slot whose stores merge, and the verifier's `merged` rule holds the legalised stages to the invariant (#769).

## [0.3.0] - 2026-11-25

### Added

- A module's debug table states the directory it was compiled in. `ir.debug.place.state_directory` records it, `ir.debug.place.directory` reads it back, and the text form writes it as `directory = "...";` at the head of the debug block. The debug records name it as the unit's directory, its `DW_AT_comp_dir`, or `.` for a module that states none. A text read into a module that already holds others (`ir.text.parse.parse_into`) keeps the module's own directory, and where the text's directory differs, its relative file paths are joined to it (#762).

## [0.2.0] - 2026-11-25

### Added

- `target.options.Options.scheduled` names a writer for the module's text once the pass schedule has run, before the constant-time gate and the back end, as `mirl compile --emit ir` prints it. `target.compile.compile` writes it there, and a text that cannot be written is refused as `family.Error.scheduled` before the back end runs (#760).

### Changed

- The manifest requires mach `^7`, and the workflows build with mach 7.0.0.

## [0.1.0] - 2026-11-23

### Added

- Initial release of `mirl`, the intermediate representation, optimizer, and code generator for Mach 7 targeting `x86_64`, `x86`, `aarch64`, `riscv64`, `riscv32`, WebAssembly, and SPIR-V, with SSA verification, optimization passes, instruction selection, register allocation, calling convention legalization, debug info generation, and constant-time lowering checks.
