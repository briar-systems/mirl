# A tag's case in a flag

Under mach's own convention (`mirl.target.abi.own`, the `mach` role rows) a tag of two cases that returns in registers returns its case in a condition flag, and its payload alone in the result registers. A caller that branches on the case branches on the flag, with no compare, and a caller that keeps the case reads the flag into a register. It is a fixed rule of the own rows, not a per-function convention, and every caller and callee of a signature under one row agree on it (mirl#1217, epic mirl#1097).

## Which values

The rule reads the signature, never a library's names. The front end states of a result that it is a tag: the extension `cases N` (`mirl.ir.type.table.Extension.cases`, doc/ir.md), whose value is a structure whose first member, an integer at offset 0, is its discriminant and holds one of `0` to `N - 1`. mach states it of every result whose type is a tag, std's `res[T, E]`, `opt[T]` and `err[E]` and a program's own alike, since a tag's discriminant is its case's index. A discriminant past `N - 1` is a promise broken, as a tag built by reinterpreting bytes, and the case the caller receives is then unspecified. The fact is trusted, never checked, like `#[result("fresh")]`.

A result travels with its case in a flag where all of these hold:

- the signature states `cases 2` of it,
- its row names a case flag (`Convention.case`),
- it travels in registers by value, its words within the row's spread, so a result by reference keeps its case in memory,
- its discriminant is no wider than the row's word.

The discriminant takes the flag and no register. The rest of the value is classified as any other value is, over the members after the discriminant, so a payload that shared the discriminant's word travels from the first byte a member holds there: `opt[u32]` returns its payload alone in `eax` where it returned it shifted above the case in `rax`, and `res[i64, E]` returns its payload in `rax` where it took `rdx` beside the case in `rax`. A tag of two payloadless cases returns nothing but the flag.

A tag of three or more cases states `cases N` too. No row carries one in flags, since no one flag holds it, and the fact stays for a rule that would.

## The flag of each architecture

The flag holds the case: set for case 1, clear for case 0, so the success case of std's failure-first tags is the set flag on every row.

- **x86-64**: CF. `stc` and `clc` set and clear it, `bt r32, 0` copies the low bit of a register into it, and `setc` reads it into a byte, `jc` and `jnc` branch on it. The System V own row (`sysv64.mach`, Linux and Darwin) carries it. The Windows own row (`win64.mach`) does not: under `seh` an epilogue releases the stack by `add rsp, n`, which writes CF, and the unwinder takes no instruction between its pops and the return, so the flag could not be set after it either.
- **AArch64**: C of NZCV. `cmp wzr, wzr` sets it and `cmn wzr, wzr` clears it, from the zero register alone, `cmp wN, #1` sets it from a case in a register, and `cset wN, cs` reads it into the whole register in one instruction, `b.cs` and `b.cc` branch on it. Z is the other candidate, and is not taken: no instruction of the zero register alone clears Z, so a constant case 0 would need a register holding something other than zero. C has the polarity CF has, so both architectures state one rule. Every own row carries it, Windows' included: an AArch64 epilogue releases by `add sp`, which sets no flag.
- **RISC-V** has no flags. A branch reads a register (`bnez`), so a case in a register already costs the caller no compare, and the rows state no case flag.
- **WebAssembly and SPIR-V** are excluded: WebAssembly returns results as operands, and SPIR-V has no call convention of mirl's.

## Writers and readers

The convention places the discriminant in a piece whose place is the flag register (`Place.register` of masc's flag), one byte wide, so the abi legalisation (`mirl.legal.abi`) gives it the discriminant's own integer type, the case as a value, and builds and takes apart the tag as for any piece. Selection writes and reads the flag where it sends and takes a piece, from the target's selection table (`mirl.machine.select.rule.Table.cases`, each a `Case`), which states, for its flag, the rows that set it, clear it, copy a register's low bit into it and read it into a register, and the patterns the case step reads allocated code by.

**At a return** the discriminant's piece is sent last, right before the return's own rows, so only the epilogue stands between. A constant case is the set or clear row, and any other the copy of its register's low bit. A front end returns through one block that takes the value as a parameter, so the case reaching the return is rarely a constant there. The case step (`mirl.machine.case`) writes it once registers are allocated: where every path to the copy starts at a move of a constant into its register or at a read of the flag into it, walked back through blocks that write neither, the copy goes, each move is the set or clear row, written as late on its path as it may stand, at the end of its block or where the copy stood, and each read goes where nothing else reads its register, so `mov ecx, 1` and `bt ecx, 0` are `stc`, and a tag a function returns as it received it from a call returns the call's flag untouched. A move is rewritten only where every block from it to the copy goes there alone. The return reads the flag, as it reads its result registers, so the epilogue must not write it: the x86-64 System V epilogue restores by `mov` and releases by `lea`, and the AArch64 one by `ldp` and `add sp`. The frame refuses an epilogue that writes a location the return reads (`mirl.machine.frame.finish.Error.clobbered`), so a row naming a flag its frame code writes fails at its first function and never miscompiles.

**At a call** the call writes the flag, and the read of it is the first instruction after the call, into the discriminant's register. A branch on the case is then a test of that register, `test al, al` and `je` or `cmp al, 1` and `je` on x86-64. The case step writes it once registers are allocated as a branch on the flag, from the case's `turns`, where nothing between the read and the branch writes the flag or the register, nothing between the test and the branch touches what the test wrote or reads the register, and what the test wrote is dead after the branch, and drops the read where nothing else reads the register. So `setc al; test al, al; je L` is `jae L`, and AArch64's `cset w1, cs; and w0, w1, #255; cbz w0, L` is `b.cc L`, the `and` a keep of the case. A select on the case is turned the same way, `test cl, cl; mov ecx, 7; cmove rax, rcx` as `mov ecx, 7; cmovae rax, rcx` and AArch64's `cmp w1, #0; csel x0, x1, x0, eq` as `csel x0, x1, x0, cc`. Allocation puts no flag writer between them: its spills, reloads and copies are moves, and the step runs before the zeroing stage, which writes `xor` only where the flags are dead.

A caller that stores the tag stores the read register, one `setc` where the case was in `al` already, and on x86-64 a store of the read register's byte that is the register's last use is `setc` into memory, so the tag lands in a stack slot by `setc byte [rsp]` with no register at all. A caller that returns the tag it received by a sibling tail call passes the flag through untouched, since the two signatures are classified alike.

## Platform entries and inlining

The rule is the placement of the own rows alone. A platform row never names a case flag, so every symbol boundary, `ext fun`, `#[export]`, `#[symbol]`, the entry, a platform-marked function type and a callback C calls, returns the case in a register as the psABI says. Where an own call's result crosses to a platform return, as an export's wrapper or a function under `#[convention("platform")]` returning what it called, the call's flag is read into a register and the platform return places that register. The front end states `cases 2` on both signatures and each row reads it its own way.

An inlined call has no convention: the inliner runs before the abi legalisation, the callee's tag flows into the caller as a value, and nothing of the rule applies. A call through a value is classified by its function type, which carries the extension, so it agrees with the function it reaches.

## What it costs and saves

On x86-64 a branch on a returned case drops the caller's `test` or `cmp`, the callee's constant case is `stc` or `clc` in one byte where a move of 1 or 0 into `eax` took five, and the result register the case held is free for the payload. A case returned from a register costs `bt` where it cost a zero extension. A caller that keeps the case in a register pays a `setc` after a `mov` of zero, which leaves the flags alone where `xor` would clear them and never merges into the register's old value, as `setc` alone and `sbb` do. The set or clear row stands as late as it may, so a zero written before it is an `xor`, and the dead-flag test the zeroing stage asks takes each flag alone, so the flags an `xor` writes and the case's own row ends are dead together. On AArch64 the branch was already one `cbz` or `tbz`, so the gain is the freed register and the payload no longer packed with the case.
