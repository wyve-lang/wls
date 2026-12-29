# 12. Numbers, and what stops a program

*In objc-spec: nothing. In C, most of what this chapter is about is undefined.*

A program that goes on has done what its text says. Where that cannot be, it stops at that place: it does not go on with a wrong
number, and does not touch memory that is not its own. What has been printed before is printed.

## Whole numbers

1. `+`, `-` and `*` of whole numbers have the exact result. If it does not fit the type, the program stops.
2. `/` and `%` by zero stop the program.
3. A cast to a whole number that the value does not fit stops the program.

```wyve body
int most = 2147483647;
Log(@"%d %ld", most - 1, (Int64)most + 1);
```

```output
2147483646 2147483648
```

```wyve body stops
int most = 2147483647;
Log(@"%d", most + 1);
```

```wyve body stops
UInteger none = 0;
Log(@"%zu", none - 1);
```

```wyve body stops
int zero = 0;
Log(@"%d", 7 / zero);
```

```wyve body stops
int many = 300;
Byte b = (Byte)many;
Log(@"%d", (int)b);
```

`float` and `double` have no such limit: they go on with `inf` and `nan`, as IEEE 754 says.

```wyve body
double zero = 0;
Log(@"%f %f", 1.0 / zero, zero / zero);
```

```output
inf nan
```

4. A number that stands in the text and does not fit is an error when compiling.

```wyve body reject="does not fit `Byte`"
Byte b = 300;
```

## Elements

5. `xs[i]` is an element of `xs`. If `i` is not below the length, the program stops, for reading and for writing.

```wyve body stops
MutableArray<int> *xs = [MutableArray array];
[xs addObject:1];
int at = 1;
Log(@"%d", xs[at]);
```

## Checks that are not made

6. A compiler may leave out a check that cannot fail, and one that says so in a contract has to (chapter 14). This never changes
   what a program does.

`wyvec why file.wyv` tells which checks are left in each function.
