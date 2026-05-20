from __future__ import annotations

PROFILE_HINTS = {
    "cli": {
        "keywords": ["usage", "command", "install", "example", "quick start", "quickstart"],
        "must_have": ["installation command", "usage example", "test instructions"],
    },
    "library": {
        "keywords": ["api", "import", "install", "example", "version", "reference"],
        "must_have": ["install instructions", "minimal API example", "versioning notes"],
    },
    "app": {
        "keywords": ["screenshot", "demo", "configuration", "deploy", "run"],
        "must_have": ["screenshot or demo", "run instructions", "configuration notes"],
    },
    "research": {
        "keywords": ["citation", "dataset", "model", "reproduce", "paper", "benchmark"],
        "must_have": ["reproducibility steps", "data/model notes", "citation guidance"],
    },
    "security-poc": {
        "keywords": ["disclaimer", "affected", "mitigation", "cve", "reproduce", "legal"],
        "must_have": ["legal disclaimer", "affected versions", "mitigation guidance"],
    },
}


def profile_keywords(profile: str) -> list[str]:
    return list(PROFILE_HINTS.get(profile, PROFILE_HINTS["cli"])["keywords"])


def profile_must_have(profile: str) -> list[str]:
    return list(PROFILE_HINTS.get(profile, PROFILE_HINTS["cli"])["must_have"])
