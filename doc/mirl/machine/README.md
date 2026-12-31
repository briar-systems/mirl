[mirl](../README.md) / **machine**

# mirl.machine

| Module | |
| :--- | :--- |
| [`addressed`](addressed.md) | which frame slots of an allocated function let their address out of the registers |
| [`block`](block.md) | machine blocks: a list of instructions in order |
| [`case`](case.md) | the reading and setting of a tag's case in a flag once registers are allocated |
| [`class`](class.md) | register classes and the locations an allocator assigns |
| [`clean`](clean.md) | the insertion of the instruction that cleans a register state the convention wants clean at calls and returns |
| [`cold`](cold.md) | cold code: the blocks of a machine function that run rarely, read from the faults they end in and the calls they make of functions their declarations state cold (`FunctionData.cold`) |
| [`compile`](compile.md) | the compilation of a module for a register machine, see doc/machine/emit.md |
| [`configure`](configure.md) | the insertion of the instructions that establish a configuration state |
| [`constants`](constants.md) | the sharing of the constants a selected function forms more than once, and their hoisting out of loops |
| [`constraint`](constraint.md) | the register constraints of an instruction's row, asked of its operand values |
| [`cost`](cost.md) | relative instruction and memory costs used under register pressure |
| [`dead`](dead.md) | whether locations an instruction would leave changed are dead after it, once registers are allocated |
| [`effects`](effects.md) | what each instruction of a machine function reads and writes beyond its virtual operands, asked of masc once per function |
| [`encode`](encode.md) | the writing of each instruction in the encoding the build admits once registers are allocated |
| [`footprints`](footprints.md) | what masc's footprint says each instruction of a machine function touches, kept while the instruction stands |
| [`formed`](formed.md) | the instructions that form a value from constants alone |
| [`frame`](frame.md) | the stack frame of a register machine function, see doc/machine/frame.md |
| [`function`](function.md) | machine functions: blocks, instructions, virtual registers and frame slots |
| [`fuse`](fuse.md) | the fusing of two adjacent instructions into one once registers are allocated |
| [`inline`](inline.md) | inline assembly blocks in the machine form |
| [`instruction`](instruction.md) | machine instructions: an opcode, its operands and the metadata it came with |
| [`isa`](isa.md) | the record of one instruction set mirl carries, and a registry of them |
| [`lifetime`](lifetime.md) | the storage rule of the machine form, the ir's (`mirl.verify.storage`) where selection carries its markers |
| [`lowpart`](lowpart.md) | the folding of the low half of a symbol's address into the accesses at it |
| [`operand`](operand.md) | the operands of a machine instruction |
| [`order`](order.md) | the order rule: the steps after the frame slots are shared keep each instruction where it stood |
| [`pair`](pair.md) | the pairing of two loads, or two stores, of adjacent memory at one base into one instruction |
| [`point`](point.md) | value binding records of a machine function: where a source variable's value is from a point of the code on, as the ir's records state it above |
| [`pseudo`](pseudo.md) | the target-neutral pseudo-instructions, which emit no bytes |
| [`range`](range.md) | where each source variable is over the code of a framed machine function |
| [`shape`](shape.md) | the shape of a selected machine function: its graph, dominance, loops and linear order |
| [`storage`](storage.md) | the storage model of the machine form: where a value lies, read from masc |
| [`tie`](tie.md) | the forms a tied instruction may take, which selection states and allocation chooses among |
| [`timing`](timing.md) | the machine form's constant-time check of a selected function |
| [`verify`](verify.md) | the machine form verifier, which a checked compilation runs after every stage |
| [`view`](view.md) | the graph view of a machine function |
| [`vstate`](vstate.md) | the configuration state an instruction runs under |
| [`wider`](wider.md) | the wider row an instruction is written in when its registers lie past its row's ranges |
| [`zero`](zero.md) | the writing of a row of a register and zero in the set's row of that register alone once registers are allocated |

| Directory | |
| :--- | :--- |
| [`alloc/`](alloc/README.md) |  |
| [`copy/`](copy/README.md) |  |
| [`emit/`](emit/README.md) |  |
| [`frame/`](frame/README.md) | the stack frame of a register machine function, see doc/machine/frame.md |
| [`layout/`](layout/README.md) |  |
| [`loop/`](loop/README.md) |  |
| [`select/`](select/README.md) |  |
| [`text/`](text/README.md) |  |

