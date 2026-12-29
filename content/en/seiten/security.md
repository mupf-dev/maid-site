---
title: Security & governance
summary: Sandbox per agent, egress filter, central policies, audit without content, secure mode with local models, Entra ID, budgets and supply-chain evidence.
toc: ja
de: sicherheit
---
AI agents read files, run commands and open websites. MAID therefore treats every agent as an
**untrusted process**: it runs in isolation, its network traffic is filtered, and the organization
decides what it is allowed to do.

> **Status:** December 2026. Items marked *in progress* exist in the development branch but have not yet been
> released. MAID provides building blocks for your compliance – the product itself is not certified.

## Agent sandbox {#sandbox}

- **One container per conversation** (Docker or Podman); on Windows alternatively in a dedicated WSL distribution
  without Docker.
- Unprivileged, only individual capabilities, only the working folder is visible.
- **Strict mode:** read-only root file system, all capabilities dropped, `no-new-privileges`.
- Limits for memory, CPU, processes and temporary storage are configurable.
- The “Sandbox for Code” policy forces Code mode into the container as well.
- **Cloud:** every cloud conversation gets its own container. The hub itself has no access to the
  Docker socket, only via a filtering proxy; a verification script demonstrates the isolation.

## Egress filter {#egress}

The sandbox can reach only the model gateway and approved destinations. Everything else is rejected with
**403 and a reason**.

Central network rules of the organization –

- allowlist and blocklist,
- four egress modes up to **“Model only”**,
- optional corporate proxy,
- also applied to cloud sessions, WebFetch and the agent browser.

## Secure mode and local models {#secure-mode}

- The **model source** (local, gateway, hub) is chosen per conversation; policies can enforce a minimum level.
- The **“Offline”** level allows only connections to your own computer.
- Local conversations stay **local for good**: no sync, no handover to the cloud, no publishing.
- Memory, chat search and project knowledge from local conversations never reach the gateway.
- Downloads of local models can be routed through your own mirror or blocked.

## Policies {#policies}

Around **40 policy fields**, including:

| Area | Examples |
|---|---|
| Models and modes | allowed models, Chat/Cowork/Code, minimum secure-mode level |
| Tools | blocked tools, MCP servers, MCP only with local models |
| Sandbox and network | mandatory sandbox, egress mode, allow/block lists |
| Browser | approved websites only, internal addresses, sign-in and payment pages |
| Sharing | share links, publishing artifacts |
| Operations | minimum desktop version, telephony, budgets |

Policies are merged from **default → organization → team → person**. Fields can be marked as
**enforced**, and a preview shows the effective policy for each person. Templates: *Strict*, *Standard*,
*Developer*, *Local only* and *Compliance*.

**Organization instructions:** admins define a text that the assistant receives in every new conversation. Teams
can add to it, and everyone can read the text that applies to them.

Outdated desktop versions below the minimum version no longer receive data or keys.

## Tool permissions {#permissions}

The person approves the agents' tool calls in a dialog; tools blocked by policy are not
available at all. Plugins cannot bypass this dialog.

## Audit and evidence {#audit}

- **Audit log** for sign-ins, approvals, MCP calls, changes to policies, budgets, extensions and
  projects – **without content and without keys**. Retention is configurable (default 365 days).
- **Tamper evidence:** entries form a hash chain, and verifying it reveals changes. It stays verifiable even
  after personal data of deleted users is removed.
- **Forwarding:** the audit log can be streamed to a SIEM via OpenTelemetry (off by default).
- **Evidence per device** – “policy applied / outdated”, “sandbox missing” – and a log of blocked
  destinations from sandbox, WebFetch, browser and cloud.
- The LLM relay logs metadata only.

## Identity, roles, budgets {#identity}

- **Microsoft Entra ID** (SSO): admin role via an app role, Entra groups become teams; local teams and
  blocking people are possible. Terraform templates for the app registration are included.
- **SCIM 2.0** from Entra ID: people and groups are created, updated and blocked automatically.
- Roles *Admin* and *Member*, additional permissions for telephony and project reporting, an emergency admin that cannot be blocked.
- **Budgets** per person, team and organization via personal virtual gateway keys – or IT manages
  its central gateway itself.
- **Project reporting** by project number with privacy thresholds (minimum group size, per-person evaluation
  can be switched off, retention).

## Keys and secrets {#secrets}

- Keys are stored in the operating system's secure storage (Windows DPAPI, macOS Keychain, Linux Secret Service).
- Credentials for MCP servers are stored encrypted and displayed only masked.
- With the *Hub* model source, the gateway keys never leave the backend.

## Artifacts and sharing {#artifacts}

Artifacts run in an isolated frame with their own origin and a strict content security policy without
network access. Published artifacts are served from a separate address without cookies; share links are
revocable and have their own permissions.

## Extensions {#extensions}

MCP bundles (.mcpb) are checked for their signature – bundles with an invalid signature are always rejected.
Admins distribute extensions centrally as **mandatory** or **optional**, with encrypted settings.

## Supply chain {#supply-chain}

Every delivery comes with an **SBOM in CycloneDX 1.6 format**, third-party notices and a license check
against a defined policy – aligned with the requirements of the Cyber Resilience Act.

To be open and honest: code signing of the installers is prepared but not yet active for Windows; macOS builds
are currently only ad-hoc signed.

## Frameworks {#frameworks}

Development and reviews follow a review catalog covering the **EU AI Act, Cyber Resilience Act, GDPR, NIS2,
ISO/IEC 42001 and 27001** as well as the **OWASP Top 10 for LLM Applications**. This is a review framework for
development, not a certification.
