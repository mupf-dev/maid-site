#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 MAID contributors
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Website von MAID (my AI desktop) – Angaben der Website; der Generator ist der gemeinsame Kern site-kit (kit/sitekit.py).

Aufruf:  python3 build.py            # baut nach docs/
         python3 build.py --out DIR  # anderes Zielverzeichnis
Aufbau der Inhalte, Kopffelder und Prüfungen: README.md und tools/INHALTSREGELN.md.
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "kit"))
import sitekit  # noqa: E402  (Kopie aus site-kit, siehe kit/README.md)

SITE_NAME = "MAID"
SITE_SHORT = "my AI desktop"
# Öffentliche Adresse (nur für Open-Graph-Angaben; alle Links der Seiten bleiben relativ)
SITE_URL = "https://mupf-dev.github.io/maid-site/"
# Pfad der Website auf dem Server (nur für die 404-Seite, die GitHub Pages unter beliebigen Pfaden ausliefert).
BASE_PATH = "/maid-site/"

LANGS = {
    "de": {
        "dir": "",
        "docs": "doku",
        "search": "suche.html",
        "index_json": "suche-index.json",
        "nav": [
            ("index.html", "Start"),
            ("funktionen.html", "Funktionen"),
            ("sicherheit.html", "Sicherheit & Governance"),
            ("entwickler.html", "Entwickler"),
            ("white-label.html", "White-Label"),
            ("vergleich.html", "Vergleich"),
            ("doku/index.html", "Doku"),
            ("mitmachen.html", "Kontakt"),
        ],
        "groups": [("konzept", "Architektur & Sicherheit"), ("betrieb", "Betrieb")],
        "t": {
            "skip": "Zum Inhalt springen", "menu": "Menü", "mainnav": "Hauptnavigation",
            "search": "Suche", "search_ph": "Suchen …", "home_label": "Startseite",
            "toc_label": "Inhalt dieser Seite", "toc_title": "Auf dieser Seite",
            "anchor": "Link zu diesem Abschnitt", "crumbs": "Brotkrumen", "start": "Start",
            "docs": "Dokumentation", "pager": "Weitere Seiten", "source": "Aufbereitet aus",
            "switch": "English", "switch_short": "EN", "switch_label": "English version of this page",
            "tagline": "Der White-Label-KI-Desktop für die eigene Infrastruktur – mit Sandbox, Richtlinien und Audit.",
            "og_title": "MAID – my AI desktop: KI-Desktop für private Infrastrukturen",
            "foot_license": 'Texte dieser Website unter <a href="https://creativecommons.org/licenses/by/4.0/deed.de" rel="license noopener">CC BY 4.0</a>. MAID selbst ist nicht quelloffen. Keine Cookies, kein Tracking, keine externen Ressourcen.',
            "foot_links": [("mitmachen.html#lizenz", "Lizenz"), ("mitmachen.html#sicherheit", "Sicherheitslücke melden"),
                           ("suche.html", "Suche"), ("impressum.html", "Impressum"), ("datenschutz.html", "Datenschutz")],
            "foot_nav": "Rechtliches und Service",
            "prefix_note": "",
            "docs_lead": "Architektur, Sicherheitsmodell und Betrieb von MAID.",
            "docs_desc": "Architektur, Sicherheit und Betrieb von MAID.",
            "docs_index_s": "Übersicht über Architektur, Sicherheit und Betrieb",
            "pages": "Seiten",
            "search_label": "Suchbegriff", "search_btn": "Suchen", "search_desc": "Volltextsuche",
            "search_noscript": 'Die Suche benötigt JavaScript. Alternativ: <a href="doku/index.html">Dokumentationsübersicht</a>.',
            "nf_title": "Seite nicht gefunden",
        },
    },
    "en": {
        "dir": "en/",
        "docs": "docs",
        "search": "search.html",
        "index_json": "search-index.json",
        "nav": [
            ("index.html", "Home"),
            ("features.html", "Features"),
            ("security.html", "Security & governance"),
            ("developers.html", "Developers"),
            ("white-label.html", "White label"),
            ("comparison.html", "Comparison"),
            ("docs/index.html", "Docs"),
            ("contribute.html", "Contact"),
        ],
        "groups": [("konzept", "Architecture & security"), ("betrieb", "Operations")],
        "t": {
            "skip": "Skip to content", "menu": "Menu", "mainnav": "Main navigation",
            "search": "Search", "search_ph": "Search …", "home_label": "Home",
            "toc_label": "Contents of this page", "toc_title": "On this page",
            "anchor": "Link to this section", "crumbs": "Breadcrumb", "start": "Home",
            "docs": "Docs", "pager": "More pages", "source": "Adapted from",
            "switch": "Deutsch", "switch_short": "DE", "switch_label": "Deutsche Fassung dieser Seite",
            "tagline": "The white-label AI desktop for your own infrastructure – with sandboxing, policies and audit.",
            "og_title": "MAID – my AI desktop: the AI desktop for private infrastructure",
            "foot_license": 'Website texts under <a href="https://creativecommons.org/licenses/by/4.0/deed.en" rel="license noopener">CC BY 4.0</a>. MAID itself is not open source. No cookies, no tracking, no third-party resources.',
            "foot_links": [("contribute.html#license", "License"), ("contribute.html#security", "Report a vulnerability"),
                           ("search.html", "Search"), ("legal-notice.html", "Legal notice"), ("privacy.html", "Privacy policy")],
            "foot_nav": "Legal and service",
            "prefix_note": "",
            "docs_lead": "Architecture, security model and operations of MAID.",
            "docs_desc": "Architecture, security and operations of MAID.",
            "docs_index_s": "Overview of architecture, security and operations",
            "pages": "Pages",
            "search_label": "Search term", "search_btn": "Search", "search_desc": "Full-text search",
            "search_noscript": 'Search needs JavaScript. Alternatively, browse the <a href="docs/index.html">documentation overview</a>.',
            "nf_title": "Page not found",
        },
    },
}

# Logo: die MAID-Eule (orange, feste Farben – bewusst unabhängig vom grünen Seitenakzent)
LOGO_SVG = (
    '<svg class="logo" viewBox="0 0 512 512" width="28" height="28" aria-hidden="true" focusable="false">'
    '<rect x="16" y="16" width="480" height="480" rx="112" fill="#F76707"/><path d="M146 176 L132 92 L206 140 Z M366 176 L380 92 L306 140 Z" fill="#FFF4E6"/><path d="M256 120 C352 120 392 186 392 268 C392 364 330 424 256 424 C182 424 120 364 120 268 C120 186 160 120 256 120 Z" fill="#FFF4E6"/><circle cx="204" cy="236" r="54" fill="#fff" stroke="#C2410C" stroke-width="12"/><circle cx="308" cy="236" r="54" fill="#fff" stroke="#C2410C" stroke-width="12"/><circle cx="212" cy="240" r="26" fill="#3B1F0E"/><circle cx="300" cy="240" r="26" fill="#3B1F0E"/><path d="M256 270 L236 294 L256 322 L276 294 Z" fill="#E8590C"/></svg>'
)

# Umbruchstellen der Kopfzeile (px): kompakt, enger, Menü-Schalter – abhängig von der Länge der Navigation.
# Werte so wählen, dass die Kopfzeile bis zur dritten Stelle einzeilig bleibt (im Browser schmaler ziehen).
NAV_BREAKPOINTS = (1340, 1240, 1160)

sitekit.configure(
    root=ROOT, site_name=SITE_NAME, site_short=SITE_SHORT, base_path=BASE_PATH,
    site_url=SITE_URL, og_image="assets/img/ui/vorschau.webp",  # 1200×630, Ausschnitt der Startansicht (dunkel)
    nav_breakpoints=NAV_BREAKPOINTS, langs=LANGS, logo_svg=LOGO_SVG,
)

if __name__ == "__main__":
    sys.exit(sitekit.run())
