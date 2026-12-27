---
title: Vergleich
summary: Sachliche Einordnung von MAID gegenüber Langdock, Claude Desktop und Open WebUI – Betrieb, White-Label, Agenten-Isolation, Governance und Modellwahl.
toc: ja
---
Langdock, Claude Desktop und Open WebUI sind etablierte Produkte mit jeweils eigenem Schwerpunkt. Diese Seite
ordnet ein, **wo MAID sich unterscheidet** – sachlich und mit Quellen.

> **Stand: 1. Dezember 2026.** Angaben zu anderen Produkten stammen aus deren öffentlichen Webseiten und
> Dokumentationen (Quellen unten). Preise, Schwellen und Funktionen ändern sich häufig – bitte vor einer
> Entscheidung beim jeweiligen Anbieter prüfen. Hinweise auf Fehler nehmen wir gern auf.

## Auf einen Blick {#ueberblick}

| | MAID | Langdock | Claude Desktop | Open WebUI |
|---|---|---|---|---|
| **Betrieb** | Self-Hosted (Docker Compose); Azure im eigenen Tenant in Arbeit | SaaS (EU); eigene Cloud/On-Prem ab großen Seat-Zahlen | Client für den Cloud-Dienst; Inferenz optional über Bedrock, Vertex oder Foundry | Self-Hosted |
| **White-Label** | vollständig: Name, Logo, Installer, App-ID, Update-Server | Name, Logo, Farben anpassbar | nicht vorgesehen | ab 50 Nutzern nur mit Enterprise-Lizenz |
| **Desktop-App** | Windows, macOS, Linux + Web-App | macOS, Windows | macOS, Windows; Linux Beta | Desktop-App im frühen Alpha-Stadium |
| **Agenten-Isolation** | Container je Unterhaltung, Egress-Filter mit zentralen Listen | Agenten in der Cloud | Cowork in lokaler VM, Egress-Allowlist | konfigurationsabhängig (Container/Jupyter) |
| **Richtlinien** | ≈ 40 Felder, Org → Team → Person, verbindliche Felder | Admin-Kontrollen | Admin-Steuerung von Konnektoren (Enterprise) | Rollen, Gruppen, Rechte je Ressource |
| **Audit** | Audit-Log ohne Inhalte, manipulationsgeschützt (Hash-Kette), Nachweis je Gerät | ja | Audit-Logs und Compliance-API (Enterprise) | Datei-Log per Konfiguration |
| **SSO / SCIM** | Entra ID / SCIM 2.0 | SSO, SAML, SCIM | SSO; SCIM in Enterprise | OIDC, LDAP / SCIM 2.0 |
| **Modelle** | Ihr Gateway, Hub-Relay oder lokal – je Unterhaltung | 30+ Modelle, eigene Schlüssel möglich | nur Claude | viele Anbieter, Ollama |
| **Lokale Modelle / Offline** | eingebaut (llama.cpp), Ollama, LM Studio; Offline-Stufe | – | – | ja (Ollama) |
| **MCP** | lokal + entfernt, signierte Bundles, zentrale Verteilung | Remote-MCP | lokal + entfernt, Admin-Sperre | Streamable HTTP |
| **Telefon** | KI-Assistent per SIP | – | – | – |

„–“ bedeutet: in den gesichteten Quellen nicht gefunden.

## Wo MAID sich unterscheidet {#unterschiede}

### Gebaut für den Eigenbetrieb

MAID ist nicht als SaaS entstanden, das man nachträglich „on-prem“ bekommt, sondern von Anfang an für den Betrieb in
der eigenen Infrastruktur gebaut – ohne Mindestanzahl an Lizenzen. Hub, Audit-Log, Unterhaltungen und
Modell-Schlüssel bleiben bei Ihnen.

### Echtes White-Label

Neben Name, Logo und Farben zur Laufzeit lassen sich **eigene Installer** mit eigener App-ID und eigenem
Update-Server bauen. Damit kann ein IT-Dienstleister MAID als eigenes Produkt ausliefern – je Kunde getrennt.

### Agenten technisch eingehegt

Statt sich nur auf Freigabedialoge zu verlassen, laufen Agenten in **einem Container je Unterhaltung** – lokal wie in
der Cloud – und erreichen das Netz nur über einen Egress-Filter, den die Organisation zentral steuert.

### Lokal und Cloud in einer Oberfläche

Die Modellquelle wird **je Unterhaltung** gewählt. Lokale Unterhaltungen bleiben dauerhaft lokal; die Offline-Stufe
lässt keine Verbindung nach außen zu. So können sensible und alltägliche Aufgaben in derselben App laufen.

### Desktop, Web und Telefon aus einem Guss

Eine Installation bedient Desktop-Apps, die Web-App und einen Telefon-Assistenten – mit denselben Richtlinien,
Werkzeugen und demselben Audit-Log.

## Wo andere stärker sind {#grenzen}

- **SAML** und weitere Identitätsanbieter: MAID unterstützt derzeit nur Entra ID, mit SCIM 2.0.
- **Modellauswahl:** Langdock und Open WebUI binden sehr viele Anbieter direkt ein; MAID setzt auf ein
  OpenAI-kompatibles Gateway und ist für Agenten vor allem mit Claude-Modellen erprobt.
- **Reife:** MAID ist eine Vorabversion (0.0.x). Die Code-Signatur der Installer ist noch nicht aktiv.
- **Community:** Open WebUI hat eine große Open-Source-Community; der Code von MAID ist nicht öffentlich.

## Quellen {#quellen}

- Langdock: [Enterprise](https://langdock.com/enterprise), [Preise](https://langdock.com/pricing),
  [Desktop-App](https://langdock.com/products/desktop), [MCP](https://docs.langdock.com/en/using-langdock/guides/integrations/mcp/mcp.md)
- Claude: [Preise und Pläne](https://claude.com/pricing), [Claude Desktop mit Drittanbieter-Clouds](https://claude.com/docs/third-party/claude-desktop/overview),
  [Cowork-Netzzugriff](https://claude.com/docs/cowork/guide/network-access.md), [Download](https://claude.com/download)
- Open WebUI: [Lizenz](https://docs.openwebui.com/license/), [Funktionen](https://docs.openwebui.com/features/),
  [SCIM](https://docs.openwebui.com/features/authentication-access/auth/scim), [Desktop-App](https://github.com/open-webui/desktop/releases)
