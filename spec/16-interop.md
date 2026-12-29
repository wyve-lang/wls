# 16. Seen from C and Swift

*In objc-spec: nothing. C cannot call Objective-C's methods by a name.*

1. Every `+` method and `-` method that C can call has a C name, made of its interface and its selector. A colon becomes `_`, a `-` method has `__`
   after its type, and a `_` in a name becomes `_1`.
2. The types are those of C: `int` is `int`, `Int64` is `int64_t`, `UInteger` is `size_t`, `Byte` is `uint8_t`. An array or a text that is only read is a pointer and
   a length.

```wyve
@interface Search
@bounds(xs: n) + (UInteger)indexOf:(int)key in:(const int *)xs count:(UInteger)n;
+ (int)sum:(Array<int> *)xs;
@end
@implementation Search
+ (UInteger)indexOf:(int)key in:(const int *)xs count:(UInteger)n { for (UInteger i = 0; i < n; i++) { if (xs[i] == key) { return i; } } return n; }
+ (int)sum:(Array<int> *)xs { int s = 0; for (int x in xs) { s += x; } return s; }
@end
```

```header
size_t Search_indexOf_in_count_(int key, const int* xs, size_t n);
int Search_sum_(const int* xs, size_t xs_count);
```

3. An array that is returned is a `WYVArray_int` or the like, a pointer and a length. It lives in the pool that is open: C opens one by
   `wyve_pool_open` and closes it by `wyve_pool_close`.
4. C has no packages, so the names that a header has of the language's own begin with `WYV`.
5. A method that takes a block, returns a struct, or makes an array of the caller grow cannot be called from C. *Open.*
6. A check that fails in a method that C called stops the whole program.
