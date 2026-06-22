# Contributing

This is a curated directory of public **consumer web browsers with built-in AI**.
Listings are pointers to official homepages (name, org, category, the browser's
own license) — no third-party code is vendored.

## Add or update an entry

1. Edit [`data.py`](data.py) — add a `Browser(...)` with the correct category, the
   `open_source` flag (for the **browser itself**), the license (or
   `"Proprietary"`), a short note (call out the AI feature and any open engine),
   and the official homepage. Omit anything you can't verify.
2. Run `python main.py generate` to refresh `README.md`.
3. Run `pytest -q`.
4. Open a PR linking the official homepage.

## Quality bar

- This is the *end-user browser* catalog — **not** a list of frameworks that
  drive a browser (those are "browser agents").
- `open_source` reflects the browser; the AI features are usually proprietary
  even when the engine (e.g. Chromium) is open — note that.
- `python main.py generate` must leave `README.md` unchanged in CI.
