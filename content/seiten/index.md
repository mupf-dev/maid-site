---
title: Start
summary: MAID (my AI desktop) – der White-Label-KI-Desktop für private Infrastrukturen. Agenten in der Sandbox, zentrale Richtlinien, Audit ohne Inhalte, lokale Modelle und eigenes Branding.
hero: ja
---
::: html
<section class="hero" aria-labelledby="hero-titel">
  <div class="wrap hero-grid">
    <div>
      <p class="eyebrow">White-Label · Self-Hosted · Vorabversion</p>
      <h1 id="hero-titel">Ihr KI-Desktop.<br><span class="hl">In Ihrer Infrastruktur.</span></h1>
      <p class="lead"><strong>MAID (my AI desktop)</strong> bringt Chat, Agenten und Code-Assistenz auf Windows, macOS, Linux und ins Web – betrieben auf Ihren Servern, unter Ihrem Namen. Agenten arbeiten in abgeschotteten Containern, die IT steuert Modelle, Netzwerkzugriffe und Werkzeuge zentral, und das Audit-Log zeigt, was passiert ist, ohne Inhalte mitzuschreiben.</p>
      <div class="buttons">
        <a class="btn primary" href="sicherheit.html">Sicherheit &amp; Governance</a>
        <a class="btn" href="vergleich.html">Vergleich mit Alternativen</a>
      </div>
      <ol class="flow" aria-label="Weg einer Anfrage in Kurzform">
        <li><b>Desktop</b></li><li>Richtlinie</li><li>Sandbox</li><li>Egress-Filter</li><li><b>Ihr Modell</b></li>
      </ol>
    </div>
    <div class="hero-art">
      <svg class="art" viewBox="0 0 520 400" role="img" aria-labelledby="art-t art-d">
        <title id="art-t">Ein KI-Agent arbeitet abgeschottet</title>
        <desc id="art-d">Ein Desktop-Fenster mit Chat, darunter ein abgeschotteter Container mit dem Agenten. Ein Egress-Filter lässt nur freigegebene Ziele durch: das eigene Modell-Gateway und eine freigegebene Website. Eine unbekannte Adresse wird mit 403 abgewiesen. Daneben ein Audit-Log ohne Inhalte.</desc>
        <circle class="ring" cx="200" cy="170" r="130"/>
        <g class="float">
          <rect class="dev" x="40" y="40" width="300" height="190" rx="8"/>
          <rect class="dev-2" x="40" y="40" width="300" height="24" rx="8"/>
          <circle class="led" cx="56" cy="52" r="3"/><circle class="led l2" cx="68" cy="52" r="3"/><circle class="led l3" cx="80" cy="52" r="3"/>
          <text class="t-strong" x="190" y="56" text-anchor="middle">MAID</text>
          <rect class="dev-2" x="56" y="78" width="180" height="22" rx="4"/>
          <text x="66" y="93">Berichte zusammenfassen …</text>
          <rect class="dev-2" x="140" y="108" width="184" height="22" rx="4"/>
          <text x="150" y="123">Agent in der Sandbox</text>
          <rect class="dev" x="56" y="144" width="268" height="70" rx="5" stroke-dasharray="5 4"/>
          <text class="t-strong" x="68" y="164">Sandbox</text>
          <text x="68" y="182">nur Arbeitsordner · keine Rechte</text>
          <text x="68" y="200">Netz nur über Egress-Filter</text>
        </g>
        <path class="wire" d="M324 180 C380 180 380 120 420 120"/>
        <path class="wire" d="M324 190 C390 190 390 210 420 210"/>
        <path class="wire" stroke-dasharray="4 5" d="M324 200 C380 200 380 300 420 300"/>
        <path class="pulse" d="M324 180 C380 180 380 120 420 120"/>
        <path class="pulse p2" d="M324 190 C390 190 390 210 420 210"/>
        <rect class="dev" x="420" y="100" width="92" height="40" rx="5"/><circle class="led" cx="432" cy="120" r="3"/><text x="442" y="124">Modell</text>
        <rect class="dev" x="420" y="190" width="92" height="40" rx="5"/><circle class="led l2" cx="432" cy="210" r="3"/><text x="442" y="214">Freigabe</text>
        <rect class="dev" x="420" y="280" width="92" height="40" rx="5" stroke-dasharray="4 3"/><circle class="led-warn" cx="432" cy="300" r="3"/><text x="442" y="304">403</text>
        <rect class="dev-2" x="40" y="262" width="300" height="104" rx="6"/>
        <text class="t-strong" x="54" y="284">Audit-Log</text>
        <text x="54" y="304" style="font-family: var(--mono); font-size: 12px">09:14 richtlinie.geändert</text>
        <text x="54" y="322" style="font-family: var(--mono); font-size: 12px">09:15 mcp.aufruf  freigegeben</text>
        <text x="54" y="340" style="font-family: var(--mono); font-size: 12px">09:15 egress.gesperrt  1 Ziel</text>
        <text x="54" y="358" style="font-family: var(--mono); font-size: 12px">ohne Inhalte · ohne Schlüssel</text>
      </svg>
    </div>
  </div>
</section>

<div class="wrap stats-band">
  <ul class="stats" aria-label="Eckdaten">
    <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><rect x="3" y="4" width="18" height="12" rx="1"/><path d="M8 20h8M12 16v4"/></svg></span><div><b>3 + Web</b><span>Windows, macOS, Linux und Web-App (PWA)</span></div></li>
    <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M9 12l2 2 4-4"/></svg></span><div><b>≈ 40</b><span>Richtlinienfelder, von Organisation über Team bis Person</span></div></li>
    <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><rect x="4" y="4" width="16" height="16" rx="2"/><path d="M4 9h16M9 9v11"/></svg></span><div><b>1 Container</b><span>je Agenten-Unterhaltung, lokal wie in der Cloud</span></div></li>
    <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M3 12h4l3-8 4 16 3-8h4"/></svg></span><div><b>3 Quellen</b><span>für Modelle: lokal, Ihr Gateway oder der Hub – je Unterhaltung</span></div></li>
  </ul>
</div>

<section class="section" aria-labelledby="oberflaeche">
  <div class="wrap">
    <div class="section-head">
      <p class="eyebrow">Die Oberfläche</p>
      <h2 id="oberflaeche">Ein Desktop für Chat, Cowork und Code.</h2>
      <p>Projekte, Ordner und angepinnte Unterhaltungen links, die Arbeit rechts – lokal, über Ihr Gateway oder in der Cloud.</p>
    </div>
<figure class="shot">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/img/ui/start-dunkel.webp" width="1200" height="820">
    <img src="assets/img/ui/start-hell.webp" width="1200" height="820" loading="lazy" decoding="async" alt="Startansicht der MAID-Desktop-App: links Projekte, angepinnte Unterhaltungen und Ordner mit Beispielchats wie Urlaubsplanung, Angebot Kunde A und Marktanalyse Q4, rechts das Eingabefeld mit den Modi Chat, Cowork und Code sowie der Modellwahl.">
  </picture>
  <figcaption>Desktop-App unter Linux – echte Oberfläche, fiktive Beispieldaten.</figcaption>
</figure>
  </div>
</section>

<section class="section" aria-labelledby="prinzipien">
  <div class="wrap">
    <div class="section-head">
      <p class="eyebrow">Warum MAID</p>
      <h2 id="prinzipien">Die Arbeitsweise moderner KI-Assistenten, die Kontrolle bleibt bei Ihnen.</h2>
      <p>Agenten, die Dateien bearbeiten, Befehle ausführen und im Web recherchieren, sind produktiv und schwer zu kontrollieren. MAID wurde für Organisationen gebaut, die beides wollen: den Komfort eines modernen KI-Desktops und den Nachweis, dass Daten, Netz und Werkzeuge unter Kontrolle bleiben.</p>
    </div>
    <ul class="features">
      <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><rect x="4" y="4" width="16" height="16" rx="2"/><path d="M4 9h16M9 9v11"/></svg></span><h3>Agenten in der Sandbox</h3><p>Jede Agenten-Unterhaltung läuft in einem eigenen, nicht privilegierten Container, der nur den Arbeitsordner sieht – auf dem Rechner (Docker, Podman oder WSL) und in der Cloud.</p></li>
      <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M4 12h16M12 4v16"/><circle cx="12" cy="12" r="8"/></svg></span><h3>Egress unter Kontrolle</h3><p>Netzzugriffe laufen über einen Filter mit Frei- und Sperrlisten der Organisation – bis hin zu „nur das Modell“. Gesperrte Ziele landen im Audit-Log.</p></li>
      <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M5 4h14v16H5z"/><path d="M8 8h8M8 12h8M8 16h5"/></svg></span><h3>Zentrale Richtlinien</h3><p>Modelle, Modi, Werkzeuge, MCP, Browser, Freigabelinks und Mindestversion – verbindlich vorgegeben, mit Vorlagen wie „Streng“, „Nur lokal“ oder „Compliance“.</p></li>
      <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M9 3h6l1 4H8z"/><rect x="5" y="7" width="14" height="14" rx="2"/><path d="M9 12h6M9 16h4"/></svg></span><h3>Audit ohne Inhalte</h3><p>Anmeldungen, Freigaben, MCP-Aufrufe und Änderungen an Richtlinien werden protokolliert – ohne Gesprächsinhalte und ohne Schlüssel, mit einstellbarer Aufbewahrung.</p></li>
      <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><rect x="5" y="11" width="14" height="10" rx="1"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/></svg></span><h3>Lokal, wenn nötig</h3><p>Lokale Modelle (eingebautes llama.cpp, Ollama, LM Studio) mit Offline-Stufe. Lokale Unterhaltungen bleiben dauerhaft lokal – kein Sync, keine Übergabe in die Cloud.</p></li>
      <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M8 8l-4 4 4 4M16 8l4 4-4 4M14 5l-4 14"/></svg></span><h3>Für Entwickler gebaut</h3><p>Code-Modus mit Git, Diff, Terminal und Worktrees, parallele Unteragenten, MCP, Skills, Plugins und eine lokale, OpenAI- und Anthropic-kompatible API.</p></li>
      <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="8"/><path d="M12 4a8 8 0 0 0 0 16"/></svg></span><h3>Ihr Name, Ihr Logo</h3><p>White-Label zur Laufzeit und beim Bauen: eigener Produktname, Logo, Farben, Installer, App-ID und Update-Server.</p></li>
      <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><rect x="3" y="4" width="18" height="6" rx="1"/><rect x="3" y="14" width="18" height="6" rx="1"/><path d="M7 7h.01M7 17h.01"/></svg></span><h3>Self-Hosted</h3><p>Der Hub läuft per Docker Compose auf Ihren Servern, mit Reverse Proxy, Backup und Restore. Eine komplett private Azure-Variante im eigenen Tenant ist vorbereitet.</p></li>
    </ul>
  </div>
</section>

<section class="section alt" aria-labelledby="sicherheit">
  <div class="wrap split">
    <div>
      <p class="eyebrow">Sicherheit &amp; Governance</p>
      <h2 id="sicherheit" class="h2-plain">Was der Agent darf, entscheidet die Organisation.</h2>
      <p class="muted-lead">Richtlinien werden von der Organisation über Teams bis zur einzelnen Person zusammengeführt. Einzelne Felder lassen sich verbindlich machen, eine Vorschau zeigt das Ergebnis für jede Person. Der Hub prüft, ob jedes Gerät die aktuelle Richtlinie anwendet.</p>
      <ul class="checks">
        <li><strong>Sandbox erzwingen</strong> – auch für den Code-Modus, mit Grenzen für Speicher, CPU und Prozesse</li>
        <li><strong>Vier Egress-Modi</strong> bis „nur das Modell“, Unternehmens-Proxy und eigene CA</li>
        <li><strong>Schlüssel bleiben im Backend</strong>: Mit dem LLM-Relay sehen Clients keine Modell-Schlüssel</li>
        <li><strong>Signierte MCP-Erweiterungen</strong>, zentral verteilt als Pflicht oder Angebot</li>
        <li><strong>Entra-ID-SSO</strong>, Rollen, Gruppen als Teams, Budgets je Person, Team und Organisation</li>
        <li><strong>SBOM je Auslieferung</strong> (CycloneDX) und Lizenzampel – ausgerichtet auf den Cyber Resilience Act</li>
      </ul>
      <p class="note">MAID liefert Bausteine und Nachweise für Ihre Compliance – das Produkt selbst ist nicht zertifiziert. Mehr: <a href="sicherheit.html">Sicherheit &amp; Governance</a>.</p>
    </div>
    <figure class="art-card">
      <svg class="diagram" viewBox="0 0 360 300" role="img" aria-labelledby="ru-t ru-d">
        <title id="ru-t">Zusammenführung der Richtlinien</title>
        <desc id="ru-d">Vier Ebenen von oben nach unten: Standard, Organisation, Team und Person. Verbindliche Felder der Organisation können weiter unten nicht überschrieben werden. Ergebnis ist die wirksame Richtlinie je Gerät.</desc>
        <rect class="box" x="30" y="16" width="300" height="40" rx="5"/><text class="b" x="46" y="41">Standard</text><text class="s" x="316" y="41" text-anchor="end">Vorlage</text>
        <rect class="box" x="30" y="72" width="300" height="40" rx="5"/><text class="b" x="46" y="97">Organisation</text><text class="s" x="316" y="97" text-anchor="end">verbindlich 🔒</text>
        <rect class="box" x="30" y="128" width="300" height="40" rx="5"/><text class="b" x="46" y="153">Team</text><text class="s" x="316" y="153" text-anchor="end">Entra-Gruppe</text>
        <rect class="box" x="30" y="184" width="300" height="40" rx="5"/><text class="b" x="46" y="209">Person</text><text class="s" x="316" y="209" text-anchor="end">Ausnahme</text>
        <path class="ln" d="M180 224 V250"/>
        <rect class="box" x="70" y="250" width="220" height="36" rx="5" style="stroke: var(--accent)"/><text class="b" x="180" y="273" text-anchor="middle">wirksame Richtlinie je Gerät</text>
      </svg>
      <figcaption>Standard → Organisation → Team → Person: verbindliche Felder setzen sich durch.</figcaption>
    </figure>
  </div>
</section>

<section class="section" aria-labelledby="entwickler">
  <div class="wrap split rev">
    <div class="console" role="group" aria-label="Beispiel: lokale Entwickler-API">
      <div class="console-bar"><i></i><i></i><i></i><span>Entwickler-API</span></div>
<pre><code><span class="p">$</span> export OPENAI_BASE_URL=http://127.0.0.1:&lt;port&gt;/v1
<span class="p">$</span> export OPENAI_API_KEY=&lt;lokaler Schlüssel aus MAID&gt;
<span class="p">$</span> curl -s $OPENAI_BASE_URL/models | jq -r '.data[].id'
claude-sonnet
claude-haiku
lokal/qwen3-coder</code></pre>
    </div>
    <div>
      <p class="eyebrow">Für Entwickler</p>
      <h2 id="entwickler" class="h2-plain">Agentisch programmieren – ohne Schatten-IT.</h2>
      <p class="muted-lead">Entwickler bekommen Code-Agent, Unteragenten, MCP und eine lokale API für eigene Werkzeuge. Die Organisation behält Modelle, Budgets und Netzzugriffe im Griff.</p>
      <ul class="checks">
        <li><strong>Code-Modus</strong> im Git-Projekt: Diff, Terminal, Worktrees, Commit und Push, <code>CLAUDE.md</code>/<code>AGENTS.md</code></li>
        <li><strong>Unteragenten</strong> parallel, als Karten sichtbar, eigene Agenten-Typen</li>
        <li><strong>Live-Konsole</strong>: Befehle der Agenten in tmux mitverfolgen und eingreifen</li>
        <li><strong>Lokale API</strong>, kompatibel zu OpenAI und Anthropic – für IDE, Skripte und eigene Tools</li>
      </ul>
      <p class="note">Ausgabe beispielhaft; Modellnamen hängen von Ihrem Gateway ab. Mehr: <a href="entwickler.html">Für Entwickler</a>.</p>
    </div>
  </div>
</section>

<section class="section alt" aria-labelledby="vergleich">
  <div class="wrap">
    <div class="section-head">
      <p class="eyebrow">Einordnung</p>
      <h2 id="vergleich">Was MAID anders macht.</h2>
      <p>Langdock, Claude Desktop und Open WebUI sind gute Produkte mit anderem Schwerpunkt. MAID richtet sich an Organisationen, die einen KI-Desktop selbst betreiben, unter eigenem Namen anbieten und Agenten technisch einhegen wollen.</p>
    </div>
    <div class="compare">
      <div class="col">
        <h3>Typische Alternativen <span class="tag">Stand 12/2026</span></h3>
        <ul>
          <li><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14"/></svg><span>SaaS als Standard; eigener Betrieb oft erst ab großen Lizenzmengen oder gar nicht</span></li>
          <li><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14"/></svg><span>Branding nur eingeschränkt änderbar oder an Lizenzstufen gebunden</span></li>
          <li><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14"/></svg><span>Desktop-App, Web-Oberfläche und Agenten-Isolation aus unterschiedlichen Quellen</span></li>
        </ul>
      </div>
      <div class="col us">
        <h3>MAID <span class="tag acc">bei Ihnen</span></h3>
        <ul>
          <li><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12l5 5 9-10"/></svg><span>von Anfang an für den Eigenbetrieb gebaut – Hub, Gateway und Daten bei Ihnen</span></li>
          <li><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12l5 5 9-10"/></svg><span>vollständiges White-Label: Name, Logo, Installer, App-ID, Update-Server</span></li>
          <li><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12l5 5 9-10"/></svg><span>Desktop, Web und Telefon aus einem Guss – mit Sandbox und Egress-Filter für jeden Agenten</span></li>
        </ul>
      </div>
    </div>
    <p class="note">Ausführlicher, mit Quellen: <a href="vergleich.html">Vergleich mit Langdock, Claude Desktop und Open WebUI</a>.</p>
  </div>
</section>

<section class="section" aria-labelledby="zielgruppen">
  <div class="wrap">
    <div class="section-head">
      <p class="eyebrow">Für wen?</p>
      <h2 id="zielgruppen">Drei typische Einsätze.</h2>
    </div>
    <ul class="tiers">
      <li><p class="n">Unternehmen</p><h3>Interner KI-Arbeitsplatz</h3><p>Ein KI-Desktop für alle Mitarbeitenden, angebunden an Entra ID und das eigene Modell-Gateway, mit Budgets und Projekt-Reporting.</p></li>
      <li><p class="n">IT-Dienstleister</p><h3>Eigenes Produkt anbieten</h3><p>MAID unter eigenem Namen an Kunden ausliefern – je Kunde eigenes Erscheinungsbild, eigene Installation, eigener Update-Server.</p></li>
      <li><p class="n">Regulierte Bereiche</p><h3>Sensible Daten</h3><p>Secure-Mode mit lokalen Modellen und Offline-Stufe, Sandbox-Pflicht und Egress „nur das Modell“ für besonders schutzbedürftige Arbeit.</p></li>
    </ul>
  </div>
</section>

<section class="section cta" aria-labelledby="kontakt-cta">
  <div class="wrap">
    <div>
      <p class="eyebrow">Vorabversion</p>
      <h2 id="kontakt-cta">Interesse an einer Pilotinstallation?</h2>
      <p>MAID ist in aktiver Entwicklung (Versionsreihe 0.0.x) und läuft bereits im Eigenbetrieb. Der Quellcode ist derzeit nicht öffentlich. Für Pilotinstallationen, White-Label-Partnerschaften oder Fragen zur Sicherheit freuen wir uns über eine Nachricht.</p>
      <div class="buttons">
        <a class="btn primary" href="mitmachen.html">Kontakt aufnehmen</a>
        <a class="btn" href="funktionen.html">Alle Funktionen</a>
      </div>
    </div>
  </div>
</section>
:::
