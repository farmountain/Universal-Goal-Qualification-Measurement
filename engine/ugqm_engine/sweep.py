"""Version-changes sweep response parser (fix phase, Fix 4).

Proof run 1 defect: a coordinator sweep parser misclassified
rate-limited responses as checked/0-changes, invalidating the first
boundary post-sweep and part of the drift-completion sweep. It was
caught pre-verdict only because 40 known edits had to show as changed.

Rule mechanised here: a page counts as checked ONLY on a well-formed
"changes" response. Rate-limited, quota, approval-denied, error, and
unavailable responses are never checked, never 0-changes. Anything
unparseable fails closed as error.
"""

from __future__ import annotations

import json

CHECKED = "checked"
RATE_LIMITED = "rate_limited"
ERROR = "error"
UNAVAILABLE = "unavailable"

_RATE_MARKERS = ("rate", "quota", "429", "limit", "too many")


def _error_kind(message: str) -> str:
    low = message.lower()
    if any(k in low for k in _RATE_MARKERS):
        return RATE_LIMITED
    return ERROR


def classify_version_changes_response(raw) -> dict:
    """Classify one notion-get-version-changes response.

    Accepts the raw CLI JSON (dict or str) in any of the shapes the
    connector returns. Returns {status, changes, authors, error} where
    changes is an int only when status == "checked", else None.
    """
    def fail(kind, message):
        return {"status": kind, "changes": None, "authors": [],
                "error": str(message)[:400]}

    if isinstance(raw, str):
        try:
            raw = json.loads(raw)
        except Exception:
            return fail(_error_kind(raw), raw)
    if not isinstance(raw, dict):
        return fail(ERROR, f"unexpected response type {type(raw).__name__}")

    if raw.get("ok") is False or raw.get("error"):
        msg = str(raw.get("error") or raw)
        return fail(_error_kind(msg), msg)

    sc = raw.get("structured_content") or raw.get("structuredContent")
    if sc is None and isinstance(raw.get("result"), dict):
        sc = raw["result"].get("structuredContent") \
            or raw["result"].get("structured_content")
    if sc is None:
        content = raw.get("content") or (raw.get("result") or {}).get("content")
        if content and isinstance(content, list) and content[0].get("text"):
            try:
                sc = json.loads(content[0]["text"])
            except Exception as exc:
                return fail(ERROR, f"unparseable content text: {exc}")
    if sc is None and raw.get("type") in ("changes", "unavailable"):
        sc = raw
    if not isinstance(sc, dict):
        return fail(ERROR, f"unexpected response shape: {str(raw)[:200]}")
    if sc.get("error"):
        return fail(_error_kind(str(sc["error"])), sc["error"])
    if sc.get("type") == "unavailable":
        return {"status": UNAVAILABLE, "changes": None, "authors": [],
                "error": str(sc.get("reason", "unavailable"))[:400]}
    if sc.get("type") != "changes" or not isinstance(sc.get("changes"), list):
        return fail(ERROR, f"unexpected response shape: {str(sc)[:200]}")
    return {
        "status": CHECKED,
        "changes": len(sc["changes"]),
        "authors": [a.get("name") for a in sc.get("authors", [])
                    if isinstance(a, dict)],
        "changes_detail": [
            {"type": c.get("type"), "action": c.get("action"),
             "first_edit_time": c.get("first_edit_time"),
             "last_edit_time": c.get("last_edit_time")}
            for c in sc["changes"] if isinstance(c, dict)],
        "error": "",
    }
