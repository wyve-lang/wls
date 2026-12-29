# 4. Methods and calls

*In objc-spec: chapters 1 and 2. Same: how methods are written, named and called. Changed: which one runs is known when compiling.
Gone: `id`, `SEL`, and asking an object what it can do.*

1. `+` methods belong to an interface, `-` methods to a struct. In a `-` method `self` is the struct itself, and what is changed there is
   changed for the caller. In a `+` method `[self f]` calls another `+` method of the same interface.
2. The name of a method is its selector: all its labels with their colons, in order, and whether it is `+` or `-`. Types and the names of
   parameters are no part of it.

```wyve
@interface Counter : Struct
@property int n;
- (void)add:(int)x times:(int)k;
+ (int)twice:(int)x;
+ (int)four:(int)x;
@end
@implementation Counter
- (void)add:(int)x times:(int)k { self.n += x * k; }
+ (int)twice:(int)x { return 2 * x; }
+ (int)four:(int)x { return [self twice:[self twice:x]]; }
@end
int main(void) {
    Counter c = {1};
    [c add:2 times:3];
    Log(@"%d %d", c.n, [Counter four:5]);
    return 0;
}
```

```output
7 20
```

```wyve reject="is declared twice"
@interface T
+ (int)f:(int)x;
+ (int)f:(double)x;
@end
@implementation T
+ (int)f:(int)x { return 1; }
+ (int)f:(double)x { return 2; }
@end
int main(void) { return 0; }
```

3. A call to a method that is not there is an error.

```wyve reject="no kernel or function `fly`"
@interface T
@end
@implementation T
@end
int main(void) { [T fly]; return 0; }
```

4. A method that is declared has to be defined. One that is only in the `@implementation` can be called in its own file only.

```wyve reject="never implemented"
@interface T
+ (int)f;
@end
@implementation T
@end
int main(void) { return 0; }
```

5. The receiver and the arguments are worked out from left to right, each once.
6. Every parameter is a copy and can be changed in the method, but for a length in `@bounds` (chapter 14) and what is `const`. Arrays and
   dictionaries that can change are the caller's own (chapters 8 and 9).
7. A method can return a number, a struct, a text, or an array of numbers. It
   cannot return an array of structs or texts, a `MutableArray`, a dictionary or a block. *Open, but for blocks.*
8. A method may call itself.

```wyve
@interface Math2
+ (Int64)factorial:(int)n;
@end
@implementation Math2
+ (Int64)factorial:(int)n { return n < 2 ? 1 : n * [Math2 factorial:n - 1]; }
@end
int main(void) { Log(@"%ld", [Math2 factorial:20]); return 0; }
```

```output
2432902008176640000
```
