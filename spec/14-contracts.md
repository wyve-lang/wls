# 14. Contracts

*In objc-spec: nothing.*

A contract is a promise before a method in its `@interface`. The compiler holds the method to it, and refuses the program if it cannot.

1. `@bounds(x: n)` says that `x`, a `T *`, has `n` elements. Every such parameter of a method needs one. A call has to pass as many.

```wyve
@interface Sum
@bounds(xs: n) + (int)of:(const int *)xs count:(UInteger)n;
@end
@implementation Sum
+ (int)of:(const int *)xs count:(UInteger)n { int s = 0; for (UInteger i = 0; i < n; i++) { s += xs[i]; } return s; }
@end
int main(void) { int xs[] = {1, 2, 3}; Log(@"%d %d", [Sum of:xs count:3], [Sum of:xs + 1 count:2]); return 0; }
```

```output
6 5
```

```wyve stops
@interface Sum
@bounds(xs: n) + (int)of:(const int *)xs count:(UInteger)n;
@end
@implementation Sum
+ (int)of:(const int *)xs count:(UInteger)n { return 0; }
@end
int main(void) { int xs[3]; UInteger n = 4; return [Sum of:xs count:n]; }
```

2. `@effect(reads(…), writes(…))` lists all the arrays that the method reads and writes, also by what it calls.

```wyve reject="`y` is written, but the contract does not declare writes(y)"
@interface T
@effect(reads(x)) @bounds(x: n, y: n) + (void)f:(const float *)x to:(float *)y n:(UInteger)n;
@end
@implementation T
+ (void)f:(const float *)x to:(float *)y n:(UInteger)n { for (UInteger i = 0; i < n; i++) { y[i] = x[i]; } }
@end
int main(void) { return 0; }
```

3. `@noalias` before the type of a parameter says that no other parameter shares memory with it. A call that breaks this is refused, or stops
   the program. *clang cannot read this form. It is to become `float *restrict`.*
4. `@vectorize(require)` says that the loop works on several elements at once. If it cannot, the program does not compile. `width:` and
   `interleave:` say on how many. The result is the same, bit for bit, as of one after the other.

```wyve
@interface Mix
@effect(reads(x, y), writes(y))
@bounds(x: n, y: n)
@vectorize(require)
+ (void)add:(@noalias const float *)x to:(@noalias float *)y count:(UInteger)n;
@end
@implementation Mix
+ (void)add:(@noalias const float *)x to:(@noalias float *)y count:(UInteger)n { for (UInteger i = 0; i < n; i++) { y[i] = x[i] + y[i]; } }
@end
int main(void) { float x[] = {1, 2}; float y[] = {10, 20}; [Mix add:x to:y count:2]; Log(@"%.0f %.0f", y[0], y[1]); return 0; }
```

```output
11 22
```

```wyve reject="the loop carries a dependence"
@interface Mix
@bounds(x: n)
@vectorize(require)
+ (void)run:(float *)x count:(UInteger)n;
@end
@implementation Mix
+ (void)run:(float *)x count:(UInteger)n { for (UInteger i = 1; i < n; i++) { x[i] = x[i - 1] + 1.0f; } }
@end
int main(void) { return 0; }
```

5. `@fp(reassoc)` lets the sums of a method be made in lanes, in an order that is the same on every machine.
6. A method that has one of `@vectorize`, `@limit` or `@profile` is a *kernel*. In a kernel every subscript has to be proven to be in range, so
   nothing is checked as it runs.

| Contract | Says |
|---|---|
| `@limit(n: 256)` | `n` is at most 256 |
| `@align(64)` | on a parameter: it begins at a multiple of 64 bytes |
| `@profile(airborne)` | effects, lengths and limits are all given |
| `@peak(90%, at: 4096)` | `wyvec peak` measures it and fails below 90 % of what the machine can do |
| `@product(require)`, `@outer(require)`, `@transpose(require)`, `@scan(require)` | the loop is one of a known shape and runs in a known way |

What a contract says never changes what a method gives.
