# 8. Arrays

*In objc-spec: chapters 7 and 10. Changed: arrays hold numbers, structs and texts themselves, and what is put in is copied.*

## `Array` and `MutableArray`

1. `Array<T> *` cannot be changed once it has a name, and `MutableArray<T> *` can. `T` is a number, a struct, a text, or an array (8.11).
2. `@[a, b]` is an `Array`. It stands where an array gets its name, after `in`, and as the argument of `addObject:`; elsewhere it needs a name first.
   *Open.* A `MutableArray` begins as `[MutableArray array]`, which is empty, as `[MutableArray arrayWithLength:n]`, which has `n` zeros, or as a copy,
   `[xs mutableCopy]`. One of texts or of arrays cannot begin with a length. *Open.*
3. `xs[i]` is an element, `xs.count` says how many there are, also `length`. A subscript out of range stops the program (12.5).

```wyve body
Array<int> *days = @[31, 28, 31];
MutableArray<int> *xs = [days mutableCopy];
[xs addObject:30];
xs[1] += 1;
[xs addObjectsFromArray:days];
[xs removeLastObject];
[xs sort];
for (int x in xs) { Print(@"%d ", x); }
Log(@"%zu %d", xs.count, days[1]);
```

```output
28 29 30 31 31 31 6 28
```

```wyve body reject="is an `Array`, which does not change"
Array<int> *xs = @[1, 2];
xs[0] = 3;
```

   `[xs objectAtIndex:i]` is `xs[i]`, `xs.firstObject` is `xs[0]`, and `xs.lastObject` is the one at `xs.count - 1`. There is no `nil` in an
   array, so the last two stop the program if it is empty. `[xs containsObject:e]` says if there is an equal
   number or text. Structs cannot be looked for.

   `[xs indexOfObject:e]` returns a `Result<UInteger> *`: the index of the first that is equal, or the error `NotFound`. There is no number that
   stands for "not there".

```wyve body
Array<String *> *xs = @[@"a", @"b", @"b"];
Result<UInteger> *at = [xs indexOfObject:@"b"];
if (at.ok) { Log(@"%lu", at.value); }
Log(@"%lu", [[xs indexOfObject:@"z"] valueOr:xs.count]);
```

```output
1
3
```

```wyve body reject="may have no value here"
Array<int> *xs = @[1, 2];
Result<UInteger> *at = [xs indexOfObject:2];
Log(@"%lu", at.value);
```

   `[xs insertObject:e atIndex:i]` puts `e` at `i`, and what was there and after it moves up by one; `i` can be `xs.count`.
   `[xs removeObjectAtIndex:i]` takes one out, and what comes after moves down. `[xs replaceObjectAtIndex:i withObject:e]` is `xs[i] = e`.
   `[xs removeObject:e]` takes out all that are equal to `e`, and `[xs exchangeObjectAtIndex:i withObjectAtIndex:j]` changes the places of two.
   A place past these stops the program. Arrays of arrays have none of this paragraph. *Open.*

```wyve body
MutableArray<String *> *xs = [MutableArray array];
[xs addObject:@"b"];
[xs insertObject:@"a" atIndex:0];
[xs insertObject:@"d" atIndex:xs.count];
[xs replaceObjectAtIndex:1 withObject:xs.lastObject];
[xs removeObjectAtIndex:2];
xs[0] = @"c";
Log(@"%@ %@ %d %d", xs.firstObject, xs.lastObject, [xs containsObject:@"a"], [xs containsObject:@"c"]);
```

```output
c d 0 1
```

```wyve body stops
MutableArray<int> *xs = [@[1, 2] mutableCopy];
[xs removeObjectAtIndex:2];
```

```wyve body reject="does not change"
Array<int> *xs = @[1, 2];
[xs removeObjectAtIndex:0];
```

4. To store a struct or a text copies it. What is changed later outside of the array is not changed in it.

```wyve
typedef struct { int x; } Ball;
int main(void) {
    MutableArray<Ball> *balls = [MutableArray array];
    Ball b = {1};
    [balls addObject:b];
    b.x = 9;
    balls[0].x += 1;
    Log(@"%d %d", balls[0].x, b.x);
    return 0;
}
```

```output
2 9
```

5. `[xs sort]` puts numbers and texts in order, upwards, and texts by their bytes. `[xs sortUsingComparator:^(T a, T b) { … }]` asks a block
   that returns an `int`: less than 0 if `a` comes first, more if `b` does. What is equal keeps its order.
6. An array that a method is passed as `MutableArray<T> *` is the caller's own, and changes there. An `Array<T> *` may be either kind, and is
   only read.

```wyve
@interface T
+ (void)fill:(MutableArray<int> *)xs;
+ (int)sum:(Array<int> *)xs;
@end
@implementation T
+ (void)fill:(MutableArray<int> *)xs { [xs addObject:7]; }
+ (int)sum:(Array<int> *)xs { int s = 0; for (int x in xs) { s += x; } return s; }
@end
int main(void) {
    MutableArray<int> *xs = [MutableArray array];
    [T fill:xs];
    [T fill:xs];
    Log(@"%d", [T sum:xs]);
    return 0;
}
```

```output
14
```

7. What a loop goes through cannot grow, shrink or be sorted in it.

```wyve body reject="cannot change while"
MutableArray<int> *xs = [@[1] mutableCopy];
for (int x in xs) { [xs addObject:x]; }
```

## Arrays as in C

8. `T xs[n];` is an array of a length that is known when the method begins. It is 0 but for what is given, each time that its line is
   reached.
9. `T xs[a][b];` has two lengths, or more. Each subscript is checked against its own.
10. `T *` and `const T *` are parameters for arrays from outside, with a length by `@bounds` (chapter 14).

```wyve body
int days[] = {31, 28, 31};
int cells[2][3] = {{1, 2, 3}, {4}};
cells[1][2] = 9;
Log(@"%d %d %d %d", days[2], cells[0][2], cells[1][1], cells[1][2]);
```

```output
31 3 0 9
```

```wyve body stops
int cells[2][3];
int j = 3;
Log(@"%d", cells[0][j]);
```

## Arrays of arrays

11. In `MutableArray<Array<T> *> *rows` a row can be added, replaced and taken out, but not changed. To add one copies it.
    `Array<T> *row = rows[i];` is the row as it is then, whatever happens to `rows`.
12. In `MutableArray<MutableArray<T> *> *rows` the rows change as well. There `MutableArray<T> *row = rows[i];` is the same row as `rows[i]`, and
    while it has its name no rows can be taken out or replaced. If `T` is a text, a name for a row keeps what is there then, and the variable of a
    loop is the row in the array.

```wyve body
MutableArray<Array<int> *> *rows = [MutableArray array];
[rows addObject:@[1, 2]];
Array<int> *old = rows[0];
rows[0] = @[7, 8, 9];
MutableArray<MutableArray<int> *> *next = [MutableArray array];
[next addObject:[MutableArray array]];
MutableArray<int> *row = next[0];
[row addObject:5];
[next[0] addObject:6];
Log(@"%zu %zu %d %zu", old.count, rows[0].count, rows[0][2], row.count);
```

```output
2 3 9 2
```

```wyve body
MutableArray<MutableArray<String *> *> *lines = [MutableArray array];
[lines addObject:@[@"a", @"b"]];
[lines[0] addObject:@"c"];
MutableArray<String *> *kept = lines[0];
for (MutableArray<String *> *line in lines) { [line addObject:@"d"]; }
Log(@"%lu %lu", kept.count, lines[0].count);
```

```output
3 4
```

13. Arrays can be three deep. `cube[i]` is an array of arrays, and has what 8.12 says; `Array<Array<T> *> *plane = cube[i];` has what is there then. There are
    none that are deeper. *Open.* Arrays of structs that have arrays can be as deep as one likes: 5.27.

```wyve body
MutableArray<MutableArray<MutableArray<int> *> *> *cube = [MutableArray array];
[cube addObject:@[@[1, 2], @[3]]];
[cube[0][1] addObject:4];
cube[0][0][1] += 5;
int sum = 0;
for (Array<Array<int> *> *plane in cube) { for (Array<int> *row in plane) { for (int x in row) { sum += x; } } }
Log(@"%d %d %lu", sum, cube[0][0][1], cube[0][1].count);
```

```output
15 7 2
```
