---
name: ai-browsers-directory
description: Pure-stdlib curated directory and CLI for consumer web browsers with built-in AI across AI-native browsers, mainstream browsers with integrated AI assistants, and AI-enhanced productivity browsers.
---

# ai-browsers-directory

Use this skill to list, filter (by category or open-source browser engine license), search, export, and regenerate the curated directory of consumer AI web browsers (`aibrowser-dir` / `python3 main.py`).

## Guarantees and Scope

- Pure Python 3.10+ standard library runtime (`argparse`, `csv`, `dataclasses`, `enum`, `json`, `pathlib`): zero third-party runtime dependencies and zero network calls.
- Schema-validated catalog (`data.py`): every `Browser` record specifies `name`, `org`, `category` (`ai_native`, `ai_assistant`, `productivity`), official `url`, `open_source` (reflecting whether the browser codebase itself is open source), verified `license`, `note`, and `tags`.
- Deterministic `README.md` generation (`report.py` via `python3 main.py generate`) verified in CI via `git diff --exit-code README.md`.

## Deterministic CLI Workflow

```bash
# 1. List all AI web browsers or filter open-source / category subsets
python3 main.py list
python3 main.py list --open-source
python3 main.py list --category ai_native
python3 main.py list --category ai_assistant

# 2. Search across browser names, organizations, engines, and tags
python3 main.py search chromium
python3 main.py search open-source
python3 main.py stats

# 3. Export machine-readable JSON or CSV
python3 main.py export --format json
python3 main.py export --format csv > /tmp/ai_browsers.csv

# 4. Regenerate README.md after updating data.py or report.py and run tests
python3 main.py generate
PYTHONPATH=. python3 -m pytest -q
```

## Continuous `0-100` Analog Confidence Calibration

When pairing interactive browser research and web-clipped notes with an **Analog `0-100` Org Brain** (`org-brain-generator`), represent every captured page, citation, and synthesis note on continuous `0-100%` (`0-100`) Analog Confidence, Signal Strength, Freshness, and Contention scales calibrated around **`70%` (`70/100`) Default Usable Confidence** (`default_usable_confidence_0_100 = 70`), retaining sub-`70%` exploratory tab captures in the manifold with their exact `0-100` score.

## Reference Files

- Generated catalog overview: [README.md](README.md)
- LLM discovery index: [llms.txt](llms.txt)
- Attribution and prior-art notice: [ATTRIBUTION_AND_PRIOR_ART.md](ATTRIBUTION_AND_PRIOR_ART.md)
- License terms: [LICENSE](LICENSE)
