# canaryshape

An adapter is kept only when its canary command starts with pytest.

`ship` is the new rule. It writes `kept.txt` only when that rule passes. The copied tool `adaptershelf` is unchanged.

No API key. Python 3.11 or newer and the standard library.

## Run

```bash
python test_canaryshape.py
```
