# 5. Properties

*In objc-spec: chapters 4 and 9. Same: `@property`, `readonly`, `_name`. Changed: a property is a field, and no methods stand between.
Gone: `weak`, `atomic`, `getter=`, `@dynamic`, properties of a class.*

1. `@property T name;` is a field of the struct. `x.name` reads it, and `x.name = e` and `x.name += e` change it.
2. Inside of the struct's methods `_name` is `self.name`.
3. A `readonly` property is set when the struct is made, and after that only by the struct's own methods, as `_name`.

```wyve
@interface Account : Struct
@property (readonly) int balance;
- (void)add:(int)money;
@end
@implementation Account
- (void)add:(int)money { _balance += money; }
@end
int main(void) { Account a = {5}; [a add:3]; Log(@"%d", a.balance); return 0; }
```

```output
8
```

```wyve reject="readonly"
@interface Account : Struct
@property (readonly) int balance;
@end
@implementation Account
@end
int main(void) { Account a = {5}; a.balance = 9; return 0; }
```

4. These are read and change nothing: `nonatomic`, `readwrite`, `assign`, `strong` and `copy` of a text or an array, `nonnull`, `nullable`, and
   `@synthesize name;`.
5. `weak` and `atomic` are refused: nothing is held, and no struct is shared.

```wyve reject="has no meaning here"
@interface Account : Struct
@property (weak) String *owner;
@end
@implementation Account
@end
int main(void) { return 0; }
```

## Arrays

6. A property can be an `Array<T> *`, where `T` is a number or a struct without texts and arrays. It is empty at first. What it is given is
   copied: an array by its name, `@[…]`, or what a method returns; a `MutableArray`, too.
7. A copy of the struct has an array of its own. To give one of the two a new array leaves the other as it is.

```wyve
@interface Player : Struct
@property Array<int> *scores;
- (int)total;
@end
@implementation Player
- (int)total { int sum = 0; for (int s in _scores) { sum += s; } return sum; }
@end
int main(void) {
    Player a = [Player new];
    Print(@"%zu ", a.scores.count);
    MutableArray<int> *xs = [@[3, 4] mutableCopy];
    a.scores = xs;
    xs[0] = 100;
    Player b = a;
    b.scores = @[5];
    Log(@"%d %d %d", [a total], [b total], a.scores[1]);
    return 0;
}
```

```output
0 7 5 4
```

8. As any `Array` it does not change (8.1). To change it is to give the property a new one.

```wyve reject="give the property a new one"
@interface Player : Struct
@property Array<int> *scores;
@end
@implementation Player
@end
int main(void) { Player a = [Player new]; a.scores[0] = 1; return 0; }
```

9. `Array<T> *xs = p.xs;` copies nothing, and `xs` stays what it is when `p.xs` is given another. `for (T x in p.xs)` asks for `p.xs` once.

```wyve
@interface Player : Struct
@property Array<int> *scores;
@end
@implementation Player
@end
int main(void) {
    Player a = [Player new];
    a.scores = @[1, 2, 3];
    Array<int> *before = a.scores;
    for (int s in a.scores) { a.scores = @[]; Print(@"%d ", s); }
    Log(@"%zu %zu", before.count, a.scores.count);
    return 0;
}
```

```output
1 2 3 3 0
```

10. What is in the array lies in the pool of the struct, as the texts in it do. A struct from outside of an inner `@autoreleasepool` can be
    read there, but not be given a new array. *Open.*

```wyve reject="from outside this @autoreleasepool"
@interface Player : Struct
@property Array<int> *scores;
@end
@implementation Player
@end
int main(void) {
    Player a = [Player new];
    @autoreleasepool { a.scores = @[1]; }
    return 0;
}
```
