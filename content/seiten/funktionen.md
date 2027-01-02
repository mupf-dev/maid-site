---
title: Funktionen
summary: Was MAID heute kann – Chat, Cowork und Code, Projekte, Artefakte, geplante Aufgaben, Telefon-Assistent, lokale Modelle und Web-App.
toc: ja
---
MAID besteht aus drei Teilen: der **Desktop-App** für Windows, macOS und Linux, der **Web-App** (PWA, auch mobil)
und dem **Hub**, dem Server in Ihrer Infrastruktur. Der Hub verwaltet Anmeldung, Richtlinien, Audit, Cloud-Sitzungen,
Telefon und das Teilen von Ergebnissen.

> **Stand:** Dezember 2026, Versionsreihe 0.0.x. Funktionen mit dem Hinweis *in Arbeit* sind auf dem
> Entwicklungsstand vorhanden, aber noch nicht in einer veröffentlichten Version.

## Drei Arbeitsmodi

| Modus | Wofür | Wo läuft der Agent |
|---|---|---|
| **Chat** | Fragen, Texte, Recherche mit Websuche und WebFetch, Anhänge per Einfügen oder Ziehen | – |
| **Cowork** | Agent bearbeitet Dateien, führt Befehle aus, erstellt Dokumente | in einem Container je Unterhaltung |
| **Code** | Agentisches Programmieren im Git-Projekt | auf dem Rechner oder – per Richtlinie erzwingbar – im Container |

Während ein Agent arbeitet, lassen sich Nachrichten nachschieben; mehrere Unterhaltungen laufen gleichzeitig.

- **Arbeitsordner im laufenden Chat:** Ein begonnener Chat bekommt bei Bedarf einen Arbeitsordner und arbeitet mit
  Dateien und Befehlen weiter, mit dem bisherigen Verlauf – im Desktop und in der Cloud. Braucht eine Aufgabe Dateien, schlägt
  der Assistent das selbst vor; ohne Bestätigung ändert sich nichts.
- **Rückfragen mit Auswahl:** Ist ein Auftrag unklar, fragt das Modell mit einer Karte nach und arbeitet nach der
  Antwort weiter.

::: html
<figure class="shot">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/img/ui/agenten-dunkel.webp" width="1280" height="900">
    <img src="assets/img/ui/agenten-hell.webp" width="1280" height="900" loading="lazy" decoding="async" alt="MAID-Desktop-App mit einer Unterhaltung, in der drei Unteragenten parallel gearbeitet haben: rechts das Agenten-Panel mit „Doku durchsehen“ und „Tests auswerten“ (fertig) sowie „Abhängigkeiten prüfen“ (abgebrochen), je mit Dauer, Tokens und Werkzeugaufrufen.">
  </picture>
  <figcaption>Unteragenten im Agenten-Panel – echte Oberfläche, fiktive Beispieldaten.</figcaption>
</figure>
:::

## Cloud-Sitzungen

Agenten-Unterhaltungen können auf dem Hub weiterlaufen, auch wenn der Rechner zugeklappt ist. Eine Unterhaltung lässt
sich vom Rechner in die Cloud übergeben und zurückholen. Jede Cloud-Unterhaltung bekommt einen eigenen Container.

## Projekte, Memory und Suche

- **Projekte** mit eigenen Anweisungen, Wissen (durchsuchbar), Arbeitsordner und Projekt-Memory; Projekte lassen sich
  als „nur lokal“ anlegen.
- **Memory** und **Chatsuche** über frühere Unterhaltungen; in der Web-App durchsucht sie Titel, Fragen und Antworten
  eigener und geteilter Cloud-Unterhaltungen.
- **Export:** Unterhaltungen lassen sich als Markdown-Datei speichern.
- **Bereich „Geteilt“** für Unterhaltungen und Ergebnisse aus dem Team.

## Artefakte

Agenten erzeugen interaktive Artefakte – Seiten, Dashboards, Formulare, Umfragen. Sie laufen abgeschottet ohne
Netzzugriff und lassen sich mit Teams, der ganzen Organisation oder per widerrufbarem Freigabelink teilen. Eine
eingebaute Datenablage macht Formulare und Dashboards mit Live-Aktualisierung möglich.

## Geplante Aufgaben

Wiederkehrende Aufgaben per Cron-Ausdruck – in der Cloud (läuft immer) oder auf dem eigenen Rechner – und mit
Kolleginnen und Kollegen teilbar.

## Telefon-Assistent

Der Hub kann eine eigene Rufnummer (SIP) bedienen:

- Gesprächsart **klassisch** (Spracherkennung, Modell, Sprachausgabe) oder **Realtime** mit etwa 0,5–1,3 Sekunden Antwortzeit
- **Vertrauensstufen mit PIN** – erst nach Bestätigung stehen Werkzeuge und Wissen zur Verfügung
- ausgehende Anrufe, Zugriff auf freigegebene MCP-Werkzeuge
- Ansage weist auf KI und Transkription hin, **kein Audio-Mitschnitt**

## Sprache

Diktat, Vorlesen und ein Sprachmodus. Die Transkription läuft lokal (whisper.cpp). Dazu Meeting-Protokolle
mit Entscheidungen und Aufgaben; das Audio wird nach der Verarbeitung gelöscht.

## Modelle

| Modellquelle | Beschreibung |
|---|---|
| **Gateway** | Ihr Modell-Gateway (OpenAI-kompatibel, z. B. LiteLLM). Die Modellliste kommt dynamisch aus dem Gateway und lässt sich per Richtlinie einschränken. Erprobt vor allem mit Claude-Modellen. |
| **Hub (LLM-Relay)** | Der Hub leitet Anfragen weiter und prüft Modell, Budget, Sperre, Größe und Rate. Clients sehen keine Modell-Schlüssel. |
| **Lokal** | Eingebautes llama.cpp mit Modellkatalog (optional CUDA), Ollama, LM Studio oder jede OpenAI-kompatible Adresse auf dem eigenen Rechner. |

Die Modellquelle wird **je Unterhaltung** gewählt. Mehr dazu unter [Sicherheit & Governance](sicherheit.html#secure-mode).

## Erweiterungen

MCP-Server (lokal und entfernt, auch mit OAuth-Anmeldung im Browser), signierte MCP-Bundles (.mcpb), Skills und Plugins mit Slash-Befehlen. Mitgeliefert
werden Office-Skills (Word, Excel, PowerPoint, PDF) und eine eingebaute Hilfe, die Fragen zum Produkt im Chat
beantwortet. Details: [Für Entwickler](entwickler.html).

## Komfort

Schnelleingabe per Tastenkürzel, Symbol im Infobereich, Befehlspalette, Benachrichtigungen (auch Web-Push in der
PWA), Einrichtungsassistent mit den Wegen „Nur lokal“ oder „Mit Firmenkonto“.
