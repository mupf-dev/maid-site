---
title: White-Label & Betrieb
summary: MAID unter eigenem Namen ausliefern – Erscheinungsbild zur Laufzeit, eigene Installer mit eigener App-ID und eigenem Update-Server, Self-Hosting per Docker Compose.
toc: ja
---
MAID ist von Grund auf als **White-Label-Produkt** gebaut: Der Kern ist neutral, jedes Erscheinungsbild kommt aus
der Konfiguration. Das Produkt, das Ihre Nutzer sehen, trägt Ihren Namen.

## Erscheinungsbild zur Laufzeit {#laufzeit}

Admins ändern im Hub – ohne Neuinstallation der Clients –

- Produktname und Kurzname,
- Firmenname,
- Logo und App-Symbol,
- Akzentfarbe,
- Texte wie Fußzeile, Datenschutzhinweis und Support-Kontakt.

Desktop und Web übernehmen die Änderungen automatisch.

## Eigene Installer {#installer}

Ein **Markenprofil** legt beim Bauen fest:

| Angabe | Wirkung |
|---|---|
| Produktname | Installer, Startmenü, Fenstertitel, Datenordner |
| App-ID | eigene Identität im Betriebssystem, parallel installierbar zu anderen Marken |
| Symbol | App- und Installer-Symbol |
| Update-Server | Auto-Update kommt von Ihrem Server |
| Hub-Adresse | vorbelegte Verbindung zur eigenen Installation |

Gebaut werden Installer für **Windows**, Pakete für **macOS** (Apple Silicon und Intel) und ein **AppImage für
Linux**; vor jeder Veröffentlichung laufen automatische Prüfungen und Rauchtests der fertigen Pakete.

## Self-Hosting {#self-hosting}

- **Docker Compose** mit Profilen, Reverse Proxy mit TLS, Health- und Ready-Endpunkten.
- **Backup und Restore** eingebaut.
- Betrieb **hinter API-Management** mit Basis-Pfad, Abo-Schlüssel, vertrauenswürdigen Proxys, Unternehmens-Proxy und
  eigener Zertifizierungsstelle.
- *In Arbeit:* **Azure im eigenen Tenant** – Terraform-Vorlagen für eine vollständig private Installation hinter
  API-Management und Application Gateway, mit Key Vault und Skalierung auf null. Bisher nur gegen Testumgebungen
  geprüft.

## Was Sie mitbringen {#voraussetzungen}

- einen Server oder eine VM für den Hub (Linux, Docker),
- ein Modell-Gateway (z. B. LiteLLM) oder lokale Modelle,
- für Anmeldung mit Firmenkonto: Microsoft Entra ID,
- optional einen SIP-Anschluss für den Telefon-Assistenten.

## Updates {#updates}

Desktop-Clients unter Windows und Linux aktualisieren sich automatisch vom Update-Server der Marke. Eine
Versionsseite mit „Was ist neu“ ist in Desktop und Web eingebaut; per Richtlinie lässt sich eine Mindestversion
erzwingen.
