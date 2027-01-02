---
title: Features
summary: What MAID can do today – Chat, Cowork and Code, projects, artifacts, scheduled tasks, phone assistant, local models and web app.
toc: ja
de: funktionen
---
MAID consists of three parts: the **desktop app** for Windows, macOS and Linux, the **web app** (PWA, also on mobile)
and the **hub**, the server in your infrastructure. The hub manages sign-in, policies, audit, cloud sessions,
telephony and the sharing of results.

> **Status:** December 2026, version series 0.0.x. Features marked *in progress* exist in the development
> branch but are not yet part of a released version.

## Three working modes

| Mode | Used for | Where the agent runs |
|---|---|---|
| **Chat** | Questions, writing, research with web search and WebFetch, attachments via paste or drag and drop | – |
| **Cowork** | The agent edits files, runs commands and creates documents | in one container per conversation |
| **Code** | Agentic programming in a Git project | on the computer or – enforceable by policy – in the container |

While an agent is working, you can send follow-up messages; several conversations run at the same time.

::: html
<figure class="shot">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../assets/img/ui/agenten-dunkel.webp" width="1280" height="900">
    <img src="../assets/img/ui/agenten-hell.webp" width="1280" height="900" loading="lazy" decoding="async" alt="MAID desktop app with a conversation in which three subagents worked in parallel: the agents panel on the right lists reviewing docs and evaluating tests (done) and checking dependencies (cancelled), each with duration, tokens and tool calls. The UI is in German.">
  </picture>
  <figcaption>Subagents in the agents panel – real interface (in German), fictitious sample data.</figcaption>
</figure>
:::

- **Working folder in a running chat:** a chat that has already started can be given a working folder and continue
  with files and commands, keeping its history – on the desktop and in the cloud. If a task needs files, the
  assistant suggests this itself; nothing changes without confirmation.
- **Follow-up questions with options:** if a task is unclear, the model asks with a card and continues after the
  answer.

## Cloud sessions

Agent conversations can continue on the hub even when the laptop lid is closed. A conversation can be handed over
from the computer to the cloud and taken back. Every cloud conversation gets its own container.

## Projects, memory and search

- **Projects** with their own instructions, knowledge (searchable), working folder and project memory; projects can be
  created as “local only”.
- **Memory** and **chat search** across earlier conversations; in the web app it covers titles, questions and answers
  of your own and shared cloud conversations.
- **Export:** conversations can be saved as a Markdown file.
- **“Shared” area** for conversations and results from your team.

## Artifacts

Agents create interactive artifacts – pages, dashboards, forms, surveys. They run in isolation without
network access and can be shared with teams, the whole organization or via a revocable share link. A
built-in data store enables forms and dashboards with live updates.

## Scheduled tasks

Recurring tasks via cron expression – in the cloud (always running) or on your own computer – and shareable
with colleagues.

## Phone assistant

The hub can serve its own phone number (SIP):

- Call type **classic** (speech recognition, model, speech synthesis) or **realtime** with a response time of about 0.5–1.3 seconds
- **Trust levels with PIN** – tools and knowledge become available only after confirmation
- outbound calls, access to approved MCP tools
- An announcement points out AI and transcription, **no audio recording**

## Voice

Dictation, read-aloud and a voice mode. Transcription runs locally (whisper.cpp). Also included: meeting minutes
with decisions and action items; the audio is deleted after processing.

## Models

| Model source | Description |
|---|---|
| **Gateway** | Your model gateway (OpenAI-compatible, e.g. LiteLLM). The model list is retrieved dynamically from the gateway and can be restricted by policy. Tested mainly with Claude models. |
| **Hub (LLM relay)** | The hub forwards requests and checks model, budget, block, size and rate. Clients never see model keys. |
| **Local** | Built-in llama.cpp with model catalog (optional CUDA), Ollama, LM Studio or any OpenAI-compatible address on your own computer. |

The model source is chosen **per conversation**. More under [Security & governance](security.html#secure-mode).

## Extensions

MCP servers (local and remote, including OAuth sign-in in the browser), signed MCP bundles (.mcpb), skills and plugins with slash commands. Included
are Office skills (Word, Excel, PowerPoint, PDF) and a built-in help that answers questions about the product in the chat.
Details: [For developers](developers.html).

## Convenience

Quick entry via keyboard shortcut, system tray icon, command palette, notifications (including web push in the
PWA), setup wizard with the paths “Local only” or “With company account”.
