[mirl](../README.md) / [ir](README.md) / **reference**

# mirl.ir.reference

the opcode reference: every row of the opcode table written as markdown

the text is a function of the rows alone, so the committed reference cannot
drift from the table. it goes through any io.Writer, the same one the text
printer writes to.

Source: [`src/ir/reference.mach`](../../../src/ir/reference.mach)

| Functions | |
| :--- | :--- |
| [`class_words`](#class_words) | write what a class of subject is, as `an integer` |
| [`write`](#write) | write the opcode reference |

---

## Functions

### class_words

```mach
pub fun class_words(w: *std.io.writer.Writer, c: Class) err[WriteError]
```

write what a class of subject is, as `an integer`

| Parameter | |
| :--- | :--- |
| `w` | the writer the words go to |
| `c` | the class |
| **returns** | ok, or the writer's refusal |

### write

```mach
pub fun write(w: *std.io.writer.Writer) err[WriteError]
```

write the opcode reference

| Parameter | |
| :--- | :--- |
| `w` | the writer the text goes to |
| **returns** | ok, or the writer's refusal, after which nothing more was written |

