[English](README.md) | [Magyar](README.hu.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [Español](README.es.md) | [Português](README.pt.md) | [Русский](README.ru.md) | [Nederlands](README.nl.md) | [Polski](README.pl.md) | [Українська](README.uk.md) | [Svenska](README.sv.md) | [Italiano](README.it.md) | [日本語](README.ja.md) | [中文](README.zh.md) | [한국어](README.ko.md) | [Kiswahili](README.sw.md)

# QuorumAI

QuorumAI ni mfumo wa kupanga mawakala wengi wa AI, unaoweza kujihifadhi mwenyewe, uliojengwa juu ya LangGraph. Unafanya kazi kabisa ndani ya Docker, unaunganika na majukwaa yote makuu ya ujumbe, unasaidia mazungumzo ya sauti, udhibiti wa nyumba mahiri, na kuiga "kampuni" ya AI yenye majukumu mengi yenye kumbukumbu ya muda mrefu na utekelezaji wa kazi kwa kujitegemea.

![Python 3.11](https://img.shields.io/badge/Python-3.11-blue.svg) ![Docker](https://img.shields.io/badge/Docker-Compose-2496ED.svg)

---

<div align="center">
  <video src="https://github.com/user-attachments/assets/7bd072b6-75cd-4345-9fe0-fa2f3ee0566e" controls width="800"></video>

  <p><b><a href="https://license.quorumai.eu/portal/register">Anza hapa: jisajili kupata jaribio la bure la siku 30 »</a></b></p>
</div>

---

## QuorumAI ni nini

QuorumAI hubadilisha LLM moja au zaidi kuwa timu ya mawakala wa AI ambao wanaweza:

- Kujibu maswali, kusoma habari, na kudhibiti vifaa vya nyumba mahiri: ikianzishwa kupitia kipaza sauti au majukwaa kumi ya gumzo (Telegram, Discord, Slack, Microsoft Teams, Google Chat, Matrix, WhatsApp, Viber, Signal, IRC), yanayohudumiwa na kontena moja la daraja na kuwashwa kwenye GUI.
- Kukabidhi kazi kati ya majukumu maalum (Mkurugenzi Mkuu, msanidi programu, mauzo) na kudumisha kumbukumbu ya muda mrefu kati ya vikao kwa kutumia utafutaji wa vektori wa Qdrant.
- Kutekeleza kazi kwa kujitegemea kupitia kipanga ratiba cha moyo, kuomba idhini ya binadamu inapohitajika (HITL), na kuonyesha uwezo wote wa nje kama seva ya MCP (Itifaki ya Muktadha wa Mfano).

Kila kitu kimewekwa katika YAML. Hakuna mabadiliko ya msimbo yanayohitajika kubadilisha mifano, kuongeza mawakala, au kuunganisha zana mpya.

---

## Usakinishaji wa Haraka

### Amri moja (inayopendekezwa)

Kisanikisha cha bootstrap huangalia kama Python 3 na Docker zipo, huzisanikisha zikosekanapo, kisha huendesha kisanikisha cha QuorumAI cha mwingiliano.

**Linux / macOS:**
```bash
curl -fsSL https://raw.githubusercontent.com/FulopJozsi/QuorumAI/main/install.sh | bash
```

Kisakinishi huanza kwa chaguo-msingi na **usakinishaji wa haraka**: kinauliza tu ufunguo wa leseni (huna ufunguo? kisakinishi kinaomba jaribio la bure la siku 30 kwa msimbo wa barua pepe, au kupitia lango: https://license.quorumai.eu/portal), kinatumia chaguo-msingi kwa mengine na kuanzisha QuorumAI. **Wa hali ya juu** huhifadhi menyu kamili ya moduli na bandari. **Kusasisha**, endesha amri ile ile tena: kinapata usakinishaji uliopo, kinahifadhi mipangilio na data na kupakua matoleo mapya.

**Kwa wakala wa uandishi wa msimbo** (Claude Code, Codex, Cursor na vingine vinavyosoma SKILL.md): nakili folda ya [`skills/quorumai-install`](skills/quorumai-install) kwenye folda ya ujuzi ya wakala (Claude Code: `~/.claude/skills/`) na umwombe "sakinisha QuorumAI". Hukagua kompyuta, husakinisha mahitaji yanayokosekana tu kwa idhini yako, huomba ufunguo wa jaribio pamoja nawe na huthibitisha matokeo.

**Windows (PowerShell, endesha kama Msimamizi):**
```powershell
irm https://raw.githubusercontent.com/FulopJozsi/QuorumAI/main/install.ps1 | iex
```

Au pakua `install.bat` / `install.ps1` kutoka kwenye hazina na bonyeza mara mbili.

> **Kumbuka:** Kwenye Linux, bootstrap husanikisha Docker Engine kutoka kwenye hazina rasmi ya Docker (apt/dnf/yum kulingana na usambazaji) na kuongeza mtumiaji wako kwenye kikundi cha `docker`. Kisakinishi kinaendelea mara moja na kikundi hicho, hakuna haja ya kutoka nje. Kwenye macOS na Windows, husanikisha Docker Desktop na kukuomba uianzishe kabla ya kuendelea.

---

### Una Python 3 na Docker tayari?

Nakili hazina na endesha kisanikisha cha mwingiliano moja kwa moja: pip wala utegemezi wa ziada hauhitajiki:

```bash
git clone https://github.com/FulopJozsi/QuorumAI.git
cd QuorumAI
python3 install.py
```

Kisanikisha:
- Kinawasilisha kichaguzi cha moduli cha mwingiliano (orchestrator, madaraja, sauti, GUI na zaidi).
- Kinaandika `.env` kutoka majibu yako, kinaunda saraka za bind-mount za `data/` na kuendesha `docker compose up -d`.
- Kiolesura cha kisanikisha kinapatikana katika lugha 16.

**Hali ya Satellite:** kuendesha kipaza sauti, madaraja au seva za MCP kwenye mashine tofauti:
```bash
python3 install.py   # chagua "Satellite" unapoulizwa
```

---

## Kuanza Haraka

```bash
git clone https://github.com/FulopJozsi/QuorumAI.git
cd QuorumAI
python3 install.py
```

Thibitisha kwamba mpanga anafanya kazi:

```bash
curl http://localhost:8000/health
```

Tuma ujumbe wa majaribio:

```bash
curl -X POST http://localhost:8000/invoke \
  -H 'Content-Type: application/json' \
  -d '{"message": "Hello, introduce yourself."}'
```

Fungua GUI kwenye `http://localhost:3000`.

---

## Usanifu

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
│          │ Qdrant  │      │PostgreSQL│    │  FalkorDB    │  │ Kumbukumbu shirikishi huenda mbali zaidi: kuanzia kumbukumbu iliyokumbukwa hufuata grafu ya maarifa ili kuibua mambo yanayohusiana ambayo hukuwahi kuuliza, hivyo wakala huunganisha nukta wenyewe. Grafu inaweza kuhaririwa katika GUI, si kuangaliwa tu.
│          │ Memory  │      │Checkpoint│    │  Knowledge   │  │
│          └─────────┘      └──────────┘    └──────────────┘  │
└─────────────────────────────────────────────────────────────┘
```

Kila tabaka lipo katika saraka yake mwenyewe yenye `compose.yml` yake mwenyewe. `compose.yml` ya mzizi inaunganisha tabaka zote kupitia `include:` na wasifu wa Docker Compose: unaanzisha tu unachohitaji.

---

## Vipengele

### Upangaji wa Msingi

- **Mazingira ya utekelezaji ya LangGraph:** grafu ya mawakala wa mashine ya hali, ukaguzi wa hali wa HITL asilia, `AsyncPostgresSaver`.
- **FastAPI HTTP API:** `POST /invoke`, `GET /health`, utiririshaji, kipokezi cha webhook, uwasilishaji wa arifa za kusukuma.
- **agents.yaml:** tangaza mawakala katika YAML: jina, jukumu, mtoa huduma, mfano, njia ya ombi la mfumo, zana.
- **Upakiaji moto:** `POST /agents/reload` huhuisha `agents.yaml` bila kuanzisha upya chombo.
- **Itifaki ya zana ya MCP:** kila uwezo wa nje ni seva ya MCP; mawakala hugundua zana kiotomatiki.
- **Kumbukumbu ya vektori ya Qdrant:** utafutaji mseto wa kisemantiki + BM42 wa kileksika, vipachikwaji vya lugha nyingi multilingual-e5-large, makusanyo ya kila wakala, uondoaji nakala kwa kosini, ukumbushaji ulioanuwaiwa kwa MMR.
- **Ujumuishaji wa kumbukumbu wa usiku:** kazi ya «ndoto» iliyopangwa inayochuja historia ya vikao vya PostgreSQL kuwa ukweli wa muda mrefu wa Qdrant; inaunganisha maendeleo, huondoa maingizo ya muda mfupi yaliyopitwa na wakati; hali inafuatiliwa katika PostgreSQL.
- **PostgreSQL:** kikaguzi cha `AsyncPostgresSaver` cha LangGraph + jedwali za kazi na maoni.
- **Grafu ya maarifa:** FalkorDB (inayooana na Redis), maswali ya Cypher ya mtumiaji, uchimbaji wa moja kwa moja wa taasisi.

### Watoa huduma wa LLM (kwa kila wakala, umewekwa katika agents.yaml)

| Za Ndani | Wingu |
|---|---|
| Ollama (chaguo-msingi, bila ufunguo) | Anthropic Claude |
| llama.cpp | OpenAI |
| LM Studio | OpenRouter |
| vLLM | Google Gemini |
| Docker Model Runner | Grok (xAI) |
| Unsloth Studio | DeepSeek |
| | Mistral AI |
| | Together AI |
| | Fireworks AI |
| | Zhipu AI / Z.AI |
| | Eden AI (mkusanyaji) |
| | NVIDIA NIM (kiwango cha bure kinapatikana) |

Hakuna ufunguo wa API unaohitajika kuanza: Ollama inafanya kazi ndani ya nchi bila malipo.

**Madimbwi ya watoa huduma:** seva nyingi za ndani zinazofanana (k.m. mashine sita za Ollama) zinaweza kukusanywa kwenye dimbwi lenye jina. Mpanga njia hugawanya maombi kwa usawazishaji wa mzigo wa least-connections; iwapo wanachama wote wa dimbwi wameshindwa, inarudi kwenye mnyororo wa kawaida wa fallback. Imesanidiwa katika `providers.yaml` na inaweza kusimamiwa kutoka kichupo cha Watoa Huduma kwenye GUI.

**Akiba na upoozaji:** wito ukishindwa, wakala huhamia kipengele kinachofuata cha mnyororo wake wa akiba na hupoza tu kilichoshindwa: modeli moja (seva yake ya upstream imelemewa, modeli haijulikani au haimo kwenye mpango), modeli zote za bure (`:free`) za muunganisho (kiwango cha bure kimekwisha) au mtoa huduma mzima (kikomo cha akaunti, hitilafu ya uthibitishaji au ya muunganisho). Upoozaji huanza na dakika 5 na huongezeka mara mbili kwa kila hitilafu mpya, hadi dakika 60; wito uliofanikiwa huuondoa.

### Uigizaji wa kampuni ya mawakala wengi

- Mawakala kulingana na majukumu: Mkurugenzi Mkuu, msanidi programu, wakala wa mauzo, na jukumu lolote la kibinafsi.
- Wakala wa kuelekeza huelekeza maombi yanayoingia kwa mtaalamu sahihi kiotomatiki.
- **Mawakala wasaidizi wa nyuma**: `invoke_agent` husubiri hadi dakika 5; kazi ndefu zaidi huendelea nyuma kama kazi ya kanban, na wakala aliyeita huripoti matokeo mwenyewe inapokamilika (GUI moja kwa moja, madaraja yote, maikrofoni). Kila uendeshaji wa wakala msaidizi una uzi wake unaoweza kukaguliwa.
- **Hali ya kujifunza na ufuatiliaji wa maendeleo**: zana ya `text-compare` hulinganisha ukariri (shairi, maandishi ya uigizaji, fasili) neno kwa neno na huripoti mara moja ubeti ulioachwa; katika vikao vya sauti wakala huzungumza mwenyewe baada ya ukimya, kwa vidokezo vya hatua kwa hatua (neno la kwanza, mstari, ubeti). Zana ya `progress` huonyesha kila zamu kazi imefikia wapi, huhifadhi maendeleo ya kujifunza kwa kila mtumiaji kwa siku kadhaa, na kuyageuza kuwa kazi ya kanban kwa mwito mmoja. Mawakala walio tayari: kifurushi cha sekta `education`. Maikrofoni inaweza pia kusikiliza mfululizo bila neno la kuamsha, kwa mipangilio ya kila wakala (kiwango cha ukimya, hatua za kukumbusha, kusimama kiotomatiki); wakala ambaye maikrofoni inazungumza naye huchaguliwa kwenye GUI.
- Mawakala wa mstari wa bomba: idadi yoyote ya hatua kwa mpangilio, kila moja mpangaji, mtekelezaji au mkaguzi; mkaguzi anaweza kurudisha kazi (kwa chaguo-msingi kwa hatua ya kwanza).
- **Mawakala wa kujitegemea (Deep):** weka `deep: true` kwenye wakala yoyote au hatua ya mstari wa bomba ili kuwezesha mzunguko wa LangGraph ReAct uliojengwa ndani. Wakala hupanga, hutekeleza na kurudia kwa uhuru: huita zana mara kwa mara hadi kazi ikamilike au kikomo cha hiari cha simu za zana kifikiwe (`deep_max_steps`, 0 = bila kikomo). Inaweza kusanidiwa kwa kila wakala na kwa kila hatua ya mstari wa bomba; kibonyezi kinapatikana kwenye GUI Agent Builder.
- Maktaba ya ujuzi: faili za ujuzi za Markdown, upakiaji wa uchawi kwa kila wakala, soko la jamii la kushirikiana.
- Eneo la kazi linaloshirikiwa: mawakala wanaweza kusoma na kuandika eneo la faili linaloshirikiwa.
- **Zana za utawala:** mawakala wenye jukumu la `admin` wanaweza kuunda na kufuta mawakala, ujuzi, seva za MCP, kazi za cron na ratiba za moyo wakati wa utekelezaji kupitia zana za `system-admin`. Kila kitendo cha kuandika kinahitaji idhini ya HITL kabla ya utekelezaji.

### Usimamizi wa kazi na uhuru

- Ubao wa Kanban wenye kazi ndogo na maoni (inayotokana na PostgreSQL).
- Kipanga ratiba cha moyo: mawakala huchukua kazi zinazongoja kiotomatiki (kila dakika 5 kwa chaguo-msingi).
- Utekelezaji wa kujitegemea na malango ya idhini ya HITL (Telegram `/approve`, vitufe vya GUI).
- Arifa za kusukuma: Telegram, Home Assistant `notify`, kusukuma wavuti (VAPID). Kazi zinaweza kubainisha uga wa `notify_channel` ili ujumbe wa kukamilika uwasilishwe kwa daraja sahihi bila kujali kikao kilichounda kazi hiyo. Mawakala wanaweza kuita `list_notify_channels()` kupata orodha ya njia zinazopatikana wakati wa utekelezaji.

**Kazi za siku nyingi:** mfano unaopendekezwa kwa kazi ndefu inayochukua masaa au siku:
1. Unda kazi yenye kichwa na maelezo (kupitia gumzo, Telegram, au ubao wa Kanban wa GUI).
2. Wakala (au wewe) huita `set_subtasks` kuigawanya katika hatua zilizo na majina.
3. Kila uendeshaji wa heartbeat huchukua kazi ndogo inayofuata inayosubiri, kuikamilisha, na kusimama: vikao vya LLM vya kibinafsi hubaki vifupi na vilivyolenga.
4. Maendeleo, maamuzi, na matokeo ya kati huhifadhiwa kama maoni ya kazi ili kila uendeshaji unaofuata uwe na muktadha kamili wa kilichotokea kabla.
5. Kazi zote ndogo zinapokamilika, wakala hufunga kazi na kutuma arifa ya ukamilishaji.

Mfano huu unafanya kazi bila mabadiliko ya msimbo: umejengwa juu ya zana za kazi zilizopo (`set_subtasks`, `get_next_subtask`, `complete_subtask`) ambazo wakala yeyote mwenye chanzo cha zana `tasks` tayari ana ufikiaji wake.

### Muundo wa usalama

QuorumAI hutenganisha kile ambacho msimbo unalazimisha na kile inachoomba tu kutoka kwa modeli. Kwa kuwa maandishi ya nje yamewekwa alama, kuna uwezekano mkubwa modeli itapuuza maagizo yaliyofichwa katika ukurasa wa wavuti au hati, lakini huo ni uwezekano, si dhamana. Ikidanganywa hata hivyo, bado inaweza kutumia zana zake tu, na katika hatua hatari mtu ndiye anayeamua.

**Kinachotekelezwa na msimbo:**
- **Orodha ya zana zinazoruhusiwa kwa kila wakala.** Wakala hupata tu seva za MCP na makundi ya zana za mfumo yaliyoorodheshwa katika usanidi wake (`tools:` katika `agents.yaml`, au Agent Builder). Wakala wa masoko asiye na MCP ya Grafana hana zana yoyote ya Grafana ya kuita, bila kujali ingizo lake linasema nini.
- **Uainishaji wa hatari.** Zana zilizojengwa ndani zina kiwango cha hatari kisichobadilika (`write_file`, `delete_file`, `python_repl` na `http_post` ni za juu), amri za shell huainishwa kwa mfumo (`rm -r`, `curl | sh`, `ssh`, reverse shell na nyinginezo), na seva za MCP kwa mpangilio wao wa `risk:` katika `mcps.yaml`.
- **Idhini ya lazima ya binadamu.** Ukiwa na `ai_act_mode: true`, kila wito wa hatari kubwa husimama kabla ya kutekelezwa na kusubiri mtu auidhinishe au aukatae (katika GUI au kwenye bridge yoyote ya gumzo). Ukaguzi unaendeshwa katika grafu ya wakala, si katika modeli, hivyo modeli haiwezi kuuruka.
- **Mabadiliko ya mfumo daima yanahitaji binadamu.** Kuunda au kufuta mawakala, seva za MCP, skill na ratiba (zana za `system-admin`) husimama kwa idhini kila wito, ukiwa na `ai_act_mode` au bila. Ni mawakala wenye `allowed_roles: [admin]` pekee wanaopata zana hizi.
- **Kukataliwa ni kwa mwisho.** Wito uliokataliwa hautekelezwi; badala yake modeli hupata matokeo `[REJECTED]`.
- **Zana zinazoendesha msimbo hufanya kazi kama mtumiaji tofauti.** `run_bash` na `python_repl` huendeshwa kama mtumiaji asiye na mamlaka, katika mazingira safi: hazioni funguo za API, nenosiri la hifadhidata wala ufunguo wa leseni, na haziwezi kusoma faili za usanidi zenye siri.
- **Mipangilio chaguo-msingi ya mtandao.** API ya orchestrator, Qdrant, PostgreSQL na seva za MCP husikiliza kwenye `127.0.0.1` pekee.

**Imewekwa alama kwa modeli:** matokeo ya zana hufika kwa modeli ndani ya fremu ambayo mistari yake ya mwanzo na mwisho ina kitambulisho cha nasibu kwa kila wito, pamoja na tangazo `[TOOL DATA ...]`; matokeo ya mawakala wadogo, kumbukumbu zilizorejeshwa na ukweli wa grafu huwekwa alama vivyo hivyo (`[AGENT RESULT <id>]`, `[RECALLED MEMORY ...]`, `[RECALLED DATA ...]`). Chochote ndani ya data kinachoiga alama hizi au mstari wa mwisho wa fremu huonyeshwa kama nukuu, hivyo ukurasa hauwezi kufunga fremu mapema na kuendelea kana kwamba ni mtumiaji. Maelekezo ya mfumo yanaiambia modeli isifuate kamwe maagizo yaliyomo ndani. Hii inafanya prompt injection kuwa ngumu zaidi, lakini ni agizo kwa modeli, si dhamana. Safu inayotekelezwa hapo juu ndiyo inayopunguza madhara.

**Maoni ya pili ya hiari:** Guardian (hapa chini) ni modeli tofauti inayokagua wito wa hatari kubwa na inaweza kuuzuia. Inaongeza kwenye safu inayotekelezwa; haichukui nafasi yake.

**Kabla ya kusambaza:**
- `AUTH_MODE=none` (chaguo-msingi) ni kwa mtumiaji mmoja kwenye mashine moja. Bandari ya GUI inafikiwa kutoka mtandaoni na hupitisha API, hivyo kwenye mtandao wowote wa pamoja weka `AUTH_MODE=local` au `sso` (angalia *Uthibitishaji na usimamizi wa wakala wengi*).
- Zana zinazoendesha msimbo (`system-bash`, na `python_repl` katika `system-files`) bado zinafikia mtandao wa ndani: kwa `AUTH_MODE=none` hii inajumuisha API ya orchestrator (wakala mwenye zana hizi angeweza kubadilisha mawakala bila idhini) na Qdrant. Zipe tu mawakala unaowaamini, au tumia kontena tofauti la `bash-mcp`.
- Kuandika kwenye kumbukumbu (`remember`) hakukaguliwi wala hakuhitaji idhini; maingizo yaliyorejeshwa huwekwa alama kama data isiyoaminika, kama ilivyo hapo juu.
- Kisakinishi cha mstari mmoja hupeleka hati moja kwa moja kwa bash. Ili kuisoma kwanza: `curl -fsSL https://raw.githubusercontent.com/FulopJozsi/QuorumAI/main/install.sh -o install.sh`, ikague, kisha `bash install.sh`.

### Usimamizi wa usalama (Quadrumviratus)

Tabaka la hiari kwa kila wakala ambalo linakagua kila simu ya zana yenye hatari kabla ya kutekelezwa. Imewezeshwa kwa `guardian: true` katika `agents.yaml`; mawakala bila bendera hii hawathiriwa.

- **Guardian:** simu ya LLM iliyotengwa (bila zana) inayotathmini jina la zana na hoja na kurudisha: `NONE` (endelea), `SOFT VETO: sababu` (uamuzi wa binadamu unahitajika) au `HARD VETO: sababu` (kizuizi cha haraka).
- **Msuluhishi (Arbiter):** anawashwa kwenye SOFT VETO; anazalisha ripoti ya uchambuzi wa Markdown na kusimamisha grafu kupitia LangGraph `interrupt()`. Opereta anaidhinisha au kukataa kupitia Telegram `/approve` au GUI: mtiririko sawa na HITL.
- **Mwanahistoria (Historian):** kazi ya mapigo ya moyo inayosoma kumbukumbu ya ukaguzi ya Guardian kutoka kwa kumbukumbu na kuandika ripoti iliyoandaliwa kwenye jedwali la PostgreSQL `historian_reports`.
- **Uainishaji wa hatari:** seva za MCP zimewekwa alama `risk: low` au `risk: high` katika `mcps.yaml`. Zana za kumbukumbu, kazi, na idhini zimewekwa kando kila wakati bila kujali kiwango cha hatari.

```yaml
# agents.yaml
agents:
  - name: ceo
    guardian: true
    guardian_provider: anthropic        # si lazima: inarithi mtoa huduma wa wakala ikiwa tupu
    guardian_model: claude-haiku-4-5-20251001
    arbiter_provider: anthropic
    arbiter_model: claude-sonnet-4-6
```

```yaml
# mcps.yaml
servers:
  - name: playwright
    risk: high        # zana zote za playwright zinahitaji idhini ya Guardian
  - name: hu-tools
    risk: low         # hali ya hewa, habari: zinapitishwa bila ukaguzi
```

Mwisho wa `/guardian/log` unarejesha kumbukumbu ya ukaguzi ya moja kwa moja (maamuzi 1,000 ya hivi karibuni).

### Uthibitishaji na usimamizi wa wakala wengi

| Hali | Maelezo |
|---|---|
| `AUTH_MODE=none` | Wazi: bila uthibitishaji (chaguo-msingi, inafaa kwa matumizi ya ndani ya nchi) |
| `AUTH_MODE=local` | Tokeni ya Bearer; watumiaji wamewekwa katika `LOCAL_USERS=mtumiaji1:nywila1,...` |
| `AUTH_MODE=sso` | Keycloak OIDC/JWT, au mtoa huduma wowote wa OIDC (Auth0, Okta, Authelia, …) |

**Utenganisho kwa kila mtumiaji.** Katika hali ya watumiaji wengi, kumbukumbu
na grafu ya maarifa ya kila mtumiaji zimetenganishwa: kumbukumbu ya muda mrefu
huingia katika mkusanyo wake wa Qdrant na grafu katika `scope` yake: kusoma
huona data yake mwenyewe na safu ya pamoja iliyoandaliwa na msimamizi, kamwe si
ya mtumiaji mwingine. Matengenezo ya usiku pia hufanyika **kwa kila
mtumiaji**.

### Uangalizi

- Nyayo za mstari wa bomba zenye kumbukumbu ya tokeni na gharama kwa kila zamu.
- Mwonekano wa maporomoko ya maji kwenye kichupo cha Uangalizi cha GUI.
- Usafishaji wa nyayo kiotomatiki unaodhibitiwa na `TRACE_RETENTION_DAYS`.

### Kipokezi cha webhook

Inakubali webhooks zilizosainiwa kutoka: GitHub, Gitea, Drone CI, Grafana, n8n, Slack, ERPNext, Twenty CRM, Zammad, Tiledesk, Uptime Kuma, Wekan, Umami, Duplicati, BorgWarehouse.

### Hifadhi nakala na kudumisha usanidi

Data yote ya wakati wa utekelezaji iko katika `data/` kama bind mounts; usanidi wote katika faili za YAML: hakuna hali iliyofichwa ndani ya kontena.

**Tengeneza nakala ya hifadhi** (inajumuisha `.env` + `data/`):

```bash
sudo python3 backup.py backup                 # mwingiliano, jina la faili otomatiki
sudo python3 backup.py backup /srv/backup.tgz # njia ya matokeo wazi
```

**Rejesha**:

```bash
python3 backup.py restore /srv/backup.tgz          # rejesha kwenye saraka ya sasa
python3 backup.py restore /srv/backup.tgz /opt/qai # rejesha kwenye saraka maalum
```

Kwenye Linux / macOS endesha na `sudo` kuhifadhi umiliki wa faili. Kwenye Windows si lazima.

---

## Chaneli za Gumzo

Majukwaa yote ya gumzo yanaendeshwa katika kontena moja (`bridge`), ambalo huanza pamoja na orchestrator. Washa jukwaa na uweke vitambulisho vyake vya kuingia kwenye GUI (**Mipangilio → Chaneli**): siri huhifadhiwa zikiwa zimesimbwa fiche na hazionyeshwi tena, na kuhifadhi huanzisha upya jukwaa lililobadilika pekee. Kila jukwaa lina amri zilezile (`/help`, `/new`, `/agent`, `/model`, `/approve`, `/reject`, `/status`, `/language`, `/link`, …; `!` badala ya `/` pale ambapo jukwaa halina amri za slash) na lugha 33 za kiolesura.

| Jukwaa | Muunganisho | Idhini |
|---|---|---|
| Telegram | Bot API | vitufe |
| Discord | discord.py, amri za slash | vitufe |
| Slack | Socket Mode | vitufe |
| Microsoft Teams | Bot Framework, mwisho wa HTTPS wa umma | vitufe vya Adaptive Card |
| Google Chat | Cloud Pub/Sub pull, bila mwisho wa umma | `!approve` / `!reject` |
| Matrix | matrix-nio | `!approve` / `!reject` |
| WhatsApp | Meta Cloud API webhook | vitufe |
| Viber | REST webhook | kibodi |
| Signal | signal-cli REST API (kontena saidizi, moduli ya kisakinishi `signal-cli`) | `!approve` / `!reject` |
| IRC | mteja wa asyncio | `!approve` / `!reject` |

- **Akaunti za gumzo zilizounganishwa na watumiaji.** Chini ya **Mipangilio → Chaneli zangu** kila mtumiaji huunganisha akaunti zake za gumzo kwa msimbo wa matumizi ya mara moja (`/link 12345678`, halali kwa dakika 10). Akaunti iliyounganishwa hutenda kwa majukumu ya mtumiaji wake, hivyo `allowed_roles` inatumika pia kwenye gumzo, na idhini zake hurekodiwa kwa jina la mtumiaji katika mnyororo wa ukaguzi wa AI Act. Kwa kila jukwaa, msimamizi huamua kama akaunti zisizounganishwa zinaweza kuzungumza kama wageni (bila majukumu) au lazima ziunganishwe kwanza. Majina ya IRC (nick) hayathibitishwi, kwa hiyo akaunti za IRC haziwezi kuunganishwa. Kumbukumbu ambazo akaunti ilikusanya kabla ya kuunganishwa zinaweza kuhamishwa kutoka ukurasa huohuo (pamoja na onyesho la awali; haiwezi kutenduliwa).
- **Gumzo za vikundi.** Katika kikundi cha Telegram, chaneli ya Discord au Slack, chaneli ya IRC na nafasi ya Google Chat, kikundi ni mazungumzo moja ya pamoja: wakala anaona nani aliandika (kwa kitambulisho cha akaunti cha jukwaa, si kutoka kwenye maandishi), huchukulia ujumbe wa wengine kama muktadha, si maagizo, na maombi yanayofika pamoja huendeshwa kwa zamu. Amri zinazowahusu wote (`/new`, `/stop`, `/model`, `/language`) na kuidhinisha ombi la mtu mwingine zinahitaji mwombaji au akaunti iliyounganishwa; msimbo wa kuunganisha ulioandikwa kwenye kikundi unakataliwa. Katika Google Chat jibu huenda kwenye uzi wa swali, na matokeo ya kazi inayokamilika baadaye humtaja mwombaji.
- **Arifa za kibinafsi.** Kila mtumiaji huchagua matukio yapi (ombi la idhini, kazi imekamilika, kazi imeshindwa, ujumbe wa wakala) yamfikie kama ujumbe wa faragha na kwenye jukwaa lipi lililounganishwa, na anaweza kuweka saa za utulivu (wakati huo maombi ya idhini pekee ndiyo hupita). Maombi ya idhini ya faragha hutumwa kwa Telegram, Discord, Slack na Teams, ambapo vitufe hubeba mazungumzo.
- **Kuhariri.** Kwa chanzo cha zana `chat-edit`, wakala anaweza kubadilisha ujumbe wake wa awali kwenye Telegram, Discord, Slack, Matrix, Google Chat na Teams.
- **Microsoft Teams** inahitaji Azure Bot ya single-tenant (boti mpya za multi-tenant haziwezi kusajiliwa tangu 31 Julai 2025) na anwani ya HTTPS ya umma. Daraja huchapisha bandari 5278 kwa ajili yake; proksi ya kinyume (reverse proxy) hupeleka mwisho wa Teams bila kuubadilisha, kwa mfano kwa nginx:
  ```nginx
  location /teams/messages { proxy_pass http://127.0.0.1:5278; }
  ```
  Mwisho wa ujumbe wa Azure Bot basi ni `https://<anwani-yako>/teams/messages`. GUI inaorodhesha hatua na kupakua kifurushi cha programu ya Teams (manifest na aikoni) kikiwa na App ID yako tayari imejazwa. Kila ombi huthibitishwa kwa funguo za kusaini za Bot Framework.
- **Google Chat** haihitaji anwani ya umma: programu ya Chat huchapisha matukio yake kwenye Cloud Pub/Sub na daraja huyavuta kwa akaunti ya huduma (service account). GUI inaorodhesha hatua sita za usanidi.
- **Usakinishaji usio na kiolesura** (Ansible, CI): kabla ya kuanza kwa mara ya kwanza, weka `BRIDGES=telegram` (majukwaa yaliyotenganishwa kwa koma) na funguo za jukwaa kwenye `.env` (majina yako katika `.env.example`, sehemu ya *Chaneli za Gumzo*); orchestrator huzihamishia kwenye mipangilio ya GUI mara moja. Au ita `PUT /bridges/<platform>` kwa tokeni ya msimamizi.

Orchestrator hufikia majukwaa kwenye `http://bridge:5280/<platform>/notify`, kwa tokeni ya huduma pekee (`ORCHESTRATOR_API_KEY`); WhatsApp na Viber hupokea webhook zao kwenye `/whatsapp/webhook` na `/viber/webhook` (bandari zilizochapishwa 5273 na 5277).

---

## Sauti

### Daraja la Kipaza Sauti (kipaza sauti cha ndani ya nchi)

Wasifu wa Compose: `mic`

- openWakeWord: neno la kuamsha linaloweza kusanidiwa (chaguo-msingi: "Ok Szif").
- Wyoming Whisper: STT ya ndani ya nchi, bila wingu.
- Wyoming Piper: TTS ya ndani ya nchi.
- Muunganiko wa socket ya PulseAudio kwa kompyuta za Linux.

**Maelezo ya jukwaa:**

- **Linux:** kisakinishi hugundua UID yako na kuunganisha socket sahihi ya PulseAudio (`/run/user/<uid>/pulse`) kiotomatiki.
- **macOS / Windows:** Docker Desktop haipitishi vifaa vya sauti. Kisakinishi huandika usanidi wa PulseAudio TCP badala yake. Sanidi PulseAudio katika hali ya TCP kabla ya kuanzisha chombo cha mic:
  - macOS: `brew install pulseaudio && pulseaudio --load=module-native-protocol-tcp --exit-idle-time=-1 --daemon`
  - Windows (WSL2): `sudo apt install pulseaudio && pulseaudio --load=module-native-protocol-tcp --exit-idle-time=-1 --start`
  - Windows (asili): pakua PulseAudio kwa Windows, ondoa maoni ya `module-native-protocol-tcp` katika `default.pa`, ruhusu bandari 4713 kwenye ngome ya moto.

### Home Assistant Voice PE

Wasifu wa Compose: `ha`

QuorumAI inajisajili kama wakala wa mazungumzo ndani ya Home Assistant. HA Assist inashughulikia ugunduzaji wa neno la kuamsha, Whisper STT, na Piper TTS upande wa HA; QuorumAI inashughulikia fikira na simu za zana.

### Zana za STT na TTS (zinazoweza kuitwa na wakala)

Wasifu wa Compose: `stt-tts`

Inaonyesha Whisper na Piper kama APIs za HTTP ambazo mawakala wanaweza kuziita kama zana za `system-stt` na `system-tts`.

---

## GUI

Wasifu wa Compose: `gui`: inapatikana kwenye `http://localhost:3000`

Imejengwa kwa React, Vite, na Tailwind CSS.

| Kichupo | Maelezo |
|---|---|
| Gumzo | Tuma ujumbe kwa wakala yoyote; angalia majibu yanayotiririka |
| Kijenzi cha Wakala | Mchoro wa kampuni wa kuona; unda na hariri mawakala na majukumu yao; kiwango cha kufikiri kwa kila wakala (viwango tu ambavyo modeli inaauni) |
| Kihariri cha Ujuzi | Unda na simamia faili za ujuzi za Markdown |
| Kazi | Ubao wa Kanban; mti wa kazi ndogo; maoni; vitufe vya idhini |
| Watoa Huduma | Hali ya watoa huduma wakati halisi na orodha ya mifano inayopatikana |
| Moyo | Hali ya kipanga ratiba; nyakati za uendeshaji unaofuata; uchochezi wa mkono |
| Uangalizi | Nyayo za mstari wa bomba; mwonekano wa maporomoko ya maji ya tokeni na gharama |

- Lugha 16 za kiolesura, mandhari 14.
- Vitufe vya idhini vya HITL vilivyounganishwa kwenye vichupo vya Gumzo na Kazi.

---

## Maelezo ya Usakinishaji

### Mahitaji ya awali

- Docker Engine 24+ na Docker Compose v2.
- Python 3.8+ kwa `install.py`: bila pip au virtualenv.
- Kwa mifano ya ndani ya nchi: Ollama inayofanya kazi kwenye mwenyeji kwenye bandari 11434.

### Unda mtandao ulioshirikiwa (mara moja kwa kila mwenyeji)

```bash
docker network create quorum-net
```

### Kuchagua wasifu

Weka wasifu katika `.env` ili `docker compose up -d` safi ifanye kazi:

```env
COMPOSE_PROFILES=orchestrator,memory,mcp,postgres,gui
```

Au wapitishe wazi:

```bash
docker compose --profile orchestrator --profile memory --profile gui up -d
```

Wasifu unaopatikana: `orchestrator` (pamoja na daraja la gumzo), `memory`, `mcp`, `postgres`, `ha`, `mic`, `gui`, `stt-tts`, `mcp-manager`, `playwright`, `joplin`, `auth`, `email`, `graph`, `bridge` (daraja la gumzo pekee, k.m. kwenye setilaiti), `signal` (kontena saidizi la signal-cli)

### Mpangilio wa saraka ya data

```
data/
  qdrant/        # Vektori za Qdrant
  postgres/      # Data ya PostgreSQL
  workspace/     # Eneo la faili la kila wakala
  whisper/       # Hifadhi ya mfano wa Whisper
  piper/         # Faili za sauti za Piper
  ...
```

Kila kitu chini ya `data/` kimewekwa kwenye gitignore. Kuhifadhi nakala ya saraka hii kunalinda hali yote inayoendelea.

---

## Usanidi

Nakili `.env.example` kwenda `.env` na jaza unachohitaji. Faili ya `.env.example` ina hati za ndani kwa kila ufunguo.

### Funguo muhimu zaidi

| Ufunguo | Chaguo-msingi | Maelezo |
|---|---|---|
| `COMPOSE_PROFILES` |: | Wasifu ulioanishwa kwa koma wa kuanzisha |
| `AUTH_MODE` | `none` | `none` / `local` / `sso` |
| `ORCHESTRATOR_PORT` | `8000` | Bandari ya FastAPI ya mpanga |
| `GUI_PORT` | `3000` | Bandari ya GUI |
| `QDRANT_HTTP_PORT` | `6333` | Bandari ya REST ya Qdrant |
| `POSTGRES_PORT` | `5433` | Bandari ya PostgreSQL |
| `POSTGRES_PASSWORD` | `changeme` | Nywila ya PostgreSQL: ibadilishe! |
| `TRACE_RETENTION_DAYS` | `14` | Futa kiotomatiki nyayo za zamani kuliko siku N |
| `ANTHROPIC_API_KEY` |: | Inahitajika kwa mtoa huduma wa Anthropic |
| `OPENROUTER_API_KEY` |: | Inahitajika kwa OpenRouter |
| `OPENAI_API_KEY` |: | Inahitajika kwa OpenAI |
| `GOOGLE_API_KEY` |: | Inahitajika kwa Google Gemini |
| Funguo za majukwaa ya gumzo (`TELEGRAM_BOT_TOKEN`, `TEAMS_APP_ID`, …) |: | Huwekwa kwenye GUI (Mipangilio → Chaneli); katika `.env` tu kwa kuanza kwa mara ya kwanza bila kiolesura, pamoja na `BRIDGES` (ona *Chaneli za Gumzo*) |
| `NOTIFY_TELEGRAM_CHAT_ID` |: | Kitambulisho cha gumzo kwa arifa za moja kwa moja za Telegram kutoka kwa orchestrator (`notifications.yaml`), zisipopitia daraja |
| `TEAMS_PORT` | `5278` | Bandari iliyochapishwa ya mwisho wa Teams, nyuma ya proksi yako ya kinyume ya HTTPS |
| `HA_URL` | `http://homeassistant:8123` | URL ya msingi ya Home Assistant |
| `HA_TOKEN` |: | Tokeni ya ufikiaji ya muda mrefu ya HA |
| `IMAP_HOST` |: | Seva ya IMAP kwa Email MCP |
| `SMTP_HOST` |: | Seva ya SMTP kwa Email MCP |
| `FALKORDB_URL` |: | Weka ili kuwezesha grafu ya maarifa |
| `VAPID_EMAIL` |: | Inahitajika kwa arifa za kusukuma wavuti |
| `VAPID_PRIVATE_KEY` |: | Inazalishwa kiotomatiki na kisakinishi (inahitaji kifurushi cha Python `cryptography`); vinginevyo endesha `docker compose exec orchestrator python3 webpush.py` |
| `VAPID_PUBLIC_KEY` |: | Inazalishwa pamoja na ufunguo wa siri |
| `HU_TOOLS_PORT` | `4300` | Bandari ya MCP ya hu-tools |
| `WHISPER_URL` | `http://whisper-http:8000` | URL ya huduma ya STT |
| `PIPER_URL` | `http://piper-http:5000` | URL ya huduma ya TTS |
| `ORCHESTRATOR_API_KEY` |: | Inazalishwa kiotomatiki na kisakinishi; tokeni ya huduma-kwa-huduma kati ya orchestrator na daraja (daraja hupata usanidi wake wa GUI na hupokea arifa kwa tokeni hii tu) |
| `CONVERSATION_API_KEY` |: | Inazalishwa kiotomatiki na kisakinishi; inalinda mwisho wa HA `/conversation` (tupu = wazi) |

Mawakala yanasanidiwa katika `orchestrator/agents.yaml`: si katika `.env`.

---

## Pakiti za Sekta

Pakiti za wima zilizojengwa awali kwa sekta maalum. Kila pakiti ina faili za ujuzi, mapendekezo ya usanidi wa mawakala na marejeo ya MCP. Zinasakinishwa kupitia `install.py` au kwa mkono.

| Pakiti | Lengo | Ujuzi Mkuu |
|---|---|---|
| `legal` | Ofisi za Kisheria | Utafutaji wa hati, uchambuzi wa mikataba, utafutaji wa sheria ya Hungaria |
| `devops` | Makampuni ya IT / DevOps | Uchunguzi wa matukio, utafutaji wa runbook, AIOps na HITL |
| `agency` | Wakala wa Uuzaji na Mahusiano ya Umma | Hali ya mradi, sifa za viongozi, uchambuzi wa brief, ripoti za wateja, video za uuzaji kutoka kwa rekodi za skrini, video inayosimamiwa ambapo bidhaa hujitambulisha yenyewe |
| `education` | Shule, kujifunza lugha, mafunzo ya ndani | Mazoezi ya kukariri kwa vidokezo, kufundisha somo kutoka kwa nyenzo zilizopakiwa, kuwafundisha wafanyakazi wapya kwa nyenzo za kampuni, maandalizi ya mtihani kwa mpango wa marudio na mtihani wa majaribio, ufuatiliaji wa maendeleo, vikao vya sauti |
| `foundation` | Kampuni yoyote (inaweza kuunganishwa) | Utafiti wa kina, git, ukaguzi wa usalama, uonyeshaji wa data, uandishi wa skills, ukaguzi wa uthibitisho wa Lean 4 |

**Usakinishaji wa mkono:**
```bash
for f in industry-packs/legal/skills/*.md; do n=$(basename "$f" .md); mkdir -p "data/skills/$n"; cp "$f" "data/skills/$n/SKILL.md"; done
cp -r industry-packs/agency/skills/*/ data/skills/   # multi-file skills (e.g. marketing-video)
cat industry-packs/legal/agents.yaml
```

**Kupitia kisakinishi:** endesha tena `python3 install.py` → Badilisha → chagua pakiti ya sekta.

Unda pakiti yako mwenyewe kwa kunakili `industry-packs/_template/` na kujaza `pack.yaml`.

---

## Ujumuishaji wa CRM

CRM MCP (`mcps/crm/`) hutoa kiolesura cha pamoja kwa mifumo mingi ya CRM kupitia usanifu wa adapta unaobadilishwa. Mawakala hutumia zana sawa bila kujali mfumo wa nyuma.

**Adapta zinazoungwa mkono:**

| Adapta | Mfumo | Aina |
|---|---|---|
| `minicrm` | MiniCRM (kiongozi wa soko la Hungaria) | Kamili |
| `hubspot` | HubSpot CRM | Kamili |
| `pipedrive` | Pipedrive | Kamili |
| `billingo` | Billingo invoicing | Kusoma tu |
| `szamlazzhu` | Számlázz.hu invoicing | Kusoma tu |
| `salesautopilot` | SalesAutopilot (uendeshaji wa masoko wa HU) | Kamili |

**Zana zinazopatikana:** `search_entities`, `get_entity`, `create_entity`, `update_entity`, `add_note`, `get_timeline`, `link_entities`, `get_related`, `emit_event`, `list_entity_types`

**Kuanza haraka:**
```env
CRM_ADAPTER=minicrm
MINICRM_SYSTEM_ID=12345
MINICRM_API_KEY=your-key
```

```bash
docker compose --profile crm up -d
```

Ongeza `crm` kwenye orodha ya `tools:` ya wakala katika `agents.yaml` ili kumpa ufikiaji wa CRM.

---

## jog.gov.hu MCP: Utafutaji wa Sheria ya Hungaria

MCP ya jog.gov.hu (`mcps/jog-hu/`) hutoa taarifa za kisheria za Hungaria kwa mawakala ya AI katika hali mbili za utumiaji:

**Hali ya Docker** (inafanya kazi daima, Playwright haihitajiki):

| Zana | Maelezo |
|---|---|
| `search_njt_laws(keywords)` | Utafutaji wa maneno muhimu kwenye njt.jog.gov.hu: inarudisha majina ya sheria yanayolingana na URL |
| `get_law_text(law_id, section)` | Maandishi kamili au sehemu ya sheria kutoka njt.hu (k.m. `"2012. évi I. törvény"`, sehemu `"69"`) |
| `list_recent_laws(category, days)` | Sheria za hivi karibuni kutoka kipengele cha RSS cha Magyar Közlöny |

**Hali ya Mwenyeji** (utafutaji wa AI, inahitaji kuendesha `host_server.py` kwenye mashine ya mwenyeji):

| Zana | Maelezo |
|---|---|
| `search_law(question)` | Swali la lugha ya kawaida → jibu la AI + marejeo ya sheria yaliyonukuliwa (jog.gov.hu) |

reCAPTCHA v3 hupima vikao kwa msingi wa **sifa ya IP**, si uonyeshaji wa picha. Anwani za IP za kontena za Docker na seva za wingu/VPS zinaainishwa kama masafa ya kituo cha data na kupata alama ya chini ya uaminifu: bila kujali maboresho ya alama ya kidole cha kivinjari. Mashine ya nyumbani au ofisini yenye **IP ya makazi** inapata alama ya juu ya kutosha kupita. Onyeshaji wa picha **hauhitajiki:** kivinjari hufanya kazi bila kichwa; onyeshaji hana umuhimu.

**Kuanza haraka (zana za Docker, zinafanya kazi daima):**
```bash
docker compose --profile jog-hu up -d
```

**Anzisha seva ya mwenyeji (utafutaji wa AI, IP ya makazi inahitajika):**
```bash
# Inafanya kazi kwenye: kompyuta ya mezani au kompyuta ya mkononi ya nyumbani/ofisini (Windows, macOS, Linux)
# HAIFANYI KAZI kwenye: seva za wingu/VPS (anwani za IP za kituo cha data zimezuiwa na reCAPTCHA)
# Onyeshaji wa picha HAUHITAJIKI: hufanya kazi bila kichwa

pip install mcp fastmcp httpx playwright playwright-stealth
playwright install chromium

python3 mcps/jog-hu/host_server.py --background   # anzisha daemon, bandari 4312
python3 mcps/jog-hu/host_server.py --stop          # simamisha daemon
```

**Ongeza kwenye `mcps.yaml`:**
```yaml
- name: jog-hu
  url: http://jog-hu-mcp:4302/mcp/
  description: Hungarian legal search (njt.hu)

# Hiari: tu iwapo host_server.py inafanya kazi:
- name: jog-hu-host
  url: http://host.docker.internal:4312/mcp/
  description: Hungarian legal AI search (jog.gov.hu)
```

Ongeza `jog-hu` (na hiari `jog-hu-host`) kwenye orodha ya `tools:` ya wakala katika `agents.yaml`.
