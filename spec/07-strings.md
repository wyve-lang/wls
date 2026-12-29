# 7. Strings

*In objc-spec: chapter 7 for the literals. Changed: a text is UTF-8, its length counts bytes, and it is a value.*

1. A `String *` is a text of bytes, as a rule UTF-8. It never changes. `s.length` is how many bytes it has, and `s[i]` is one of them.
2. A variable can be given another text. The one that it had is not changed by that.

```wyve body
String *a = @"héllo";
String *b = a;
a = [a substringFrom:0 length:1];
Log(@"%@ %@ %zu %d", a, b, b.length, (int)b[1]);
```

```output
h héllo 6 195
```

3. `[a isEqualToString:b]` compares the bytes. `==` is no comparison of texts and is refused.

```wyve body reject="two strings are compared by `[a isEqualToString:b]`"
String *a = @"x";
if (a == @"x") { }
```

4. `[a compare:b]` is less than 0, 0 or more, by bytes.
5. A part of a text, from `substringFrom:length:` and the like, copies nothing. One past the end stops the program.

```wyve body stops
String *a = @"abc";
Log(@"%@", [a substringFrom:2 length:5]);
```

| Method | Gives |
|---|---|
| `isEqualToString:`, `hasPrefix:`, `hasSuffix:`, `containsString:` | `BOOL`; "" is in every text |
| `characterAtIndex:` | the byte `s[i]` |
| `compare:` | `int` |
| `indexOf:` a byte, `indexOfString:` | where the first one is, or the length if there is none |
| `substringFrom:length:`, `substringFromIndex:`, `substringToIndex:`, `stringByTrimmingWhitespace` | a part |
| `stringByAppendingString:` | a new text |
| `stringByReplacingOccurrencesOfString:withString:` | a new text; "" is found nowhere |
| `uppercaseString`, `lowercaseString` | a new text, with the letters of ASCII changed and no others |
| `componentsSeparatedByString:` | the parts, for a `MutableArray<String *> *` |
| `intValue`, `doubleValue` | the number that it begins with, or 0 if there is none |

```wyve body
String *s = @"name=Ann";
UInteger at = [s indexOfString:@"="];
Log(@"%zu %@ %d %zu", at, [s substringFromIndex:at + 1], [@"42nd" intValue], [s indexOfString:@"?"]);
```

```output
4 Ann 42 8
```

```wyve body
Log(@"%@ %@", [@"a-b-c" stringByReplacingOccurrencesOfString:@"-" withString:@", "], [@"Été 7" lowercaseString]);
```

```output
a, b, c Été 7
```

A number from `intValue` that does not fit an `int` stops the program.

```wyve body stops
Log(@"%d", [@"99999999999" intValue]);
```

## Output and formats

6. `Log(format, …)` prints a line, and `Print` the same without the line's end. `[String stringWithFormat:format, …]` is the text.
7. The format is a literal, and each value has to have the type that it asks for.

| | Takes |
|---|---|
| `%@` | `String *` |
| `%d` | `int`, `Int64`, `BOOL` |
| `%zu` | `UInteger` |
| `%x`, `%X` | a whole number, in hexadecimal |
| `%f`, `%.2f` | `float`, `double` |
| `%c` | `Byte` |

A width and the flags `-`, `0`, `+` and space stand before the letter, as in C.

```wyve body
Byte c = 'x';
Log(@"[%5d] [%-5d] [%05d] [%+.2f] [%x] [%c] %%", 42, 42, 42, 1.5, 255, c);
```

```output
[   42] [42   ] [00042] [+1.50] [ff] [x] %
```

```wyve body reject="needs"
Log(@"%d", 1.5);
```
