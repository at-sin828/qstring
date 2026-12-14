# qstring

Parse a query string into a dict of lists, and build one back.

Repeated keys stay in order. Blank values are kept. A leading `?` is optional.

```python
from qstring import parse_query, build_query, first_value, without_key, value_count, has_key, key_names, key_count, empty_keys, filled_keys, last_value, repeated_keys, unique_keys, unique_count, repeat_count, all_unique

parse_query("tag=a&tag=b")
build_query({"tag": ["a", "b"]})
first_value({"tag": ["a", "b"]}, "tag")  # "a"
without_key({"tag": ["a"], "q": [""]}, "tag")  # {"q": [""]}
value_count({"tag": ["a", "b"]}, "tag")  # 2
```

```bash
python -m unittest test_qstring.py
```

MIT
