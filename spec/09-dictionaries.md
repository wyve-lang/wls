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

9. A dictionary of arrays, and one that a method only reads, are not there. *Open.*
