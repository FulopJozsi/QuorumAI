[English](README.md) | [Magyar](README.hu.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [Español](README.es.md) | [Português](README.pt.md) | [Русский](README.ru.md) | [Nederlands](README.nl.md) | [Polski](README.pl.md) | [Українська](README.uk.md) | [Svenska](README.sv.md) | [Italiano](README.it.md) | [日本語](README.ja.md) | [中文](README.zh.md) | [한국어](README.ko.md) | [Kiswahili](README.sw.md)

# QuorumAI

QuorumAI to modularny, samodzielnie hostowany system orkiestracji wielu agentów AI zbudowany na LangGraph. Działa w całości w Dockerze, łączy się ze wszystkimi głównymi platformami komunikacyjnymi, obsługuje interakcję głosową, sterowanie inteligentnym domem i symuluje wielorolową „firmę" AI z długoterminową pamięcią i autonomicznym wykonywaniem zadań.

![Python 3.11](https://img.shields.io/badge/Python-3.11-blue.svg) ![Docker](https://img.shields.io/badge/Docker-Compose-2496ED.svg)

---

<div align="center">
  <video src="https://github.com/user-attachments/assets/7bd072b6-75cd-4345-9fe0-fa2f3ee0566e" controls width="800"></video>

  <p><b><a href="https://license.quorumai.eu/portal/register">Zacznij tutaj: zarejestruj się na 30-dniowy bezpłatny okres próbny »</a></b></p>
</div>

---

## Czym jest QuorumAI?

QuorumAI zamienia jeden lub więcej LLM w zespół agentów AI, który potrafi:

- Odpowiadać na pytania, czytać wiadomości i sterować urządzeniami inteligentnego domu: uruchamiany przez mikrofon lub dziesięć platform czatowych (Telegram, Discord, Slack, Microsoft Teams, Google Chat, Matrix, WhatsApp, Viber, Signal, IRC), obsługiwanych przez jeden kontener mostu i włączanych w GUI.
- Delegować pracę między wyspecjalizowanymi rolami (CEO, deweloper, sprzedaż) i utrzymywać długoterminową pamięć między sesjami dzięki wyszukiwaniu wektorowemu Qdrant.
- Autonomicznie wykonywać zadania przez planista heartbeat, żądać zatwierdzenia przez człowieka w razie potrzeby (HITL) i udostępniać każdą zewnętrzną możliwość jako serwer MCP (Model Context Protocol).

Wszystko konfiguruje się w YAML. Nie są potrzebne żadne zmiany w kodzie, aby zmienić modele, dodać agentów lub podłączyć nowe narzędzia.

---

## Szybka instalacja

### Jedna komenda (zalecane)

Skrypt bootstrap sprawdza, czy Python 3 i Docker są zainstalowane, instaluje je w razie potrzeby, a następnie uruchamia interaktywny instalator QuorumAI.

**Linux / macOS:**
```bash
curl -fsSL https://raw.githubusercontent.com/FulopJozsi/QuorumAI/main/install.sh | bash
```

Instalator domyślnie zaczyna od **szybkiej instalacji**: pyta tylko o klucz licencyjny (brak klucza? instalator zamówi darmowy 30-dniowy okres próbny kodem z e-maila, albo przez portal: https://license.quorumai.eu/portal), resztę ustawia domyślnie i uruchamia QuorumAI. Tryb **zaawansowany** zachowuje pełne menu modułów i portów. **Aby zaktualizować**, uruchom to samo polecenie ponownie: wykryje istniejącą instalację, zachowa ustawienia i dane oraz pobierze nowe wersje.

**Z agentem programistycznym** (Claude Code, Codex, Cursor i inne czytające SKILL.md): skopiuj folder [`skills/quorumai-install`](skills/quorumai-install) do folderu skilli agenta (Claude Code: `~/.claude/skills/`) i poproś: „zainstaluj QuorumAI”. Sprawdzi komputer, brakujące wymagania zainstaluje tylko za twoją zgodą, razem z tobą zamówi klucz próbny i sprawdzi wynik.

**Windows (PowerShell, uruchom jako Administrator):**
```powershell
irm https://raw.githubusercontent.com/FulopJozsi/QuorumAI/main/install.ps1 | iex
```

Lub pobierz `install.bat` / `install.ps1` z repozytorium i kliknij dwukrotnie.

> **Uwaga:** Na Linuksie skrypt bootstrap instaluje Docker Engine z oficjalnego repozytorium Docker (apt/dnf/yum w zależności od dystrybucji) i dodaje użytkownika do grupy `docker`. Instalator od razu kontynuuje z tą grupą, wylogowanie nie jest potrzebne. Na macOS i Windows instaluje Docker Desktop i prosi o jego uruchomienie przed kontynuacją.

---

### Masz już Python 3 i Docker?

Sklonuj repozytorium i uruchom interaktywny instalator bezpośrednio: pip ani dodatkowe zależności nie są wymagane:

```bash
git clone https://github.com/FulopJozsi/QuorumAI.git
cd QuorumAI
python3 install.py
```

Instalator:
- Oferuje interaktywny selektor modułów (orchestrator, mosty, głos, GUI i więcej).
- Zapisuje `.env` z Twoich odpowiedzi, tworzy katalogi bind-mount `data/` i uruchamia `docker compose up -d`.
- Interfejs instalatora jest dostępny w 16 językach.

**Tryb Satellite:** uruchamianie mikrofonu, mostów lub serwerów MCP na osobnej maszynie:
```bash
python3 install.py   # wybierz "Satellite" gdy zapytany
```

---

## Szybki start

```bash
git clone https://github.com/FulopJozsi/QuorumAI.git
cd QuorumAI
python3 install.py
```

Sprawdź, czy orkiestrator działa:

```bash
curl http://localhost:8000/health
```

Wyślij wiadomość testową:

```bash
curl -X POST http://localhost:8000/invoke \
  -H 'Content-Type: application/json' \
  -d '{"message": "Hello, introduce yourself."}'
```

GUI dostępne pod adresem: `http://localhost:3000`

---

## Architektura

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
│          │ Qdrant  │      │PostgreSQL│    │  FalkorDB    │  │ Pamięć skojarzeniowa idzie dalej: od przywołanego wspomnienia podąża po grafie wiedzy, wydobywając powiązane fakty, o które nigdy nie pytałeś, dzięki czemu agent sam łączy kropki. Graf można w GUI nie tylko oglądać, ale i edytować.
│          │ Memory  │      │Checkpoint│    │  Knowledge   │  │
│          └─────────┘      └──────────┘    └──────────────┘  │
└─────────────────────────────────────────────────────────────┘
```

Każda warstwa znajduje się we własnym katalogu z własnym `compose.yml`. Główny `compose.yml` agreguje wszystkie warstwy przez `include:` i profile Docker Compose: uruchamiasz tylko to, czego potrzebujesz.

---

## Funkcje

### Podstawowa orkiestracja

- **Środowisko uruchomieniowe LangGraph:** graf agentów maszyny stanów, natywny checkpointing HITL, `AsyncPostgresSaver`.
- **FastAPI HTTP API:** `POST /invoke`, `GET /health`, streaming, odbiornik webhooków, przekaźnik powiadomień push.
- **agents.yaml:** deklaruj agentów w YAML: nazwa, rola, dostawca, model, ścieżka do promptu systemowego, narzędzia.
- **Gorące przeładowanie:** `POST /agents/reload` przeładowuje `agents.yaml` bez restartu kontenera.
- **Protokół narzędzi MCP:** każda zewnętrzna możliwość jest serwerem MCP; agenci wykrywają narzędzia automatycznie.
- **Pamięć wektorowa Qdrant:** hybrydowe wyszukiwanie semantyczne + BM42 leksykalne, wielojęzyczne embeddingi multilingual-e5-large, kolekcje per agent, deduplikacja kosinusowa, zróżnicowane wyszukiwanie MMR.
- **Nocna konsolidacja pamięci:** zaplanowane zadanie „snu" destyluje historię sesji PostgreSQL w długoterminowe fakty Qdrant; scala postępy, usuwa przestarzałe efemeryczne wpisy; stan śledzony w PostgreSQL.
- **PostgreSQL:** checkpointer `AsyncPostgresSaver` + tabele zadań i komentarzy.
- **Graf wiedzy:** FalkorDB (kompatybilny z Redis), zapytania Cypher na użytkownika, automatyczna ekstrakcja encji.

### Dostawcy LLM (na agenta, konfigurowane w agents.yaml)

| Lokalni | Chmura |
|---|---|
| Ollama (domyślny, bez klucza) | Anthropic Claude |
| llama.cpp | OpenAI |
| LM Studio | OpenRouter |
| vLLM | Google Gemini |
| Docker Model Runner | Grok (xAI) |
| Unsloth Studio | DeepSeek |
| | Mistral AI |
| | Together AI |
| | Fireworks AI |
| | Zhipu AI / Z.AI |
| | Eden AI (agregator) |
| | NVIDIA NIM (dostępny bezpłatny tier) |

Klucz API nie jest potrzebny na start: Ollama działa lokalnie i bezpłatnie.

**Pule dostawców:** wiele identycznych serwerów lokalnych (np. sześć maszyn Ollama) można zgrupować w nazwaną pulę. Orkiestrator rozdziela żądania algorytmem least-connections; jeśli wszyscy członkowie puli zawiodą, przechodzi do zwykłego łańcucha fallback. Konfigurowane w `providers.yaml`, zarządzane z zakładki Dostawcy w GUI.

**Fallback i schładzanie:** gdy wywołanie się nie powiedzie, agent przechodzi do następnej pozycji swojego łańcucha fallback i schładza tylko to, co zawiodło: jeden model (jego host upstream jest przeciążony, model jest nieznany lub nie ma go w planie), wszystkie darmowe (`:free`) modele połączenia (wyczerpał się darmowy limit) albo całego dostawcę (limit konta, błąd uwierzytelniania lub połączenia). Schładzanie zaczyna się od 5 minut i podwaja się przy każdym kolejnym błędzie, do 60 minut; udane wywołanie je kasuje.

### Symulacja firmy wieloagentowej

- Agenci oparci na rolach: CEO, deweloper, sprzedaż i dowolna rola niestandardowa.
- Agent dispatcher automatycznie kieruje przychodzące żądania do właściwego specjalisty.
- **Subagenci w tle**: `invoke_agent` czeka do 5 minut; dłuższe uruchomienie trwa dalej w tle jako zadanie kanban, a wywołujący agent sam raportuje wynik po zakończeniu (GUI na żywo, wszystkie mosty, mikrofon). Każde uruchomienie subagenta ma własny wątek do przejrzenia.
- **Tryb nauki i śledzenie postępów**: narzędzie `text-compare` porównuje recytację (wiersz, tekst roli, definicje) słowo po słowie i od razu zgłasza pominiętą zwrotkę; w sesjach głosowych agent sam odzywa się po chwili ciszy, ze stopniowanymi podpowiedziami (pierwsze słowo, wers, zwrotka). Narzędzie `progress` w każdej turze pokazuje, na jakim etapie jest praca, zapisuje postępy w nauce każdego użytkownika na kolejne dni i jednym wywołaniem zamienia je w zadanie kanban. Gotowi agenci: pakiet branżowy `education`. Mikrofon może też słuchać bez przerwy, bez słowa wybudzającego, z ustawieniami dla każdego agenta (próg ciszy, stopniowane zagadywanie, automatyczne zakończenie); to, z którym agentem rozmawia mikrofon, wybiera się w GUI.
- Agenci potokowi: dowolna liczba etapów po kolei, każdy planista, wykonawca lub recenzent; recenzent może odesłać pracę (domyślnie do pierwszego etapu).
- **Agenci autonomiczni (Deep):** ustaw `deep: true` na dowolnym agencie lub etapie potoku, aby aktywować wbudowaną pętlę ReAct LangGraph. Agent planuje, wykonuje i iteruje autonomicznie: wywołuje narzędzia wielokrotnie, aż zadanie zostanie wykonane lub osiągnięty zostanie opcjonalny limit wywołań narzędzi (`deep_max_steps`, 0 = bez limitu). Konfigurowalny na poziomie agenta i etapu; przełącznik dostępny w GUI Agent Builder.
- Biblioteka umiejętności: pliki Markdown umiejętności, leniwe ładowanie na agenta, społecznościowy rynek.
- Współdzielony obszar roboczy: agenci mogą czytać i zapisywać we wspólnym obszarze plików.
- **Narzędzia administracyjne:** agenci z rolą `admin` mogą w czasie wykonania tworzyć i usuwać agentów, umiejętności, serwery MCP, zadania cron i harmonogramy heartbeat za pomocą narzędzi `system-admin`. Każda operacja zapisu wymaga zatwierdzenia HITL.

### Zarządzanie zadaniami i autonomia

- Tablica Kanban z podzadaniami i komentarzami (oparta na PostgreSQL).
- Planista heartbeat: agenci automatycznie pobierają oczekujące zadania (domyślnie co 5 minut).
- Autonomiczne wykonywanie z bramkami zatwierdzania HITL (Telegram `/approve`, przyciski GUI).
- Powiadomienia push: Telegram, Home Assistant `notify`, web push (VAPID). Zadania mogą określać pole `notify_channel`, dzięki czemu wiadomość o zakończeniu trafia zawsze do właściwego mostu, niezależnie od tego, która sesja utworzyła zadanie. Agenci mogą wywołać `list_notify_channels()`, aby w czasie wykonania odkryć dostępne kanały.

**Wielodniowe zadania:** zalecany wzorzec dla długotrwałych prac obejmujących godziny lub dni:
1. Utwórz zadanie z tytułem i opisem (przez czat, Telegram lub tablicę Kanban w GUI).
2. Agent (lub ty) wywołuje `set_subtasks`, aby podzielić je na nazwane kroki.
3. Każde uruchomienie heartbeat pobiera następne oczekujące podzadanie, wykonuje je i zatrzymuje się: pojedyncze sesje LLM pozostają krótkie i skupione.
4. Postęp, decyzje i wyniki pośrednie są zapisywane jako komentarze do zadania, dzięki czemu każde kolejne uruchomienie ma pełny kontekst tego, co wydarzyło się wcześniej.
5. Gdy wszystkie podzadania są gotowe, agent zamyka zadanie i wysyła powiadomienie o ukończeniu.

Ten wzorzec działa bez zmian w kodzie: jest oparty na istniejących narzędziach zadań (`set_subtasks`, `get_next_subtask`, `complete_subtask`), do których dostęp ma każdy agent ze źródłem narzędzi `tasks`.

### Model bezpieczeństwa

QuorumAI oddziela to, co wymusza kod, od tego, o co jedynie prosi model. Ponieważ tekst zewnętrzny jest oznaczony, model najprawdopodobniej zignoruje instrukcje ukryte na stronie internetowej lub w dokumencie, ale to prawdopodobieństwo, nie gwarancja. Jeśli mimo to zostanie wprowadzony w błąd, nadal może używać tylko własnych narzędzi, a o ryzykownych krokach decyduje człowiek.

**Wymuszane w kodzie:**
- **Lista dozwolonych narzędzi dla agenta.** Agent dostaje tylko serwery MCP i grupy narzędzi systemowych wymienione we własnej konfiguracji (`tools:` w `agents.yaml` lub w Agent Builderze). Agent marketingowy bez MCP Grafany nie ma żadnego narzędzia Grafany do wywołania, cokolwiek znajdzie się w jego danych wejściowych.
- **Klasyfikacja ryzyka.** Wbudowane narzędzia mają stały poziom ryzyka (`write_file`, `delete_file`, `python_repl` i `http_post` są wysokie), polecenia powłoki są klasyfikowane według wzorca (`rm -r`, `curl | sh`, `ssh`, reverse shelle i podobne), a serwery MCP według ustawienia `risk:` w `mcps.yaml`.
- **Obowiązkowa zgoda człowieka.** Przy `ai_act_mode: true` każde wywołanie wysokiego ryzyka zatrzymuje się przed wykonaniem i czeka, aż człowiek je zatwierdzi lub odrzuci (w GUI lub w dowolnym bridge'u czatu). Sprawdzenie działa w grafie agenta, nie w modelu, więc model nie może go pominąć.
- **Zmiany w systemie zawsze wymagają człowieka.** Tworzenie lub usuwanie agentów, serwerów MCP, skilli i harmonogramów (narzędzia `system-admin`) czeka na zgodę przy każdym wywołaniu, z `ai_act_mode` lub bez. Tylko agenci z `allowed_roles: [admin]` w ogóle dostają te narzędzia.
- **Odrzucenie jest ostateczne.** Odrzucone wywołanie się nie wykonuje; model dostaje zamiast tego wynik `[REJECTED]`.
- **Narzędzia wykonujące kod działają jako osobny użytkownik.** `run_bash` i `python_repl` działają jako nieuprzywilejowany użytkownik z czystym środowiskiem: nie widzą kluczy API, hasła bazy danych ani klucza licencji, a pliki konfiguracyjne z sekretami są dla nich nieczytelne.
- **Domyślne ustawienia sieci.** API orchestratora, Qdrant, PostgreSQL i serwery MCP nasłuchują tylko na `127.0.0.1`.

**Oznaczone dla modelu:** wynik narzędzi trafia do modelu w ramce, której wiersze początkowy i końcowy zawierają losowy identyfikator dla każdego wywołania, z adnotacją `[TOOL DATA ...]`; wyniki podagentów, przywołane wspomnienia i fakty z grafu są oznaczone w ten sam sposób (`[AGENT RESULT <id>]`, `[RECALLED MEMORY ...]`, `[RECALLED DATA ...]`). Wszystko, co w danych naśladuje te znaczniki lub końcowy wiersz ramki, jest pokazywane w formie cytatu, więc strona nie może przedwcześnie zamknąć ramki i pisać dalej jako użytkownik. Prompt systemowy nakazuje modelowi nigdy nie wykonywać znalezionych w nich instrukcji. To znacznie utrudnia prompt injection, ale jest to polecenie dla modelu, nie gwarancja. Szkody ogranicza warstwa wymuszana opisana wyżej.

**Opcjonalna druga opinia:** Guardian (poniżej) to osobny model, który sprawdza wywołania wysokiego ryzyka i może je zawetować. Uzupełnia warstwę wymuszaną, ale jej nie zastępuje.

**Przed wdrożeniem:**
- `AUTH_MODE=none` (domyślnie) jest przeznaczony dla jednego użytkownika na jednym komputerze. Port GUI jest dostępny z sieci i przekazuje API, więc w każdej współdzielonej sieci ustaw `AUTH_MODE=local` lub `sso` (zob. *Uwierzytelnianie i wielodostępność*).
- Narzędzia wykonujące kod (`system-bash` oraz `python_repl` w `system-files`) nadal mają dostęp do sieci wewnętrznej: przy `AUTH_MODE=none` obejmuje to API orchestratora (agent z tymi narzędziami mógłby zmieniać agentów bez zatwierdzenia) oraz Qdrant. Dawaj je tylko zaufanym agentom albo użyj osobnego kontenera `bash-mcp`.
- Zapisy do pamięci (`remember`) nie są sprawdzane ani zatwierdzane; przywołane wpisy są oznaczone jako niezaufane dane, jak wyżej.
- Jednowierszowy instalator przekazuje skrypt bezpośrednio do bash. Aby najpierw go przeczytać: `curl -fsSL https://raw.githubusercontent.com/FulopJozsi/QuorumAI/main/install.sh -o install.sh`, przejrzyj go, a potem `bash install.sh`.

### Nadzór bezpieczeństwa (Quadrumwiratus)

Opcjonalna warstwa na poziomie agenta, która sprawdza każde ryzykowne wywołanie narzędzia przed jego wykonaniem. Aktywowana przez `guardian: true` w `agents.yaml`; agenci bez tej flagi nie są dotknięci.

- **Guardian:** izolowane wywołanie LLM (bez narzędzi), które ocenia nazwę i argumenty narzędzia i zwraca: `NONE` (kontynuuj), `SOFT VETO: powód` (wymagana decyzja człowieka) lub `HARD VETO: powód` (natychmiastowe zablokowanie).
- **Arbiter:** aktywowany przy SOFT VETO; generuje raport analizy Markdown i zawiesza graf przez LangGraph `interrupt()`. Operator zatwierdza lub odrzuca przez Telegram `/approve` lub GUI: ten sam przepływ co HITL.
- **Historyk:** zadanie heartbeat, które odczytuje log audytu Guardian z pamięci i zapisuje ustrukturyzowany raport do tabeli PostgreSQL `historian_reports`.
- **Klasyfikacja ryzyka:** serwery MCP są oznaczone `risk: low` lub `risk: high` w `mcps.yaml`. Narzędzia pamięci, zadań i zatwierdzania są zawsze wykluczone z kontroli.

```yaml
# agents.yaml
agents:
  - name: ceo
    guardian: true
    guardian_provider: anthropic        # opcjonalne: dziedziczy dostawcę agenta jeśli puste
    guardian_model: claude-haiku-4-5-20251001
    arbiter_provider: anthropic
    arbiter_model: claude-sonnet-4-6
```

```yaml
# mcps.yaml
servers:
  - name: playwright
    risk: high        # wszystkie narzędzia playwright wymagają zatwierdzenia Guardiana
  - name: hu-tools
    risk: low         # pogoda, wiadomości: przesyłane bez kontroli
```

Endpoint `/guardian/log` zwraca live log audytu (ostatnie 1 000 decyzji).

### Uwierzytelnianie i wielodostępność

| Tryb | Opis |
|---|---|
| `AUTH_MODE=none` | Otwarty: bez uwierzytelniania (domyślny, do użytku lokalnego) |
| `AUTH_MODE=local` | Token Bearer; użytkownicy w `LOCAL_USERS=user1:haslo1,...` |
| `AUTH_MODE=sso` | Keycloak OIDC/JWT lub dowolny dostawca OIDC (Auth0, Okta, Authelia, …) |

**Izolacja na użytkownika.** W trybie wielu użytkowników pamięć i graf
wiedzy każdego użytkownika są rozdzielone: pamięć długoterminowa trafia do jego
własnej kolekcji Qdrant, a graf do własnego `scope`: odczyt widzi dane własne
oraz wspólną warstwę przygotowaną przez administratora, nigdy dane innego
użytkownika. Nocna konserwacja również działa **per użytkownik**.

### Obserwowalność

- Ślady potoku z logowaniem tokenów i kosztów na turę.
- Widok wodospadu w zakładce Obserwowalność w GUI.
- Automatyczne czyszczenie śladów kontrolowane przez `TRACE_RETENTION_DAYS`.

### Odbiornik webhooków

Przyjmuje podpisane webhooki z: GitHub, Gitea, Drone CI, Grafana, n8n, Slack, ERPNext, Twenty CRM, Zammad, Tiledesk, Uptime Kuma, Wekan, Umami, Duplicati, BorgWarehouse.

### Kopia zapasowa i przechowywanie konfiguracji

Wszystkie dane środowiska uruchomieniowego znajdują się w `data/` jako bind mounts; cała konfiguracja w plikach YAML: brak ukrytego stanu wewnątrz kontenerów.

**Tworzenie kopii zapasowej** (zawiera `.env` + `data/`):

```bash
sudo python3 backup.py backup                 # interaktywnie, automatyczna nazwa pliku
sudo python3 backup.py backup /srv/backup.tgz # jawna ścieżka wyjściowa
```

**Przywracanie**:

```bash
python3 backup.py restore /srv/backup.tgz          # przywróć do bieżącego katalogu
python3 backup.py restore /srv/backup.tgz /opt/qai # przywróć do wybranego katalogu
```

Na Linux / macOS uruchom z `sudo`, aby zachować właścicieli plików. Na Windows nie jest to wymagane.

---

## Kanały czatu

Wszystkie platformy czatowe działają w jednym kontenerze (`bridge`), który uruchamia się razem z orkiestratorem. Platformę włączasz i podajesz jej dane uwierzytelniające w GUI (**Ustawienia → Kanały**): sekrety są przechowywane w postaci zaszyfrowanej i nigdy więcej nie są wyświetlane, a zapis restartuje tylko zmienioną platformę. Każda platforma ma te same polecenia (`/help`, `/new`, `/agent`, `/model`, `/approve`, `/reject`, `/status`, `/language`, `/link`, …; `!` zamiast `/` tam, gdzie platforma nie obsługuje poleceń z ukośnikiem) i 33 języki interfejsu.

| Platforma | Połączenie | Zatwierdzanie |
|---|---|---|
| Telegram | Bot API | przyciski |
| Discord | discord.py, slash commands | przyciski |
| Slack | Socket Mode | przyciski |
| Microsoft Teams | Bot Framework, publiczny endpoint HTTPS | przyciski Adaptive Card |
| Google Chat | Cloud Pub/Sub pull, bez publicznego endpointu | `!approve` / `!reject` |
| Matrix | matrix-nio | `!approve` / `!reject` |
| WhatsApp | webhook Meta Cloud API | przyciski |
| Viber | webhook REST | klawiatura |
| Signal | signal-cli REST API (kontener pomocniczy, moduł instalatora `signal-cli`) | `!approve` / `!reject` |
| IRC | klient asyncio | `!approve` / `!reject` |

- **Konta czatowe powiązane z użytkownikami.** W **Ustawienia → Moje kanały** każdy użytkownik łączy swoje konta czatowe za pomocą jednorazowego kodu (`/link 12345678`, ważnego przez 10 minut). Powiązane konto działa z rolami swojego użytkownika, więc `allowed_roles` obowiązuje także na czacie, a jego zatwierdzenia są zapisywane pod nazwą użytkownika w łańcuchu audytowym AI Act. Dla każdej platformy administrator decyduje, czy niepowiązane konta mogą czatować jako goście (bez ról), czy muszą najpierw zostać powiązane. Nicki IRC nie są weryfikowane, dlatego kont IRC nie można powiązać. Wspomnienia zebrane przez konto przed powiązaniem można przejąć na tej samej stronie (z podglądem; nieodwracalnie).
- **Czaty grupowe.** W grupie Telegram, kanale Discord lub Slack, kanale IRC i przestrzeni Google Chat grupa to jedna wspólna rozmowa: agent widzi, kto napisał (po identyfikatorze konta platformy, nie z tekstu), traktuje wiadomości innych jako kontekst, a nie polecenia, a jednoczesne prośby są wykonywane po kolei. Polecenia dotyczące wszystkich (`/new`, `/stop`, `/model`, `/language`) i zatwierdzenie cudzej prośby wymagają autora prośby lub połączonego konta; kod połączenia wpisany w grupie jest odrzucany. W Google Chat odpowiedź trafia do wątku pytania, a wynik zadania ukończonego później wspomina autora prośby.
- **Powiadomienia osobiste.** Każdy użytkownik wybiera, które zdarzenia (prośba o zatwierdzenie, zadanie ukończone, zadanie nieudane, wiadomość od agenta) mają do niego trafiać jako prywatna wiadomość i na której powiązanej platformie, oraz może ustawić godziny ciszy (wtedy docierają tylko prośby o zatwierdzenie). Prywatne prośby o zatwierdzenie trafiają na Telegram, Discord, Slack i Teams, gdzie przyciski przenoszą kontekst rozmowy.
- **Edycja.** Dzięki źródłu narzędzi `chat-edit` agent może zastąpić własną wcześniejszą wiadomość na platformach Telegram, Discord, Slack, Matrix, Google Chat i Teams.
- **Microsoft Teams** wymaga jednodzierżawowego (single-tenant) bota Azure Bot (nowych botów wielodzierżawowych nie można rejestrować od 31 lipca 2025 r.) oraz publicznego adresu HTTPS. Most publikuje w tym celu port 5278; reverse proxy przekazuje endpoint Teams bez zmian, na przykład w nginx:
  ```nginx
  location /teams/messages { proxy_pass http://127.0.0.1:5278; }
  ```
  Endpoint wiadomości (messaging endpoint) bota Azure Bot to wtedy `https://<twój-adres>/teams/messages`. GUI wyświetla kolejne kroki i pobiera pakiet aplikacji Teams (manifest i ikony) z już wpisanym Twoim App ID. Każde żądanie jest weryfikowane kluczami podpisującymi Bot Framework.
- **Google Chat** nie wymaga publicznego adresu: aplikacja Chat publikuje swoje zdarzenia w Cloud Pub/Sub, a most pobiera je za pomocą konta usługi. GUI wyświetla sześć kroków konfiguracji.
- **Instalacja headless** (Ansible, CI): przed pierwszym uruchomieniem wpisz do `.env` `BRIDGES=telegram` (platformy oddzielone przecinkami) oraz klucze platformy (nazwy w `.env.example`, sekcja *Chat channels*); orkiestrator jednorazowo przejmuje je do ustawień GUI. Można też wywołać `PUT /bridges/<platform>` z tokenem administratora.

Orkiestrator łączy się z platformami pod adresem `http://bridge:5280/<platform>/notify` wyłącznie z tokenem usługi (`ORCHESTRATOR_API_KEY`); WhatsApp i Viber odbierają swoje webhooki pod `/whatsapp/webhook` i `/viber/webhook` (opublikowane porty 5273 i 5277).

---

## Głos

### Most mikrofonu (lokalny mikrofon)

Profil Compose: `mic`

- openWakeWord: konfigurowalne słowo budzące (domyślnie: "Ok Szif").
- Wyoming Whisper: lokalny STT, bez chmury.
- Wyoming Piper: lokalny TTS.
- Montowanie socketu PulseAudio dla komputerów Linux.

**Uwagi dotyczące platform:**

- **Linux:** instalator wykrywa Twój UID i automatycznie montuje właściwy socket PulseAudio (`/run/user/<uid>/pulse`).
- **macOS / Windows:** Docker Desktop nie przekazuje urządzeń audio. Instalator zapisuje zamiast tego konfigurację PulseAudio TCP. Skonfiguruj PulseAudio w trybie TCP przed uruchomieniem kontenera mic:
  - macOS: `brew install pulseaudio && pulseaudio --load=module-native-protocol-tcp --exit-idle-time=-1 --daemon`
  - Windows (WSL2): `sudo apt install pulseaudio && pulseaudio --load=module-native-protocol-tcp --exit-idle-time=-1 --start`
  - Windows (natywny): pobierz PulseAudio dla Windows, odkomentuj `module-native-protocol-tcp` w `default.pa`, zezwól na port 4713 w zaporze sieciowej.

### Home Assistant Voice PE

Profil Compose: `ha`

QuorumAI rejestruje się jako agent konwersacyjny w Home Assistant. HA Assist obsługuje wykrywanie słów budzących, Whisper STT i Piper TTS po stronie HA; QuorumAI obsługuje wnioskowanie i wywołania narzędzi.

### Narzędzia STT i TTS (wywoływalne przez agenta)

Profil Compose: `stt-tts`

Udostępnia Whisper i Piper jako API HTTP, które agenci mogą wywoływać jako narzędzia `system-stt` i `system-tts`.

---

## GUI

Profil Compose: `gui`: dostępne pod adresem `http://localhost:3000`

Zbudowane z React, Vite i Tailwind CSS.

| Zakładka | Opis |
|---|---|
| Chat | Wysyłaj wiadomości do dowolnego agenta; przeglądaj przesyłane strumieniowo odpowiedzi |
| Agent Builder | Wizualny diagram firmy; twórz i edytuj agentów oraz ich role; poziom rozumowania dla każdego agenta (tylko poziomy obsługiwane przez model) |
| Skill Editor | Twórz pliki umiejętności Markdown i zarządzaj nimi |
| Tasks | Tablica Kanban; drzewo podzadań; komentarze; przyciski zatwierdzania |
| Providers | Status dostawców w czasie rzeczywistym i lista dostępnych modeli |
| Heartbeat | Stan planisty; czasy następnego uruchomienia; ręczne wyzwalanie |
| Observability | Ślady potoku; widok wodospadu tokenów i kosztów |

- 16 języków interfejsu, 14 motywów.
- Przyciski zatwierdzania HITL zintegrowane w zakładkach Chat i Tasks.

---

## Szczegóły instalacji

### Wymagania wstępne

- Docker Engine 24+ i Docker Compose v2.
- Python 3.8+ dla `install.py`: bez pip ani virtualenv.
- Dla modeli lokalnych: Ollama uruchomiony na hoście na porcie 11434.

### Tworzenie wspólnej sieci (raz na hosta)

```bash
docker network create quorum-net
```

### Wybieranie profili

Ustaw profile w `.env`, aby plain `docker compose up -d` działał:

```env
COMPOSE_PROFILES=orchestrator,memory,mcp,postgres,gui
```

Lub podaj je jawnie:

```bash
docker compose --profile orchestrator --profile memory --profile gui up -d
```

Dostępne profile: `orchestrator` (z mostem czatu), `memory`, `mcp`, `postgres`, `ha`, `mic`, `gui`, `stt-tts`, `mcp-manager`, `playwright`, `joplin`, `auth`, `email`, `graph`, `bridge` (sam most czatu, np. na satelicie), `signal` (kontener pomocniczy signal-cli)

### Układ katalogu data

```
data/
  qdrant/        # Wektory Qdrant
  postgres/      # Dane PostgreSQL
  workspace/     # Współdzielony obszar roboczy agentów
  whisper/       # Cache modelu Whisper
  piper/         # Pliki głosowe Piper
  ...
```

Wszystko w `data/` jest gitignored. Kopia zapasowa tego katalogu zachowuje cały stan trwały.

---

## Konfiguracja

Skopiuj `.env.example` do `.env` i wypełnij to, czego potrzebujesz. Plik `.env.example` zawiera wbudowaną dokumentację każdego klucza.

### Najważniejsze klucze

| Klucz | Domyślny | Opis |
|---|---|---|
| `COMPOSE_PROFILES` |: | Profile do uruchomienia, oddzielone przecinkami |
| `AUTH_MODE` | `none` | `none` / `local` / `sso` |
| `ORCHESTRATOR_PORT` | `8000` | Port FastAPI orkiestratora |
| `GUI_PORT` | `3000` | Port GUI |
| `QDRANT_HTTP_PORT` | `6333` | Port REST Qdrant |
| `POSTGRES_PORT` | `5433` | Port PostgreSQL |
| `POSTGRES_PASSWORD` | `changeme` | Hasło PostgreSQL: zmień to! |
| `TRACE_RETENTION_DAYS` | `14` | Automatyczne usuwanie śladów starszych niż N dni |
| `ANTHROPIC_API_KEY` |: | Wymagany dla dostawcy Anthropic |
| `OPENROUTER_API_KEY` |: | Wymagany dla OpenRouter |
| `OPENAI_API_KEY` |: | Wymagany dla OpenAI |
| `GOOGLE_API_KEY` |: | Wymagany dla Google Gemini |
| Klucze platform czatowych (`TELEGRAM_BOT_TOKEN`, `TEAMS_APP_ID`, …) |: | Ustawiane w GUI (Ustawienia → Kanały); w `.env` tylko przy pierwszym uruchomieniu headless, razem z `BRIDGES` (zob. *Kanały czatu*) |
| `NOTIFY_TELEGRAM_CHAT_ID` |: | ID czatu dla bezpośrednich powiadomień Telegram z orkiestratora (`notifications.yaml`), gdy nie przechodzą przez most |
| `TEAMS_PORT` | `5278` | Opublikowany port endpointu Teams, za Twoim reverse proxy HTTPS |
| `HA_URL` | `http://homeassistant:8123` | Bazowy URL Home Assistant |
| `HA_TOKEN` |: | Długożyjący token dostępu HA |
| `IMAP_HOST` |: | Serwer IMAP dla Email MCP |
| `SMTP_HOST` |: | Serwer SMTP dla Email MCP |
| `FALKORDB_URL` |: | Ustaw, aby włączyć graf wiedzy |
| `VAPID_EMAIL` |: | Wymagany dla powiadomień web push |
| `VAPID_PRIVATE_KEY` |: | Automatycznie generowany przez instalator (wymaga pakietu Python `cryptography`); w przeciwnym razie: `docker compose exec orchestrator python3 webpush.py` |
| `VAPID_PUBLIC_KEY` |: | Generowany razem z kluczem prywatnym |
| `HU_TOOLS_PORT` | `4300` | Port MCP hu-tools |
| `WHISPER_URL` | `http://whisper-http:8000` | URL serwisu STT |
| `PIPER_URL` | `http://piper-http:5000` | URL serwisu TTS |
| `ORCHESTRATOR_API_KEY` |: | Automatycznie generowany przez instalator; token service-to-service między orkiestratorem a mostem (tylko z nim most pobiera swoją konfigurację z GUI i przyjmuje powiadomienia) |
| `CONVERSATION_API_KEY` |: | Automatycznie generowany przez instalator; chroni endpoint HA `/conversation` (pusty = otwarty) |

Konfiguracja agentów w `orchestrator/agents.yaml`: nie w `.env`.

---

## Pakiety branżowe

Gotowe pakiety wertykalne dla konkretnych branż. Każdy pakiet zawiera pliki umiejętności, sugerowane konfiguracje agentów i odniesienia do MCP. Instalowane przez `install.py` lub ręcznie.

| Pakiet | Cel | Kluczowe umiejętności |
|---|---|---|
| `legal` | Kancelarie prawne | Wyszukiwanie dokumentów, analiza umów, wyszukiwanie prawa węgierskiego |
| `devops` | Firmy IT/DevOps | Triage incydentów, wyszukiwanie runbook, AIOps z HITL |
| `agency` | Agencje marketingowe i PR | Status projektu, kwalifikacja leadów, analiza briefów, raportowanie klienta, filmy marketingowe z nagrań ekranu, nadzorowany film, w którym produkt sam się prezentuje |
| `education` | Szkoły, nauka języków, szkolenia wewnętrzne | Ćwiczenie recytacji z podpowiedziami, nauczanie przedmiotu z wgranych materiałów, wdrażanie nowych pracowników z materiałów firmy, przygotowanie do egzaminu z planem powtórek i egzaminem próbnym, śledzenie postępów, sesje głosowe |
| `foundation` | Każda firma (do łączenia) | Dogłębny research, git, przegląd bezpieczeństwa, wizualizacja danych, pisanie skilli, weryfikacja dowodów Lean 4 |

**Instalacja ręczna:**
```bash
for f in industry-packs/legal/skills/*.md; do n=$(basename "$f" .md); mkdir -p "data/skills/$n"; cp "$f" "data/skills/$n/SKILL.md"; done
cp -r industry-packs/agency/skills/*/ data/skills/   # multi-file skills (e.g. marketing-video)
cat industry-packs/legal/agents.yaml
```

**Przez instalator:** `python3 install.py` → Modyfikuj → wybierz pakiet branżowy.

Utwórz własny pakiet, kopiując `industry-packs/_template/` i wypełniając `pack.yaml`.

---

## Integracja CRM

CRM MCP (`mcps/crm/`) zapewnia ujednolicony interfejs do wielu systemów CRM poprzez wymienną architekturę adapterów. Agenci używają tych samych narzędzi niezależnie od backendu.

**Obsługiwane adaptery:**

| Adapter | System | Typ |
|---|---|---|
| `minicrm` | MiniCRM (lider rynku węgierskiego) | Pełny |
| `hubspot` | HubSpot CRM | Pełny |
| `pipedrive` | Pipedrive | Pełny |
| `billingo` | Fakturowanie Billingo | Tylko odczyt |
| `szamlazzhu` | Fakturowanie Számlázz.hu | Tylko odczyt |
| `salesautopilot` | SalesAutopilot (HU marketing automation) | Pełny |

**Dostępne narzędzia:** `search_entities`, `get_entity`, `create_entity`, `update_entity`, `add_note`, `get_timeline`, `link_entities`, `get_related`, `emit_event`, `list_entity_types`

**Szybki start:**
```env
CRM_ADAPTER=minicrm
MINICRM_SYSTEM_ID=12345
MINICRM_API_KEY=your-key
```

```bash
docker compose --profile crm up -d
```

Dodaj `crm` do listy `tools:` agenta w `agents.yaml`, aby dać mu dostęp do CRM.

---

## jog.gov.hu MCP: Wyszukiwanie prawa węgierskiego

MCP jog.gov.hu (`mcps/jog-hu/`) udostępnia agentom AI węgierskie informacje prawne w dwóch trybach wdrożenia:

**Tryb Docker** (zawsze działa, bez Playwright):

| Narzędzie | Opis |
|---|---|
| `search_njt_laws(keywords)` | Wyszukiwanie słów kluczowych na njt.jog.gov.hu: zwraca pasujące tytuły ustaw i URL-e |
| `get_law_text(law_id, section)` | Pełny lub częściowy tekst ustawy z njt.hu (np. `"2012. évi I. törvény"`, sekcja `"69"`) |
| `list_recent_laws(category, days)` | Najnowsze ustawy z kanału RSS Magyar Közlöny |

**Tryb hosta** (wyszukiwanie oparte na AI, wymaga uruchomienia `host_server.py` na maszynie hosta):

| Narzędzie | Opis |
|---|---|
| `search_law(question)` | Pytanie w języku naturalnym → odpowiedź AI + cytowane odniesienia do ustaw (jog.gov.hu) |

reCAPTCHA v3 ocenia sesje przede wszystkim na podstawie **reputacji adresu IP**. Adresy IP kontenerów Docker oraz serwerów chmurowych/VPS są klasyfikowane jako zakresy datacenter i otrzymują niski wynik zaufania: niezależnie od poprawek odcisku palca przeglądarki. Maszyna domowa lub biurowa z **adresem IP sieci domowej** uzyskuje wystarczająco wysoki wynik, aby przejść weryfikację. Graficzny ekran **nie jest wymagany:** przeglądarka działa w trybie bezgłowym; środowisko graficzne nie ma znaczenia.

**Szybki start (narzędzia Docker, zawsze działa):**
```bash
docker compose --profile jog-hu up -d
```

**Uruchomienie serwera hosta (wyszukiwanie AI, wymagany domowy adres IP):**
```bash
# Działa na: domowym/biurowym komputerze stacjonarnym lub laptopie (Windows, macOS, Linux)
# NIE działa na: serwerach chmurowych/VPS (adresy IP datacenter blokowane przez reCAPTCHA)
# Graficzny ekran NIE jest wymagany: działa bezgłowo

pip install mcp fastmcp httpx playwright playwright-stealth
playwright install chromium

python3 mcps/jog-hu/host_server.py --background   # uruchom jako daemon, port 4312
python3 mcps/jog-hu/host_server.py --stop          # zatrzymaj daemon
```

**Dodaj do `mcps.yaml`:**
```yaml
- name: jog-hu
  url: http://jog-hu-mcp:4302/mcp/
  description: Hungarian legal search (njt.hu)

# Opcjonalnie: tylko jeśli host_server.py jest uruchomiony:
- name: jog-hu-host
  url: http://host.docker.internal:4312/mcp/
  description: Hungarian legal AI search (jog.gov.hu)
```

Dodaj `jog-hu` (i opcjonalnie `jog-hu-host`) do listy `tools:` agenta w `agents.yaml`.
