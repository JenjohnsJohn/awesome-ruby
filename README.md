# Awesome Ruby hashes

Distinguish a missing setting from an explicit nil.

## Decision

Compare settings.fetch(:limit, 20) with settings[:limit] || 20. The latter discards explicit false and nil. Use fetch without a fallback when a missing key should raise KeyError.

## Reading path

1. [Compare fetch and bracket lookup](https://docs.ruby-lang.org/en/master/Hash.html)
2. [Identify failed lookups](https://docs.ruby-lang.org/en/master/KeyError.html)
3. [Look at collection transformations](https://docs.ruby-lang.org/en/master/Enumerable.html)

## Reproduce the example

Run `python3 example.py` with Python 3.11 or later. Each assertion below runs offline. A successful run prints `All examples passed`.

```python
def limit(settings):
    return settings.get("limit", 20)

assert limit({}) == 20
assert limit({"limit": None}) is None
assert limit({"limit": False}) is False
```

## Limitations

The model uses string keys and ordinary hashes without a default proc. CI checks the Python reference behavior only. External pages and framework integrations require separate verification.

[Contribute](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)
