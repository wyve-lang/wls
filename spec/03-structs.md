# 3. Structs

*In objc-spec: chapter 2. Changed: an object is a value and has no `*`. Gone: building one class on another.*

1. A struct is declared `@interface Name : Struct`, with its fields as properties, or without methods as
   `typedef struct { … } Name;`. In memory its fields lie as in C.
2. `Name x = {a, b};` gives the fields in their order. What is not given is 0 or empty. `{.field = a}` gives one by its name, and
   `(Name){a, b}` is a struct in an expression.
3. To give, pass, return or store a struct copies it.

```wyve
typedef struct { int x, y; } Point;
int main(void) {
    Point p = {1, 2};
    Point q = p;
    q.x = 9;
    Point r = {.y = 5};
    Log(@"%d %d %d %d", p.x, q.x, r.x, r.y);
    return 0;
}
```

```output
1 9 0 5
```

4. A struct can hold another, texts, and an `Array<T> *` of numbers or structs (5.6). It can hold no `MutableArray`, dictionary or block. *Open.*

```wyve
typedef struct { int x; } Ball;
typedef struct { Ball ball; String *name; } Player;
int main(void) {
    Player p = {{3}, @"Ann"};
    p.ball.x += 1;
    Log(@"%d %@", p.ball.x, p.name);
    return 0;
}
```

```output
4 Ann
```

5. There is no inheritance.

```wyve reject="there is no inheritance"
@interface Ball : Struct
@property int x;
@end
@interface Fast : Ball
@end
int main(void) { return 0; }
```

## Making one

6. `[Name alloc]` is a struct whose fields are 0 or empty. It allocates nothing. `[Name new]` is `[[Name alloc] init]`, and an `init` that
   nobody wrote changes nothing.
7. An `init…` method returns `self`. `self = [super init]` is allowed at its beginning, and `if (self)` is always taken.

```wyve
@interface Ball : Struct
@property int x;
- (instancetype)initWithX:(int)x;
@end
@implementation Ball
- (instancetype)initWithX:(int)x {
    self = [super init];
    if (self) { _x = x; }
    return self;
}
@end
int main(void) { Ball b = [[Ball alloc] initWithX:3]; Ball c = [Ball new]; Log(@"%d %d", b.x, c.x); return 0; }
```

```output
3 0
```

## In columns

8. `@layout(columns)` before the declaration says that an array of these structs lies in memory as one array for each field. It
   changes nothing that a program can see but its speed, and that `balls.x` can then be passed as an array of its own.
