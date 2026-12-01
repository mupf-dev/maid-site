#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 MAID contributors
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Prüft die generierte Website (und die Quellen) auf verbotene Inhalte – Muster dieser Website.

Die Prüflogik und die gemeinsamen Muster stehen im Kern site-kit (kit/leakcheck.py).
Endet mit Code 1, wenn etwas gefunden wird. Nur Standardbibliothek.

Aufruf:  python3 check-leaks.py [VERZEICHNIS ...]   (Standard: docs content)
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "kit"))
import leakcheck as lc  # noqa: E402  (Kopie aus site-kit, siehe kit/README.md)

lc.PATTERNS += [
    ("Ticketschlüssel", re.compile(r"\b(MIEF|R)-\d{2,3}\b", re.I)),  # Schlüssel im internen Projektmanagement / Review-Befunde
    # Der Code ist nicht öffentlich: kein technischer Projektname, keine Betriebs-Instanz, keine Kunden/Tenants
    ("Interne Namen/Instanzen", re.compile(r"aidesk|miefda[-. ]?(desktop|org|ai)|api\.miefda|updates\.miefda|git\.miefda|pm\.miefda|stmdesk|bridging|bridget|\bforgejo\b", re.I)),
    ("Tenant-/App-IDs", re.compile(r"\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b", re.I)),
]
# Rust-Projekte: lc.PATTERNS += lc.RUST_PATTERNS

lc.ALLOW_LINES += [
    # öffentliche Adressen des Projekts (Repository und diese Website); sonst bleibt der Accountname verboten
    re.compile(r"mupf-dev\.github\.io/maid-site/"),
]

if __name__ == "__main__":
    sys.exit(lc.run(ROOT, sys.argv[1:]))
