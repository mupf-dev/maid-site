---
title: Comparison
summary: An objective look at MAID compared with Langdock, Claude Desktop and Open WebUI – operation, white label, agent isolation, governance and model choice.
toc: ja
de: vergleich
---
Langdock, Claude Desktop and Open WebUI are established products, each with its own focus. This page
shows **where MAID differs** – objectively and with sources.

> **As of 1 December 2026.** Information on other products is taken from their public websites and
> documentation (sources below). Prices, thresholds and features change frequently – please check with the
> respective vendor before making a decision. We welcome corrections.

## At a glance {#overview}

| | MAID | Langdock | Claude Desktop | Open WebUI |
|---|---|---|---|---|
| **Operation** | Self-hosted (Docker Compose); Azure in your own tenant in progress | SaaS (EU); own cloud/on-prem from large seat counts | Client for the cloud service; inference optionally via Bedrock, Vertex or Foundry | Self-hosted |
| **White label** | complete: name, logo, installer, app ID, update server | name, logo, colors customizable | not provided | from 50 users only with an enterprise license |
| **Desktop app** | Windows, macOS, Linux + web app | macOS, Windows | macOS, Windows; Linux beta | desktop app in early alpha |
| **Agent isolation** | container per conversation, egress filter with central lists | agents in the cloud | Cowork in a local VM, egress allowlist | depends on configuration (container/Jupyter) |
| **Policies** | ≈ 40 fields, org → team → person, enforced fields | admin controls | admin control of connectors (Enterprise) | roles, groups, permissions per resource |
| **Audit** | audit log without content, evidence per device (in progress) | yes | audit logs and Compliance API (Enterprise) | file log via configuration |
| **SSO / SCIM** | Entra ID / – | SSO, SAML, SCIM | SSO; SCIM in Enterprise | OIDC, LDAP / SCIM 2.0 |
| **Models** | your gateway, hub relay or local – per conversation | 30+ models, own keys possible | Claude only | many providers, Ollama |
| **Local models / offline** | built in (llama.cpp), Ollama, LM Studio; offline level | – | – | yes (Ollama) |
| **MCP** | local + remote, signed bundles, central distribution | remote MCP | local + remote, admin block | Streamable HTTP |
| **Telephony** | AI assistant via SIP | – | – | – |

“–” means: not found in the sources reviewed.

## Where MAID differs {#differences}

### Built for self-hosting

MAID did not start as a SaaS product that later became available “on-prem”; it was built from the start for operation in
your own infrastructure – with no minimum number of licenses. Hub, audit log, conversations and
model keys stay with you.

### True white label

In addition to name, logo and colors at runtime, you can build **your own installers** with your own app ID and your own
update server. This lets an IT service provider ship MAID as its own product – separately for each customer.

### Agents technically contained

Instead of relying on approval dialogs alone, agents run in **one container per conversation** – locally and in
the cloud – and reach the network only through an egress filter that the organization controls centrally.

### Local and cloud in one interface

The model source is chosen **per conversation**. Local conversations stay local for good; the offline level
allows no outbound connections. This way sensitive and everyday tasks can run in the same app.

### Desktop, web and phone from a single source

One installation serves desktop apps, the web app and a phone assistant – with the same policies,
tools and the same audit log.

## Where others are stronger {#limitations}

- **SCIM** and **SAML** are offered by Langdock, Claude (Enterprise) and Open WebUI; MAID currently supports Entra ID only.
- **Model choice:** Langdock and Open WebUI integrate a very large number of providers directly; MAID relies on an
  OpenAI-compatible gateway and has been tested for agents mainly with Claude models.
- **Maturity:** MAID is a pre-release (0.0.x). Code signing of the installers is not yet active.
- **Community:** Open WebUI has a large open-source community; MAID's code is not public.

## Sources {#sources}

- Langdock: [Enterprise](https://langdock.com/enterprise), [Pricing](https://langdock.com/pricing),
  [Desktop app](https://langdock.com/products/desktop), [MCP](https://docs.langdock.com/en/using-langdock/guides/integrations/mcp/mcp.md)
- Claude: [Pricing and plans](https://claude.com/pricing), [Claude Desktop with third-party clouds](https://claude.com/docs/third-party/claude-desktop/overview),
  [Cowork network access](https://claude.com/docs/cowork/guide/network-access.md), [Download](https://claude.com/download)
- Open WebUI: [License](https://docs.openwebui.com/license/), [Features](https://docs.openwebui.com/features/),
  [SCIM](https://docs.openwebui.com/features/authentication-access/auth/scim), [Desktop app](https://github.com/open-webui/desktop/releases)
