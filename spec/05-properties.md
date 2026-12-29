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

4. These are read and change nothing: `nonatomic`, `readwrite`, `assign`, `strong` and `copy` of a text, `nonnull`, `nullable`, and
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
