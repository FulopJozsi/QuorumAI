[English](README.md) | [Magyar](README.hu.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [Español](README.es.md) | [Português](README.pt.md) | [Русский](README.ru.md) | [Nederlands](README.nl.md) | [Polski](README.pl.md) | [Українська](README.uk.md) | [Svenska](README.sv.md) | [Italiano](README.it.md) | [日本語](README.ja.md) | [中文](README.zh.md) | [한국어](README.ko.md) | [Kiswahili](README.sw.md)

# QuorumAI

QuorumAI è un sistema modulare di orchestrazione multi-agente per IA, auto-ospitato e costruito su LangGraph. Funziona interamente in Docker, si connette a tutte le principali piattaforme di messaggistica, supporta l'interazione vocale, il controllo della casa intelligente e simula una «azienda» IA multi-ruolo con memoria a lungo termine ed esecuzione autonoma dei compiti.

![Python 3.11](https://img.shields.io/badge/Python-3.11-blue.svg) ![Docker](https://img.shields.io/badge/Docker-Compose-2496ED.svg)

---

<div align="center">
  <video src="https://github.com/user-attachments/assets/7bd072b6-75cd-4345-9fe0-fa2f3ee0566e" controls width="800"></video>

  <p><b><a href="https://license.quorumai.eu/portal/register">Inizia ora: registrati per una prova gratuita di 30 giorni »</a></b></p>
</div>

---

## Cos'è QuorumAI

QuorumAI trasforma uno o più LLM in un team di agenti IA in grado di:

- Rispondere a domande, leggere le notizie e controllare dispositivi domotici: attivato da microfono o da dieci piattaforme di chat (Telegram, Discord, Slack, Microsoft Teams, Google Chat, Matrix, WhatsApp, Viber, Signal, IRC), servite da un unico container bridge e attivabili dalla GUI.
- Delegare il lavoro tra ruoli specializzati (CEO, sviluppatore, vendite) e mantenere la memoria a lungo termine tra le sessioni tramite la ricerca vettoriale di Qdrant.
- Eseguire compiti in modo autonomo tramite uno schedulatore heartbeat, richiedere l'approvazione umana quando necessario (HITL) ed esporre ogni capacità esterna come server MCP (Model Context Protocol).

Tutto si configura in YAML. Non sono necessarie modifiche al codice per cambiare modelli, aggiungere agenti o collegare nuovi strumenti.

---

## Installazione rapida

### Una riga (consigliato)

Il programma di installazione bootstrap verifica la presenza di Python 3 e Docker, li installa se mancanti, quindi avvia l'installatore interattivo di QuorumAI.

**Linux / macOS:**
```bash
curl -fsSL https://raw.githubusercontent.com/FulopJozsi/QuorumAI/main/install.sh | bash
```

L'installer parte di default con un'**installazione rapida**: chiede solo la chiave di licenza (nessuna chiave? l'installer richiede una prova gratuita di 30 giorni con un codice via e-mail, oppure dal portale: https://license.quorumai.eu/portal), usa i valori predefiniti per il resto e avvia QuorumAI. **Avanzata** mantiene il menu completo di moduli e porte. **Per aggiornare**, esegui di nuovo lo stesso comando: trova l'installazione esistente, mantiene impostazioni e dati e scarica le nuove versioni.

**Con un agente di programmazione** (Claude Code, Codex, Cursor e altri che leggono SKILL.md): copia la cartella [`skills/quorumai-install`](skills/quorumai-install) nella cartella delle skill dell'agente (Claude Code: `~/.claude/skills/`) e chiedigli "installa QuorumAI". Controlla la macchina, installa i prerequisiti mancanti solo con la tua approvazione, richiede con te la chiave di prova e verifica il risultato.

**Windows (PowerShell, eseguire come Amministratore):**
```powershell
irm https://raw.githubusercontent.com/FulopJozsi/QuorumAI/main/install.ps1 | iex
```

Oppure scarica `install.bat` / `install.ps1` dal repository e fai doppio clic.

> **Nota:** Su Linux, il bootstrap installa Docker Engine dal repository ufficiale Docker (apt/dnf/yum a seconda della distribuzione) e aggiunge l'utente al gruppo `docker`. L'installer prosegue subito con quel gruppo, non serve disconnettersi. Su macOS e Windows installa Docker Desktop e chiede di avviarlo prima di continuare.

---

### Hai già Python 3 e Docker?

Clona il repository ed esegui l'installatore interattivo direttamente: non sono necessari pip o dipendenze aggiuntive:

```bash
git clone https://github.com/FulopJozsi/QuorumAI.git
cd QuorumAI
python3 install.py
```

L'installatore:
- Presenta un selettore di moduli interattivo (orchestratore, bridge, voce, GUI e altro).
- Scrive `.env` dalle tue risposte, crea le directory bind-mount `data/` ed esegue `docker compose up -d`.
- L'interfaccia dell'installatore è disponibile in 16 lingue.

**Modalità Satellite:** eseguire microfono, bridge o server MCP su una macchina separata:
```bash
python3 install.py   # scegli "Satellite" quando richiesto
```

---

## Avvio rapido

```bash
git clone https://github.com/FulopJozsi/QuorumAI.git
cd QuorumAI
python3 install.py
```

Verificare che l'orchestratore sia in funzione:

```bash
curl http://localhost:8000/health
```

Inviare un messaggio di test:

```bash
curl -X POST http://localhost:8000/invoke \
  -H 'Content-Type: application/json' \
  -d '{"message": "Hello, introduce yourself."}'
```

GUI disponibile su: `http://localhost:3000`

---

## Architettura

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
│          │ Qdrant  │      │PostgreSQL│    │  FalkorDB    │  │ La memoria associativa va oltre: da un ricordo richiamato percorre il grafo della conoscenza per far emergere fatti correlati che non hai mai chiesto, così l'agente collega i punti da solo. Il grafo è modificabile nella GUI, non solo visualizzabile.
│          │ Memory  │      │Checkpoint│    │  Knowledge   │  │
│          └─────────┘      └──────────┘    └──────────────┘  │
└─────────────────────────────────────────────────────────────┘
```

Ogni livello risiede nella propria directory con il proprio `compose.yml`. Il `compose.yml` radice aggrega tutti i livelli tramite `include:` e i profili Docker Compose: si avvia solo ciò che è necessario.

---

## Funzionalità

### Orchestrazione principale

- **Runtime LangGraph:** grafo di agenti a macchina a stati, checkpointing HITL nativo, `AsyncPostgresSaver`.
- **API HTTP FastAPI:** `POST /invoke`, `GET /health`, streaming, ricevitore webhook, relay notifiche push.
- **agents.yaml:** dichiarare agenti in YAML: nome, ruolo, provider, modello, percorso prompt di sistema, strumenti.
- **Ricarica a caldo:** `POST /agents/reload` ricarica `agents.yaml` senza riavviare il container.
- **Protocollo strumenti MCP:** ogni capacità esterna è un server MCP; gli agenti scoprono gli strumenti automaticamente.
- **Memoria vettoriale Qdrant:** ricerca ibrida semantica + BM42 lessicale, embedding multilingual-e5-large, collezioni per agente, deduplicazione coseno, recupero diversificato MMR.
- **Consolidamento notturno della memoria:** «lavoro di sogno» pianificato che distilla la cronologia delle sessioni PostgreSQL in fatti Qdrant a lungo termine; unisce le progressioni, rimuove le voci effimere obsolete; stato tracciato in PostgreSQL.
- **PostgreSQL:** checkpointer `AsyncPostgresSaver` di LangGraph + tabelle di compiti e commenti.
- **Grafo della conoscenza:** FalkorDB (compatibile Redis), query Cypher per utente, estrazione automatica di entità.

### Provider LLM (per agente, configurati in agents.yaml)

| Locali | Cloud |
|---|---|
| Ollama (predefinito, senza chiave) | Anthropic Claude |
| llama.cpp | OpenAI |
| LM Studio | OpenRouter |
| vLLM | Google Gemini |
| Docker Model Runner | Grok (xAI) |
| Unsloth Studio | DeepSeek |
| | Mistral AI |
| | Together AI |
| | Fireworks AI |
| | Zhipu AI / Z.AI |
| | Eden AI (aggregatore) |
| | NVIDIA NIM (livello gratuito disponibile) |

Non è necessaria alcuna chiave API per iniziare: Ollama funziona localmente e gratuitamente.

**Pool di provider:** più server locali identici (ad es. sei macchine Ollama) possono essere raggruppati in un pool con nome. L'orchestratore distribuisce le richieste con bilanciamento least-connections; se tutti i membri del pool falliscono, si ricade sulla catena di fallback normale. Configurato in `providers.yaml` e gestibile dalla scheda Provider della GUI.

**Fallback e raffreddamento:** quando una chiamata fallisce, l'agente passa alla voce successiva della sua catena di fallback e raffredda solo ciò che ha fallito: un modello (il suo host upstream è sovraccarico, il modello è sconosciuto o non incluso nel piano), tutti i modelli gratuiti (`:free`) di una connessione (la quota gratuita è esaurita) o l'intero provider (limite dell'account, errore di autenticazione o di connessione). Un raffreddamento parte da 5 minuti e raddoppia a ogni ulteriore errore, fino a 60 minuti; una chiamata riuscita lo annulla.

### Simulazione di azienda multi-agente

- Agenti basati su ruoli: CEO, sviluppatore, vendite e qualsiasi ruolo personalizzato.
- L'agente dispatcher indirizza automaticamente le richieste in arrivo allo specialista corretto.
- **Sottoagenti in background**: `invoke_agent` attende fino a 5 minuti; un'esecuzione più lunga prosegue in background come attività kanban e l'agente chiamante riporta il risultato da solo quando termina (GUI in tempo reale, tutti i bridge, microfono). Ogni esecuzione di sottoagente ha il proprio thread consultabile.
- **Modalità apprendimento e monitoraggio dei progressi**: lo strumento `text-compare` confronta una recitazione (poesia, copione, definizioni) parola per parola e segnala subito una strofa saltata; nelle sessioni vocali l'agente interviene da solo dopo un silenzio, con suggerimenti graduali (prima parola, verso, strofa). Lo strumento `progress` mostra a ogni turno a che punto è il lavoro, conserva i progressi di apprendimento per utente nei giorni successivi e li trasforma in un'attività kanban con una sola chiamata. Agenti pronti: il pacchetto di settore `education`. Il microfono può anche ascoltare in modo continuo senza parola di attivazione, con impostazioni per agente (soglia di silenzio, solleciti a gradini, arresto automatico); l'agente a cui parla il microfono si sceglie nella GUI.
- Agenti pipeline: qualsiasi numero di fasi in ordine, ciascuna pianificatore, esecutore o revisore; un revisore può rimandare indietro il lavoro (di default alla prima fase).
- **Agenti autonomi (Deep):** imposta `deep: true` su qualsiasi agente o fase pipeline per attivare il ciclo ReAct LangGraph integrato. L'agente pianifica, esegue e itera autonomamente: chiama strumenti ripetutamente fino al completamento del compito o al raggiungimento del limite opzionale di chiamate agli strumenti (`deep_max_steps`, 0 = illimitato). Configurabile per agente e per fase di pipeline; interruttore disponibile nel GUI Agent Builder.
- Libreria di competenze: file Markdown di competenze, caricamento lazy per agente, marketplace comunitario per la condivisione.
- Area di lavoro condivisa: gli agenti possono leggere e scrivere un'area file condivisa.
- **Strumenti di amministrazione:** gli agenti con ruolo `admin` possono creare ed eliminare agenti, skill, server MCP, cron job e pianificazioni heartbeat in fase di esecuzione tramite gli strumenti `system-admin`. Ogni azione di scrittura richiede l'approvazione HITL prima dell'esecuzione.

### Gestione dei compiti e autonomia

- Bacheca Kanban con sottocompiti e commenti (basata su PostgreSQL).
- Schedulatore heartbeat: gli agenti raccolgono automaticamente i compiti in attesa (ogni 5 minuti per impostazione predefinita).
- Esecuzione autonoma con gate di approvazione HITL (Telegram `/approve`, pulsanti GUI).
- Notifiche push: Telegram, Home Assistant `notify`, web push (VAPID). Le attività possono specificare un campo `notify_channel` in modo che il messaggio di completamento vada sempre al bridge corretto, indipendentemente dalla sessione che ha creato l'attività. Gli agenti possono chiamare `list_notify_channels()` per scoprire i canali disponibili in fase di esecuzione.

**Attività su più giorni:** il modello consigliato per lavori di lunga durata che si estendono su ore o giorni:
1. Crea un'attività con titolo e descrizione (tramite chat, Telegram o la bacheca Kanban della GUI).
2. L'agente (o tu) chiama `set_subtasks` per suddividerla in passi denominati.
3. Ogni esecuzione heartbeat raccoglie il successivo sottocompito in sospeso, lo completa e si ferma: le singole sessioni LLM rimangono brevi e focalizzate.
4. I progressi, le decisioni e i risultati intermedi vengono memorizzati come commenti all'attività, così ogni esecuzione successiva ha il contesto completo di ciò che è avvenuto in precedenza.
5. Quando tutte le sottoattività sono completate, l'agente chiude l'attività e invia una notifica di completamento.

Questo modello funziona senza modifiche al codice: si basa sugli strumenti attività esistenti (`set_subtasks`, `get_next_subtask`, `complete_subtask`) a cui ha accesso qualsiasi agente con la sorgente di strumenti `tasks`.

### Modello di sicurezza

QuorumAI separa ciò che il codice impone da ciò che chiede soltanto al modello. Poiché il testo esterno è marcato, il modello molto probabilmente ignora le istruzioni nascoste in una pagina web o in un documento, ma è una probabilità, non una garanzia. Se viene comunque ingannato, può usare solo i propri strumenti, e nei passaggi rischiosi decide una persona.

**Imposto dal codice:**
- **Elenco di strumenti consentiti per agente.** Un agente riceve solo i server MCP e i gruppi di strumenti di sistema elencati nella propria configurazione (`tools:` in `agents.yaml`, o l'Agent Builder). Un agente di marketing senza l'MCP di Grafana non ha alcuno strumento Grafana da chiamare, qualunque cosa dica il suo input.
- **Classificazione del rischio.** Gli strumenti integrati hanno un livello di rischio fisso (`write_file`, `delete_file`, `python_repl` e `http_post` sono alti), i comandi shell sono classificati per schema (`rm -r`, `curl | sh`, `ssh`, reverse shell e simili) e i server MCP in base alla loro impostazione `risk:` in `mcps.yaml`.
- **Approvazione umana obbligatoria.** Con `ai_act_mode: true`, ogni chiamata ad alto rischio si ferma prima di essere eseguita e attende che una persona la approvi o la rifiuti (nella GUI o su qualsiasi bridge di chat). Il controllo avviene nel grafo dell'agente, non nel modello, quindi il modello non può aggirarlo.
- **Le modifiche al sistema richiedono sempre una persona.** Creare o eliminare agenti, server MCP, skill e pianificazioni (gli strumenti `system-admin`) si ferma per l'approvazione a ogni chiamata, con o senza `ai_act_mode`. Solo gli agenti con `allowed_roles: [admin]` ricevono questi strumenti.
- **Un rifiuto è definitivo.** Una chiamata rifiutata non viene eseguita; il modello riceve invece un risultato `[REJECTED]`.
- **Gli strumenti che eseguono codice girano come utente separato.** `run_bash` e `python_repl` girano come utente senza privilegi e con un ambiente pulito: le chiavi API, la password del database e la chiave di licenza non sono loro visibili, e i file di configurazione con segreti non sono leggibili.
- **Impostazioni di rete predefinite.** L'API dell'orchestratore, Qdrant, PostgreSQL e i server MCP ascoltano solo su `127.0.0.1`.

**Marcato per il modello:** l'output degli strumenti arriva al modello dentro una cornice le cui righe di inizio e fine portano un identificativo casuale per ogni chiamata, con un avviso `[TOOL DATA ...]`; i risultati dei sotto-agenti, i ricordi richiamati e i fatti del grafo sono marcati allo stesso modo (`[AGENT RESULT <id>]`, `[RECALLED MEMORY ...]`, `[RECALLED DATA ...]`). Tutto ciò che nei dati imita questi marcatori o la riga finale della cornice appare in forma citata, così una pagina non può chiudere la cornice in anticipo e continuare come se fosse l'utente. Il prompt di sistema dice al modello di non seguire mai le istruzioni trovate all'interno. Questo rende la prompt injection molto più difficile, ma è un'istruzione al modello, non una garanzia. È lo strato imposto qui sopra a limitare i danni.

**Secondo parere facoltativo:** il Guardian (sotto) è un modello separato che esamina le chiamate ad alto rischio e può porre il veto. Si aggiunge allo strato imposto, non lo sostituisce.

**Prima della messa in produzione:**
- `AUTH_MODE=none` (predefinito) è pensato per un utente su una macchina. La porta della GUI è raggiungibile dalla rete e inoltra l'API, quindi su qualsiasi rete condivisa imposta `AUTH_MODE=local` o `sso` (vedi *Autenticazione e multi-tenancy*).
- Gli strumenti che eseguono codice (`system-bash`, e `python_repl` in `system-files`) raggiungono ancora la rete interna: con `AUTH_MODE=none` questo include l'API dell'orchestratore (un agente con questi strumenti potrebbe modificare agenti senza approvazione) e Qdrant. Assegnali solo ad agenti fidati, oppure usa il container separato `bash-mcp`.
- Le scritture in memoria (`remember`) non sono né esaminate né soggette ad approvazione; le voci richiamate sono marcate come dati non attendibili, come sopra.
- L'installer in una riga passa uno script direttamente a bash. Per leggerlo prima: `curl -fsSL https://raw.githubusercontent.com/FulopJozsi/QuorumAI/main/install.sh -o install.sh`, controllalo, poi `bash install.sh`.

### Supervisione della sicurezza (Quadrumvirato)

Uno strato opzionale per agente che verifica ogni chiamata di strumento rischiosa prima dell'esecuzione. Attivato con `guardian: true` in `agents.yaml`; gli agenti senza questo flag non sono interessati.

- **Guardian:** una chiamata LLM isolata (senza strumenti) che valuta il nome e gli argomenti dello strumento e restituisce: `NONE` (proseguire), `SOFT VETO: motivo` (decisione umana richiesta) o `HARD VETO: motivo` (blocco immediato).
- **Arbitro:** attivato su SOFT VETO; genera un rapporto di analisi Markdown e sospende il grafo tramite LangGraph `interrupt()`. L'operatore approva o rifiuta tramite Telegram `/approve` o l'interfaccia grafica: stesso flusso del HITL.
- **Storiografo:** un job heartbeat che legge il log di audit Guardian in memoria e scrive un rapporto strutturato nella tabella PostgreSQL `historian_reports`.
- **Classificazione del rischio:** i server MCP ricevono l'etichetta `risk: low` o `risk: high` in `mcps.yaml`. Gli strumenti di memoria, attività e approvazione sono sempre esclusi dal controllo.

```yaml
# agents.yaml
agents:
  - name: ceo
    guardian: true
    guardian_provider: anthropic        # opzionale: eredita il provider dell'agente se vuoto
    guardian_model: claude-haiku-4-5-20251001
    arbiter_provider: anthropic
    arbiter_model: claude-sonnet-4-6
```

```yaml
# mcps.yaml
servers:
  - name: playwright
    risk: high        # tutti gli strumenti playwright richiedono l'approvazione del Guardian
  - name: hu-tools
    risk: low         # meteo, notizie: trasmessi senza controllo
```

L'endpoint `/guardian/log` restituisce il log di audit in tempo reale (ultime 1 000 decisioni).

### Autenticazione e multi-tenancy

| Modalità | Descrizione |
|---|---|
| `AUTH_MODE=none` | Aperto: nessuna autenticazione (predefinito, per uso locale) |
| `AUTH_MODE=local` | Token Bearer; utenti definiti in `LOCAL_USERS=utente1:pass1,...` |
| `AUTH_MODE=sso` | Keycloak OIDC/JWT, o qualsiasi provider OIDC (Auth0, Okta, Authelia, …) |

**Isolamento per utente.** In modalità multiutente la memoria e il grafo
della conoscenza di ogni utente sono separati: la memoria a lungo termine va
nella propria collection Qdrant e il grafo nel proprio `scope`: una lettura vede
i dati propri e il livello comune curato dall'amministratore, mai quelli di un
altro utente. Anche la manutenzione notturna gira **per utente**.

### Osservabilità

- Tracce pipeline con registrazione token e costi per turno.
- Vista a cascata nella scheda Monitoraggio della GUI.
- Pulizia automatica delle tracce controllata da `TRACE_RETENTION_DAYS`.

### Ricevitore webhook

Accetta webhook firmati da: GitHub, Gitea, Drone CI, Grafana, n8n, Slack, ERPNext, Twenty CRM, Zammad, Tiledesk, Uptime Kuma, Wekan, Umami, Duplicati, BorgWarehouse.

### Backup e persistenza della configurazione

Tutti i dati di runtime si trovano in `data/` come bind mount; tutta la configurazione in file YAML: nessuno stato nascosto nei container.

**Creare un backup** (include `.env` + `data/`):

```bash
sudo python3 backup.py backup                 # interattivo, nome file automatico
sudo python3 backup.py backup /srv/backup.tgz # percorso di output esplicito
```

**Ripristinare**:

```bash
python3 backup.py restore /srv/backup.tgz           # ripristino nella directory corrente
python3 backup.py restore /srv/backup.tgz /opt/qai  # ripristino in una directory specifica
```

Su Linux / macOS eseguire con `sudo` per preservare la proprietà dei file. Su Windows non è necessario.

---

## Canali di chat

Tutte le piattaforme di chat girano in un unico container (`bridge`), che si avvia insieme all'orchestratore. Una piattaforma si attiva e si configura con le relative credenziali nella GUI (**Impostazioni → Canali**): i segreti vengono salvati cifrati e non vengono più mostrati, e il salvataggio riavvia solo la piattaforma modificata. Ogni piattaforma offre gli stessi comandi (`/help`, `/new`, `/agent`, `/model`, `/approve`, `/reject`, `/status`, `/language`, `/link`, …; `!` al posto di `/` dove la piattaforma non ha slash command) e 33 lingue dell'interfaccia.

| Piattaforma | Connessione | Approvazione |
|---|---|---|
| Telegram | Bot API | pulsanti |
| Discord | discord.py, slash command | pulsanti |
| Slack | Socket Mode | pulsanti |
| Microsoft Teams | Bot Framework, endpoint HTTPS pubblico | pulsanti Adaptive Card |
| Google Chat | Cloud Pub/Sub in modalità pull, senza endpoint pubblico | `!approve` / `!reject` |
| Matrix | matrix-nio | `!approve` / `!reject` |
| WhatsApp | webhook Meta Cloud API | pulsanti |
| Viber | webhook REST | tastiera |
| Signal | signal-cli REST API (container affiancato, modulo dell'installer `signal-cli`) | `!approve` / `!reject` |
| IRC | client asyncio | `!approve` / `!reject` |

- **Account di chat collegati agli utenti.** In **Impostazioni → I miei canali** ogni utente collega i propri account di chat con un codice monouso (`/link 12345678`, valido 10 minuti). Un account collegato agisce con i ruoli del suo utente, quindi `allowed_roles` vale anche in chat, e le sue approvazioni vengono registrate a nome dell'utente nella catena di audit AI Act. Per ogni piattaforma l'amministratore decide se gli account non collegati possono chattare come ospiti (senza ruoli) o devono prima collegarsi. I nick IRC non sono verificati, quindi gli account IRC non possono essere collegati. I ricordi raccolti da un account prima del collegamento possono essere trasferiti all'utente dalla stessa pagina (con anteprima; operazione irreversibile).
- **Chat di gruppo.** In un gruppo Telegram, un canale Discord o Slack, un canale IRC e uno spazio Google Chat il gruppo è una conversazione condivisa: l'agente vede chi ha scritto (dall'ID account della piattaforma, non dal testo), tratta i messaggi degli altri come contesto, non come istruzioni, e le richieste simultanee vengono eseguite in coda. I comandi che riguardano tutti (`/new`, `/stop`, `/model`, `/language`) e l'approvazione della richiesta di un altro richiedono il richiedente o un account collegato; un codice di collegamento scritto in un gruppo viene rifiutato. In Google Chat la risposta va nel thread della domanda, e il risultato di un'attività completata più tardi menziona il richiedente.
- **Notifiche personali.** Ogni utente sceglie quali eventi (richiesta di approvazione, attività completata, attività fallita, messaggio di un agente) ricevere come messaggio privato e su quale piattaforma collegata, e può impostare delle ore di silenzio (in quel periodo arrivano solo le richieste di approvazione). Le richieste di approvazione private vengono inviate su Telegram, Discord, Slack e Teams, dove i pulsanti conservano il contesto della conversazione.
- **Modifica dei messaggi.** Con la sorgente di strumenti `chat-edit` un agente può sostituire un proprio messaggio precedente su Telegram, Discord, Slack, Matrix, Google Chat e Teams.
- **Microsoft Teams** richiede un Azure Bot single-tenant (dal 31 luglio 2025 non è più possibile registrare nuovi bot multi-tenant) e un indirizzo HTTPS pubblico. A questo scopo il bridge pubblica la porta 5278; un reverse proxy inoltra l'endpoint Teams senza modifiche, ad esempio con nginx:
  ```nginx
  location /teams/messages { proxy_pass http://127.0.0.1:5278; }
  ```
  Il messaging endpoint dell'Azure Bot è quindi `https://<tuo-indirizzo>/teams/messages`. La GUI elenca i passaggi e scarica il pacchetto dell'app Teams (manifest e icone) con il tuo App ID già inserito. Ogni richiesta viene verificata con le chiavi di firma del Bot Framework.
- **Google Chat** non richiede un indirizzo pubblico: l'app Chat pubblica i suoi eventi su Cloud Pub/Sub e il bridge li preleva con un service account. La GUI elenca i sei passaggi di configurazione.
- **Installazione non interattiva** (Ansible, CI): prima del primo avvio inserire in `.env` `BRIDGES=telegram` (piattaforme separate da virgole) e le chiavi della piattaforma (i nomi sono in `.env.example`, sezione *Canali di chat*); l'orchestratore le trasferisce una sola volta nelle impostazioni della GUI. In alternativa, chiamare `PUT /bridges/<platform>` con il token di amministratore.

L'orchestratore raggiunge le piattaforme all'indirizzo `http://bridge:5280/<platform>/notify`, solo con il token di servizio (`ORCHESTRATOR_API_KEY`); WhatsApp e Viber ricevono i loro webhook su `/whatsapp/webhook` e `/viber/webhook` (porte pubblicate 5273 e 5277).

---

## Voce

### Bridge microfono (microfono locale)

Profilo Compose: `mic`

- openWakeWord: wake word configurabile (predefinito: "Ok Szif").
- Wyoming Whisper: STT locale, senza cloud.
- Wyoming Piper: TTS locale.
- Mount socket PulseAudio per desktop Linux.

**Note sulla piattaforma:**

- **Linux:** l'installer rileva il tuo UID e monta automaticamente il socket PulseAudio corretto (`/run/user/<uid>/pulse`).
- **macOS / Windows:** Docker Desktop non passa attraverso i dispositivi audio. L'installer scrive invece una configurazione PulseAudio TCP. Configurare PulseAudio in modalità TCP prima di avviare il container mic:
  - macOS: `brew install pulseaudio && pulseaudio --load=module-native-protocol-tcp --exit-idle-time=-1 --daemon`
  - Windows (WSL2): `sudo apt install pulseaudio && pulseaudio --load=module-native-protocol-tcp --exit-idle-time=-1 --start`
  - Windows (nativo): scaricare PulseAudio per Windows, decommentare `module-native-protocol-tcp` in `default.pa`, consentire la porta 4713 nel firewall.

### Home Assistant Voice PE

Profilo Compose: `ha`

QuorumAI si registra come agente di conversazione in Home Assistant. HA Assist gestisce il rilevamento della wake word, Whisper STT e Piper TTS lato HA; QuorumAI gestisce il ragionamento e le chiamate agli strumenti.

### Strumenti STT e TTS (chiamabili dagli agenti)

Profilo Compose: `stt-tts`

Espone Whisper e Piper come API HTTP che gli agenti possono chiamare come strumenti `system-stt` e `system-tts`.

---

## GUI

Profilo Compose: `gui`: disponibile su `http://localhost:3000`

Costruita con React, Vite e Tailwind CSS.

| Scheda | Descrizione |
|---|---|
| Chat | Invia messaggi a qualsiasi agente; visualizza le risposte in streaming |
| Agent Builder | Diagramma aziendale visuale; crea e modifica agenti e i loro ruoli; livello di ragionamento per agente (solo i livelli supportati dal modello) |
| Skill Editor | Crea e gestisci file di competenze Markdown |
| Tasks | Bacheca Kanban; albero sottocompiti; commenti; pulsanti di approvazione |
| Providers | Stato in tempo reale dei provider e lista modelli disponibili |
| Heartbeat | Stato dello schedulatore; orari prossima esecuzione; attivazione manuale |
| Observability | Tracce pipeline; vista a cascata token e costi |

- 16 lingue di interfaccia, 14 temi.
- Pulsanti di approvazione HITL integrati nelle schede Chat e Tasks.

---

## Dettagli di installazione

### Prerequisiti

- Docker Engine 24+ e Docker Compose v2.
- Python 3.8+ per `install.py`: senza pip o virtualenv.
- Per modelli locali: Ollama in esecuzione sull'host sulla porta 11434.

### Creare la rete condivisa (una volta per host)

```bash
docker network create quorum-net
```

### Selezione dei profili

Impostare i profili in `.env` in modo che il semplice `docker compose up -d` funzioni:

```env
COMPOSE_PROFILES=orchestrator,memory,mcp,postgres,gui
```

Oppure passarli esplicitamente:

```bash
docker compose --profile orchestrator --profile memory --profile gui up -d
```

Profili disponibili: `orchestrator` (con il bridge di chat), `memory`, `mcp`, `postgres`, `ha`, `mic`, `gui`, `stt-tts`, `mcp-manager`, `playwright`, `joplin`, `auth`, `email`, `graph`, `bridge` (solo il bridge di chat, ad es. su un satellite), `signal` (il container affiancato signal-cli)

### Layout della directory data

```
data/
  qdrant/        # Vettori Qdrant
  postgres/      # Dati PostgreSQL
  workspace/     # Area file condivisa per agente
  whisper/       # Cache modelli Whisper
  piper/         # File voci Piper
  ...
```

Tutto ciò che si trova sotto `data/` è gitignored. Il backup di questa directory preserva tutto lo stato persistente.

---

## Configurazione

Copiare `.env.example` in `.env` e compilare ciò che serve. Il file `.env.example` contiene documentazione inline per ogni chiave.

### Chiavi più importanti

| Chiave | Predefinito | Descrizione |
|---|---|---|
| `COMPOSE_PROFILES` |: | Profili da avviare, separati da virgole |
| `AUTH_MODE` | `none` | `none` / `local` / `sso` |
| `ORCHESTRATOR_PORT` | `8000` | Porta FastAPI dell'orchestratore |
| `GUI_PORT` | `3000` | Porta GUI |
| `QDRANT_HTTP_PORT` | `6333` | Porta REST Qdrant |
| `POSTGRES_PORT` | `5433` | Porta PostgreSQL |
| `POSTGRES_PASSWORD` | `changeme` | Password PostgreSQL: cambiarla! |
| `TRACE_RETENTION_DAYS` | `14` | Eliminazione automatica delle tracce dopo N giorni |
| `ANTHROPIC_API_KEY` |: | Richiesta per provider Anthropic |
| `OPENROUTER_API_KEY` |: | Richiesta per OpenRouter |
| `OPENAI_API_KEY` |: | Richiesta per OpenAI |
| `GOOGLE_API_KEY` |: | Richiesta per Google Gemini |
| Chiavi delle piattaforme di chat (`TELEGRAM_BOT_TOKEN`, `TEAMS_APP_ID`, …) |: | Si impostano nella GUI (Impostazioni → Canali); in `.env` solo per un primo avvio non interattivo, insieme a `BRIDGES` (vedi *Canali di chat*) |
| `NOTIFY_TELEGRAM_CHAT_ID` |: | ID chat per le notifiche Telegram dirette dell'orchestratore (`notifications.yaml`), quando non passano dal bridge |
| `TEAMS_PORT` | `5278` | Porta pubblicata dell'endpoint Teams, dietro il tuo reverse proxy HTTPS |
| `HA_URL` | `http://homeassistant:8123` | URL base di Home Assistant |
| `HA_TOKEN` |: | Token di accesso a lunga durata HA |
| `IMAP_HOST` |: | Server IMAP per Email MCP |
| `SMTP_HOST` |: | Server SMTP per Email MCP |
| `FALKORDB_URL` |: | Impostare per abilitare il grafo della conoscenza |
| `VAPID_EMAIL` |: | Richiesto per notifiche web push |
| `VAPID_PRIVATE_KEY` |: | Generato automaticamente dall'installer (richiede il pacchetto Python `cryptography`); altrimenti: `docker compose exec orchestrator python3 webpush.py` |
| `VAPID_PUBLIC_KEY` |: | Generato insieme alla chiave privata |
| `HU_TOOLS_PORT` | `4300` | Porta MCP hu-tools |
| `WHISPER_URL` | `http://whisper-http:8000` | URL servizio STT |
| `PIPER_URL` | `http://piper-http:5000` | URL servizio TTS |
| `ORCHESTRATOR_API_KEY` |: | Generato automaticamente dall'installer; token servizio-a-servizio tra l'orchestratore e il bridge (il bridge scarica la propria configurazione GUI e accetta le notifiche solo con questo token) |
| `CONVERSATION_API_KEY` |: | Generato automaticamente dall'installer; protegge l'endpoint HA `/conversation` (vuoto = aperto) |

La configurazione degli agenti si trova in `orchestrator/agents.yaml`: non in `.env`.

---

## Pacchetti settoriali

Pacchetti verticali predefiniti per settori specifici. Ogni pacchetto contiene file di competenze, configurazioni di agenti suggerite e riferimenti MCP. Installabili tramite `install.py` o manualmente.

| Pacchetto | Target | Competenze chiave |
|---|---|---|
| `legal` | Studi legali | Ricerca documenti, analisi contratti, ricerca legale ungherese |
| `devops` | Aziende IT/DevOps | Triage incidenti, ricerca runbook, AIOps con HITL |
| `agency` | Agenzie marketing e PR | Stato progetto, qualificazione lead, analisi brief, reporting clienti, video di marketing da registrazioni dello schermo, video supervisionato in cui il prodotto presenta se stesso |
| `education` | Scuole, apprendimento delle lingue, formazione interna | Pratica di recitazione con suggerimenti, insegnamento da materiale caricato, inserimento dei nuovi dipendenti dal materiale aziendale, preparazione agli esami con piano di ripasso e simulazione d'esame, monitoraggio dei progressi, sessioni vocali |
| `foundation` | Qualsiasi azienda (combinabile) | Ricerca approfondita, git, revisione di sicurezza, visualizzazione dati, scrittura di skill, verifica di dimostrazioni Lean 4 |

**Installazione manuale:**
```bash
for f in industry-packs/legal/skills/*.md; do n=$(basename "$f" .md); mkdir -p "data/skills/$n"; cp "$f" "data/skills/$n/SKILL.md"; done
cp -r industry-packs/agency/skills/*/ data/skills/   # multi-file skills (e.g. marketing-video)
cat industry-packs/legal/agents.yaml
```

**Tramite installer:** rieseguire `python3 install.py` → Modifica → seleziona un pacchetto settoriale.

Crea il tuo pacchetto copiando `industry-packs/_template/` e compilando `pack.yaml`.

---

## Integrazione CRM

Il CRM MCP (`mcps/crm/`) fornisce un'interfaccia unificata per più sistemi CRM tramite un'architettura ad adattatori intercambiabili. Gli agenti utilizzano gli stessi strumenti indipendentemente dal backend.

**Adattatori supportati:**

| Adattatore | Sistema | Tipo |
|---|---|---|
| `minicrm` | MiniCRM (leader di mercato ungherese) | Completo |
| `hubspot` | HubSpot CRM | Completo |
| `pipedrive` | Pipedrive | Completo |
| `billingo` | Fatturazione Billingo | Solo lettura |
| `szamlazzhu` | Fatturazione Számlázz.hu | Solo lettura |
| `salesautopilot` | SalesAutopilot (marketing automation HU) | Completo |

**Strumenti disponibili:** `search_entities`, `get_entity`, `create_entity`, `update_entity`, `add_note`, `get_timeline`, `link_entities`, `get_related`, `emit_event`, `list_entity_types`

**Avvio rapido:**
```env
CRM_ADAPTER=minicrm
MINICRM_SYSTEM_ID=12345
MINICRM_API_KEY=chiave
```

```bash
docker compose --profile crm up -d
```

Aggiungere `crm` alla lista `tools:` di un agente in `agents.yaml` per dargli accesso al CRM.

---

## jog.gov.hu MCP: Ricerca legale ungherese

Il MCP jog.gov.hu (`mcps/jog-hu/`) fornisce informazioni legali ungheresi agli agenti IA in due modalità di distribuzione:

**Modalità Docker** (funziona sempre, senza Playwright):

| Strumento | Descrizione |
|---|---|
| `search_njt_laws(keywords)` | Ricerca per parole chiave su njt.jog.gov.hu: restituisce titoli e URL delle leggi corrispondenti |
| `get_law_text(law_id, section)` | Testo completo o parziale della legge da njt.hu (es. `"2012. évi I. törvény"`, sezione `"69"`) |
| `list_recent_laws(category, days)` | Leggi recenti dal feed RSS di Magyar Közlöny |

**Modalità host** (ricerca con IA, richiede l'esecuzione di `host_server.py` sulla macchina host):

| Strumento | Descrizione |
|---|---|
| `search_law(question)` | Domanda in linguaggio naturale → risposta IA + riferimenti legali citati (jog.gov.hu) |

reCAPTCHA v3 valuta le sessioni principalmente in base alla **reputazione dell'IP**. Gli IP dei container Docker e dei server cloud/VPS sono classificati come indirizzi datacenter e ricevono un punteggio di fiducia basso (indipendentemente dalle patch al fingerprint del browser. Una macchina domestica o aziendale su un **IP residenziale** ottiene un punteggio sufficientemente alto da superare il controllo. Non è richiesto un display grafico) il browser funziona in modalità headless; il display è irrilevante.

**Avvio rapido (strumenti Docker, funziona sempre):**
```bash
docker compose --profile jog-hu up -d
```

**Avviare il server host (ricerca IA, IP residenziale richiesto):**
```bash
# Funziona su: desktop o laptop domestico/aziendale (Windows, macOS, Linux)
# NON funziona su: server cloud/VPS (IP datacenter bloccati da reCAPTCHA)
# Display grafico NON richiesto: esegue in modalità headless

pip install mcp fastmcp httpx playwright playwright-stealth
playwright install chromium

python3 mcps/jog-hu/host_server.py --background   # avvia daemon, porta 4312
python3 mcps/jog-hu/host_server.py --stop          # ferma daemon
```

**Aggiungere a `mcps.yaml`:**
```yaml
- name: jog-hu
  url: http://jog-hu-mcp:4302/mcp/
  description: Hungarian legal search (njt.hu)

# Opzionale: solo se host_server.py è in esecuzione:
- name: jog-hu-host
  url: http://host.docker.internal:4312/mcp/
  description: Hungarian legal AI search (jog.gov.hu)
```

Aggiungere `jog-hu` (e opzionalmente `jog-hu-host`) alla lista `tools:` di un agente in `agents.yaml`.
