# wls: the Wyve language specification

[objc-spec](https://github.com/wyve-lang/objc-spec) says what Objective-C is, as clang reads it. This says what
[Wyve](https://github.com/wyve-lang/wyve) is. Wyve is what Objective-C would be if it were born in 2026: its syntax, without its
running program, and with promises about speed that a compiler checks.

## Rules

1. **This text decides.** For Objective-C, clang is right and the text follows. Here it is the other way round: where a compiler
   and this text differ, one of them has a bug, and it is settled here which.
2. **Every example is run.** One that is right compiles, and prints what the text says. One that is wrong is refused, with the
   words that the text gives, or stops as it runs.
3. **It is for more than one compiler.** The one in Lean and the one in Rattle are held against the same examples.
4. **The syntax stays within objc-spec.** What clang cannot parse as Objective-C is not Wyve.
5. **Each chapter says first what it takes from objc-spec**, what it changes, and what it adds. What is the same is not told again.
6. **Rules have numbers**, so that an error message, a test or an issue can name one: `wls 12.3`.

## Words

- **Open**: not there, and nothing speaks against it. A later version may add it.
- What is refused without that word is refused on purpose.
- An example marked `differs` is one that the compilers do not follow yet. The number is that of the issue. `check.py` says when it is settled.

## Chapters

| | Chapter | From objc-spec |
|---|---|---|
| 1 | [Programs and files](spec/01-programs.md) | 2 |
| 2 | [Types and values](spec/02-types.md) | 1 |
| 3 | [Structs](spec/03-structs.md) | 2 |
| 4 | [Methods and calls](spec/04-methods.md) | 1, 2 |
| 5 | [Properties](spec/05-properties.md) | 4, 9 |
| 6 | [Categories](spec/06-categories.md) | 5 |
| 7 | [Strings](spec/07-strings.md) | 7 |
| 8 | [Arrays](spec/08-arrays.md) | 7, 10 |
| 9 | [Dictionaries](spec/09-dictionaries.md) | 7, 10 |
| 10 | [Statements and expressions](spec/10-statements.md) | 6 |
| 11 | [Blocks](spec/11-blocks.md) | 8 |
| 12 | [Numbers, and what stops a program](spec/12-checks.md) | new |
| 13 | [Memory and pools](spec/13-memory.md) | 6, 11 |
| 14 | [Contracts](spec/14-contracts.md) | new |
| 15 | [Packages](spec/15-packages.md) | 12 |
| 16 | [Seen from C and Swift](spec/16-interop.md) | new |
| 17 | [Beside Objective-C](spec/17-objective-c.md) | all |

## Checking

```sh
WYVEC=path/to/wyvec python3 check.py
```
