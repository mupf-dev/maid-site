---
title: Architektur
summary: Aufbau von MAID – Desktop-App, Web-App und Hub, Modellquellen, Sandbox und Egress-Filter, Datenflüsse.
group: konzept
order: 10
quelle: Betriebshandbuch
---
## Bausteine

| Baustein | Aufgabe |
|---|---|
| **Desktop-App** | Electron-App für Windows, macOS und Linux: Chat, Cowork, Code, lokale Modelle, lokale Entwickler-API, Sandbox-Steuerung |
| **Web-App** | PWA im Browser, auch mobil, mit Web-Push |
| **Hub** | Server in Ihrer Infrastruktur: Anmeldung (Entra ID), Richtlinien, Audit-Log, Cloud-Sitzungen, Artefakte und Freigaben, geplante Aufgaben, Telefon, LLM-Relay |
| **Agenten-Container** | ein Container je Agenten-Unterhaltung – auf dem Rechner oder auf dem Server |
| **Egress-Filter** | einziger Weg der Sandbox ins Netz: Modell-Gateway und freigegebene Ziele |
| **Modell-Gateway** | Ihr OpenAI-kompatibles Gateway (z. B. LiteLLM) – oder lokale Modelle |

## Datenfluss einer Agenten-Anfrage

1. Die Desktop-App lädt beim Start die wirksame **Richtlinie** vom Hub und meldet, welche Version sie anwendet.
2. Die Person wählt **Modus** und **Modellquelle** (lokal, Gateway, Hub).
3. Der Agent startet in einem **Container**, der nur den Arbeitsordner sieht.
4. Werkzeugaufrufe gehen durch den **Berechtigungsdialog**; gesperrte Werkzeuge stehen nicht zur Verfügung.
5. Netzzugriffe laufen über den **Egress-Filter**; gesperrte Ziele werden abgewiesen und protokolliert.
6. Modellanfragen gehen an das Gateway – bei der Quelle *Hub* über das **LLM-Relay**, das Modell, Budget und Rate
   prüft, sodass der Client keinen Modell-Schlüssel braucht.
7. Relevante Ereignisse landen im **Audit-Log** des Hubs – ohne Inhalte und ohne Schlüssel.

## Modellquellen

| Quelle | Weg | Schlüssel liegt |
|---|---|---|
| Lokal | Desktop → llama.cpp / Ollama / LM Studio | – |
| Gateway | Desktop → Gateway | persönlicher virtueller Schlüssel im Schlüsselspeicher des Betriebssystems |
| Hub | Desktop/Web → Hub (Relay) → Gateway | nur im Backend |

## Cloud-Sitzungen

Cloud-Unterhaltungen laufen in eigenen Containern auf dem Server. Der Hub startet sie über einen filternden Proxy
und hat selbst keinen direkten Zugriff auf den Container-Daemon. Unterhaltungen lassen sich zwischen Rechner und
Cloud übergeben – außer lokalen Unterhaltungen, die dauerhaft lokal bleiben.

## Betrieb

Der Hub läuft als Docker-Compose-Installation mit Reverse Proxy (TLS), Datenbank, Backup-Dienst und Update-Server für
die Desktop-Pakete. Mehr unter [White-Label & Betrieb](../white-label.html).
