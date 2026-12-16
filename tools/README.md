# Offline reproducibility

Requires Python 3.10 or later; no third-party packages or network access.

```bash
python3 tools/analyse.py all
python3 -m unittest discover -s tests -v
```

Each case uses the committed synthetic data. Expected JSON is hand-specified and checked by the tests. KQL, SPL and PowerShell files are illustrative examples for authorised lab replay (no live service execution is implied). No script changes accounts, contacts remote services or executes containment.
