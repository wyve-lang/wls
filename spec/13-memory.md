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

4. An array or a dictionary grows only in the pool that it was made in, and in methods that are called there. *Open.*

```wyve body reject="can only grow in the pool it is from"
MutableArray<int> *xs = [MutableArray array];
@autoreleasepool { [xs addObject:1]; }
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

6. If there is no memory left, the program stops.
