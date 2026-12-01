---
title: White label & operations
summary: Ship MAID under your own name – branding at runtime, your own installers with your own app ID and update server, self-hosting with Docker Compose.
toc: ja
de: white-label
---
MAID is built from the ground up as a **white-label product**: the core is neutral, and every brand appearance comes from
configuration. The product your users see carries your name.

## Branding at runtime {#runtime}

In the hub, admins change – without reinstalling the clients –

- product name and short name,
- company name,
- logo and app icon,
- accent color,
- texts such as footer, privacy notice and support contact.

Desktop and web pick up the changes automatically.

## Your own installers {#installer}

A **brand profile** defines at build time:

| Setting | Effect |
|---|---|
| Product name | installer, start menu, window title, data folder |
| App ID | its own identity in the operating system, installable side by side with other brands |
| Icon | app and installer icon |
| Update server | auto-update comes from your server |
| Hub address | preconfigured connection to your own installation |

The build produces installers for **Windows**, packages for **macOS** (Apple Silicon and Intel) and an **AppImage for
Linux**; before every release, automated checks and smoke tests of the finished packages are run.

## Self-hosting {#self-hosting}

- **Docker Compose** with profiles, reverse proxy with TLS, health and ready endpoints.
- **Backup and restore** built in.
- Operation **behind API management** with base path, subscription key, trusted proxies, corporate proxy and
  your own certificate authority.
- *In progress:* **Azure in your own tenant** – Terraform templates for a fully private installation behind
  API Management and Application Gateway, with Key Vault and scale to zero. So far tested only against test
  environments.

## What you need {#requirements}

- a server or VM for the hub (Linux, Docker),
- a model gateway (e.g. LiteLLM) or local models,
- for sign-in with a company account: Microsoft Entra ID,
- optionally a SIP line for the phone assistant.

## Updates {#updates}

Desktop clients on Windows and Linux update automatically from the brand's update server. A
release page with “What's new” is built into desktop and web; a minimum version can be
enforced by policy.
