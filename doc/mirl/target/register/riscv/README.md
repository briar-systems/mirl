[mirl](../../../README.md) / [target](../../README.md) / [register](../README.md) / **riscv**

# mirl.target.register.riscv

| Module | |
| :--- | :--- |
| [`abi`](abi.md) | the risc-v calling conventions: lp64, lp64f, lp64d, ilp32, ilp32f, ilp32d and ilp32e |
| [`axes`](axes.md) | the risc-v rows of every axis a target is assembled from |
| [`frame`](frame.md) | the RISC-V frame code: the instructions of each move the frame makes |
| [`hook`](hook.md) | the guards and derived immediates the RISC-V table's rules need beyond a type test |
| [`isa`](isa.md) | what mirl writes for RISC-V, one of each for RV32 and RV64: the selection table, the frame code, the moves and the loops its record in mirl.target.register.isa joins to masc's set |
| [`lanes`](lanes.md) | the risc-v vector rules: the v extension's loads, stores, lanewise operations, splat, extract, insert, slides, shuffles and reductions, the guards they read and the immediates they compute |
| [`loop`](loop.md) | the RISC-V loops: the read-modify-writes no instruction does, each a load-reserved and store-conditional pair, or with Zacas a compare and swap |
| [`lowpart`](lowpart.md) | risc-v's addresses in two halves: auipc, or lui where the address is absolute, forms the high part and addi the low twelve bits, which a load takes as its offset in the i layout and a store in the s layout |
| [`move`](move.md) | the RISC-V moves: the whole value of one register into another of its class |
| [`rules`](rules.md) | the RISC-V selection table: rules, constants and the classes that hold values |
| [`vtype`](vtype.md) | how risc-v establishes its vector type and vector length |

