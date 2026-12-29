# wls: the Wyve language specification

*A design with two sample chapters. The other chapters are not written yet.*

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

## Chapters

| | Chapter | From objc-spec |
|---|---|---|
| 1 | Programs and files | |
| 2 | Types and values | 1 |
| 3 | Structs | 2 |
| 4 | Methods and calls | 1, 2 |
| 5 | Properties | 4, 9 |
| 6 | Categories | 5 |
| 7 | Strings | 7 |
| 8 | Arrays | 7, 10 |
| 9 | Dictionaries | 7, 10 |
| 10 | Statements | 6 |
| 11 | Blocks | 8 |
| 12 | [Numbers, and what stops a program](spec/12-checks.md) | new |
| 13 | Memory and pools | 11 |
| 14 | Contracts | new |
| 15 | Packages | 12 |
| 16 | Seen from C and Swift | new |
| 17 | [Beside Objective-C](spec/17-objective-c.md) | all |

## Checking

```sh
WYVEC=path/to/wyvec python3 check.py
```
