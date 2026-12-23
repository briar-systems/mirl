[mirl](../../README.md) / [machine](../README.md) / **frame**

# mirl.machine.frame

the stack frame of a register machine function, see doc/machine/frame.md

the frame reads every fact from the target's convention row, its stack
alignment at a call, red zone, shadow space, return address, frame pointer
and record, its preserved and reserved registers, and from masc's rows, the
stack pointer, each register's storage and each instruction's transfer and
writes. it lays out the slots, saves the preserved registers the function
writes, writes the prologue and epilogues through the target's frame code
in the shape the convention row's prologue states, and states the call
frame rules as mink's frame records, which masc's cfi calls take.

The directory's root module is [`mirl.machine.frame`](../frame.md).

| Module | |
| :--- | :--- |
| [`based`](based.md) | the addresses whose base is a frame slot, as the laid out frame places them |
| [`candidate`](candidate.md) | the locations a stage may take for its own once the frame is laid out |
| [`code`](code.md) | the frame code a target supplies |
| [`finish`](finish.md) | the writing of a laid out frame |
| [`lay`](lay.md) | the layout of a frame, read from the convention row and masc's rows |
| [`record`](record.md) | what a frame states: where each slot is, which registers it saves where, and the call frame facts of its prologue and epilogues |
| [`returned`](returned.md) | the copies that slot sharing leaves going back to the slot they came from |
| [`rewrite`](rewrite.md) | a framed function written anew by a stage, instruction by instruction |
| [`scan`](scan.md) | what a frame reads off its function, in one walk over the instructions |
| [`scavenge`](scavenge.md) | the scavenging of a scratch register where none is free |
| [`share`](share.md) | the sharing of frame slots whose contents are never live at once |
| [`wrap`](wrap.md) |  |

