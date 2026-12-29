# 6. Categories

*In objc-spec: chapter 5. Same, but a category can never replace a method that is there.*

1. `@interface Name (Label)` with its `@implementation Name (Label)` gives a struct more methods, in any file. The label says nothing to
   the compiler.
2. Of the language's own types only `String` can have them. *Open.*
3. `@interface Name ()` declares methods for the file that it is in.
4. A category has no properties, and no method that is there already.

```wyve
@interface String (Words)
- (int)blanks;
@end
@implementation String (Words)
- (int)blanks { int n = 0; for (Byte c in self) { if (c == ' ') { n += 1; } } return n; }
@end
int main(void) { Log(@"%d", [@"a b c" blanks]); return 0; }
```

```output
2
```

```wyve reject="is a method that every `String` has already"
@interface String (Mine)
- (BOOL)hasPrefix:(String *)start;
@end
@implementation String (Mine)
- (BOOL)hasPrefix:(String *)start { return NO; }
@end
int main(void) { return 0; }
```
