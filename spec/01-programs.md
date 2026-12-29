# 1. Programs and files

*In objc-spec: chapter 2 for the forms. New are `main` as the only function, imports without header files, and that all files are
compiled as one.*

1. A program is a file with `int main(void)`. What `main` returns is the exit status, and at its end it returns 0.
2. A file begins with its imports. After them come interfaces, implementations, constants, types and `main`, in any order.

```wyve
int main(void) {
    Log(@"hello");
}
```

```output
hello
```

3. There are no functions but `main`, and no variables outside of methods.

```wyve reject="a function belongs to an @implementation"
int twice(int x) { return 2 * x; }
int main(void) { return 0; }
```

```wyve reject="a variable outside of methods is not there"
int count = 0;
int main(void) { return 0; }
```

## Constants

4. `const T NAME = e;` outside of methods names a number or a text. `e` is worked out when compiling, from literals and other
   constants, and has to fit `T`. `static` before it changes nothing.

```wyve
const int WORDS = 8;
const int BYTES = 4 * WORDS;
static const String *NAME = @"wyve";
int main(void) { Log(@"%@ %d", NAME, BYTES); return 0; }
```

```output
wyve 32
```

```wyve reject="does not fit"
const int MANY = 4000000000;
int main(void) { return 0; }
```

## Imports

5. `#import "path.wyv"` lets a file use what another one declares: its types, their methods, and its constants. The path starts at the
   file that it is in.
6. A file is read once, however often it is imported. Two files may import each other.
7. A file sees only what it imports itself, and not what those files import.

```wyve
// file: main.wyv
#import "Ball.wyv"
int main(void) { Ball b = {LIMIT}; Log(@"%d", b.x); return 0; }
// file: Ball.wyv
const int LIMIT = 9;
@interface Ball : Struct
@property int x;
@end
@implementation Ball
@end
```

```output
9
```

```wyve reject="which this file does not import"
// file: main.wyv
#import "Table.wyv"
int main(void) { Ball b = {1}; return 0; }
// file: Table.wyv
#import "Ball.wyv"
// file: Ball.wyv
typedef struct { int x; } Ball;
```

8. A type has one name in the whole program: two files cannot both declare a `Ball`.

## Comments and spelling

9. Comments are `// …` and `/* … */`. `#pragma mark` is read and changes nothing. There is no other `#`: no macros and no `#if`.

```wyve reject="there is no `#define`"
#define LIMIT 3
int main(void) { return LIMIT; }
```
