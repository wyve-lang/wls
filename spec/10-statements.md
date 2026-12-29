# 10. Statements and expressions

*In objc-spec: chapter 6. Same: C's statements, `for … in`, `@autoreleasepool` (chapter 13). Changed: an assignment is a statement and no value.
Gone: `@try`, `@throw`, `@synchronized`, `goto`.*

1. There are `if`, `else`, `while`, `do … while`, `for`, `for … in`, `switch`, `break`, `continue` and `return`, as in C.
2. `x = e;`, `x += e;` and the like, `x++;` and `x--;` are statements. `a = b = e;` sets `b` and then `a`.

```wyve body reject="`++` inside of an expression"
int i = 0;
int j = i++;
```

3. The operators are those of C, with its precedence, but for `&x`, `*p`, `,`, `sizeof` and `->`. Operands are worked out from left to right.
   Whole numbers are divided towards 0, so `-7 / 2` is −3 and `-7 % 2` is −1.
4. `&&`, `||` and `? :` work out only what they need. `a ?: b` is `a` if that is not 0, and works it out once.

```wyve body
int a = 0;
int b = a ?: 5;
int c = 0;
c = b = 7;
Log(@"%d %d %d", b, c, -7 / 2);
```

```output
7 7 -3
```

5. `for (T x in e)` goes through the elements of an array, the bytes of a text (`Byte`), or the keys of a dictionary (`String *`). `x` is a copy.

```wyve body
int s = 0;
for (int x in @[1, 2, 3]) { if (x == 2) { continue; } s += x; }
String *ab = @"ab";
for (Byte c in ab) { s += c; }
Log(@"%d", s);
```

```output
199
```

6. In a `switch` over whole numbers a case without a `break` runs on into the next.

```wyve body
switch (2) { case 1: Print(@"one "); case 2: Print(@"two "); case 3: Print(@"three "); break; default: Print(@"else"); }
Log(@"");
```

```output
two three 
```

7. In `for (UInteger i = a; i < n; i++)` the variable `i` cannot be changed in the loop.

```wyve body reject="cannot assign to loop variable"
for (UInteger i = 0; i < 3; i++) { i = 7; }
```

8. A name is known from its declaration to the end of its block, and cannot be declared again inside.

```wyve body reject="is already defined"
int i = 0;
if (YES) { int i = 1; }
```

9. There are no exceptions. A method returns what went wrong.

```wyve body reject="there are no exceptions"
@throw;
```
