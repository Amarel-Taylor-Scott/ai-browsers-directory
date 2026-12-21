# Attribution, Prior Art, and Originality Notice

This repository contains **original, clean-room Python standard library code and curated catalog metadata** released under the MIT License ([LICENSE](LICENSE)). No browser binaries, engine source code, or proprietary extensions are copied or vendored into this repository; each catalogued browser remains governed by its own upstream license and trademark terms.

| Concept / Standard Used | Foundational Author(s) / Body | Reference | Our Implementation |
| --- | --- | --- | --- |
| Open Browser Engine Licensing Distinction | Chromium Project (BSD); Mozilla Foundation (MPL-2.0) | Open-source browser core vs proprietary cloud AI service separation | Explicit `open_source` browser-engine flag paired with AI-feature licensing notes in `data.py` and `report.py`. |
| Software License Identification | Linux Foundation / SPDX Workgroup | SPDX License List & OSI Open-Source Definition | Verified license metadata (`MPL-2.0` vs `Proprietary`) in `data.py`. |
| Tabular Catalog Serialization | Y. Shafranovich | IETF RFC 4180 (CSV Format) | Deterministic JSON and RFC 4180 CSV export in `main.py` (`cmd_export`). |

Please report any license metadata correction or attribution request via the repository issue tracker.
