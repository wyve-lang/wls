# 13. Memory and pools

*In objc-spec: chapters 6 and 11. Same: `@autoreleasepool`. Gone: counting. Nothing is retained or released.*

1. Numbers, structs and arrays as in C live as long as their variables.
2. The memory of an array, a dictionary or a new text comes from a *pool*: the innermost `@autoreleasepool` that is open. If a method opens
   none, it is its caller's, and in `main` that of the program. When the pool closes, all its memory is free again.
3. A name cannot be used outside of its pool, and a variable from outside of a pool cannot be given a text or an array from inside. So no
   program can use memory that is gone.

```wyve body reject="from inside this @autoreleasepool"
String *s = @"";
@autoreleasepool { s = [@"a" stringByAppendingString:@"b"]; }
```

4. An array or a dictionary belongs to the pool that it was made in, wherever it grows. What it is given in a pool inside of that stays when
   the inner pool closes, however it is left.

```wyve body
MutableArray<int> *xs = [MutableArray array];
for (int i = 0; i < 100; i++) {
    @autoreleasepool {
        [xs addObject:i * i];
        if (i == 50) { break; }
    }
}
Log(@"%zu %d", xs.count, xs[50]);
```

```output
51 2500
```

5. What is taken out of an array or a dictionary is free when the pool closes, and not before. A program that runs for long opens a pool in
   its loop.

```wyve body
int all = 0;
for (int i = 0; i < 1000; i++) {
    @autoreleasepool {
        String *s = [String stringWithFormat:@"%d", i];
        all += (int)s.length;
    }
}
Log(@"%d", all);
```

```output
2890
```

6. A struct owns the texts and arrays in its properties. One that is given to it takes the place of the old one, so a loop that replaces it
   needs no more memory than for the longest. One that is `strong` (5.15) stays until the pool closes.

```wyve
@interface Player : Struct
@property String *name;
@end
@implementation Player
@end
int main(void) {
    Player a = [Player new];
    a.name = @"Ann";
    String *before = a.name;
    a.name = @"Bea";
    Log(@"%@ %@", before, a.name);
    return 0;
}
```

```output
Ann Bea
```

7. If there is no memory left, the program stops.
