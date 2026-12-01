---
title: Architecture
summary: How MAID is built – desktop app, web app and hub, model sources, sandbox and egress filter, data flows.
group: konzept
order: 10
quelle: Operations manual
de: architektur
---
## Building blocks

| Building block | Purpose |
|---|---|
| **Desktop app** | Electron app for Windows, macOS and Linux: Chat, Cowork, Code, local models, local developer API, sandbox control |
| **Web app** | PWA in the browser, also on mobile, with web push |
| **Hub** | Server in your infrastructure: sign-in (Entra ID), policies, audit log, cloud sessions, artifacts and sharing, scheduled tasks, telephony, LLM relay |
| **Agent container** | one container per agent conversation – on the computer or on the server |
| **Egress filter** | the sandbox's only route to the network: model gateway and approved destinations |
| **Model gateway** | your OpenAI-compatible gateway (e.g. LiteLLM) – or local models |

## Data flow of an agent request

1. On startup, the desktop app loads the effective **policy** from the hub and reports which version it applies.
2. The person chooses the **mode** and **model source** (local, gateway, hub).
3. The agent starts in a **container** that sees only the working folder.
4. Tool calls go through the **permission dialog**; blocked tools are not available.
5. Network access goes through the **egress filter**; blocked destinations are rejected and logged.
6. Model requests go to the gateway – with the *Hub* source via the **LLM relay**, which checks model, budget and rate,
   so the client does not need a model key.
7. Relevant events are recorded in the hub's **audit log** – without content and without keys.

## Model sources

| Source | Route | Where the key is stored |
|---|---|---|
| Local | Desktop → llama.cpp / Ollama / LM Studio | – |
| Gateway | Desktop → gateway | personal virtual key in the operating system's key store |
| Hub | Desktop/web → hub (relay) → gateway | in the backend only |

## Cloud sessions

Cloud conversations run in their own containers on the server. The hub starts them via a filtering proxy
and has no direct access to the container daemon itself. Conversations can be handed over between computer and
cloud – except local conversations, which stay local for good.

## Operations

The hub runs as a Docker Compose installation with reverse proxy (TLS), database, backup service and update server for
the desktop packages. More under [White label & operations](../white-label.html).
