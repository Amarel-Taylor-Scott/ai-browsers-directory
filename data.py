"""AI Web Browsers Directory — curated registry.

A catalog of **consumer web browsers with built-in AI** — browsers built around
an AI agent, mainstream browsers that ship an AI assistant, and AI-enhanced
productivity browsers.

This is the *end-user browser* catalog — distinct from a list of frameworks that
drive a browser for you (see "browser agents"). Each entry records: name, org,
category, whether the browser itself is open source, its license (or
"Proprietary"), a short note, and the official homepage. The AI features in these
browsers are generally proprietary even when the browser engine is open source —
that nuance is called out in the notes. Uncertain entries/URLs are omitted.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum


class Category(Enum):
    ai_native = "ai_native"
    ai_assistant = "ai_assistant"
    productivity = "productivity"

    @property
    def label(self) -> str:
        return {
            "ai_native": "AI-Native Browsers",
            "ai_assistant": "Browsers with a Built-in AI Assistant",
            "productivity": "AI-Enhanced Productivity Browsers",
        }[self.value]


@dataclass(frozen=True)
class Browser:
    name: str
    org: str
    category: Category
    url: str               # official homepage
    open_source: bool      # is the BROWSER itself open source (AI features may not be)
    license: str           # SPDX-ish id, or "Proprietary"
    note: str = ""
    tags: tuple[str, ...] = field(default_factory=tuple)


# ---------------------------------------------------------------------------
# Registry — curated, public AI consumer browsers (links only).
# open_source reflects the browser itself; AI features are generally proprietary.
# ---------------------------------------------------------------------------
BROWSERS: list[Browser] = [
    # --- AI-native browsers ---
    Browser("Comet", "Perplexity", Category.ai_native,
            "https://www.perplexity.ai/comet", False, "Proprietary",
            note="Agentic AI browser built around search and task automation.",
            tags=("agentic", "search", "new")),
    Browser("Dia", "The Browser Company", Category.ai_native,
            "https://www.diabrowser.com", False, "Proprietary",
            note="AI-native browser from the makers of Arc; chat/assist over your tabs.",
            tags=("ai-native", "tabs")),

    # --- Browsers with a built-in AI assistant ---
    Browser("Microsoft Edge (Copilot)", "Microsoft", Category.ai_assistant,
            "https://www.microsoft.com/edge", False, "Proprietary",
            note="Chromium-based browser with the built-in Copilot assistant.",
            tags=("copilot", "chromium")),
    Browser("Google Chrome (Gemini)", "Google", Category.ai_assistant,
            "https://www.google.com/chrome", False, "Proprietary",
            note="Chromium-based browser adding Gemini-powered AI features.",
            tags=("gemini", "chromium")),
    Browser("Brave (Leo)", "Brave", Category.ai_assistant,
            "https://brave.com", True, "MPL-2.0",
            note="Open-source, Chromium-based privacy browser with the Leo AI assistant.",
            tags=("privacy", "leo", "open-source")),
    Browser("Opera (Aria)", "Opera", Category.ai_assistant,
            "https://www.opera.com", False, "Proprietary",
            note="Browser with the built-in Aria AI assistant and agentic features.",
            tags=("aria", "assistant")),
    Browser("Firefox (AI sidebar)", "Mozilla", Category.ai_assistant,
            "https://www.mozilla.org/firefox/", True, "MPL-2.0",
            note="Open-source browser with an optional AI chatbot sidebar.",
            tags=("open-source", "sidebar")),

    # --- AI-enhanced productivity browsers ---
    Browser("Arc", "The Browser Company", Category.productivity,
            "https://arc.net", False, "Proprietary",
            note="Productivity-focused browser with AI features (Arc Max).",
            tags=("productivity", "arc-max")),
]
