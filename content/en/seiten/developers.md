---
title: For developers
summary: Code mode with Git and worktrees, parallel subagents, live console, development environment in the sandbox, MCP, skills, plugins and a local OpenAI-/Anthropic-compatible API.
toc: ja
de: entwickler
---
MAID is also a tool for agentic programming – with the same guardrails as for everything else.

## Code mode {#code}

- Works in the **Git project** on your computer; by policy (*in progress*) also in the container.
- **Permission modes** for file access and commands.
- Reads project instructions from `CLAUDE.md` and `AGENTS.md`.
- Integrated **diff view**, **terminal**, **worktrees**, commit and push.

## Subagents {#subagents}

Agents start subagents that work in parallel, shown as cards and individually cancellable. Custom agent types
are described as Markdown files in the project (`.claude/agents/*.md`).

## Live console {#live-console}

You can follow the commands an agent runs in the shell live in **tmux** – and take over when needed.

## Development environment in the sandbox {#sandbox}

The agent container ships with Node 24 with pnpm, Python, gcc, git, ripgrep and other tools. Package caches
persist between runs; `sudo` and `apt` can optionally be enabled. Network access goes through the
[egress filter](security.html#egress).

## MCP {#mcp}

- Local (stdio) and remote (HTTP) MCP servers: set up, import, test.
- **MCP bridge:** make local servers available to cloud sessions and the phone assistant as well.
- **MCP bundles (.mcpb)** with signature verification; central distribution by admins.
- Credentials are stored encrypted.

## Skills, plugins, slash commands {#skills}

Custom skills and plugins from a folder or as a `.zip`; plugins bring slash commands. Included: Office
(docx, xlsx, pptx, pdf) and the built-in help.

## Local developer API {#api}

The desktop app provides an API on `127.0.0.1` that is compatible with **OpenAI** (Chat Completions, Models, Embeddings) and
**Anthropic** (Messages):

- separate local keys, independent of the gateway keys,
- forwarding to the organization's gateway **or to a local model**,
- this lets you connect IDE extensions, scripts and your own tools without distributing gateway keys –
  policies and budgets still apply.

```sh
curl http://127.0.0.1:<port>/v1/chat/completions \
  -H "Authorization: Bearer <local key>" \
  -H "Content-Type: application/json" \
  -d '{"model":"<model>","messages":[{"role":"user","content":"Hello"}]}'
```

## Hub API {#hub-api}

The hub describes its interface as an OpenAPI specification; templates for operation behind an
API management layer are included.

## Planned {#planned}

A command line or terminal UI is planned but not yet started.
