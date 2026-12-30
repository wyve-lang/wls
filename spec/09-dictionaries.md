# 9. Dictionaries

*In objc-spec: chapters 7 and 10. Changed: a key that is not there gives 0 or an empty value, as there is no `nil`.*

1. The keys of `Dictionary<String *, V> *` and `MutableDictionary<String *, V> *` are texts, and `V` is a number, a text or a struct. The type of the
   keys may be left out.
2. `@{k: v}` is a `Dictionary`. A `MutableDictionary` begins as `[MutableDictionary dictionary]` or as a copy, `[d mutableCopy]`.
3. `d[k] = v` adds a key or changes its value. `d[k] += v` begins at 0. `d[k]` of a key that is not there is 0 or empty, and adds nothing.
   `[d setObject:v forKey:k]` and `[d objectForKey:k]` are the same in words.
4. `[d containsKey:k]` says whether it is there, and `d.count` how many are.

```wyve body
MutableDictionary<String *, int> *seen = [MutableDictionary dictionary];
for (String *w in @[@"b", @"a", @"b"]) { seen[w] += 1; }
Log(@"%d %d %zu %d", seen[@"b"], seen[@"zz"], seen.count, [seen containsKey:@"zz"]);
for (String *key in seen) { Print(@"%@ ", key); }
Log(@"");
```

```output
2 0 2 0
b a 
```

5. The keys come in the order in which they were added. `indexesSortedByKey` and `indexesSortedByValue` give their places in another, for
   `keyAtIndex:` and `valueAtIndex:`.

```wyve body
Dictionary<String *, int> *ages = @{@"Bo": 31, @"Ann": 27};
Array<UInteger> *order = [ages indexesSortedByKey];
for (UInteger i in order) { Print(@"%@ %d ", [ages keyAtIndex:i], [ages valueAtIndex:i]); }
Log(@"");
```

```output
Ann 27 Bo 31 
```

6. With a struct as value, `d[k].field += 1` and `[d[k] method]` begin with one that is all 0 and empty.
7. `[d removeAllObjects]` takes out everything, and `[d removeObjectForKey:k]` one key with its value. The others keep their order. It does nothing if
   the key is not there.
8. `d.allKeys` is an `Array` of the keys, and `d.allValues` one of the values, both in the order of 9.5, as they are then: what happens to `d` later
   does not change them. So `for (… in d.allKeys)` may add and take out keys, and `for (… in d)` may not.

```wyve body
MutableDictionary<String *, int> *d = [@{@"a": 1, @"b": 2, @"c": 3} mutableCopy];
Array<int> *before = d.allValues;
for (String *k in d.allKeys) { if (d[k] != 2) { [d removeObjectForKey:k]; } }
[d setObject:4 forKey:@"a"];
[d removeObjectForKey:@"zz"];
Log(@"%@ %zu %d", [d.allKeys componentsJoinedByString:@","], before.count, d[@"a"]);
```

```output
b,a 3 4
```

```wyve body reject="cannot change while"
MutableDictionary<String *, int> *d = [@{@"a": 1} mutableCopy];
for (String *k in d) { [d removeObjectForKey:k]; }
```

9. A value can be an array: `MutableDictionary<K, MutableArray<T> *> *`. Each key has an array of its own, so `d[a] = d[b]` copies what is in it.
   `[d[k] addObject:x]` makes an array for a key that is not there. In Objective-C it does nothing. `d[k]` as a condition says whether the key is there.

```wyve body
MutableDictionary<String *, MutableArray<int> *> *groups = [MutableDictionary dictionary];
for (int i = 1; i < 6; i++) {
    String *key = i % 2 == 0 ? @"even" : @"odd";
    [groups[key] addObject:i];
}
if (!groups[@"none"]) { groups[@"none"] = [MutableArray array]; }
groups[@"even"][0] += 10;
for (String *key in groups) {
    Print(@"%@:", key);
    for (int x in groups[key]) { Print(@" %d", x); }
    Log(@"");
}
```

```output
odd: 1 3 5
even: 12 4
none:
```

10. With `Array<T> *` as value the arrays do not change: a key gets another as a whole. A method that takes a `Dictionary<K, Array<T> *> *` can be
    passed either.

```wyve body reject="do not change"
MutableDictionary<String *, Array<int> *> *d = [MutableDictionary dictionary];
d[@"a"] = @[1, 2];
[d[@"a"] addObject:3];
```

11. An array can hold dictionaries: `Array<Dictionary<K, V> *> *`. Each place has one of its own, and what is added is copied. `v[i][k] = x` changes it
    where it is. As the variable of a loop, a `MutableDictionary` is the one in the array. Another name, `Dictionary<K, V> *d = v[i];`, has what is
    there at that time.

```wyve body
MutableArray<MutableDictionary<String *, int> *> *rows = [MutableArray array];
[rows addObject:@{@"a": 1}];
[rows addObject:rows[0]];
Dictionary<String *, int> *before = rows[0];
rows[0][@"a"] = 5;
for (MutableDictionary<String *, int> *row in rows) { row[@"b"] = (int)row.count; }
Log(@"%d %d %d %d", rows[0][@"a"], rows[1][@"a"], rows[1][@"b"], before[@"a"]);
```

```output
5 1 1 1
```

12. An array or a dictionary in a struct that is a value is changed there: `[d[k].xs addObject:x]`, `d[k].xs[i] = x`. As in 9.6, there is a struct for the
    key from then on. What goes in is worked out before that.
13. A method that changes a struct in a dictionary can also return a number, `BOOL ok = [d[k] take:3];`. It is sent before the rest of the statement, and
    so cannot stand after `&&`, `||` or `?`, or in the condition of a loop. *Open.*

```wyve
@interface Account : Struct
@property int left;
- (BOOL)take:(int)n;
@end
@implementation Account
- (BOOL)take:(int)n { if (n > self.left) { return NO; } self.left -= n; return YES; }
@end
int main(void) {
    MutableDictionary<String *, Account> *accounts = [MutableDictionary dictionary];
    accounts[@"Ann"].left = 5;
    BOOL first = [accounts[@"Ann"] take:3];
    BOOL second = [accounts[@"Ann"] take:3];
    Log(@"%d %d %d", first, second, accounts[@"Ann"].left);
    return 0;
}
```

```output
1 0 2
```

14. `Dictionary<K, V> *e = d;` is another name for the variable `d`, as 8 has it for arrays. What a method or a computed property returns can be asked right
    there: `s.values[k]`, `for (String *k in s.values)`.
