# 2. Types and values

*In objc-spec: chapter 1 for `BOOL`. Changed: C's types whose size is open are gone, and the types of the language have no prefix.*

| Type | Holds |
|---|---|
| `int`, also `Int32` | −2³¹ to 2³¹ − 1 |
| `Int64`, `UInt64` | whole numbers of 64 bits, with a sign and without |
| `Integer`, `UInteger` | as wide as an address: `Int64` and `UInt64` where that has 64 bits |
| `Byte` | 0 to 255 |
| `float`, `double` | IEEE 754, of 32 and 64 bits |
| `BOOL` | `YES` or `NO` |
| `String *` | a text (chapter 7) |
| `Array<T> *`, `MutableArray<T> *` | chapter 8 |
| `Dictionary<K, V> *`, `MutableDictionary<K, V> *` | chapter 9 |
| a struct | chapter 3 |

1. Everything is a value. To give a variable another's value makes a copy, and no two names stand for one struct.
2. There is no `nil`, and no variable without a value: `int a;` is 0, `BOOL b;` is `NO`, `String *s;` is empty, and so is every field of
   `Ball b;`.

```wyve body
int a; BOOL b; double d; String *s;
Log(@"%d %d %.1f [%@]", a, b, d, s);
```

```output
0 0 0.0 []
```

3. `char`, `long`, `short`, `unsigned` and `size_t` are refused, as they are not the same on every machine.

```wyve body reject="differs between machines"
long x = 3;
```

4. These names cannot be given to a type of a program: `String`, `Array`, `MutableArray`, `Dictionary`, `MutableDictionary`,
   `Integer`, `UInteger`, `Int32`, `Int64`, `UInt64`, `Byte`, `Struct`, `Log`, `Print`. `File`, `Input`, `ProcessInfo`, `Bits` and `Math`
   come with the language, but a program's own type by such a name goes before them.

## Literals

5. A whole number is written `42`, `0x2A` or `052`, and `'a'` is the number of that byte. It takes the type that is wanted, and `int` where none
   is. `1.5` is a `double` and `1.5f` a `float`.

```wyve body
Log(@"%d %d %d %d %.2f", 42, 0x2A, 052, 'a', 1.5f);
```

```output
42 42 42 97 1.50
```

## From one type to another

6. A value takes a wider type by itself if that has every value of its own: `Byte` to `int`, `int` to `Int64` or `double`, `float` to
   `double`. It is worked out in its own type first.

```wyve body
double half = 7 / 2;
Int64 wide = 'a';
Log(@"%.1f %ld", half, wide);
```

```output
3.0 97
```

7. Anything else needs a cast, `(T)e`. The value has to fit, else the program stops (12.3). A cast of a `float` or `double` to a whole
   number drops the fraction.

```wyve body reject="this expression is not int"
int x = 2.5;
```

```wyve body
Log(@"%d %d", (int)2.9, (int)-2.9);
```

```output
2 -2
```

8. `==`, `<` and the others compare the *numbers*, also of an `int` and a `UInteger`.

```wyve body
int less = -1;
UInteger none = 0;
Log(@"%d", less < none);
```

```output
1
```

9. As a condition a number means whether it is not 0. A number is no `BOOL` else: `BOOL b = n;` is refused, and one writes `n != 0`.

```wyve body reject="`n` is int, but BOOL is needed here"
int n = 3;
BOOL b = n;
```

## Other names

10. `typedef int Meters;` is another name for a type, and not another type.
11. An enumeration is another name for `int`, with constants. A value is one more than the one before it, unless it says.

```wyve
typedef enum : int { Red, Green = 5, Blue, Both = Red | Green } Color;
int main(void) { Color c = Blue; Log(@"%d %d", c, Both); return 0; }
```

```output
6 5
```

12. `__auto_type x = e;` has the type of `e`.
