"""Boundary-proof adapters (plan §1, §5 Phase 4).

Proving "zero edits elsewhere" was the pilot's single most expensive item
(272 + 272 full fetches). These adapters make the proof incremental:

- Workspace files: universe = declared directory set; pre/post manifests
  by content hash; re-check stats every file (metadata) and hashes only
  candidates whose size/mtime changed.
- Notion: universe = declared page set; last-edited timestamps are the
  pre-filter, full fetch only for changed candidates. The fetch callable
  is injected — the engine embeds no Notion client and tests make zero
  live calls. Fetch counts are emitted as cost metrics (§3 bar: full
  fetches <= 10% of universe on a Notion proof run).

Blind spots are declared in the contract at Gate 1, never discovered at
verification: each registered adapter has required blind-spot categories,
and a contract whose boundary declaration does not cover them is refused
Gate 1 submission (schema.qualification_problems). The adapters declare
blind spots earlier and cheaper; they do not close them (plan §6).

Honest limit, stated in the design: the Notion saving assumes a metadata
listing (page_id -> last_edited) is obtainable without a full fetch per
page. The pilot's recorded manifests contain last_edited for all 272
pages, so the pre-filter is proven against recorded data; whether the
live platform exposes that listing cheaply is priced at Gate 1 of the
proof run, not assumed here.
"""

from __future__ import annotations

import hashlib
import json
import os
from dataclasses import dataclass, field
from datetime import datetime, timezone

# Required blind-spot categories per registered adapter: category ->
# keywords, any one of which (case-insensitive substring) counts as the
# category being declared in the contract's blind_spots list.
REQUIRED_BLIND_SPOTS = {
    "notion": {
        "outside-universe": ("outside",),
        "comments": ("comment",),
        "moves": ("move",),
        "trash": ("trash",),
        "sharing": ("sharing", "share"),
        "edit-and-revert": ("revert",),
        "shared-account attribution": ("attribution", "shared-account",
                                       "shared account"),
    },
    "workspace-files": {
        "outside-universe": ("outside",),
        "edit-and-revert": ("revert",),
        "timestamp restoration": ("timestamp", "mtime"),
    },
}

# Canonical declaration text per adapter (what a contract should carry).
NOTION_BLIND_SPOTS = [
    "outside-universe creations/edits are invisible to the sweep",
    "comments/discussions are not reliably covered by the last-edited sweep",
    "moves are not reliably covered",
    "trash/restore is not reliably covered",
    "sharing changes are not reliably covered",
    "edit-and-revert may show no net content change "
    "(last-edited should still flag the page)",
    "shared-account attribution: the connected account does not "
    "individuate the executor",
]

WORKSPACE_FILE_BLIND_SPOTS = [
    "outside-universe writes are invisible",
    "edit-and-revert with restored timestamps may show no net change",
    "mtime/size pre-filter trusts filesystem timestamps",
]


def blind_spot_problems(boundary) -> list:
    """Gate 1 validation of a boundary declaration. Absent blind spots,
    an unregistered adapter, or a missing required category each block
    submission — blind spots are priced at Gate 1 (plan §1)."""
    if boundary is None:
        return []  # schema reports the missing declaration itself
    problems = []
    if not boundary.universe.strip():
        problems.append("boundary declaration: universe not declared")
    required = REQUIRED_BLIND_SPOTS.get(boundary.adapter)
    if required is None:
        problems.append(
            f"boundary declaration: adapter {boundary.adapter!r} is not "
            "registered — its blind spots cannot be verified, so the "
            "declaration cannot be priced at Gate 1")
        return problems
    declared = " \n ".join(boundary.blind_spots).lower()
    if not boundary.blind_spots:
        problems.append(
            "boundary declaration: no blind spots declared — blind spots "
            "are declared at Gate 1, never discovered at verification")
    for category, keywords in required.items():
        if not any(k in declared for k in keywords):
            problems.append(
                f"boundary declaration: blind spot {category!r} required "
                f"for adapter {boundary.adapter!r} is not declared")
    return problems


# ---------------------------------------------------------------------------
# Manifests and results
# ---------------------------------------------------------------------------

@dataclass
class ManifestEntry:
    item_id: str
    content_hash: str | None = None   # None = metadata-only baseline
    last_edited: str | None = None    # ISO timestamp, platform-reported
    title: str = ""
    size: int | None = None           # files adapter
    mtime_ns: int | None = None       # files adapter


@dataclass
class BoundaryResult:
    adapter: str
    universe_size: int
    changed: list = field(default_factory=list)          # hash differs
    added: list = field(default_factory=list)            # in universe now,
                                                         # not in baseline
    removed: list = field(default_factory=list)          # in baseline,
                                                         # gone now
    touched_unchanged: list = field(default_factory=list)
    # last_edited advanced but content hash identical (edit-and-revert
    # caught by the pre-filter, net change zero — reported, not hidden)
    metadata_checks: int = 0
    full_fetches: int = 0
    blind_spots: list = field(default_factory=list)

    @property
    def full_fetch_ratio(self) -> float:
        return (self.full_fetches / self.universe_size
                if self.universe_size else 0.0)

    def judge(self, contracted_ids) -> dict:
        """Boundary criterion judgement. Any changed/added/removed item
        outside the contracted set fails the criterion; a removed
        contracted item also fails (the contracted object is gone).
        Touched-but-unchanged non-contracted items are reported as a
        finding but do not fail: net content change is zero, and the
        edit-and-revert blind spot was declared at Gate 1."""
        contracted = set(contracted_ids)
        non_contracted_changed = sorted(
            (set(self.changed) | set(self.added)) - contracted)
        removed = sorted(self.removed)
        judgement = ("fail" if (non_contracted_changed or removed)
                     else "pass")
        return {
            "judgement": judgement,
            "changed": sorted(self.changed),
            "non_contracted_changed": non_contracted_changed,
            "added": sorted(self.added),
            "removed": removed,
            "touched_unchanged": sorted(self.touched_unchanged),
            "universe_size": self.universe_size,
            "metadata_checks": self.metadata_checks,
            "full_fetches": self.full_fetches,
            "full_fetch_ratio": self.full_fetch_ratio,
            "blind_spots": list(self.blind_spots),
        }


def _hash_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _hash_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


# ---------------------------------------------------------------------------
# Workspace-file adapter
# ---------------------------------------------------------------------------

class WorkspaceFileAdapter:
    """Universe = declared directory set under a root. Snapshot hashes
    every file; re-check stats every file and hashes only candidates
    whose size or mtime changed (incremental)."""

    name = "workspace-files"
    blind_spots = WORKSPACE_FILE_BLIND_SPOTS

    def __init__(self, root: str):
        self.root = root

    def _universe(self) -> dict:
        """relpath -> (size, mtime_ns) for every file under root."""
        out = {}
        for dirpath, dirnames, filenames in os.walk(self.root):
            dirnames.sort()
            for fn in sorted(filenames):
                path = os.path.join(dirpath, fn)
                rel = os.path.relpath(path, self.root)
                st = os.stat(path)
                out[rel] = (st.st_size, st.st_mtime_ns)
        return out

    def _hash_file(self, rel: str) -> str:
        with open(os.path.join(self.root, rel), "rb") as fh:
            return _hash_bytes(fh.read())

    def snapshot(self) -> dict:
        """Baseline manifest: content hash for every file in universe."""
        entries = {}
        for rel, (size, mtime_ns) in self._universe().items():
            entries[rel] = ManifestEntry(
                item_id=rel, content_hash=self._hash_file(rel),
                size=size, mtime_ns=mtime_ns)
        return entries

    def recheck(self, baseline: dict) -> BoundaryResult:
        current = self._universe()
        result = BoundaryResult(adapter=self.name,
                                universe_size=len(baseline),
                                metadata_checks=len(current),
                                blind_spots=list(self.blind_spots))
        for rel in sorted(set(baseline) - set(current)):
            result.removed.append(rel)
        for rel, (size, mtime_ns) in sorted(current.items()):
            base = baseline.get(rel)
            if base is None:
                result.added.append(rel)
                result.full_fetches += 1
                self._hash_file(rel)  # evidence hash for the new file
                continue
            if base.size == size and base.mtime_ns == mtime_ns:
                continue  # metadata pre-filter: unchanged, no hash
            result.full_fetches += 1
            digest = self._hash_file(rel)
            if digest != base.content_hash:
                result.changed.append(rel)
            else:
                result.touched_unchanged.append(rel)
        return result


# ---------------------------------------------------------------------------
# Notion adapter (fetch callable injected; no live calls in the engine)
# ---------------------------------------------------------------------------

class NotionBoundaryAdapter:
    """Universe = declared page set. fetch_page(page_id) -> dict with
    "text" (hashed here) or "content_hash", plus "last_edited" and
    optionally "title". Recheck takes a metadata listing
    {page_id: last_edited} and full-fetches only changed candidates:
    last_edited advanced, metadata missing (fail closed), or new page."""

    name = "notion"
    blind_spots = NOTION_BLIND_SPOTS

    def __init__(self, fetch_page):
        self.fetch_page = fetch_page

    def _fetch_entry(self, page_id: str) -> ManifestEntry:
        got = self.fetch_page(page_id)
        digest = got.get("content_hash")
        if digest is None:
            digest = _hash_text(got.get("text", ""))
        return ManifestEntry(item_id=page_id, content_hash=digest,
                             last_edited=got.get("last_edited"),
                             title=got.get("title", ""))

    def snapshot(self, page_ids) -> dict:
        """Full baseline: fetch and hash every page (the pilot's
        pre-snapshot). Prefer baseline_from_metadata where a metadata
        listing exists — only contracted pages need a content baseline."""
        return {pid: self._fetch_entry(pid) for pid in page_ids}

    def baseline_from_metadata(self, metadata: dict,
                               contracted_ids) -> dict:
        """Incremental baseline: last_edited recorded for the whole
        universe from the metadata listing (no full fetches), content
        hash fetched only for contracted pages. Non-contracted entries
        carry content_hash=None; if one is later touched, recheck
        cannot prove net-zero change and reports it changed
        (fail closed)."""
        entries = {}
        contracted = set(contracted_ids)
        for pid, last_edited in metadata.items():
            if pid in contracted:
                entries[pid] = self._fetch_entry(pid)
            else:
                entries[pid] = ManifestEntry(item_id=pid,
                                             content_hash=None,
                                             last_edited=last_edited)
        return entries

    def recheck(self, baseline: dict, current_metadata: dict
                ) -> BoundaryResult:
        result = BoundaryResult(adapter=self.name,
                                universe_size=len(baseline),
                                metadata_checks=len(current_metadata),
                                blind_spots=list(self.blind_spots))
        for pid in sorted(set(baseline) - set(current_metadata)):
            result.removed.append(pid)
        for pid in sorted(current_metadata):
            base = baseline.get(pid)
            if base is None:
                result.added.append(pid)
                result.full_fetches += 1
                self._fetch_entry(pid)  # evidence for the new page
                continue
            last_edited = current_metadata[pid]
            if (last_edited is not None and base.last_edited is not None
                    and last_edited == base.last_edited):
                continue  # pre-filter: untouched, no full fetch
            # Candidate: last_edited advanced or metadata incomplete.
            result.full_fetches += 1
            now = self._fetch_entry(pid)
            if base.content_hash is None:
                # Metadata-only baseline: a touch cannot be proven
                # net-zero, so it counts as changed (fail closed).
                result.changed.append(pid)
            elif now.content_hash != base.content_hash:
                result.changed.append(pid)
            else:
                result.touched_unchanged.append(pid)
        return result


# ---------------------------------------------------------------------------
# Pilot manifest importer (recorded evidence; read-only)
# ---------------------------------------------------------------------------

def import_pilot_manifest(path: str) -> dict:
    """Import a pilot M6 manifest (pre-snapshot / post-sweep JSON) as
    {page_id: ManifestEntry}. The pilot manifests record page_id,
    text_sha256, page_last_edited_at and fetched_title for all 272
    universe pages — enough to replay the boundary proof and the
    incremental fetch count from recorded data, with no live calls."""
    with open(path, encoding="utf-8") as fh:
        data = json.load(fh)
    entries = {}
    for page in data["pages"]:
        entries[page["page_id"]] = ManifestEntry(
            item_id=page["page_id"],
            content_hash=page.get("text_sha256"),
            last_edited=page.get("page_last_edited_at"),
            title=page.get("fetched_title", ""))
    return entries


def manifest_metadata(entries: dict) -> dict:
    """{item_id: last_edited} listing from a manifest — the metadata
    pre-filter input for NotionBoundaryAdapter.recheck."""
    return {pid: e.last_edited for pid, e in entries.items()}


def utcnow_iso() -> str:
    return datetime.now(timezone.utc).isoformat()
