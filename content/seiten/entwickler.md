---
title: Für Entwickler
summary: Code-Modus mit Git und Worktrees, parallele Unteragenten, Live-Konsole, Entwicklungsumgebung in der Sandbox, MCP, Skills, Plugins und lokale OpenAI-/Anthropic-kompatible API.
toc: ja
---
MAID ist auch ein Werkzeug für agentisches Programmieren – mit denselben Leitplanken wie für alle anderen.

## Code-Modus {#code}

- Arbeitet im **Git-Projekt** auf dem Rechner; per Richtlinie (*in Arbeit*) auch im Container.
- **Berechtigungsmodi** für Dateizugriffe und Befehle.
- Liest Projektanweisungen aus `CLAUDE.md` und `AGENTS.md`.
- Integrierte **Diff-Ansicht**, **Terminal**, **Worktrees**, Commit und Push.

## Unteragenten {#unteragenten}

Agenten starten parallel arbeitende Unteragenten, sichtbar als Karten und einzeln abbrechbar. Eigene Agenten-Typen
werden als Markdown-Dateien im Projekt beschrieben (`.claude/agents/*.md`).

## Live-Konsole {#live-konsole}

Befehle, die ein Agent in der Shell ausführt, lassen sich live in **tmux** mitverfolgen – und bei Bedarf übernehmen.

## Entwicklungsumgebung in der Sandbox {#sandbox}

Der Agenten-Container bringt Node 24 mit pnpm, Python, gcc, git, ripgrep und weitere Werkzeuge mit. Paket-Caches
bleiben zwischen Läufen erhalten; optional sind `sudo` und `apt` freigebbar. Netzzugriffe laufen über den
[Egress-Filter](sicherheit.html#egress).

## MCP {#mcp}

- Lokale (stdio) und entfernte (HTTP) MCP-Server: einrichten, importieren, testen.
- **MCP-Brücke:** lokale Server auch für Cloud-Sitzungen und den Telefon-Assistenten freigeben.
- **MCP-Bundles (.mcpb)** mit Signaturprüfung; zentrale Verteilung durch Admins.
- Zugangsdaten werden verschlüsselt gespeichert.

## Skills, Plugins, Slash-Befehle {#skills}

Eigene Skills und Plugins aus einem Ordner oder als `.zip`; Plugins bringen Slash-Befehle mit. Mitgeliefert: Office
(docx, xlsx, pptx, pdf) und die eingebaute Hilfe.

## Lokale Entwickler-API {#api}

Die Desktop-App stellt auf `127.0.0.1` eine API bereit, die zu **OpenAI** (Chat Completions, Models, Embeddings) und
**Anthropic** (Messages) kompatibel ist:

- eigene lokale Schlüssel, getrennt von den Gateway-Schlüsseln,
- Weiterleitung an das Gateway der Organisation **oder an ein lokales Modell**,
- damit lassen sich IDE-Erweiterungen, Skripte und eigene Werkzeuge anbinden, ohne Gateway-Schlüssel zu verteilen –
  Richtlinien und Budgets gelten weiter.

```sh
curl http://127.0.0.1:<port>/v1/chat/completions \
  -H "Authorization: Bearer <lokaler Schlüssel>" \
  -H "Content-Type: application/json" \
  -d '{"model":"<modell>","messages":[{"role":"user","content":"Hallo"}]}'
```

## Hub-API {#hub-api}

Der Hub beschreibt seine Schnittstelle als OpenAPI-Spezifikation; Vorlagen für den Betrieb hinter einem
API-Management liegen bei.

## Geplant {#geplant}

Eine Kommandozeile bzw. Terminal-Oberfläche ist geplant, aber noch nicht begonnen.
