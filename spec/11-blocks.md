# 11. Blocks

*In objc-spec: chapter 8. Same: how they are written. Changed: a block is no object, and which one a call runs is known when compiling.
Gone: storing and returning them.*

1. A block is written where it is passed, or given to a variable when that is declared. The variable keeps it.
2. It has copies of the numbers, structs and texts around it, as they were when it was made, and cannot change them: there is no `__block`. Arrays and
   dictionaries are the ones outside.

```wyve
@interface Table
+ (void)each:(Array<int> *)xs do:(void (^)(int x))body;
@end
@implementation Table
+ (void)each:(Array<int> *)xs do:(void (^)(int x))body { for (int x in xs) { body(x); } }
@end
int main(void) {
    Array<int> *xs = @[1, 2, 3];
    int low = 1;
    int (^twice)(int) = ^(int x) { return x * 2 + low; };
    low = 100;
    MutableArray<int> *found = [MutableArray array];
    [Table each:xs do:^(int x) { if (x > 1) { [found addObject:twice(x)]; } }];
    Log(@"%zu %d %d", found.count, found[0], found[1]);
    return 0;
}
```

```output
2 5 7
```

```wyve body reject="a block gets a copy of `n`"
int n = 0;
void (^more)(void) = ^{ n += 1; };
more();
```

3. A `+` method can take blocks, call them, and pass them on. It cannot return or store one. A `-` method cannot take one. *Open.*
4. A method that takes a block is compiled for each block that it is given, so a call of one goes through no pointer.
