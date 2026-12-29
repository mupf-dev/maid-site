---
title: Sicherheit & Governance
summary: Sandbox je Agent, Egress-Filter, zentrale Richtlinien, Audit ohne Inhalte, Secure-Mode mit lokalen Modellen, Entra-ID, Budgets und Lieferketten-Nachweise.
toc: ja
---
KI-Agenten lesen Dateien, führen Befehle aus und rufen Websites auf. MAID behandelt jeden Agenten deshalb als
**nicht vertrauenswürdigen Prozess**: Er läuft isoliert, sein Netzverkehr wird gefiltert, und was er darf, legt die
Organisation fest.

> **Stand:** Dezember 2026. Punkte mit *in Arbeit* sind auf dem Entwicklungsstand vorhanden, aber noch nicht
> veröffentlicht. MAID liefert Bausteine für Ihre Compliance – das Produkt ist nicht zertifiziert.

## Agenten-Sandbox {#sandbox}

- **Ein Container je Unterhaltung** (Docker oder Podman), unter Windows alternativ in einer eigenen WSL-Distribution
  ohne Docker.
- Nicht privilegiert, nur einzelne Rechte, nur der Arbeitsordner ist sichtbar.
- **Strenger Modus:** schreibgeschütztes Root-Dateisystem, alle Rechte entzogen, `no-new-privileges`.
- Grenzen für Speicher, CPU, Prozesse und temporären Speicher einstellbar.
- Die Richtlinie „Sandbox für Code“ zwingt auch den Code-Modus in den Container.
- **Cloud:** Jede Cloud-Unterhaltung bekommt einen eigenen Container. Der Hub selbst hat keinen Zugriff auf den
  Docker-Socket, sondern nur über einen filternden Proxy; ein Prüfskript belegt die Isolation.

## Egress-Filter {#egress}

Die Sandbox erreicht nur das Modell-Gateway und freigegebene Ziele. Alles andere wird mit **403 und Begründung**
abgewiesen.

Zentrale Netzregeln der Organisation –

- Freigabe- und Sperrliste,
- vier Egress-Modi bis **„Nur das Modell“**,
- optionaler Unternehmens-Proxy,
- gültig auch für Cloud-Sitzungen, WebFetch und den Agent-Browser.

## Secure-Mode und lokale Modelle {#secure-mode}

- Die **Modellquelle** (lokal, Gateway, Hub) wird je Unterhaltung gewählt; Richtlinien können eine Mindeststufe vorgeben.
- Die Stufe **„Offline“** erlaubt nur Verbindungen zum eigenen Rechner.
- Lokale Unterhaltungen bleiben **dauerhaft lokal**: kein Sync, keine Übergabe in die Cloud, kein Veröffentlichen.
- Memory, Chatsuche und Projektwissen aus lokalen Unterhaltungen gelangen nicht an das Gateway.
- Downloads lokaler Modelle lassen sich über einen eigenen Spiegel führen oder sperren.

## Richtlinien {#richtlinien}

Rund **40 Richtlinienfelder**, unter anderem:

| Bereich | Beispiele |
|---|---|
| Modelle und Modi | erlaubte Modelle, Chat/Cowork/Code, Secure-Mode-Mindeststufe |
| Werkzeuge | gesperrte Werkzeuge, MCP-Server, MCP nur mit lokalen Modellen |
| Sandbox und Netz | Sandbox-Pflicht, Egress-Modus, Frei-/Sperrlisten |
| Browser | nur freigegebene Websites, interne Adressen, Anmelde- und Bezahlseiten |
| Teilen | Freigabelinks, Veröffentlichen von Artefakten |
| Betrieb | Mindestversion des Desktops, Telefon, Budgets |

Richtlinien werden von **Standard → Organisation → Team → Person** zusammengeführt. Felder lassen sich als
**verbindlich** markieren, eine Vorschau zeigt die wirksame Richtlinie je Person. Vorlagen: *Streng*, *Standard*,
*Entwickler*, *Nur lokal* und *Compliance*.

**Anweisungen der Organisation:** Admins legen einen Text fest, den der Assistent in jeder neuen Unterhaltung
mitbekommt. Teams können ihn ergänzen, alle Personen können den für sie geltenden Text lesen.

Veraltete Desktop-Versionen unterhalb der Mindestversion bekommen keine Daten und keine Schlüssel mehr.

## Berechtigungen für Werkzeuge {#berechtigungen}

Werkzeugaufrufe der Agenten gibt die Person im Dialog frei; per Richtlinie gesperrte Werkzeuge sind gar nicht
verfügbar. Plugins können diesen Dialog nicht umgehen.

## Audit und Nachweis {#audit}

- **Audit-Log** für Anmeldungen, Freigaben, MCP-Aufrufe, Änderungen an Richtlinien, Budgets, Erweiterungen und
  Projekten – **ohne Inhalte und ohne Schlüssel**. Aufbewahrung einstellbar (Standard 365 Tage).
- **Manipulationsschutz:** Die Einträge bilden eine Hash-Kette, deren Prüfung Veränderungen anzeigt. Sie bleibt
  auch prüfbar, wenn personenbezogene Daten gelöschter Benutzer entfernt werden.
- **Weiterleitung:** Das Audit-Log lässt sich laufend per OpenTelemetry an ein SIEM senden (Standard: aus).
- **Nachweis je Gerät** – „Richtlinie angewendet / veraltet“, „Sandbox fehlt“ – und Protokoll gesperrter
  Ziele aus Sandbox, WebFetch, Browser und Cloud.
- Das LLM-Relay protokolliert nur Metadaten.

## Identität, Rollen, Budgets {#identitaet}

- **Microsoft Entra ID** (SSO): Admin-Rolle über eine App-Rolle, Entra-Gruppen werden zu Teams; lokale Teams und
  das Sperren von Personen sind möglich. Terraform-Vorlagen für die App-Registrierung liegen bei.
- **SCIM 2.0** aus Entra ID: Personen und Gruppen werden automatisch angelegt, geändert und gesperrt.
- Rollen *Admin* und *Mitglied*, Zusatzrechte für Telefon und Projekt-Reporting, ein nicht sperrbarer Notfall-Admin.
- **Budgets** je Person, Team und Organisation über persönliche virtuelle Gateway-Schlüssel – oder die IT verwaltet
  ihr zentrales Gateway selbst.
- **Projekt-Reporting** nach Projektnummer mit Datenschutzschwellen (Mindestgruppengröße, Auswertung je Person
  abschaltbar, Aufbewahrung).

## Schlüssel und Geheimnisse {#secrets}

- Schlüssel liegen in der sicheren Ablage des Betriebssystems (Windows DPAPI, macOS Keychain, Linux Secret Service).
- Zugangsdaten für MCP-Server werden verschlüsselt gespeichert und nur maskiert angezeigt.
- Mit der Modellquelle *Hub* verlassen die Gateway-Schlüssel das Backend nie.

## Artefakte und Freigaben {#artefakte}

Artefakte laufen in einem abgeschotteten Rahmen mit eigener Herkunft und strenger Content-Security-Policy ohne
Netzzugriff. Veröffentlichte Artefakte kommen von einer separaten Adresse ohne Cookies; Freigabelinks sind
widerrufbar und haben eigene Rechte.

## Erweiterungen {#erweiterungen}

MCP-Bundles (.mcpb) werden auf ihre Signatur geprüft – Bundles mit ungültiger Signatur werden immer abgelehnt.
Admins verteilen Erweiterungen zentral als **Pflicht** oder **Angebot**, mit verschlüsselten Vorgaben.

## Lieferkette {#lieferkette}

Zu jeder Auslieferung gehören eine **SBOM im Format CycloneDX 1.6**, Third-Party-Notices und eine Lizenzprüfung
nach festgelegter Richtlinie – ausgerichtet auf die Anforderungen des Cyber Resilience Act.

Offen und ehrlich: Die Code-Signatur der Installer ist vorbereitet, für Windows aber noch nicht aktiv; macOS-Builds
sind derzeit nur ad-hoc signiert.

## Regelwerke {#regelwerke}

Entwicklung und Reviews orientieren sich an einem Prüfkatalog zu **EU AI Act, Cyber Resilience Act, DSGVO, NIS2,
ISO/IEC 42001 und 27001** sowie den **OWASP Top 10 für LLM-Anwendungen**. Das ist ein Prüfrahmen für die
Entwicklung, keine Zertifizierung.
