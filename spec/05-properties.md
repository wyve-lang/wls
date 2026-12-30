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

4. These are read and change nothing: `nonatomic`, `readwrite`, `assign`, `nonnull`, `nullable`, and
   `@synthesize name;`.
5. `weak` and `atomic` are refused: nothing is held, and no struct is shared.

```wyve reject="nothing for `weak` to do"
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

10. What is in the array lies in the pool of the struct, as the texts in it do. That is so too if it is given in an `@autoreleasepool` inside
    of that one.

```wyve
@interface Player : Struct
@property String *name;
@property Array<int> *scores;
@end
@implementation Player
@end
int main(void) {
    Player a = [Player new];
    @autoreleasepool { a.scores = @[1, 2]; a.name = [String stringWithFormat:@"no. %d", 7]; }
    Log(@"%@ %d", a.name, a.scores[1]);
    return 0;
}
```

```output
no. 7 2
```

11. A property can be a `MutableArray<T> *`, with the same `T`. It is empty at first, and changed where it is: `x.xs[i] = e`, `addObject:`,
    `addObjectsFromArray:`, `insertObject:atIndex:`, `removeObjectAtIndex:`, `replaceObjectAtIndex:withObject:`, `removeLastObject`, `removeAllObjects`. What it is given is copied, as in 5.6.
12. Each struct has an array of its own. Whatever makes a copy of a struct makes one of its arrays: a declaration, an assignment, `addObject:`,
    an argument, what a method returns, what a block keeps. A compiler may leave a copy out where no program can tell.

```wyve
@interface Player : Struct
@property MutableArray<int> *items;
- (int)against:(Player)other;
@end
@implementation Player
- (int)against:(Player)other { _items[0] = 100; return other.items[0]; }
@end
int main(void) {
    Player a = [Player new];
    [a.items addObject:3];
    Player b = a;
    [b.items addObject:4];
    b.items[0] = 9;
    MutableArray<Player> *all = [MutableArray array];
    [all addObject:a];
    all[0].items[0] += 1;
    Print(@"%zu %d %d %d ", a.items.count, a.items[0], b.items[0], all[0].items[0]);
    Log(@"%d %d", [a against:a], a.items[0]);
    return 0;
}
```

```output
1 3 9 4 3 100
```

13. `MutableArray<T> *xs = p.xs;` is `p.xs` by another name, as long as `p` is there, and `p.xs` cannot be given another array while it is. `Array<T> *xs = p.xs;`
    is what `p.xs` has then, and does not change with it. `for (T x in p.xs)` goes through what is there when it begins.

```wyve
@interface Player : Struct
@property MutableArray<int> *items;
@end
@implementation Player
@end
int main(void) {
    Player p = [Player new];
    MutableArray<int> *items = p.items;
    Array<int> *before = p.items;
    [items addObject:1];
    [items addObject:2];
    for (int x in p.items) { [items addObject:x * 10]; }
    Log(@"%zu %zu %d", before.count, p.items.count, p.items[3]);
    return 0;
}
```

```output
0 4 20
```

14. `[p.xs sort]` and `sortUsingComparator:` put the array in order where it is. `p.xs` can be passed where a method takes a `MutableArray`, also from an element
    or a dictionary: what the method does is done to the array in the struct.

```wyve
@interface Bag : Struct
@property MutableArray<int> *xs;
@end
@implementation Bag
@end
@interface Fill
+ (void)add:(int)v to:(MutableArray<int> *)xs;
@end
@implementation Fill
+ (void)add:(int)v to:(MutableArray<int> *)xs { [xs addObject:v]; }
@end
int main(void) {
    Bag b = [Bag new];
    [Fill add:5 to:b.xs];
    [Fill add:3 to:b.xs];
    MutableArray<Bag> *bags = [MutableArray array];
    [bags addObject:b];
    [Fill add:1 to:bags[0].xs];
    [bags[0].xs sort];
    Log(@"%lu %d %lu", b.xs.count, bags[0].xs[0], bags[0].xs.count);
    return 0;
}
```

```output
2 1 3
```

15. A text or an array can be `copy` or `strong`, and is `copy` without either. With `copy` each struct has its own. With `strong` a copy of
    the struct has the same one, which makes that copy cheap; one that was replaced is in memory until the pool closes. No program prints
    anything else for it. A `MutableArray` cannot be `strong`: one struct would change with another.

```wyve reject="one array in two structs"
@interface Player : Struct
@property (strong) MutableArray<int> *items;
@end
@implementation Player
@end
int main(void) { return 0; }
```

```wyve
@interface Player : Struct
@property (copy) Array<int> *scores;
@property (strong) Array<int> *levels;
@end
@implementation Player
@end
int main(void) {
    Player a = [Player new];
    a.scores = @[1, 2];
    a.levels = @[3];
    Player b = a;
    b.scores = @[4];
    b.levels = @[5, 6];
    Log(@"%d %d %d %d", a.scores[0], a.levels[0], b.scores[0], b.levels[1]);
    return 0;
}
```

```output
1 3 4 6
```

16. A dictionary can be a property, of numbers, texts, or structs. It is empty at first. A copy of the struct has a
    dictionary of its own. `p.d = e` copies what is in `e`, and so does `[p.d mutableCopy]`.

```wyve
@interface Team : Struct
@property MutableDictionary<String *, int> *wins;
@property Dictionary<String *, String *> *colours;
@end
@implementation Team
@end
int main(void) {
    Team a = [Team new];
    a.wins[@"Ann"] += 2;
    Team b = a;
    b.wins[@"Ann"] = 9;
    b.wins[@"Bob"] = 1;
    a.colours = @{@"Ann": @"red"};
    for (String *who in b.wins.allKeys) { Log(@"%@ %d %d", who, a.wins[who], b.wins[who]); }
    Log(@"%@ %lu %lu", a.colours[@"Ann"], a.wins.count, b.colours.count);
    return 0;
}
```

```output
Ann 2 9
Bob 0 1
red 1 0
```

17. A `Dictionary` that is a property only gets another as a whole.

```wyve reject="does not change"
@interface Team : Struct
@property Dictionary<String *, int> *wins;
@end
@implementation Team
@end
int main(void) {
    Team a = [Team new];
    a.wins[@"Ann"] = 1;
    return 0;
}
```

18. An array of texts can be a property. It is empty at first, a copy of the struct has an array of its own, and `p.names = xs` copies what is
    in `xs`. As an argument it is a copy.

```wyve
@interface Team : Struct
@property MutableArray<String *> *names;
+ (UInteger)letters:(Array<String *> *)all;
@end
@implementation Team
+ (UInteger)letters:(Array<String *> *)all { UInteger n = 0; for (String *s in all) { n += s.length; } return n; }
@end
int main(void) {
    Team a = [Team new];
    a.names = @[@"Ann", @"Bob"];
    Team b = a;
    b.names[0] = @"Cy";
    [b.names addObject:@"Di"];
    Log(@"%@ %@ %lu %lu", a.names[0], b.names[0], a.names.count, [Team letters:b.names]);
    return 0;
}
```

```output
Ann Cy 2 7
```

19. The structs in an array or a dictionary that is a property can have texts, arrays and dictionaries themselves, to any depth. Each struct has
    its own.

```wyve
@interface Player : Struct
@property String *name;
@property MutableArray<int> *items;
@end
@implementation Player
@end
@interface Team : Struct
@property MutableArray<Player> *players;
@end
@implementation Team
@end
int main(void) {
    Player p = [Player new];
    p.name = @"Ann";
    Team a = [Team new];
    [a.players addObject:p];
    Team b = a;
    b.players[0].name = @"Bob";
    [b.players[0].items addObject:3];
    Log(@"%@ %lu %@ %lu", a.players[0].name, a.players[0].items.count, b.players[0].name, b.players[0].items.count);
    return 0;
}
```

```output
Ann 0 Bob 1
```

20. A struct cannot have an array, or a dictionary, of its own kind.

```wyve reject="which has"
@interface Node : Struct
@property int k;
@property MutableArray<Node> *below;
@end
@implementation Node
@end
int main(void) { Node n = [Node new]; return n.k; }
```

21. `for (T x in p.balls[i].xs)` goes through an array in an element. It sees the array as it is when the loop begins.

22. An array of arrays can be a property, two deep. Each struct has rows of its own, and a row that is added is copied. `p.rows[i]` is an array like
    any other, and `p.rows[i][j]` an element of it.

```wyve
@interface Grid : Struct
@property MutableArray<MutableArray<int> *> *rows;
@end
@implementation Grid
@end
int main(void) {
    Grid a = [Grid new];
    [a.rows addObject:@[1, 2]];
    [a.rows addObject:@[3]];
    Grid b = a;
    b.rows[0][1] = 9;
    [b.rows[1] addObject:4];
    for (Array<int> *row in b.rows) { for (int x in row) { Print(@"%d ", x); } }
    Log(@"%d %lu", a.rows[0][1], a.rows[1].count);
    return 0;
}
```

```output
1 9 3 4 2 1
```

23. All rows at once are no argument and have no other name. *Open.*

24. A dictionary that is a property can be passed where a `Dictionary` is taken. The method sees it as it is, and nothing is copied.

```wyve
@interface Team : Struct
@property MutableDictionary<String *, int> *wins;
@end
@implementation Team
@end
@interface Count
+ (int)all:(Dictionary<String *, int> *)d;
@end
@implementation Count
+ (int)all:(Dictionary<String *, int> *)d { int n = 0; for (int v in d.allValues) { n += v; } return n; }
@end
int main(void) {
    Team a = [Team new];
    a.wins[@"Ann"] = 2;
    a.wins[@"Bob"] = 3;
    Log(@"%d", [Count all:a.wins]);
    return 0;
}
```

```output
5
```

25. The keys of a dictionary that is a property can be whole numbers as well: `MutableDictionary<int, String *> *`. `for (int k in p.d)` goes through
    them.

```wyve
@interface Log2 : Struct
@property MutableDictionary<int, String *> *lines;
@end
@implementation Log2
@end
int main(void) {
    Log2 a = [Log2 new];
    a.lines[7] = @"seven";
    a.lines[-1] = @"less";
    for (int k in a.lines) { Print(@"%d %@, ", k, a.lines[k]); }
    Log(@"%zu", a.lines.count);
    return 0;
}
```

```output
7 seven, -1 less, 2
```

26. Where a `MutableDictionary` is taken, and for another name, it has to be a copy: `[p.d mutableCopy]`.

```wyve reject="as an argument"
@interface Team : Struct
@property MutableDictionary<String *, int> *wins;
+ (void)clear:(MutableDictionary<String *, int> *)d;
@end
@implementation Team
+ (void)clear:(MutableDictionary<String *, int> *)d { [d removeAllObjects]; }
@end
int main(void) {
    Team a = [Team new];
    [Team clear:a.wins];
    return 0;
}
```

27. What is several arrays down is written with a subscript for each: `v[0].rows[1].items[2]`. There it is read, given a value, changed by messages and
    gone through by loops, as in one array, and nothing on the way is copied. A dictionary on the way has its key there. Each subscript is checked.
28. `lastObject` and `firstObject` can stand on the way. They are of what comes right before them: `p.rows.lastObject[0]` is in the last row, and
    `p.rows[0].lastObject` at the end of the first.

```wyve
@interface Row : Struct
@property MutableArray<int> *items;
@end
@implementation Row
@end
@interface Page : Struct
@property MutableArray<Row> *rows;
@property MutableArray<MutableArray<int> *> *cells;
@end
@implementation Page
@end
int main(void) {
    Row r = [Row new];
    [r.items addObject:1];
    [r.items addObject:2];
    Page p = [Page new];
    [p.rows addObject:r];
    [p.cells addObject:@[3, 4]];
    [p.cells addObject:@[5, 6]];
    MutableArray<Page> *v = [MutableArray array];
    [v addObject:p];
    v[0].rows[0].items[1] += 5;
    [v[0].rows[0].items addObject:8];
    [v[0].rows[0].items removeObjectAtIndex:0];
    for (int x in v[0].rows[0].items) { Print(@"%d ", x); }
    Log(@"%d %d %lu", v[0].cells.lastObject[0], v[0].cells[0].lastObject, p.rows[0].items.count);
    return 0;
}
```

```output
7 8 5 4 2
```

29. `MutableArray<T> *r = v[i].xs;` is another name for the array that is there, with `i` as it is then, and so is the variable of `for (MutableArray<T> *r in p.rows)`
    for each row. While it has that name nothing on the way may be replaced or taken out. If `T` is a text there is no such name. *Open.*

```wyve
@interface Bag : Struct
@property MutableArray<int> *xs;
@property MutableArray<MutableArray<int> *> *rows;
@end
@implementation Bag
@end
int main(void) {
    Bag b = [Bag new];
    [b.rows addObject:@[1]];
    [b.rows addObject:@[2, 3]];
    MutableArray<Bag> *v = [MutableArray array];
    [v addObject:b];
    MutableArray<int> *r = v[0].xs;
    [r addObject:7];
    for (MutableArray<int> *row in b.rows) { [row addObject:0]; }
    Log(@"%d %lu", v[0].xs[0], b.rows[1].count);
    return 0;
}
```

```output
7 3
```

```wyve reject="taken out further down"
@interface Bag : Struct
@property MutableArray<MutableArray<int> *> *rows;
@end
@implementation Bag
@end
int main(void) {
    Bag b = [Bag new];
    [b.rows addObject:@[1]];
    MutableArray<int> *r = b.rows[0];
    [b.rows removeObjectAtIndex:0];
    [r addObject:2];
    return 0;
}
```
