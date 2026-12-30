# 17. Beside Objective-C

Wyve has the syntax of Objective-C, so that Xcode and clang can read it, but not its running program: which method a call runs is
known when compiling, an object is a value, and nothing is `nil`. This chapter goes through those of
[objc-spec](https://github.com/wyve-lang/objc-spec) and says what became of each.

| | |
|---|---|
| **Same** | as in Objective-C |
| **Other** | the syntax is there and means something else, or another form does the same |
| **None** | refused, on purpose or for now |

## 1. Messages

**Same**: `[object method:x with:y]`, `object.name`, class methods. **None**: `id`, `SEL`, `@selector`, `@encode`, and an unknown
method is always an error.

```wyve
@interface Ball : Struct
@property double x;
- (void)moveBy:(double)d;
@end
@implementation Ball
- (void)moveBy:(double)d { self.x += d; }
@end
int main(void) {
    Ball b = {3};
    [b moveBy:1];
    Log(@"%.1f", b.x);
    return 0;
}
```

```wyve body reject="found `@selector`"
SEL one = @selector(length);
```

## 2. Classes

**Same**: `@interface`, `@implementation`, `@class`, `instancetype`, `self = [super init]`. **Other**: a class is built on `Struct`
or on nothing, `Ball b` is the ball itself and no pointer, and its fields are properties, as there is no `{ … }` for them.
**None**: building one class on another.

```wyve reject="there is no inheritance"
@interface Ball : Struct
@property int x;
@end
@interface Fast : Ball
@end
int main(void) { return 0; }
```

## 3. Protocols

**Same**: `@protocol`, `<Moving>` behind the type that a class is built on, `id<Moving>` as the type of a parameter, protocols that take in others.
**Other**: the method is there once for each type that it is called with, so nothing is looked up when it runs. The argument is a value like any other, and is not changed. **None**: a variable, a property or an
array of `id<Moving>`, `@optional`, and `+` methods in a protocol.

```wyve
@protocol Moving
- (int)step;
@end
@interface Ball : Struct <Moving>
@property int x;
@end
@implementation Ball
- (int)step { return self.x + 2; }
@end
@interface Game
+ (int)run:(id<Moving>)one;
@end
@implementation Game
+ (int)run:(id<Moving>)one { return [one step] + [one step]; }
@end
int main(void) {
    Ball b = [Ball new];
    b.x = 1;
    Log(@"%d", [Game run:b]);
    return 0;
}
```

```output
6
```

## 4. Properties

**Same**: `@property`, `readonly`, `copy` and `strong` of a string or an array, `nonatomic`, `@synthesize`, `_name` in the class.
**Other**: without either it is `copy`; a `MutableArray` cannot be `strong`; `assign` is read and changes nothing. **None**: `weak`, `atomic`, `@dynamic`, properties of the class.

```wyve
@interface Account : Struct
@property (nonatomic, copy) String *owner;
@property (nonatomic, readonly) int balance;
- (void)add:(int)money;
@end
@implementation Account
- (void)add:(int)money { _balance += money; }
@end
int main(void) { Account a = [[Account alloc] init]; [a add:3]; return a.balance - 3; }
```

## 5. Categories

**Same** for a class of one's own, with extensions, and for `String`. **None** for the other classes of the language.

```wyve
@interface String (Words)
- (String *)twice;
@end
@implementation String (Words)
- (String *)twice { return [self stringByAppendingString:self]; }
@end
int main(void) { Log(@"%@", [@"wy" twice]); return 0; }
```

## 6. Statements

**Same**: `for (… in …)`, `@autoreleasepool`. **Other**: a loop goes through numbers as well. **None**: `@try`, `@throw`,
`@synchronized`.

```wyve body
Array<int> *numbers = @[1, 2, 3];
for (int x in numbers) { Log(@"%d", x); }
```

```wyve body reject="there are no exceptions"
@try { } @finally { }
```

## 7. Literals

**Same**: `@"…"`, `@[…]`, `@{…}`, `xs[i]`, `d[k]`. **Other**: numbers stand in an array as they are, without `@`.

```wyve body
MutableDictionary<String *, int> *ages = [MutableDictionary dictionary];
ages[@"ann"] = 31;
Log(@"%d", ages[@"ann"]);
```

## 8. Blocks

**Same**: block variables, blocks as arguments. **Other**: a block is no object, and each place that is given one is
compiled for it. **None**: `__block`, and storing or returning a block.

```wyve body
int (^add)(int, int) = ^(int a, int b) { return a + b; };
Log(@"%d", add(3, 4));
```

## 9. Nullability

**Other**: `nonnull` and `nullable` are read and change nothing, as no name can be `nil`.

## 10. Type parameters

**Other**: `Array<int>` holds numbers and structs themselves. **None**: classes of one's own with type parameters, `__kindof`.

## 11. Memory

**None**: there is nothing to count. A value lives as long as its variable, and what grows as long as the pool around it.

```wyve body reject="there is no `retain`"
String *s = [@"a" retain];
```

## 12. Attributes, modules, versions

**Same**: `typedef enum : int { … } Color;`. **Other**: `@import Name;` takes a Wyve package. **None**: `__attribute__`, `@available`.
In their place are contracts, which the compiler checks: `@bounds`, `@vectorize`, `@effect`, `@peak`.
