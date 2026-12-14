---
title: Home
summary: MAID (my AI desktop) – the white-label AI desktop for private infrastructure. Sandboxed agents, central policies, audit without content, local models and your own branding.
hero: ja
de: index
---
::: html
<section class="hero" aria-labelledby="hero-title">
  <div class="wrap hero-grid">
    <div>
      <p class="eyebrow">White label · Self-hosted · Pre-release</p>
      <h1 id="hero-title">Your AI desktop.<br><span class="hl">In your infrastructure.</span></h1>
      <p class="lead"><strong>MAID (my AI desktop)</strong> brings chat, agents and coding assistance to Windows, macOS, Linux and the web – operated on your servers, under your name. Agents work in isolated containers, IT controls models, network access and tools centrally, and the audit log shows what happened without recording any content.</p>
      <div class="buttons">
        <a class="btn primary" href="security.html">Security &amp; governance</a>
        <a class="btn" href="comparison.html">Comparison with alternatives</a>
      </div>
      <ol class="flow" aria-label="Path of a request in brief">
        <li><b>Desktop</b></li><li>Policy</li><li>Sandbox</li><li>Egress filter</li><li><b>Your model</b></li>
      </ol>
    </div>
    <div class="hero-art">
      <svg class="art" viewBox="0 0 520 400" role="img" aria-labelledby="art-t art-d">
        <title id="art-t">An AI agent works in isolation</title>
        <desc id="art-d">A desktop window with chat, below it an isolated container with the agent. An egress filter lets only approved destinations through: your own model gateway and an approved website. An unknown address is rejected with 403. Next to it, an audit log without content.</desc>
        <circle class="ring" cx="200" cy="170" r="130"/>
        <g class="float">
          <rect class="dev" x="40" y="40" width="300" height="190" rx="8"/>
          <rect class="dev-2" x="40" y="40" width="300" height="24" rx="8"/>
          <circle class="led" cx="56" cy="52" r="3"/><circle class="led l2" cx="68" cy="52" r="3"/><circle class="led l3" cx="80" cy="52" r="3"/>
          <text class="t-strong" x="190" y="56" text-anchor="middle">MAID</text>
          <rect class="dev-2" x="56" y="78" width="180" height="22" rx="4"/>
          <text x="66" y="93">Summarize reports …</text>
          <rect class="dev-2" x="140" y="108" width="184" height="22" rx="4"/>
          <text x="150" y="123">Agent in sandbox</text>
          <rect class="dev" x="56" y="144" width="268" height="70" rx="5" stroke-dasharray="5 4"/>
          <text class="t-strong" x="68" y="164">Sandbox</text>
          <text x="68" y="182">working folder only · no privileges</text>
          <text x="68" y="200">network only via egress filter</text>
        </g>
        <path class="wire" d="M324 180 C380 180 380 120 420 120"/>
        <path class="wire" d="M324 190 C390 190 390 210 420 210"/>
        <path class="wire" stroke-dasharray="4 5" d="M324 200 C380 200 380 300 420 300"/>
        <path class="pulse" d="M324 180 C380 180 380 120 420 120"/>
        <path class="pulse p2" d="M324 190 C390 190 390 210 420 210"/>
        <rect class="dev" x="420" y="100" width="92" height="40" rx="5"/><circle class="led" cx="432" cy="120" r="3"/><text x="442" y="124">Model</text>
        <rect class="dev" x="420" y="190" width="92" height="40" rx="5"/><circle class="led l2" cx="432" cy="210" r="3"/><text x="442" y="214">Approved</text>
        <rect class="dev" x="420" y="280" width="92" height="40" rx="5" stroke-dasharray="4 3"/><circle class="led-warn" cx="432" cy="300" r="3"/><text x="442" y="304">403</text>
        <rect class="dev-2" x="40" y="262" width="300" height="104" rx="6"/>
        <text class="t-strong" x="54" y="284">Audit log</text>
        <text x="54" y="304" style="font-family: var(--mono); font-size: 12px">09:14 policy.changed</text>
        <text x="54" y="322" style="font-family: var(--mono); font-size: 12px">09:15 mcp.call  approved</text>
        <text x="54" y="340" style="font-family: var(--mono); font-size: 12px">09:15 egress.blocked  1 target</text>
        <text x="54" y="358" style="font-family: var(--mono); font-size: 12px">no content · no keys</text>
      </svg>
    </div>
  </div>
</section>

<div class="wrap stats-band">
  <ul class="stats" aria-label="Key facts">
    <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><rect x="3" y="4" width="18" height="12" rx="1"/><path d="M8 20h8M12 16v4"/></svg></span><div><b>3 + Web</b><span>Windows, macOS, Linux and web app (PWA)</span></div></li>
    <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M9 12l2 2 4-4"/></svg></span><div><b>≈ 40</b><span>policy fields, from organization to team to person</span></div></li>
    <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><rect x="4" y="4" width="16" height="16" rx="2"/><path d="M4 9h16M9 9v11"/></svg></span><div><b>1 Container</b><span>per agent conversation, locally and in the cloud</span></div></li>
    <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M3 12h4l3-8 4 16 3-8h4"/></svg></span><div><b>3 sources</b><span>for models: local, your gateway or the hub – per conversation</span></div></li>
  </ul>
</div>

<section class="section" aria-labelledby="interface">
  <div class="wrap">
    <div class="section-head">
      <p class="eyebrow">The interface</p>
      <h2 id="interface">One desktop for chat, cowork and code.</h2>
      <p>Projects, folders and pinned conversations on the left, the work on the right – local, through your gateway or in the cloud.</p>
    </div>
<figure class="shot">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../assets/img/ui/start-dunkel.webp" width="1200" height="820">
    <img src="../assets/img/ui/start-hell.webp" width="1200" height="820" loading="lazy" decoding="async" alt="Start view of the MAID desktop app: projects, pinned conversations and folders with sample chats such as holiday planning, an offer for a customer and a Q4 market analysis on the left, the input box with the Chat, Cowork and Code modes and the model picker on the right. The UI is in German.">
  </picture>
  <figcaption>Desktop app on Linux – real interface (in German), fictitious sample data.</figcaption>
</figure>
  </div>
</section>

<section class="section" aria-labelledby="principles">
  <div class="wrap">
    <div class="section-head">
      <p class="eyebrow">Why MAID</p>
      <h2 id="principles">The way modern AI assistants work – with control staying with you.</h2>
      <p>Agents that edit files, run commands and research on the web are productive and hard to control. MAID was built for organizations that want both: the convenience of a modern AI desktop and proof that data, network and tools remain under control.</p>
    </div>
    <ul class="features">
      <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><rect x="4" y="4" width="16" height="16" rx="2"/><path d="M4 9h16M9 9v11"/></svg></span><h3>Sandboxed agents</h3><p>Every agent conversation runs in its own unprivileged container that sees only the working folder – on the computer (Docker, Podman or WSL) and in the cloud.</p></li>
      <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M4 12h16M12 4v16"/><circle cx="12" cy="12" r="8"/></svg></span><h3>Egress under control</h3><p>Network access goes through a filter with the organization's allow and block lists – down to “model only”. Blocked destinations are recorded in the audit log.</p></li>
      <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M5 4h14v16H5z"/><path d="M8 8h8M8 12h8M8 16h5"/></svg></span><h3>Central policies</h3><p>Models, modes, tools, MCP, browser, share links and minimum version – enforced centrally, with templates such as “Strict”, “Local only” or “Compliance”.</p></li>
      <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M9 3h6l1 4H8z"/><rect x="5" y="7" width="14" height="14" rx="2"/><path d="M9 12h6M9 16h4"/></svg></span><h3>Audit without content</h3><p>Sign-ins, approvals, MCP calls and policy changes are logged – without conversation content and without keys, with configurable retention.</p></li>
      <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><rect x="5" y="11" width="14" height="10" rx="1"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/></svg></span><h3>Local when needed</h3><p>Local models (built-in llama.cpp, Ollama, LM Studio) with an offline level. Local conversations stay local for good – no sync, no handover to the cloud.</p></li>
      <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M8 8l-4 4 4 4M16 8l4 4-4 4M14 5l-4 14"/></svg></span><h3>Built for developers</h3><p>Code mode with Git, diff, terminal and worktrees, parallel subagents, MCP, skills, plugins and a local OpenAI- and Anthropic-compatible API.</p></li>
      <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="8"/><path d="M12 4a8 8 0 0 0 0 16"/></svg></span><h3>Your name, your logo</h3><p>White label at runtime and at build time: your own product name, logo, colors, installer, app ID and update server.</p></li>
      <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><rect x="3" y="4" width="18" height="6" rx="1"/><rect x="3" y="14" width="18" height="6" rx="1"/><path d="M7 7h.01M7 17h.01"/></svg></span><h3>Self-hosted</h3><p>The hub runs on your servers with Docker Compose, with reverse proxy, backup and restore. A fully private Azure variant in your own tenant is in preparation.</p></li>
    </ul>
  </div>
</section>

<section class="section alt" aria-labelledby="security">
  <div class="wrap split">
    <div>
      <p class="eyebrow">Security &amp; governance</p>
      <h2 id="security" class="h2-plain">The organization decides what the agent may do.</h2>
      <p class="muted-lead">Policies are merged from the organization through teams down to the individual person. Individual fields can be enforced, and a preview shows the result for each person. The hub checks whether every device applies the current policy.</p>
      <ul class="checks">
        <li><strong>Enforce the sandbox</strong> – also for Code mode, with limits for memory, CPU and processes</li>
        <li><strong>Four egress modes</strong> down to “model only”, corporate proxy and your own CA</li>
        <li><strong>Keys stay in the backend</strong>: with the LLM relay, clients never see model keys</li>
        <li><strong>Signed MCP extensions</strong>, distributed centrally as mandatory or optional</li>
        <li><strong>Entra ID SSO</strong>, roles, groups as teams, budgets per person, team and organization</li>
        <li><strong>SBOM per delivery</strong> (CycloneDX) and license traffic light – aligned with the Cyber Resilience Act</li>
      </ul>
      <p class="note">MAID provides building blocks and evidence for your compliance – the product itself is not certified. More: <a href="security.html">Security &amp; governance</a>.</p>
    </div>
    <figure class="art-card">
      <svg class="diagram" viewBox="0 0 360 300" role="img" aria-labelledby="ru-t ru-d">
        <title id="ru-t">How policies are merged</title>
        <desc id="ru-d">Four levels from top to bottom: default, organization, team and person. Enforced fields of the organization cannot be overridden further down. The result is the effective policy per device.</desc>
        <rect class="box" x="30" y="16" width="300" height="40" rx="5"/><text class="b" x="46" y="41">Default</text><text class="s" x="316" y="41" text-anchor="end">Template</text>
        <rect class="box" x="30" y="72" width="300" height="40" rx="5"/><text class="b" x="46" y="97">Organization</text><text class="s" x="316" y="97" text-anchor="end">enforced 🔒</text>
        <rect class="box" x="30" y="128" width="300" height="40" rx="5"/><text class="b" x="46" y="153">Team</text><text class="s" x="316" y="153" text-anchor="end">Entra group</text>
        <rect class="box" x="30" y="184" width="300" height="40" rx="5"/><text class="b" x="46" y="209">Person</text><text class="s" x="316" y="209" text-anchor="end">Exception</text>
        <path class="ln" d="M180 224 V250"/>
        <rect class="box" x="70" y="250" width="220" height="36" rx="5" style="stroke: var(--accent)"/><text class="b" x="180" y="273" text-anchor="middle">effective policy per device</text>
      </svg>
      <figcaption>Default → organization → team → person: enforced fields take precedence.</figcaption>
    </figure>
  </div>
</section>

<section class="section" aria-labelledby="developers">
  <div class="wrap split rev">
    <div class="console" role="group" aria-label="Example: local developer API">
      <div class="console-bar"><i></i><i></i><i></i><span>Developer API</span></div>
<pre><code><span class="p">$</span> export OPENAI_BASE_URL=http://127.0.0.1:&lt;port&gt;/v1
<span class="p">$</span> export OPENAI_API_KEY=&lt;local key from MAID&gt;
<span class="p">$</span> curl -s $OPENAI_BASE_URL/models | jq -r '.data[].id'
claude-sonnet
claude-haiku
local/qwen3-coder</code></pre>
    </div>
    <div>
      <p class="eyebrow">For developers</p>
      <h2 id="developers" class="h2-plain">Agentic programming – without shadow IT.</h2>
      <p class="muted-lead">Developers get a code agent, subagents, MCP and a local API for their own tools. The organization stays in control of models, budgets and network access.</p>
      <ul class="checks">
        <li><strong>Code mode</strong> in the Git project: diff, terminal, worktrees, commit and push, <code>CLAUDE.md</code>/<code>AGENTS.md</code></li>
        <li><strong>Subagents</strong> in parallel, shown as cards, custom agent types</li>
        <li><strong>Live console</strong>: follow the agents' commands in tmux and step in</li>
        <li><strong>Local API</strong>, compatible with OpenAI and Anthropic – for IDEs, scripts and your own tools</li>
      </ul>
      <p class="note">Example output; model names depend on your gateway. More: <a href="developers.html">For developers</a>.</p>
    </div>
  </div>
</section>

<section class="section alt" aria-labelledby="comparison">
  <div class="wrap">
    <div class="section-head">
      <p class="eyebrow">How it compares</p>
      <h2 id="comparison">What MAID does differently.</h2>
      <p>Langdock, Claude Desktop and Open WebUI are good products with a different focus. MAID is aimed at organizations that want to operate an AI desktop themselves, offer it under their own name and technically contain their agents.</p>
    </div>
    <div class="compare">
      <div class="col">
        <h3>Typical alternatives <span class="tag">As of 12/2026</span></h3>
        <ul>
          <li><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14"/></svg><span>SaaS by default; self-hosting often only from large license volumes or not at all</span></li>
          <li><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14"/></svg><span>Branding only partly customizable or tied to license tiers</span></li>
          <li><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14"/></svg><span>Desktop app, web interface and agent isolation from different sources</span></li>
        </ul>
      </div>
      <div class="col us">
        <h3>MAID <span class="tag acc">on your premises</span></h3>
        <ul>
          <li><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12l5 5 9-10"/></svg><span>built for self-hosting from the start – hub, gateway and data stay with you</span></li>
          <li><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12l5 5 9-10"/></svg><span>complete white label: name, logo, installer, app ID, update server</span></li>
          <li><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12l5 5 9-10"/></svg><span>desktop, web and phone from a single source – with sandbox and egress filter for every agent</span></li>
        </ul>
      </div>
    </div>
    <p class="note">In more detail, with sources: <a href="comparison.html">Comparison with Langdock, Claude Desktop and Open WebUI</a>.</p>
  </div>
</section>

<section class="section" aria-labelledby="audiences">
  <div class="wrap">
    <div class="section-head">
      <p class="eyebrow">Who is it for?</p>
      <h2 id="audiences">Three typical use cases.</h2>
    </div>
    <ul class="tiers">
      <li><p class="n">Companies</p><h3>Internal AI workplace</h3><p>An AI desktop for all employees, connected to Entra ID and your own model gateway, with budgets and project reporting.</p></li>
      <li><p class="n">IT service providers</p><h3>Offer your own product</h3><p>Ship MAID to customers under your own name – with its own branding, installation and update server for each customer.</p></li>
      <li><p class="n">Regulated sectors</p><h3>Sensitive data</h3><p>Secure mode with local models and offline level, mandatory sandbox and “model only” egress for particularly sensitive work.</p></li>
    </ul>
  </div>
</section>

<section class="section cta" aria-labelledby="contact-cta">
  <div class="wrap">
    <div>
      <p class="eyebrow">Pre-release</p>
      <h2 id="contact-cta">Interested in a pilot installation?</h2>
      <p>MAID is in active development (version series 0.0.x) and is already running in self-hosted operation. The source code is currently not public. For pilot installations, white-label partnerships or security questions, we look forward to hearing from you.</p>
      <div class="buttons">
        <a class="btn primary" href="contribute.html">Get in touch</a>
        <a class="btn" href="features.html">All features</a>
      </div>
    </div>
  </div>
</section>
:::
