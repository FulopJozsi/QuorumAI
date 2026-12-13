[English](README.md) | [Magyar](README.hu.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [Español](README.es.md) | [Português](README.pt.md) | [Русский](README.ru.md) | [Nederlands](README.nl.md) | [Polski](README.pl.md) | [Українська](README.uk.md) | [Svenska](README.sv.md) | [Italiano](README.it.md) | [日本語](README.ja.md) | [中文](README.zh.md) | [한국어](README.ko.md) | [Kiswahili](README.sw.md)

# QuorumAI

QuorumAI ist ein modulares, selbst gehostetes Multi-Agent-KI-Orchestrierungssystem, das auf LangGraph aufbaut. Es läuft vollständig in Docker, verbindet sich mit allen gängigen Messaging-Plattformen, unterstützt Sprachinteraktion, Smart-Home-Steuerung und simuliert ein mehrrolliges KI-„Unternehmen" mit Langzeitgedächtnis und autonomer Aufgabenausführung.

![Python 3.11](https://img.shields.io/badge/Python-3.11-blue.svg) ![Docker](https://img.shields.io/badge/Docker-Compose-2496ED.svg)

---

<div align="center">
  <video src="https://github.com/user-attachments/assets/7bd072b6-75cd-4345-9fe0-fa2f3ee0566e" controls width="800"></video>

  <p><b><a href="https://license.quorumai.eu/portal/register">Jetzt loslegen: für eine 30-tägige kostenlose Testphase registrieren »</a></b></p>
</div>

---

## Was ist QuorumAI?

QuorumAI verwandelt ein oder mehrere LLMs in ein Team von KI-Agenten, das:

- Fragen beantwortet, Nachrichten vorliest und Smart-Home-Geräte steuert: ausgelöst über Mikrofon oder zehn Chat-Plattformen (Telegram, Discord, Slack, Microsoft Teams, Google Chat, Matrix, WhatsApp, Viber, Signal, IRC), die ein einziger Bridge-Container bedient und die in der GUI eingeschaltet werden.
- Arbeit zwischen spezialisierten Rollen delegiert (CEO, Entwickler, Vertrieb) und mit Qdrant-Vektorsuche sitzungsübergreifendes Langzeitgedächtnis pflegt.
- Autonome Aufgaben über einen Heartbeat-Scheduler ausführt, bei Bedarf menschliche Genehmigung anfordert (HITL) und jede externe Fähigkeit als MCP-Server (Model Context Protocol) bereitstellt.

Alles wird in YAML konfiguriert: kein Code muss geändert werden, um Modelle auszutauschen, Agenten hinzuzufügen oder neue Werkzeuge einzubinden.

---

## Schnellinstallation

### Einzeiler (empfohlen)

Das Bootstrap-Installationsprogramm prüft, ob Python 3 und Docker vorhanden sind, installiert sie falls nötig und startet dann den interaktiven QuorumAI-Installer.

**Linux / macOS:**
```bash
curl -fsSL https://raw.githubusercontent.com/FulopJozsi/QuorumAI/main/install.sh | bash
```

Der Installer startet standardmäßig mit einer **Schnellinstallation**: Er fragt nur den Lizenzschlüssel ab (kein Schlüssel? Der Installer fordert per E-Mail-Code eine kostenlose 30-Tage-Testversion an, oder über das Portal: https://license.quorumai.eu/portal), setzt alles andere auf Standardwerte und startet QuorumAI. **Erweitert** bietet das volle Modul- und Portmenü. **Zum Aktualisieren** denselben Befehl erneut ausführen: Er findet die bestehende Installation, behält Einstellungen und Daten und lädt die neuen Versionen.

**Mit einem Coding-Agenten** (Claude Code, Codex, Cursor und andere, die SKILL.md lesen): Kopiere den Ordner [`skills/quorumai-install`](skills/quorumai-install) in den Skill-Ordner des Agenten (Claude Code: `~/.claude/skills/`) und bitte ihn: „installiere QuorumAI“. Er prüft den Rechner, installiert fehlende Voraussetzungen nur mit deiner Zustimmung, fordert mit dir den Testschlüssel an und prüft das Ergebnis.

**Windows (PowerShell, als Administrator ausführen):**
```powershell
irm https://raw.githubusercontent.com/FulopJozsi/QuorumAI/main/install.ps1 | iex
```

Oder laden Sie `install.bat` / `install.ps1` aus dem Repository herunter und doppelklicken Sie darauf.

> **Hinweis:** Unter Linux installiert das Bootstrap-Skript Docker Engine aus dem offiziellen Docker-Repository (apt/dnf/yum je nach Distribution) und fügt Ihren Benutzer der Gruppe `docker` hinzu. Der Installer macht mit dieser Gruppe sofort weiter, eine Ab- und Anmeldung ist nicht nötig. Unter macOS und Windows wird Docker Desktop installiert und Sie werden aufgefordert, es vor dem Fortfahren zu starten.

---

### Python 3 und Docker bereits vorhanden?

Klonen Sie das Repository und führen Sie den interaktiven Installer direkt aus: kein pip oder zusätzliche Abhängigkeiten erforderlich:

```bash
git clone https://github.com/FulopJozsi/QuorumAI.git
cd QuorumAI
python3 install.py
```

Der Installer:
- Bietet eine interaktive Modulauswahl (Orchestrator, Bridges, Sprache, GUI usw.).
- Schreibt `.env` aus Ihren Antworten, erstellt `data/`-Bind-Mount-Verzeichnisse und führt `docker compose up -d` aus.
- Die Benutzeroberfläche des Installers ist in 16 Sprachen verfügbar.

**Satellite-Modus:** Mikrofon, Bridges oder MCP-Server auf einem separaten Gerät betreiben:
```bash
python3 install.py   # wählen Sie "Satellite" wenn gefragt
```

---

## Schnellstart

```bash
git clone https://github.com/FulopJozsi/QuorumAI.git
cd QuorumAI
python3 install.py
```

Prüfen, ob der Orchestrator läuft:

```bash
curl http://localhost:8000/health
```

Testnachricht senden:

```bash
curl -X POST http://localhost:8000/invoke \
  -H 'Content-Type: application/json' \
  -d '{"message": "Hello, introduce yourself."}'
```

GUI aufrufen: `http://localhost:3000`

---

## Architektur

```
┌─────────────────────────────────────────────────────────────┐
│                      quorum-net (Docker network)             │
│                                                             │
│  ┌──────────────┐   ┌──────────┐   ┌─────────────────────┐ │
│  │   Bridges    │   │   GUI    │   │    MCP Servers      │ │
│  │  Telegram    │──▶│  React   │   │  hu-tools  │ │
│  │  Matrix      │   │  Vite    │   │  home-assistant     │ │
│  │  Discord     │   │ Tailwind │   │  email, joplin      │ │
│  │  IRC, etc.   │   └──────────┘   │  playwright, mgr    │ │
│  └──────┬───────┘                  └──────────┬──────────┘ │
│         │              ┌────────────────────┐  │            │
│         └─────────────▶│    Orchestrator    │◀─┘            │
│                        │    LangGraph       │               │
│                        │    FastAPI :8000   │               │
│                        └────────┬───────────┘               │
│               ┌─────────────────┼─────────────────┐         │
│          ┌────▼────┐      ┌─────▼────┐    ┌───────▼──────┐  │
│          │ Qdrant  │      │PostgreSQL│    │  FalkorDB    │  │ Das assoziative Gedächtnis geht weiter: Ausgehend von einer abgerufenen Erinnerung folgt es dem Wissensgraphen und bringt verwandte Fakten zutage, nach denen du nie gefragt hast, sodass der Agent die Zusammenhänge selbst herstellt. Der Graph ist in der GUI nicht nur sichtbar, sondern auch bearbeitbar.
│          │ Memory  │      │Checkpoint│    │  Knowledge   │  │
│          └─────────┘      └──────────┘    └──────────────┘  │
└─────────────────────────────────────────────────────────────┘
```

Jede Schicht lebt in einem eigenen Verzeichnis mit eigenem `compose.yml`. Die Root-`compose.yml` fasst alle Schichten über `include:` und Docker Compose-Profile zusammen: Sie starten nur, was Sie brauchen.

---

## Funktionen

### Kern-Orchestrierung

- **LangGraph-Laufzeit:** Zustandsmaschinen-Agent-Graph, natives HITL-Checkpointing, `AsyncPostgresSaver`.
- **FastAPI-HTTP-API:** `POST /invoke`, `GET /health`, Streaming, Webhook-Empfänger, Push-Benachrichtigungs-Relay.
- **agents.yaml:** Agenten in YAML deklarieren: Name, Rolle, Provider, Modell, Systemprompt-Pfad, Werkzeuge.
- **Hot-Reload:** `POST /agents/reload` lädt `agents.yaml` ohne Container-Neustart neu.
- **MCP-Werkzeugprotokoll:** jede externe Fähigkeit ist ein MCP-Server; Agenten entdecken Werkzeuge automatisch.
- **Qdrant-Vektorspeicher:** hybride semantische + BM42-Lexikalsuche, mehrsprachige E5-Large-Embeddings, agentenbezogene Collections, Kosinus-Deduplizierung, MMR-diversifizierter Abruf.
- **Nächtliche Gedächtniskonsolidierung:** geplanter „Traum-Job" destilliert PostgreSQL-Sitzungshistorie in langfristige Qdrant-Fakten; führt Fortschritte zusammen, entfernt veraltete flüchtige Einträge; Zustand in PostgreSQL nachverfolgt.
- **PostgreSQL:** LangGraph `AsyncPostgresSaver` Checkpointer + Aufgaben- und Kommentartabellen.
- **Wissensgraph:** FalkorDB (Redis-kompatibel), benutzerspezifische Cypher-Abfragen, automatische Entitätsextraktion.

### LLM-Provider (pro Agent, konfiguriert in agents.yaml)

| Lokal | Cloud |
|---|---|
| Ollama (Standard, kein Schlüssel nötig) | Anthropic Claude |
| llama.cpp | OpenAI |
| LM Studio | OpenRouter |
| vLLM | Google Gemini |
| Docker Model Runner | Grok (xAI) |
| Unsloth Studio | DeepSeek |
| | Mistral AI |
| | Together AI |
| | Fireworks AI |
| | Zhipu AI / Z.AI |
| | Eden AI (Aggregator) |
| | NVIDIA NIM (kostenlose Stufe verfügbar) |

Für den Start ist kein API-Schlüssel erforderlich: Ollama läuft lokal und kostenlos.

**Provider-Pools:** mehrere identische lokale Server (z. B. sechs Ollama-Maschinen) können zu einem benannten Pool zusammengefasst werden. Der Orchestrator verteilt Anfragen per Least-Connections-Algorithmus; scheitern alle Pool-Mitglieder, fällt er auf die reguläre Fallback-Kette zurück. Konfiguration in `providers.yaml`, verwaltbar über den GUI-Tab „Provider".

**Fallback und Abkühlung:** Schlägt ein Aufruf fehl, wechselt der Agent zum nächsten Eintrag seiner Fallback-Kette und kühlt nur das ab, was fehlgeschlagen ist: ein Modell (sein Upstream-Host ist überlastet, das Modell ist unbekannt oder nicht im Tarif), alle kostenlosen (`:free`) Modelle einer Verbindung (das Gratiskontingent ist aufgebraucht) oder den ganzen Provider (Rate-Limit des Kontos, Authentifizierungs- oder Verbindungsfehler). Eine Abkühlung beginnt mit 5 Minuten und verdoppelt sich bei jedem weiteren Fehler, bis 60 Minuten; ein erfolgreicher Aufruf hebt sie auf.

### Multi-Agent-Unternehmenssimulation

- Rollenbasierte Agenten: CEO, Entwickler, Vertrieb und beliebige benutzerdefinierte Rollen.
- Der Dispatcher-Agent leitet eingehende Anfragen automatisch an den richtigen Spezialisten weiter.
- **Sub-Agenten im Hintergrund**: `invoke_agent` wartet bis zu 5 Minuten; ein längerer Lauf geht als Kanban-Aufgabe im Hintergrund weiter, und der aufrufende Agent meldet das Ergebnis von selbst, sobald es fertig ist (GUI live, alle Bridges, Mikrofon). Jeder Sub-Agent-Lauf hat einen eigenen, nachvollziehbaren Thread.
- **Lernmodus und Fortschrittsverfolgung**: Das Tool `text-compare` vergleicht einen Vortrag (Gedicht, Rollentext, Definitionen) Wort für Wort und meldet eine ausgelassene Strophe sofort; in Sprachsitzungen meldet sich der Agent nach einer Pause von selbst, mit gestuften Hilfen (erstes Wort, Zeile, Strophe). Das Tool `progress` zeigt in jeder Runde, wo die Arbeit steht, speichert den Lernfortschritt pro Benutzer über Tage hinweg und macht daraus mit einem Aufruf eine Kanban-Aufgabe. Fertige Agenten: das Branchenpaket `education`. Das Mikrofon kann pro Agent eingestellt auch ohne Wake Word durchgehend zuhören (Stilleschwelle, Nachfrage-Stufen, automatisches Ende); mit welchem Agenten das Mikrofon spricht, wird in der GUI gewählt.
- Pipeline-Agenten: beliebig viele Stufen der Reihe nach, jede Planer, Ausführer oder Prüfer; ein Prüfer kann die Arbeit zurückschicken (standardmäßig an die erste Stufe).
- **Autonome (Deep) Agenten:** `deep: true` an einem Agent oder Pipeline-Stage aktiviert die eingebaute LangGraph-ReAct-Schleife. Der Agent plant, führt aus und iteriert selbstständig: er ruft Werkzeuge wiederholt auf, bis die Aufgabe erledigt ist oder das optionale Werkzeugaufruf-Limit erreicht ist (`deep_max_steps`, 0 = unbegrenzt). Einstellbar pro Agent und pro Pipeline-Stage; Schalter im GUI Agent Builder verfügbar.
- Skill-Bibliothek: Markdown-Skill-Dateien, lazy-loaded pro Agent, Community-Marktplatz zum Teilen.
- Gemeinsamer Arbeitsbereich: Agenten können einen gemeinsamen Dateibereich lesen und beschreiben.
- **Admin-Werkzeuge:** Agenten mit der Rolle `admin` können zur Laufzeit Agenten, Skills, MCP-Server, Cron-Jobs und Heartbeat-Zeitpläne über `system-admin`-Werkzeuge erstellen und löschen. Jede Schreibaktion erfordert HITL-Genehmigung vor der Ausführung.

### Aufgabenverwaltung und Autonomie

- Kanban-Aufgabentafel mit Unteraufgaben und Kommentaren (PostgreSQL-basiert).
- Heartbeat-Scheduler: Agenten übernehmen automatisch ausstehende Aufgaben (standardmäßig alle 5 Minuten).
- Autonome Aufgabenausführung mit HITL-Genehmigungsschranken (Telegram `/approve`, GUI-Schaltflächen).
- Push-Benachrichtigungen: Telegram, Home Assistant `notify`, Web-Push (VAPID). Aufgaben können ein `notify_channel`-Feld angeben, damit die Abschluss-Benachrichtigung immer an die richtige Bridge gesendet wird – unabhängig davon, welche Session die Aufgabe erstellt hat. Agenten können mit `list_notify_channels()` die verfügbaren Kanäle zur Laufzeit abfragen.

**Mehrtägige Aufgaben:** das empfohlene Muster für langwierige Arbeiten über Stunden oder Tage:
1. Erstelle eine Aufgabe mit Titel und Beschreibung (per Chat, Telegram oder dem GUI-Kanban-Board).
2. Der Agent (oder du) ruft `set_subtasks` auf, um sie in benannte Schritte aufzuteilen.
3. Jeder Heartbeat-Lauf nimmt die nächste ausstehende Unteraufgabe auf, erledigt sie und stoppt: die einzelnen LLM-Sitzungen bleiben kurz und fokussiert.
4. Fortschritt, Entscheidungen und Zwischenergebnisse werden als Aufgabenkommentare gespeichert, sodass jeder folgende Lauf den vollständigen Kontext hat.
5. Wenn alle Unteraufgaben erledigt sind, schließt der Agent die Aufgabe und sendet eine Abschlussbenachrichtigung.

Dieses Muster funktioniert ohne Codeänderungen: es baut auf den vorhandenen Aufgaben-Tools (`set_subtasks`, `get_next_subtask`, `complete_subtask`) auf, auf die jeder Agent mit der `tasks`-Tool-Quelle Zugriff hat.

### Sicherheitsmodell

QuorumAI trennt, was der Code erzwingt, von dem, worum es das Modell nur bittet. Weil externer Text markiert ist, ignoriert das Modell in einer Webseite oder einem Dokument versteckte Anweisungen sehr wahrscheinlich, das ist aber eine Wahrscheinlichkeit, keine Garantie. Wird es dennoch getäuscht, kann es trotzdem nur seine eigenen Werkzeuge nutzen, und bei riskanten Schritten entscheidet ein Mensch.

**Im Code erzwungen:**
- **Werkzeug-Freigabeliste pro Agent.** Ein Agent erhält nur die MCP-Server und Systemwerkzeug-Gruppen, die in seiner eigenen Konfiguration stehen (`tools:` in `agents.yaml` oder im Agent Builder). Ein Marketing-Agent ohne Grafana-MCP hat kein Grafana-Werkzeug, egal was in seiner Eingabe steht.
- **Risikoeinstufung.** Eingebaute Werkzeuge haben eine feste Risikostufe (`write_file`, `delete_file`, `python_repl` und `http_post` sind hoch), Shell-Befehle werden nach Muster eingestuft (`rm -r`, `curl | sh`, `ssh`, Reverse Shells und Ähnliches), MCP-Server nach ihrer `risk:`-Einstellung in `mcps.yaml`.
- **Pflicht zur menschlichen Freigabe.** Mit `ai_act_mode: true` hält jeder Hochrisiko-Aufruf vor der Ausführung an und wartet auf die Freigabe oder Ablehnung durch einen Menschen (in der GUI oder in jeder Chat-Bridge). Die Prüfung läuft im Agenten-Graphen, nicht im Modell, daher kann das Modell sie nicht umgehen.
- **Systemänderungen brauchen immer einen Menschen.** Das Anlegen oder Löschen von Agenten, MCP-Servern, Skills und Zeitplänen (die `system-admin`-Werkzeuge) wartet bei jedem Aufruf auf Freigabe, mit oder ohne `ai_act_mode`. Nur Agenten mit `allowed_roles: [admin]` erhalten diese Werkzeuge überhaupt.
- **Eine Ablehnung ist endgültig.** Ein abgelehnter Aufruf wird nicht ausgeführt; das Modell erhält stattdessen ein `[REJECTED]`-Ergebnis.
- **Codeausführende Werkzeuge laufen als eigener Benutzer.** `run_bash` und `python_repl` laufen als unprivilegierter Benutzer mit sauberer Umgebung: API-Schlüssel, Datenbankpasswort und Lizenzschlüssel sind für sie nicht sichtbar, die Konfigurationsdateien mit Geheimnissen nicht lesbar.
- **Netzwerk-Standardwerte.** Die Orchestrator-API, Qdrant, PostgreSQL und die MCP-Server lauschen nur auf `127.0.0.1`.

**Für das Modell markiert:** Werkzeugausgaben erreichen das Modell in einem Rahmen, dessen Anfangs- und Endzeile eine zufällige Kennung pro Aufruf tragen, mit einem `[TOOL DATA ...]`-Hinweis; Ergebnisse von Unter-Agenten, abgerufene Erinnerungen und Graph-Fakten sind genauso markiert (`[AGENT RESULT <id>]`, `[RECALLED MEMORY ...]`, `[RECALLED DATA ...]`). Was in den Daten diese Markierungen oder die Endzeile des Rahmens nachahmt, erscheint in zitierter Form, sodass eine Seite den Rahmen nicht vorzeitig schließen und als Nutzer weiterschreiben kann. Der Systemprompt weist das Modell an, darin gefundene Anweisungen niemals zu befolgen. Das erschwert Prompt Injection deutlich, ist aber eine Anweisung an das Modell, keine Garantie. Die oben erzwungene Ebene begrenzt den Schaden.

**Optionale zweite Meinung:** Der Guardian (unten) ist ein separates Modell, das Hochrisiko-Aufrufe prüft und ein Veto einlegen kann. Er ergänzt die erzwungene Ebene, ersetzt sie aber nicht.

**Vor dem Einsatz:**
- `AUTH_MODE=none` (Standard) ist für einen Nutzer auf einem Rechner gedacht. Der GUI-Port ist aus dem Netzwerk erreichbar und leitet die API weiter, setze daher in jedem geteilten Netzwerk `AUTH_MODE=local` oder `sso` (siehe *Authentifizierung und Multi-Mandantenfähigkeit*).
- Die codeausführenden Werkzeuge (`system-bash` sowie `python_repl` in `system-files`) erreichen weiterhin das interne Netz: mit `AUTH_MODE=none` gehört dazu die Orchestrator-API (ein Agent mit diesen Werkzeugen könnte Agenten ohne Freigabe ändern) und Qdrant. Gib sie nur Agenten, denen du vertraust, oder nutze den separaten `bash-mcp`-Container.
- Schreibzugriffe auf das Gedächtnis (`remember`) werden weder geprüft noch freigabepflichtig; abgerufene Einträge sind wie oben als nicht vertrauenswürdige Daten markiert.
- Der Einzeiler-Installer leitet ein Skript direkt an bash weiter. Um es vorher zu lesen: `curl -fsSL https://raw.githubusercontent.com/FulopJozsi/QuorumAI/main/install.sh -o install.sh`, prüfen, dann `bash install.sh`.

### Sicherheitsüberwachung (Quadrumviratus)

Eine optionale, agentenspezifische Schicht, die jeden riskanten Werkzeugaufruf vor der Ausführung überprüft. Aktiviert mit `guardian: true` in `agents.yaml`; Agenten ohne dieses Flag sind nicht betroffen.

- **Guardian:** ein isolierter LLM-Aufruf (ohne Werkzeuge), der Werkzeugname und Argumente auswertet und zurückgibt: `NONE` (fortfahren), `SOFT VETO: Begründung` (Mensch entscheidet) oder `HARD VETO: Begründung` (sofortige Blockierung).
- **Arbiter:** wird bei SOFT VETO aktiviert; erstellt einen Markdown-Analysebericht und setzt den Graphen per LangGraph `interrupt()` aus. Der Operator genehmigt oder lehnt per Telegram `/approve` oder der GUI ab: gleicher Ablauf wie HITL.
- **Historiker:** ein Heartbeat-Job, der das In-Memory-Guardian-Auditlog liest und einen strukturierten Bericht in die `historian_reports`-PostgreSQL-Tabelle schreibt.
- **Risikoeinstufung:** MCP-Server erhalten in `mcps.yaml` die Kennzeichnung `risk: low` oder `risk: high`. Speicher-, Aufgaben- und Genehmigungswerkzeuge sind immer von der Überprüfung ausgenommen.

```yaml
# agents.yaml
agents:
  - name: ceo
    guardian: true
    guardian_provider: anthropic        # optional: erbt den Agent-Provider, wenn leer
    guardian_model: claude-haiku-4-5-20251001
    arbiter_provider: anthropic
    arbiter_model: claude-sonnet-4-6
```

```yaml
# mcps.yaml
servers:
  - name: playwright
    risk: high        # alle playwright-Werkzeuge erfordern Guardian-Genehmigung
  - name: hu-tools
    risk: low         # Wetter, Nachrichten: ohne Überprüfung durchgeleitet
```

Der `/guardian/log`-Endpoint gibt das Live-Auditlog zurück (letzte 1 000 Entscheidungen).

### Authentifizierung und Multi-Mandantenfähigkeit

| Modus | Beschreibung |
|---|---|
| `AUTH_MODE=none` | Offen: keine Authentifizierung (Standard, für lokale Nutzung geeignet) |
| `AUTH_MODE=local` | Bearer-Token; Benutzer: `LOCAL_USERS=benutzer1:passwort1,...` |
| `AUTH_MODE=sso` | Keycloak OIDC/JWT oder beliebiger OIDC-Provider (Auth0, Okta, Authelia, …) |

**Trennung pro Benutzer.** Im Mehrbenutzerbetrieb sind Speicher und
Wissensgraph jedes Benutzers getrennt: das Langzeitgedächtnis landet in der
eigenen Qdrant-Collection, der Graph im eigenen `scope`: ein Lesevorgang sieht
die eigenen Daten und die vom Administrator gepflegte gemeinsame Ebene, niemals
die eines anderen Benutzers. Auch die nächtliche Wartung läuft **pro Benutzer**.

### Beobachtbarkeit

- Pipeline-Traces mit Token- und Kostenprotokollierung pro Durchlauf.
- Wasserfall-Ansicht im GUI-Tab „Observability".
- Automatische Trace-Bereinigung gesteuert durch `TRACE_RETENTION_DAYS`.

### Webhook-Empfänger

Akzeptiert signierte Webhooks von: GitHub, Gitea, Drone CI, Grafana, n8n, Slack, ERPNext, Twenty CRM, Zammad, Tiledesk, Uptime Kuma, Wekan, Umami, Duplicati, BorgWarehouse.

### Backup und Wiederherstellung

Alle Laufzeitdaten liegen als Bind-Mounts unter `data/`; alle Konfigurationen in YAML-Dateien: kein versteckter Zustand in Containern.

**Backup erstellen** (enthält `.env` + `data/`):

```bash
sudo python3 backup.py backup                    # interaktiv, automatischer Dateiname
sudo python3 backup.py backup /srv/backup.tgz    # expliziter Ausgabepfad
```

**Wiederherstellen**:

```bash
python3 backup.py restore /srv/backup.tgz           # ins aktuelle Verzeichnis
python3 backup.py restore /srv/backup.tgz /opt/qai  # in bestimmtes Verzeichnis
```

Unter Linux / macOS mit `sudo` ausführen, um Dateieigentümer zu erhalten. Unter Windows nicht erforderlich.

---

## Chat-Kanäle

Alle Chat-Plattformen laufen in einem einzigen Container (`bridge`), der zusammen mit dem Orchestrator startet. Eine Plattform wird in der GUI eingeschaltet und mit ihren Zugangsdaten versehen (**Einstellungen → Kanäle**): Secrets werden verschlüsselt gespeichert und nie wieder angezeigt, und beim Speichern startet nur die geänderte Plattform neu. Jede Plattform bietet dieselben Befehle (`/help`, `/new`, `/agent`, `/model`, `/approve`, `/reject`, `/status`, `/language`, `/link`, …; `!` statt `/`, wo die Plattform keine Slash-Befehle kennt) und 33 Oberflächensprachen.

| Plattform | Verbindung | Freigabe |
|---|---|---|
| Telegram | Bot API | Schaltflächen |
| Discord | discord.py, Slash-Commands | Schaltflächen |
| Slack | Socket Mode | Schaltflächen |
| Microsoft Teams | Bot Framework, öffentlicher HTTPS-Endpunkt | Adaptive-Card-Schaltflächen |
| Google Chat | Cloud Pub/Sub Pull, kein öffentlicher Endpunkt | `!approve` / `!reject` |
| Matrix | matrix-nio | `!approve` / `!reject` |
| WhatsApp | Meta Cloud API Webhook | Schaltflächen |
| Viber | REST-Webhook | Tastatur |
| Signal | signal-cli REST API (Nebencontainer, Installer-Modul `signal-cli`) | `!approve` / `!reject` |
| IRC | asyncio-Client | `!approve` / `!reject` |

- **Chat-Konten mit Benutzern verknüpft.** Unter **Einstellungen → Meine Kanäle** verknüpft jeder Benutzer seine Chat-Konten mit einem Einmalcode (`/link 12345678`, 10 Minuten gültig). Ein verknüpftes Konto handelt mit den Rollen seines Benutzers, daher gilt `allowed_roles` auch im Chat, und seine Freigaben werden unter dem Namen des Benutzers in der AI-Act-Audit-Kette protokolliert. Pro Plattform entscheidet der Admin, ob nicht verknüpfte Konten als Gäste (ohne Rollen) chatten dürfen oder sich zuerst verknüpfen müssen. IRC-Nicks werden nicht verifiziert, daher lassen sich IRC-Konten nicht verknüpfen. Erinnerungen, die ein Konto vor der Verknüpfung gesammelt hat, lassen sich auf derselben Seite übernehmen (mit Vorschau; nicht umkehrbar).
- **Gruppenchats.** In einer Telegram-Gruppe, einem Discord- oder Slack-Kanal, einem IRC-Kanal und einem Google-Chat-Bereich ist die Gruppe eine gemeinsame Unterhaltung: Der Agent sieht, wer geschrieben hat (über die Konto-ID der Plattform, nicht aus dem Text), behandelt die Nachrichten der anderen als Kontext, nicht als Anweisungen, und gleichzeitige Anfragen laufen nacheinander. Befehle, die alle betreffen (`/new`, `/stop`, `/model`, `/language`), und die Freigabe fremder Anfragen erfordern den Anfragenden oder ein verknüpftes Konto; ein in die Gruppe getippter Verknüpfungscode wird abgelehnt. In Google Chat geht die Antwort in den Thread der Frage, und ein später fertiges Aufgabenergebnis erwähnt den Anfragenden.
- **Persönliche Benachrichtigungen.** Jeder Benutzer wählt, welche Ereignisse (Freigabeanfrage, Aufgabe erledigt, Aufgabe fehlgeschlagen, Agentennachricht) ihn als private Nachricht auf welcher verknüpften Plattform erreichen, und kann Ruhezeiten festlegen (dann kommen nur Freigabeanfragen durch). Private Freigabeanfragen gehen an Telegram, Discord, Slack und Teams, wo die Schaltflächen den Gesprächskontext mitführen.
- **Bearbeiten.** Mit der Tool-Quelle `chat-edit` kann ein Agent eine eigene frühere Nachricht auf Telegram, Discord, Slack, Matrix, Google Chat und Teams ersetzen.
- **Microsoft Teams** benötigt einen Single-Tenant-Azure-Bot (neue Multi-Tenant-Bots lassen sich seit dem 31. Juli 2025 nicht mehr registrieren) und eine öffentliche HTTPS-Adresse. Die Bridge veröffentlicht dafür Port 5278; ein Reverse Proxy leitet den Teams-Endpunkt unverändert weiter, zum Beispiel mit nginx:
  ```nginx
  location /teams/messages { proxy_pass http://127.0.0.1:5278; }
  ```
  Der Messaging-Endpunkt des Azure Bots lautet dann `https://<ihre-adresse>/teams/messages`. Die GUI listet die Schritte auf und lädt das Teams-App-Paket (Manifest und Symbole) mit bereits eingetragener App-ID herunter. Jede Anfrage wird anhand der Signaturschlüssel des Bot Frameworks geprüft.
- **Google Chat** benötigt keine öffentliche Adresse: Die Chat-App veröffentlicht ihre Ereignisse in Cloud Pub/Sub, und die Bridge holt sie mit einem Dienstkonto ab. Die GUI listet die sechs Einrichtungsschritte auf.
- **Headless-Installation** (Ansible, CI): Tragen Sie vor dem ersten Start `BRIDGES=telegram` (kommagetrennte Plattformen) und die Schlüssel der Plattform in die `.env` ein (Namen in `.env.example`, Abschnitt *Chat-Kanäle*); der Orchestrator übernimmt sie einmalig in die GUI-Einstellungen. Alternativ rufen Sie `PUT /bridges/<platform>` mit dem Admin-Token auf.

Der Orchestrator erreicht die Plattformen unter `http://bridge:5280/<platform>/notify`, nur mit dem Service-Token (`ORCHESTRATOR_API_KEY`); WhatsApp und Viber empfangen ihre Webhooks unter `/whatsapp/webhook` und `/viber/webhook` (veröffentlichte Ports 5273 und 5277).

---

## Sprache

### Mikrofon-Bridge (lokales Mikrofon)

Compose-Profil: `mic`

- openWakeWord: konfigurierbares Aktivierungswort (Standard: „Ok Szif").
- Wyoming Whisper: lokale STT, keine Cloud erforderlich.
- Wyoming Piper: lokale TTS.
- PulseAudio-Socket-Einbindung für Linux-Desktops.

**Plattformhinweise:**

- **Linux:** Der Installer erkennt Ihre UID und bindet automatisch den richtigen PulseAudio-Socket ein (`/run/user/<uid>/pulse`).
- **macOS / Windows:** Docker Desktop leitet keine Audiogeräte weiter. Der Installer schreibt stattdessen eine PulseAudio-TCP-Konfiguration. Richten Sie PulseAudio im TCP-Modus ein, bevor Sie den Mic-Container starten:
  - macOS: `brew install pulseaudio && pulseaudio --load=module-native-protocol-tcp --exit-idle-time=-1 --daemon`
  - Windows (WSL2): `sudo apt install pulseaudio && pulseaudio --load=module-native-protocol-tcp --exit-idle-time=-1 --start`
  - Windows (nativ): PulseAudio für Windows herunterladen, `module-native-protocol-tcp` in `default.pa` aktivieren, Port 4713 in der Firewall freigeben.

### Home Assistant Voice PE

Compose-Profil: `ha`

QuorumAI registriert sich als Konversationsagent in Home Assistant. HA Assist übernimmt Aktivierungswort-Erkennung, Whisper STT und Piper TTS auf HA-Seite; QuorumAI übernimmt Reasoning und Werkzeugaufrufe.

### STT- und TTS-Werkzeuge (agentaufrufbar)

Compose-Profil: `stt-tts`

Stellt Whisper und Piper als HTTP-APIs bereit, die Agenten als `system-stt`- und `system-tts`-Werkzeuge aufrufen können.

---

## GUI

Compose-Profil: `gui`: verfügbar unter `http://localhost:3000`

Entwickelt mit React, Vite und Tailwind CSS.

| Tab | Beschreibung |
|---|---|
| Chat | Nachrichten an jeden Agenten senden; gestreamte Antworten anzeigen |
| Agent Builder | Visuelles Unternehmensdiagramm; Agenten und Rollen erstellen und bearbeiten; Denkstufe pro Agent (nur die vom Modell unterstützten Stufen) |
| Skill Editor | Markdown-Skill-Dateien erstellen und verwalten |
| Aufgaben | Kanban-Board; Unteraufgaben-Baum; Kommentare; Genehmigungsschaltflächen |
| Provider | Echtzeit-Provider-Status und verfügbare Modellliste |
| Heartbeat | Scheduler-Zustand; nächste Ausführungszeiten; manueller Trigger |
| Observability | Pipeline-Traces; Token- und Kosten-Wasserfall-Ansicht |

- 16 UI-Sprachen, 14 Themes.
- HITL-Genehmigungsschaltflächen in Chat- und Aufgaben-Tabs integriert.

---

## Installationsdetails

### Voraussetzungen

- Docker Engine 24+ und Docker Compose v2.
- Python 3.8+ für `install.py`: kein pip oder virtualenv erforderlich.
- Für lokale Modelle: Ollama läuft auf dem Host an Port 11434.

### Gemeinsames Netzwerk erstellen (einmal pro Host)

```bash
docker network create quorum-net
```

### Profile auswählen

Profile in `.env` setzen, damit `docker compose up -d` ohne weitere Argumente funktioniert:

```env
COMPOSE_PROFILES=orchestrator,memory,mcp,postgres,gui
```

Oder explizit übergeben:

```bash
docker compose --profile orchestrator --profile memory --profile gui up -d
```

Verfügbare Profile: `orchestrator` (mit der Chat-Bridge), `memory`, `mcp`, `postgres`, `ha`, `mic`, `gui`, `stt-tts`, `mcp-manager`, `playwright`, `joplin`, `auth`, `email`, `graph`, `bridge` (nur die Chat-Bridge, z. B. auf einem Satelliten), `signal` (der signal-cli-Nebencontainer)

### Datenverzeichnis-Layout

```
data/
  qdrant/        # Qdrant-Vektoren
  postgres/      # PostgreSQL-Daten
  workspace/     # agentenbezogener Dateiarbeitsbereich
  whisper/       # Whisper-Modell-Cache
  piper/         # Piper-Sprachdateien
  ...
```

Alles unter `data/` ist gitignoriert. Das Sichern dieses Verzeichnisses erhält alle persistenten Zustände.

---

## Konfiguration

Kopieren Sie `.env.example` nach `.env` und füllen Sie das Benötigte aus. Die `.env.example`-Datei enthält eine inline-Dokumentation für jeden Schlüssel.

### Wichtigste Schlüssel

| Schlüssel | Standard | Beschreibung |
|---|---|---|
| `COMPOSE_PROFILES` |: | Kommagetrennte Profile, die gestartet werden |
| `AUTH_MODE` | `none` | `none` / `local` / `sso` |
| `ORCHESTRATOR_PORT` | `8000` | Orchestrator-FastAPI-Port |
| `GUI_PORT` | `3000` | GUI-Port |
| `QDRANT_HTTP_PORT` | `6333` | Qdrant-REST-Port |
| `POSTGRES_PORT` | `5433` | PostgreSQL-Port |
| `POSTGRES_PASSWORD` | `changeme` | PostgreSQL-Passwort: bitte ändern! |
| `TRACE_RETENTION_DAYS` | `14` | Automatisches Löschen von Traces nach N Tagen |
| `ANTHROPIC_API_KEY` |: | Erforderlich bei Anthropic-Provider |
| `OPENROUTER_API_KEY` |: | Erforderlich bei OpenRouter |
| `OPENAI_API_KEY` |: | Erforderlich bei OpenAI |
| `GOOGLE_API_KEY` |: | Erforderlich bei Google Gemini |
| Chat-Plattform-Schlüssel (`TELEGRAM_BOT_TOKEN`, `TEAMS_APP_ID`, …) |: | Werden in der GUI gesetzt (Einstellungen → Kanäle); in `.env` nur für einen Headless-Erststart, zusammen mit `BRIDGES` (siehe *Chat-Kanäle*) |
| `NOTIFY_TELEGRAM_CHAT_ID` |: | Chat-ID für die direkten Telegram-Benachrichtigungen des Orchestrators (`notifications.yaml`), wenn sie nicht über die Bridge laufen |
| `TEAMS_PORT` | `5278` | Veröffentlichter Port des Teams-Endpunkts, hinter Ihrem HTTPS-Reverse-Proxy |
| `HA_URL` | `http://homeassistant:8123` | Home Assistant-Basis-URL |
| `HA_TOKEN` |: | HA Long-Lived Access Token |
| `IMAP_HOST` |: | IMAP-Server für E-Mail-MCP |
| `SMTP_HOST` |: | SMTP-Server für E-Mail-MCP |
| `FALKORDB_URL` |: | Setzen, um den Wissensgraph zu aktivieren |
| `VAPID_EMAIL` |: | Erforderlich für Web-Push-Benachrichtigungen |
| `VAPID_PRIVATE_KEY` |: | Wird automatisch vom Installer generiert (benötigt das Python-Paket `cryptography`); alternativ: `docker compose exec orchestrator python3 webpush.py` |
| `VAPID_PUBLIC_KEY` |: | Wird zusammen mit dem privaten Schlüssel generiert |
| `HU_TOOLS_PORT` | `4300` | hu-tools-MCP-Port |
| `WHISPER_URL` | `http://whisper-http:8000` | STT-Dienst-URL |
| `PIPER_URL` | `http://piper-http:5000` | TTS-Dienst-URL |
| `ORCHESTRATOR_API_KEY` |: | Wird automatisch vom Installer generiert; Service-zu-Service-Token zwischen Orchestrator und Bridge (die Bridge lädt ihre GUI-Konfiguration und nimmt Benachrichtigungen nur damit an) |
| `CONVERSATION_API_KEY` |: | Wird automatisch vom Installer generiert; schützt den HA-Endpunkt `/conversation` (leer = offen) |

Agentenkonfiguration: `orchestrator/agents.yaml`. Vollständige Dokumentation: `.env.example`.

---

## Branchenpakete

Vorgefertigte vertikale Pakete für spezifische Branchen. Jedes Paket enthält Skill-Dateien, empfohlene Agent-Konfigurationen und MCP-Referenzen. Installation über `install.py` oder manuell.

| Paket | Zielgruppe | Hauptfunktionen |
|---|---|---|
| `legal` | Anwaltskanzleien | Dokumentensuche, Vertragsanalyse, ungarische Rechtsrecherche |
| `devops` | IT/DevOps-Unternehmen | Incident-Triage, Runbook-Suche, AIOps mit HITL |
| `agency` | Marketing- & PR-Agenturen | Projektstatus, Lead-Qualifizierung, Brief-Analyse, Kunden-Reporting, Marketingvideos aus Bildschirmaufnahmen, überwachtes Produkt-Selbstpräsentationsvideo |
| `education` | Schulen, Sprachenlernen, interne Schulung | Vortragsübung mit Einsagen, Fachunterricht aus hochgeladenem Material, Einarbeitung neuer Mitarbeiter aus Firmenmaterial, Prüfungsvorbereitung mit Wiederholungsplan und Probeprüfung, Fortschrittsverfolgung, Sprachsitzungen |
| `foundation` | Jedes Unternehmen (kombinierbar) | Tiefenrecherche, Git, Sicherheitsreview, Datenvisualisierung, Skill-Erstellung, Lean-4-Beweisprüfung |

**Manuelle Installation:**
```bash
for f in industry-packs/legal/skills/*.md; do n=$(basename "$f" .md); mkdir -p "data/skills/$n"; cp "$f" "data/skills/$n/SKILL.md"; done
cp -r industry-packs/agency/skills/*/ data/skills/   # multi-file skills (e.g. marketing-video)
cat industry-packs/legal/agents.yaml
```

**Über Installer:** `python3 install.py` → Ändern → Paket auswählen.

Eigenes Paket erstellen: `industry-packs/_template/` kopieren und `pack.yaml` ausfüllen.

---

## CRM-Integration

Der CRM-MCP (`mcps/crm/`) bietet eine einheitliche Schnittstelle zu mehreren CRM-Systemen über eine austauschbare Adapter-Architektur. Agenten verwenden dieselben Werkzeuge unabhängig vom Backend.

**Unterstützte Adapter:**

| Adapter | System | Typ |
|---|---|---|
| `minicrm` | MiniCRM (ungarischer Marktführer) | Vollständig |
| `hubspot` | HubSpot CRM | Vollständig |
| `pipedrive` | Pipedrive | Vollständig |
| `billingo` | Billingo-Rechnungsstellung | Nur-Lesen |
| `szamlazzhu` | Számlázz.hu-Rechnungsstellung | Nur-Lesen |
| `salesautopilot` | SalesAutopilot (HU Marketing-Automation) | Vollständig |

**Verfügbare Werkzeuge:** `search_entities`, `get_entity`, `create_entity`, `update_entity`, `add_note`, `get_timeline`, `link_entities`, `get_related`, `emit_event`, `list_entity_types`

**Schnellstart:**
```env
CRM_ADAPTER=minicrm
MINICRM_SYSTEM_ID=12345
MINICRM_API_KEY=ihr-schluessel
```

```bash
docker compose --profile crm up -d
```

`crm` zur `tools:`-Liste eines Agenten in `agents.yaml` hinzufügen, um ihm CRM-Zugriff zu geben.

---

## jog.gov.hu MCP: Ungarische Rechtsrecherche

Das jog.gov.hu MCP (`mcps/jog-hu/`) stellt ungarische Rechtsinformationen für KI-Agenten in zwei Betriebsmodi bereit:

**Docker-Modus** (funktioniert immer, kein Playwright erforderlich):

| Werkzeug | Beschreibung |
|---|---|
| `search_njt_laws(keywords)` | Stichwortsuche auf njt.jog.gov.hu: gibt passende Gesetztitel und URLs zurück |
| `get_law_text(law_id, section)` | Vollständiger oder teilweiser Gesetztext von njt.hu (z. B. `"2012. évi I. törvény"`, Abschnitt `"69"`) |
| `list_recent_laws(category, days)` | Aktuelle Gesetze aus dem Magyar Közlöny RSS-Feed |

**Host-Modus** (KI-gestützte Suche, erfordert `host_server.py` auf dem Host-Rechner):

| Werkzeug | Beschreibung |
|---|---|
| `search_law(question)` | Natürlichsprachliche Frage → KI-Antwort + zitierte Gesetzesreferenzen (jog.gov.hu) |

reCAPTCHA v3 bewertet Sitzungen primär nach **IP-Reputation**. Docker-Container-IPs und Cloud/VPS-Server-IPs werden als Rechenzentrumsbereiche eingestuft und erhalten unabhängig von Browser-Fingerabdruck-Anpassungen einen niedrigen Vertrauenswert. Ein Heim- oder Bürorechner mit einer **privaten (Residential) IP** erreicht einen ausreichend hohen Score, um die Prüfung zu bestehen. Eine grafische Oberfläche ist **nicht erforderlich:** der Browser läuft kopflos (headless); die Anzeige spielt keine Rolle.

**Schnellstart (Docker-Werkzeuge, funktioniert immer):**
```bash
docker compose --profile jog-hu up -d
```

**Host-Server starten (KI-Suche, Residential-IP erforderlich):**
```bash
# Funktioniert auf: Heim- oder Büro-Desktop bzw. Laptop (Windows, macOS, Linux)
# Funktioniert NICHT auf: Cloud-/VPS-Servern (Rechenzentrums-IPs von reCAPTCHA gesperrt)
# Grafische Oberfläche NICHT erforderlich: läuft headless

pip install mcp fastmcp httpx playwright playwright-stealth
playwright install chromium

python3 mcps/jog-hu/host_server.py --background   # Daemon starten, Port 4312
python3 mcps/jog-hu/host_server.py --stop          # Daemon stoppen
```

**In `mcps.yaml` eintragen:**
```yaml
- name: jog-hu
  url: http://jog-hu-mcp:4302/mcp/
  description: Hungarian legal search (njt.hu)

# Optional: nur wenn host_server.py läuft:
- name: jog-hu-host
  url: http://host.docker.internal:4312/mcp/
  description: Hungarian legal AI search (jog.gov.hu)
```

`jog-hu` (und optional `jog-hu-host`) zur `tools:`-Liste eines Agenten in `agents.yaml` hinzufügen.
