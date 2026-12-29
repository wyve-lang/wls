# 15. Packages

*In objc-spec: chapter 12 for `@import`. Changed: it takes a package and no module of clang.*

1. A folder with a `Package.wyv` is a package.

```ebnf
package     = "@package" name [ "from:" string ] { requirement } "@end" ;
requirement = "@requires" name ( "at:" string | version "from:" string ) ;
import      = "@import" name [ "(" name "as" name { "," name "as" name } ")" ] ";" ;
```

2. Others see the types and constants in the `.wyv` files of the folder itself. Folders below it are its own business, and no `#import` leaves the
   package.

```wyve
// file: game/main.wyv
@import Shapes;
int main(void) { Circle c = {2}; Log(@"%d", c.r + CORNERS); return 0; }
// file: game/Package.wyv
@package Game
@requires Shapes at:@"../shapes"
@end
// file: shapes/Package.wyv
@package Shapes
@end
// file: shapes/Circle.wyv
const int CORNERS = 4;
typedef struct { int r; } Circle;
```

```output
6
```

3. The names of two packages never meet. A name of one's own package goes before those of others. If two imported packages both have a name, the file
   that uses it gives one of them another: `@import Maps (World as MapWorld);`.
4. What a package imports is not passed on. Packages cannot import each other in a circle.
5. A package that is fetched is named by an address and a least version. Of all the versions that a program asks for, the highest is taken. Versions
   that begin with another number are different packages.
6. `Package.lock` has the hash of what was fetched. Every build compares it, and a difference is an error.
7. Nothing of a package runs when it is fetched. Only `add` and `fetch` use the network.
