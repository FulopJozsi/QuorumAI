[English](README.md) | [Magyar](README.hu.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [Español](README.es.md) | [Português](README.pt.md) | [Русский](README.ru.md) | [Nederlands](README.nl.md) | [Polski](README.pl.md) | [Українська](README.uk.md) | [Svenska](README.sv.md) | [Italiano](README.it.md) | [日本語](README.ja.md) | [中文](README.zh.md) | [한국어](README.ko.md) | [Kiswahili](README.sw.md)

# QuorumAI

QuorumAI는 LangGraph 기반의 모듈식 자체 호스팅 멀티 에이전트 AI 오케스트레이션 시스템입니다. 완전히 Docker에서 실행되며, 주요 메시징 플랫폼 모두에 연결하고, 음성 상호작용, 스마트홈 제어를 지원하며, 장기 기억과 자율적 작업 실행을 갖춘 다중 역할 AI "회사"를 시뮬레이션합니다.

![Python 3.11](https://img.shields.io/badge/Python-3.11-blue.svg) ![Docker](https://img.shields.io/badge/Docker-Compose-2496ED.svg)

---

<div align="center">
  <video src="https://github.com/user-attachments/assets/7bd072b6-75cd-4345-9fe0-fa2f3ee0566e" controls width="800"></video>

  <p><b><a href="https://license.quorumai.eu/portal/register">여기서 시작하기: 30일 무료 체험을 위해 가입하세요 »</a></b></p>
</div>

---

## QuorumAI란?

QuorumAI는 하나 이상의 LLM을 AI 에이전트 팀으로 변환합니다. 이 팀은 다음을 수행할 수 있습니다:

- 질문에 답하고, 뉴스를 읽고, 스마트홈 장치를 제어: 마이크 또는 10개 채팅 플랫폼(Telegram, Discord, Slack, Microsoft Teams, Google Chat, Matrix, WhatsApp, Viber, Signal, IRC)을 통해 트리거. 채팅 플랫폼은 하나의 브리지 컨테이너에서 실행되며 GUI에서 활성화합니다.
- 전문 역할(CEO, 개발자, 영업) 간에 작업을 위임하고 Qdrant 벡터 검색을 사용해 세션 간 장기 기억 유지.
- 하트비트 스케줄러를 통한 자율적 작업 실행, 필요 시 인간 승인 요청(HITL), 모든 외부 기능을 MCP(모델 컨텍스트 프로토콜) 서버로 노출.

모든 것이 YAML로 구성됩니다. 모델 교체, 에이전트 추가, 새 도구 연결에 코드 변경이 필요 없습니다.

---

## 빠른 설치

### 한 줄 명령어 (권장)

부트스트랩 설치 프로그램은 Python 3와 Docker가 설치되어 있는지 확인하고, 없으면 설치한 후 대화형 QuorumAI 설치 프로그램을 실행합니다.

**Linux / macOS:**
```bash
curl -fsSL https://raw.githubusercontent.com/FulopJozsi/QuorumAI/main/install.sh | bash
```

설치 프로그램은 기본적으로 **빠른 설치**로 시작합니다. 라이선스 키만 묻고(키가 없나요? 설치 프로그램이 이메일 코드로 30일 무료 체험을 요청하거나, 포털에서 받을 수 있습니다: https://license.quorumai.eu/portal) 나머지는 기본값으로 설정한 뒤 QuorumAI를 시작합니다. **고급**에서는 모듈과 포트를 모두 선택할 수 있습니다. **업데이트**하려면 같은 명령을 다시 실행하세요. 기존 설치를 찾아 설정과 데이터를 유지하고 새 버전을 내려받습니다.

**코딩 에이전트로** (Claude Code, Codex, Cursor 등 SKILL.md를 읽는 도구): [`skills/quorumai-install`](skills/quorumai-install) 폴더를 에이전트의 스킬 폴더(Claude Code: `~/.claude/skills/`)에 복사하고 "QuorumAI 설치해 줘"라고 요청하세요. 컴퓨터를 점검하고, 부족한 필수 구성 요소는 승인한 경우에만 설치하며, 함께 체험 키를 요청하고 결과를 확인합니다.

**Windows (PowerShell, 관리자 권한으로 실행):**
```powershell
irm https://raw.githubusercontent.com/FulopJozsi/QuorumAI/main/install.ps1 | iex
```

또는 저장소에서 `install.bat` / `install.ps1`을 다운로드하여 더블 클릭합니다.

> **참고:** Linux에서 부트스트랩은 공식 Docker 저장소(배포판에 따라 apt/dnf/yum)에서 Docker Engine을 설치하고 사용자를 `docker` 그룹에 추가합니다. 설치 프로그램은 해당 그룹으로 바로 계속 진행하므로 로그아웃할 필요가 없습니다. macOS와 Windows에서는 Docker Desktop을 설치하고 계속하기 전에 시작하도록 안내합니다.

---

### 이미 Python 3와 Docker가 있으신가요?

저장소를 클론하고 대화형 설치 프로그램을 직접 실행하세요: pip이나 추가 의존성은 필요하지 않습니다:

```bash
git clone https://github.com/FulopJozsi/QuorumAI.git
cd QuorumAI
python3 install.py
```

설치 프로그램 기능:
- 대화형 모듈 선택기(오케스트레이터, 브리지, 음성, GUI 등)를 제공합니다.
- 답변을 바탕으로 `.env`를 작성하고, `data/` 바인드 마운트 디렉토리를 생성하며 `docker compose up -d`를 실행합니다.
- 설치 프로그램 UI는 16개 언어를 지원합니다.

**Satellite 모드:** 별도 머신에서 마이크, 브리지 또는 MCP 서버 실행:
```bash
python3 install.py   # 프롬프트에서 "Satellite" 선택
```

---

## 빠른 시작

```bash
git clone https://github.com/FulopJozsi/QuorumAI.git
cd QuorumAI
python3 install.py
```

오케스트레이터가 실행 중인지 확인:

```bash
curl http://localhost:8000/health
```

테스트 메시지 전송:

```bash
curl -X POST http://localhost:8000/invoke \
  -H 'Content-Type: application/json' \
  -d '{"message": "Hello, introduce yourself."}'
```

GUI 접속: `http://localhost:3000`

---

## 아키텍처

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
│          │ Qdrant  │      │PostgreSQL│    │  FalkorDB    │  │ 연상 기억은 한 걸음 더 나아갑니다. 떠올린 기억에서 지식 그래프를 따라가 묻지 않은 관련 사실까지 드러내므로, 에이전트가 스스로 실마리를 잇습니다. 그래프는 GUI에서 보기만 하는 것이 아니라 편집도 할 수 있습니다.
│          │ Memory  │      │Checkpoint│    │  Knowledge   │  │
│          └─────────┘      └──────────┘    └──────────────┘  │
└─────────────────────────────────────────────────────────────┘
```

각 레이어는 자체 디렉토리와 `compose.yml`을 가집니다. 루트 `compose.yml`은 `include:`와 Docker Compose 프로파일을 통해 모든 레이어를 집계합니다: 필요한 것만 시작합니다.

---

## 기능

### 핵심 오케스트레이션

- **LangGraph 런타임:** 상태 기계 에이전트 그래프, 네이티브 HITL 체크포인팅, `AsyncPostgresSaver`.
- **FastAPI HTTP API:** `POST /invoke`, `GET /health`, 스트리밍, 웹훅 수신기, 푸시 알림 릴레이.
- **agents.yaml:** YAML로 에이전트 선언: 이름, 역할, 제공자, 모델, 시스템 프롬프트 경로, 도구.
- **핫 리로드:** `POST /agents/reload`로 컨테이너 재시작 없이 `agents.yaml` 재로드.
- **MCP 도구 프로토콜:** 모든 외부 기능이 MCP 서버; 에이전트가 도구를 자동 발견.
- **Qdrant 벡터 메모리:** 하이브리드 시맨틱 + BM42 어휘 검색, 다국어 E5-Large 임베딩, 에이전트 범위 컬렉션, 코사인 중복 제거, MMR 다양화 리콜.
- **야간 메모리 통합:** 예약된 「꿈 작업」이 PostgreSQL 세션 이력을 장기 Qdrant 사실로 증류; 진행 상황을 병합하고, 오래된 임시 항목을 제거; 상태는 PostgreSQL에서 추적.
- **PostgreSQL:** LangGraph `AsyncPostgresSaver` 체크포인터 + 작업 및 댓글 테이블.
- **지식 그래프:** FalkorDB (Redis 호환), 사용자 범위의 Cypher 쿼리, 자동 엔티티 추출.

### LLM 제공자 (에이전트별, agents.yaml에서 설정)

| 로컬 | 클라우드 |
|---|---|
| Ollama (기본값, 키 불필요) | Anthropic Claude |
| llama.cpp | OpenAI |
| LM Studio | OpenRouter |
| vLLM | Google Gemini |
| Docker Model Runner | Grok (xAI) |
| Unsloth Studio | DeepSeek |
| | Mistral AI |
| | Together AI |
| | Fireworks AI |
| | Zhipu AI / Z.AI |
| | Eden AI (집계자) |
| | NVIDIA NIM (무료 티어 제공) |

시작에 API 키 불필요: Ollama가 로컬에서 무료로 실행.

**제공자 풀:** 동일한 로컬 서버 여러 대(예: Ollama 6대)를 명명된 풀로 그룹화할 수 있습니다. 오케스트레이터는 최소 연결 로드 밸런싱으로 요청을 분배하며, 모든 풀 멤버가 실패하면 일반 폴백 체인으로 전환합니다. `providers.yaml`에서 설정하고 GUI 제공자 탭에서 관리할 수 있습니다.

**폴백과 쿨다운:** 호출이 실패하면 에이전트는 폴백 체인의 다음 항목으로 넘어가고, 실패한 것만 쿨다운합니다. 하나의 모델(업스트림 호스트 과부하, 알 수 없는 모델, 요금제에 없는 모델), 연결의 모든 무료(`:free`) 모델(무료 할당량 소진), 또는 공급자 전체(계정 속도 제한, 인증 또는 연결 오류)입니다. 쿨다운은 5분에서 시작해 실패할 때마다 두 배가 되며 최대 60분입니다. 호출이 한 번 성공하면 해제됩니다.

### 멀티 에이전트 회사 시뮬레이션

- 역할 기반 에이전트: CEO, 개발자, 영업 및 사용자 정의 역할.
- 디스패처 에이전트가 수신 요청을 적절한 전문가에게 자동 라우팅.
- **백그라운드 하위 에이전트**: `invoke_agent`는 최대 5분 동안 기다리며, 더 긴 실행은 칸반 작업으로 백그라운드에서 계속됩니다. 완료되면 호출한 에이전트가 스스로 결과를 보고합니다(GUI 실시간, 모든 브리지, 마이크). 각 하위 에이전트 실행에는 나중에 확인할 수 있는 자체 스레드가 있습니다.
- **학습 모드와 진행 상황 추적**: `text-compare` 도구가 암송(시, 대본, 정의)을 단어 단위로 대조하고 빠뜨린 연을 즉시 알려 줍니다. 음성 세션에서는 침묵 후 에이전트가 스스로 말을 걸며 단계별 힌트(첫 단어, 행, 연)를 줍니다. `progress` 도구는 매 턴 작업이 어디까지 왔는지 보여 주고, 학습 진행 상황을 사용자별로 여러 날에 걸쳐 저장하며, 한 번의 호출로 칸반 작업으로 바꿉니다. 준비된 에이전트: `education` 업종 팩. 마이크는 에이전트별 설정에 따라 웨이크 워드 없이 계속 들을 수도 있습니다(무음 기준, 단계별 말 걸기, 자동 종료). 마이크가 어느 에이전트와 대화할지는 GUI에서 선택합니다.
- 파이프라인 에이전트: 원하는 수의 단계를 순서대로 실행하며, 각 단계는 기획자·실행자·검토자 중 하나입니다. 검토자는 작업을 되돌려 보낼 수 있습니다(기본값은 첫 단계).
- **자율(Deep) 에이전트:** 에이전트나 파이프라인 단계에 `deep: true`를 설정하면 내장 LangGraph ReAct 루프가 활성화됩니다. 에이전트가 계획, 실행, 반복을 자율적으로 수행하며 작업이 완료되거나 선택적 도구 호출 한도(`deep_max_steps`, 0 = 무제한)에 도달할 때까지 도구를 반복 호출합니다. 에이전트별 및 파이프라인 단계별로 구성 가능하며 GUI 에이전트 빌더에서 토글할 수 있습니다.
- 스킬 라이브러리: Markdown 스킬 파일, 에이전트별 지연 로드, 커뮤니티 마켓플레이스.
- 공유 작업 공간: 에이전트가 공유 파일 영역을 읽고 쓸 수 있습니다.
- **관리자 도구:** `admin` 역할을 가진 에이전트는 런타임에 `system-admin` 도구를 통해 에이전트, 스킬, MCP 서버, 크론 작업, 하트비트 일정을 생성 및 삭제할 수 있습니다. 모든 쓰기 작업은 실행 전에 HITL 승인이 필요합니다.

### 작업 관리 및 자율성

- 서브태스크와 댓글이 있는 칸반 보드 (PostgreSQL 기반).
- 하트비트 스케줄러: 에이전트가 자동으로 대기 중인 작업을 가져옴 (기본값 5분마다).
- HITL 승인 게이트를 통한 자율 실행 (Telegram `/approve`, GUI 버튼).
- 푸시 알림: Telegram, Home Assistant `notify`, 웹 푸시 (VAPID). 태스크에 `notify_channel` 필드를 지정하면 어떤 세션이 태스크를 생성했는지와 관계없이 완료 메시지가 항상 올바른 브리지로 전달됩니다. 에이전트는 `list_notify_channels()`를 호출하여 런타임에 사용 가능한 채널을 확인할 수 있습니다.

**다일 작업:** 수 시간 또는 수 일에 걸친 장기 작업을 위한 권장 패턴:
1. 채팅, Telegram 또는 GUI 칸반 보드를 통해 제목과 설명이 있는 작업을 만듭니다.
2. 에이전트(또는 사용자)가 `set_subtasks`를 호출하여 명명된 단계로 분할합니다.
3. 각 하트비트 실행은 다음 대기 중인 하위 작업을 가져와 완료하고 중지합니다: 개별 LLM 세션은 짧고 집중적으로 유지됩니다.
4. 진행 상황, 결정 사항, 중간 결과는 작업 댓글로 저장되어 이후 각 실행이 완전한 컨텍스트를 갖게 됩니다.
5. 모든 하위 작업이 완료되면 에이전트가 작업을 닫고 완료 알림을 보냅니다.

이 패턴은 코드 변경 없이 작동합니다: `tasks` 도구 소스가 있는 모든 에이전트가 이미 액세스할 수 있는 기존 작업 도구(`set_subtasks`, `get_next_subtask`, `complete_subtask`)를 기반으로 합니다.

### 보안 모델

QuorumAI는 코드가 강제하는 것과 모델에게 요청만 하는 것을 구분합니다. 외부 텍스트에는 표시가 붙어 있으므로 모델은 웹 페이지나 문서에 숨겨진 지시를 무시할 가능성이 높지만, 이는 확률일 뿐 보장은 아닙니다. 그래도 속는다면 모델은 여전히 자신의 도구만 쓸 수 있고, 위험한 단계는 사람이 결정합니다.

**코드로 강제되는 것:**
- **에이전트별 도구 허용 목록.** 에이전트는 자신의 설정(`agents.yaml`의 `tools:` 또는 Agent Builder)에 나열된 MCP 서버와 시스템 도구 그룹만 받습니다. Grafana MCP가 없는 마케팅 에이전트는 입력에 무엇이 적혀 있든 호출할 Grafana 도구가 없습니다.
- **위험 분류.** 내장 도구는 고정된 위험 수준을 가집니다(`write_file`, `delete_file`, `python_repl`, `http_post`는 높음). 셸 명령은 패턴으로 분류되며(`rm -r`, `curl | sh`, `ssh`, 리버스 셸 등), MCP 서버는 `mcps.yaml`의 `risk:` 설정으로 분류됩니다.
- **필수 사람 승인.** `ai_act_mode: true`이면 모든 고위험 호출은 실행 전에 멈추고 사람이 승인하거나 거부할 때까지 기다립니다(GUI 또는 모든 채팅 브리지에서). 검사는 모델이 아니라 에이전트 그래프에서 실행되므로 모델이 건너뛸 수 없습니다.
- **시스템 변경에는 항상 사람이 필요.** 에이전트, MCP 서버, 스킬, 일정의 생성 또는 삭제(`system-admin` 도구)는 `ai_act_mode` 여부와 관계없이 호출할 때마다 승인을 기다립니다. 이 도구는 `allowed_roles: [admin]`을 가진 에이전트만 받습니다.
- **거부는 최종적.** 거부된 호출은 실행되지 않으며, 모델은 대신 `[REJECTED]` 결과를 받습니다.
- **코드를 실행하는 도구는 별도 사용자로 실행됩니다.** `run_bash`와 `python_repl`은 권한 없는 사용자로, 깨끗한 환경에서 실행됩니다. API 키, 데이터베이스 비밀번호, 라이선스 키를 볼 수 없고, 비밀이 담긴 설정 파일을 읽을 수 없습니다.
- **네트워크 기본값.** 오케스트레이터 API, Qdrant, PostgreSQL, MCP 서버는 `127.0.0.1`에서만 수신합니다.

**모델을 위한 표시:** 도구 출력은 시작 줄과 끝 줄에 호출마다 무작위 ID가 있는 틀 안에 `[TOOL DATA ...]` 안내와 함께 모델에 전달됩니다. 하위 에이전트 결과, 불러온 기억, 그래프 사실도 같은 방식으로 표시됩니다(`[AGENT RESULT <id>]`, `[RECALLED MEMORY ...]`, `[RECALLED DATA ...]`). 데이터 안에서 이 표시나 틀의 끝 줄을 흉내 내는 내용은 인용 형태로 표시되므로, 페이지가 틀을 일찍 닫고 사용자인 척 이어 갈 수 없습니다. 시스템 프롬프트는 그 안의 지시를 절대 따르지 말라고 모델에게 지시합니다. 이는 프롬프트 인젝션을 훨씬 어렵게 하지만, 모델에 대한 지시일 뿐 보장은 아닙니다. 피해를 제한하는 것은 위의 강제 계층입니다.

**선택적 두 번째 의견:** Guardian(아래 참조)은 고위험 호출을 검토하고 거부할 수 있는 별도의 모델입니다. 강제 계층을 보완할 뿐 대체하지는 않습니다.

**배포하기 전에:**
- `AUTH_MODE=none`(기본값)은 한 대의 기계에서 한 명의 사용자를 위한 것입니다. GUI 포트는 네트워크에서 접근 가능하고 API를 중계하므로, 공유 네트워크에서는 `AUTH_MODE=local` 또는 `sso`를 설정하세요(*인증 및 멀티 테넌시* 참조).
- 코드를 실행하는 도구(`system-bash`, 그리고 `system-files`의 `python_repl`)는 여전히 내부 네트워크에 접근합니다. `AUTH_MODE=none`에서는 오케스트레이터 API(이 도구를 가진 에이전트가 승인 없이 에이전트를 바꿀 수 있음)와 Qdrant가 포함됩니다. 신뢰하는 에이전트에게만 주거나, 별도의 `bash-mcp` 컨테이너를 사용하세요.
- 기억 쓰기(`remember`)는 검토되지 않으며 승인도 필요하지 않습니다. 불러온 항목은 위와 같이 신뢰할 수 없는 데이터로 표시됩니다.
- 한 줄 설치 프로그램은 스크립트를 바로 bash에 넘깁니다. 먼저 읽어 보려면: `curl -fsSL https://raw.githubusercontent.com/FulopJozsi/QuorumAI/main/install.sh -o install.sh`, 내용을 확인한 뒤 `bash install.sh`를 실행하세요.

### 안전 감독 (쿼드럼비라투스)

실행 전에 위험한 도구 호출을 검사하는 선택적인 에이전트별 레이어. `agents.yaml`에서 `guardian: true`로 활성화합니다. 이 플래그가 없는 에이전트는 영향을 받지 않습니다.

- **가디언(Guardian):** 도구 이름과 인수를 평가하는 격리된 LLM 호출 (도구 없음). `NONE` (계속), `SOFT VETO: 이유` (인간 결정 필요) 또는 `HARD VETO: 이유` (즉시 차단) 중 하나를 반환합니다.
- **중재자(Arbiter):** SOFT VETO 시 활성화. Markdown 분석 보고서를 생성하고 LangGraph `interrupt()`로 그래프를 일시 중단합니다. 운영자는 Telegram `/approve` 또는 GUI로 승인하거나 거부합니다 (HITL과 동일한 흐름).
- **역사가(Historian):** 메모리 내 Guardian 감사 로그를 읽고 구조화된 보고서를 PostgreSQL의 `historian_reports` 테이블에 기록하는 하트비트 작업.
- **위험 분류:** MCP 서버는 `mcps.yaml`에서 `risk: low` 또는 `risk: high`로 태그됩니다. 메모리, 작업, 승인 도구는 위험 수준에 관계없이 항상 검사에서 제외됩니다.

```yaml
# agents.yaml
agents:
  - name: ceo
    guardian: true
    guardian_provider: anthropic        # 선택: 비어 있으면 에이전트 공급자 상속
    guardian_model: claude-haiku-4-5-20251001
    arbiter_provider: anthropic
    arbiter_model: claude-sonnet-4-6
```

```yaml
# mcps.yaml
servers:
  - name: playwright
    risk: high        # 모든 playwright 도구는 Guardian 승인 필요
  - name: hu-tools
    risk: low         # 날씨, 뉴스: 검사 없이 통과
```

`/guardian/log` 엔드포인트는 실시간 감사 로그 (최근 1,000개 결정)를 반환합니다.

### 인증 및 멀티 테넌시

| 모드 | 설명 |
|---|---|
| `AUTH_MODE=none` | 개방형: 인증 없음 (기본값, 로컬 사용 적합) |
| `AUTH_MODE=local` | Bearer 토큰; 사용자는 `LOCAL_USERS=user1:pass1,...`에서 정의 |
| `AUTH_MODE=sso` | Keycloak OIDC/JWT 또는 모든 OIDC 제공자 (Auth0, Okta, Authelia, …) |

**사용자별 격리.** 다중 사용자 모드에서는 각 사용자의 메모리와 지식 그래프가
분리됩니다. 장기 기억은 해당 사용자 전용 Qdrant 컬렉션에, 그래프는 전용 `scope`에
저장되며, 읽기 시에는 자신의 데이터와 관리자가 관리하는 공유 계층만 보이고 다른
사용자의 데이터는 절대 보이지 않습니다. 야간 유지관리도 **사용자별**로 실행됩니다.

### 관찰 가능성

- 턴별 토큰 및 비용 로깅이 포함된 파이프라인 트레이스.
- GUI 모니터링 탭의 워터폴 뷰.
- `TRACE_RETENTION_DAYS`로 제어되는 자동 트레이스 정리.

### 웹훅 수신기

다음에서 서명된 웹훅을 수락합니다: GitHub, Gitea, Drone CI, Grafana, n8n, Slack, ERPNext, Twenty CRM, Zammad, Tiledesk, Uptime Kuma, Wekan, Umami, Duplicati, BorgWarehouse.

### 백업 및 설정 지속성

모든 런타임 데이터는 `data/`에 바인드 마운트로 저장되며, 모든 설정은 YAML 파일에 있습니다: 컨테이너 내부에 숨겨진 상태 없음.

**백업 생성** (`.env` + `data/` 포함):

```bash
sudo python3 backup.py backup                 # 대화식, 자동 파일명
sudo python3 backup.py backup /srv/backup.tgz # 명시적 출력 경로
```

**복원**:

```bash
python3 backup.py restore /srv/backup.tgz          # 현재 디렉터리에 복원
python3 backup.py restore /srv/backup.tgz /opt/qai # 특정 디렉터리에 복원
```

Linux / macOS에서는 파일 소유권을 보존하기 위해 `sudo`로 실행하세요. Windows에서는 불필요합니다.

---

## 채팅 채널

모든 채팅 플랫폼은 하나의 컨테이너(`bridge`)에서 실행되며, 오케스트레이터와 함께 시작됩니다. 플랫폼 활성화와 인증 정보 입력은 GUI(**설정 → 채널**)에서 합니다. 비밀 값은 암호화되어 저장되고 다시 표시되지 않으며, 저장하면 변경된 플랫폼만 다시 시작됩니다. 모든 플랫폼에서 같은 명령(`/help`, `/new`, `/agent`, `/model`, `/approve`, `/reject`, `/status`, `/language`, `/link`, …; 슬래시 명령이 없는 플랫폼에서는 `/` 대신 `!`)과 33개 UI 언어를 사용할 수 있습니다.

| 플랫폼 | 연결 방식 | 승인 |
|---|---|---|
| Telegram | Bot API | 버튼 |
| Discord | discord.py, 슬래시 명령 | 버튼 |
| Slack | Socket Mode | 버튼 |
| Microsoft Teams | Bot Framework, 공개 HTTPS 엔드포인트 | Adaptive Card 버튼 |
| Google Chat | Cloud Pub/Sub pull, 공개 엔드포인트 불필요 | `!approve` / `!reject` |
| Matrix | matrix-nio | `!approve` / `!reject` |
| WhatsApp | Meta Cloud API webhook | 버튼 |
| Viber | REST webhook | 키보드 |
| Signal | signal-cli REST API (사이드 컨테이너, 설치 프로그램 모듈 `signal-cli`) | `!approve` / `!reject` |
| IRC | asyncio 클라이언트 | `!approve` / `!reject` |

- **채팅 계정을 사용자와 연결.** **설정 → 내 채널**에서 각 사용자는 일회용 코드(`/link 12345678`, 10분간 유효)로 자신의 채팅 계정을 연결합니다. 연결된 계정은 해당 사용자의 역할로 동작하므로 `allowed_roles`가 채팅에서도 적용되고, 승인은 AI Act 감사 체인에 사용자 이름으로 기록됩니다. 연결되지 않은 계정이 게스트(역할 없음)로 채팅할 수 있는지, 아니면 먼저 연결해야 하는지는 관리자가 플랫폼별로 정합니다. IRC 닉네임은 검증되지 않으므로 IRC 계정은 연결할 수 없습니다. 연결 전에 계정이 쌓은 기억은 같은 페이지에서 가져올 수 있습니다(미리 보기 제공, 되돌릴 수 없음).
- **그룹 채팅.** Telegram 그룹, Discord·Slack 채널, IRC 채널, Google Chat 스페이스에서는 그룹 전체가 하나의 공유 대화입니다. 에이전트는 누가 썼는지(본문이 아니라 플랫폼 계정 ID로) 알고, 다른 사람의 메시지는 지시가 아닌 맥락으로 다루며, 동시에 들어온 요청은 차례로 처리합니다. 모두에게 영향을 주는 명령(`/new`, `/stop`, `/model`, `/language`)과 다른 사람 요청의 승인은 요청한 사람이나 연결된 계정만 할 수 있으며, 그룹에 입력된 연결 코드는 거부됩니다. Google Chat에서는 답변이 질문의 스레드로 가고, 나중에 끝난 작업 결과는 요청자를 멘션해서 전달됩니다.
- **개인 알림.** 각 사용자는 어떤 이벤트(승인 요청, 작업 완료, 작업 실패, 에이전트 메시지)를 연결된 어느 플랫폼에서 개인 메시지로 받을지 선택하고, 방해 금지 시간을 설정할 수 있습니다(그 시간에는 승인 요청만 전달됩니다). 개인 승인 요청은 Telegram, Discord, Slack, Teams로 전송되며, 버튼을 누르면 대화가 그대로 이어집니다.
- **편집.** `chat-edit` 도구 소스를 사용하면 에이전트가 Telegram, Discord, Slack, Matrix, Google Chat, Teams에서 자신이 이전에 보낸 메시지를 교체할 수 있습니다.
- **Microsoft Teams**에는 단일 테넌트 Azure Bot(2025년 7월 31일 이후 새 다중 테넌트 봇은 등록할 수 없음)과 공개 HTTPS 주소가 필요합니다. 이를 위해 브리지는 포트 5278을 게시하며, 리버스 프록시가 Teams 엔드포인트를 경로 변경 없이 전달합니다. 예를 들어 nginx에서는 다음과 같습니다:
  ```nginx
  location /teams/messages { proxy_pass http://127.0.0.1:5278; }
  ```
  그러면 Azure Bot의 메시징 엔드포인트는 `https://<your-address>/teams/messages`가 됩니다. GUI에 단계가 안내되며, App ID가 채워진 Teams 앱 패키지(매니페스트와 아이콘)를 내려받을 수 있습니다. 모든 요청은 Bot Framework의 서명 키로 검증됩니다.
- **Google Chat**에는 공개 주소가 필요 없습니다. Chat 앱이 이벤트를 Cloud Pub/Sub에 게시하고, 브리지가 서비스 계정으로 이를 가져옵니다. GUI에 6단계 설정 과정이 안내됩니다.
- **헤드리스 설치**(Ansible, CI): 첫 시작 전에 `BRIDGES=telegram`(쉼표로 구분한 플랫폼 목록)과 해당 플랫폼의 키를 `.env`에 넣습니다(키 이름은 `.env.example`의 *Chat channels* 섹션 참고). 오케스트레이터가 이 값들을 한 번 GUI 설정으로 가져옵니다. 또는 관리자 토큰으로 `PUT /bridges/<platform>`을 호출합니다.

오케스트레이터는 서비스 토큰(`ORCHESTRATOR_API_KEY`)을 사용할 때만 `http://bridge:5280/<platform>/notify`로 각 플랫폼에 접근합니다. WhatsApp과 Viber는 `/whatsapp/webhook`과 `/viber/webhook`에서 웹훅을 받습니다(게시 포트 5273과 5277).

---

## 음성

### 마이크 브리지 (로컬 마이크)

Compose 프로파일: `mic`

- openWakeWord: 설정 가능한 웨이크 워드 (기본값: "Ok Szif").
- Wyoming Whisper: 로컬 STT, 클라우드 불필요.
- Wyoming Piper: 로컬 TTS.
- Linux 데스크톱용 PulseAudio 소켓 마운트.

**플랫폼 참고 사항:**

- **Linux:** 설치 프로그램이 UID를 감지하여 올바른 PulseAudio 소켓(`/run/user/<uid>/pulse`)을 자동으로 마운트합니다.
- **macOS / Windows:** Docker Desktop은 오디오 장치를 통과시키지 않습니다. 설치 프로그램은 대신 PulseAudio TCP 설정을 작성합니다. mic 컨테이너를 시작하기 전에 PulseAudio를 TCP 모드로 설정하세요:
  - macOS: `brew install pulseaudio && pulseaudio --load=module-native-protocol-tcp --exit-idle-time=-1 --daemon`
  - Windows (WSL2): `sudo apt install pulseaudio && pulseaudio --load=module-native-protocol-tcp --exit-idle-time=-1 --start`
  - Windows (네이티브): PulseAudio for Windows를 다운로드하고, `default.pa`에서 `module-native-protocol-tcp` 주석을 해제하고, 방화벽에서 포트 4713을 허용하세요.

### Home Assistant Voice PE

Compose 프로파일: `ha`

QuorumAI가 Home Assistant에 대화 에이전트로 등록됩니다. HA Assist가 웨이크 워드 감지, Whisper STT, Piper TTS를 HA 측에서 처리하며; QuorumAI가 추론 및 도구 호출을 담당합니다.

### STT 및 TTS 도구 (에이전트 호출 가능)

Compose 프로파일: `stt-tts`

에이전트가 `system-stt` 및 `system-tts` 도구로 호출할 수 있는 HTTP API로 Whisper와 Piper를 노출합니다.

---

## GUI

Compose 프로파일: `gui`: `http://localhost:3000`에서 접속

React, Vite, Tailwind CSS로 구축.

| 탭 | 설명 |
|---|---|
| 채팅 | 에이전트에 메시지 전송; 스트리밍 응답 확인 |
| 에이전트 빌더 | 시각적 회사 다이어그램; 에이전트와 역할 생성 및 편집; 에이전트별 추론 수준(모델이 지원하는 수준만) |
| 스킬 편집기 | Markdown 스킬 파일 생성 및 관리 |
| 작업 | 칸반 보드; 하위 작업 트리; 댓글; 승인 버튼 |
| 제공자 | 실시간 제공자 상태 및 사용 가능한 모델 목록 |
| 하트비트 | 스케줄러 상태; 다음 실행 시간; 수동 트리거 |
| 관찰 가능성 | 파이프라인 트레이스; 토큰 및 비용 워터폴 뷰 |

- 16개 UI 언어, 14개 테마.
- 채팅 및 작업 탭에 HITL 승인 버튼 통합.

---

## 설치 세부 정보

### 사전 요구 사항

- Docker Engine 24+ 및 Docker Compose v2.
- `install.py`용 Python 3.8+: pip 또는 virtualenv 불필요.
- 로컬 모델의 경우: 호스트의 포트 11434에서 실행 중인 Ollama.

### 공유 네트워크 생성 (호스트당 한 번)

```bash
docker network create quorum-net
```

### 프로파일 선택

`.env`에서 프로파일을 설정하면 `docker compose up -d`만으로 실행됩니다:

```env
COMPOSE_PROFILES=orchestrator,memory,mcp,postgres,gui
```

또는 명시적으로 전달:

```bash
docker compose --profile orchestrator --profile memory --profile gui up -d
```

사용 가능한 프로파일: `orchestrator` (채팅 브리지 포함), `memory`, `mcp`, `postgres`, `ha`, `mic`, `gui`, `stt-tts`, `mcp-manager`, `playwright`, `joplin`, `auth`, `email`, `graph`, `bridge` (채팅 브리지만, 예: 위성 서버에서), `signal` (signal-cli 사이드 컨테이너)

### 데이터 디렉토리 레이아웃

```
data/
  qdrant/        # Qdrant 벡터
  postgres/      # PostgreSQL 데이터
  workspace/     # 에이전트별 파일 작업 공간
  whisper/       # Whisper 모델 캐시
  piper/         # Piper 음성 파일
  ...
```

`data/` 아래의 모든 것은 gitignore됩니다. 이 디렉토리를 백업하면 모든 영구 상태가 보존됩니다.

---

## 구성

`.env.example`을 `.env`로 복사하고 필요한 내용을 채우세요. `.env.example` 파일에는 모든 키에 대한 인라인 문서가 포함되어 있습니다.

### 주요 키

| 키 | 기본값 | 설명 |
|---|---|---|
| `COMPOSE_PROFILES` |: | 시작할 프로파일, 쉼표로 구분 |
| `AUTH_MODE` | `none` | `none` / `local` / `sso` |
| `ORCHESTRATOR_PORT` | `8000` | 오케스트레이터 FastAPI 포트 |
| `GUI_PORT` | `3000` | GUI 포트 |
| `QDRANT_HTTP_PORT` | `6333` | Qdrant REST 포트 |
| `POSTGRES_PORT` | `5433` | PostgreSQL 포트 |
| `POSTGRES_PASSWORD` | `changeme` | PostgreSQL 비밀번호: 변경 필수 |
| `TRACE_RETENTION_DAYS` | `14` | N일보다 오래된 트레이스 자동 삭제 |
| `ANTHROPIC_API_KEY` |: | Anthropic 제공자 사용 시 필요 |
| `OPENROUTER_API_KEY` |: | OpenRouter 사용 시 필요 |
| `OPENAI_API_KEY` |: | OpenAI 사용 시 필요 |
| `GOOGLE_API_KEY` |: | Google Gemini 사용 시 필요 |
| 채팅 플랫폼 키 (`TELEGRAM_BOT_TOKEN`, `TEAMS_APP_ID`, …) |: | GUI(설정 → 채널)에서 설정합니다. `.env`에는 헤드리스 첫 시작 시에만 `BRIDGES`와 함께 넣습니다(*채팅 채널* 참고) |
| `NOTIFY_TELEGRAM_CHAT_ID` |: | 오케스트레이터가 브리지를 거치지 않고 직접 보내는 Telegram 알림(`notifications.yaml`)용 채팅 ID |
| `TEAMS_PORT` | `5278` | Teams 엔드포인트의 게시 포트 (HTTPS 리버스 프록시 뒤에 둠) |
| `HA_URL` | `http://homeassistant:8123` | Home Assistant 기본 URL |
| `HA_TOKEN` |: | HA 장기 액세스 토큰 |
| `IMAP_HOST` |: | 이메일 MCP용 IMAP 서버 |
| `SMTP_HOST` |: | 이메일 MCP용 SMTP 서버 |
| `FALKORDB_URL` |: | 지식 그래프 활성화 시 설정 |
| `VAPID_EMAIL` |: | 웹 푸시 알림에 필요 |
| `VAPID_PRIVATE_KEY` |: | 설치 프로그램이 자동 생성 (`cryptography` Python 패키지 필요); 또는 `docker compose exec orchestrator python3 webpush.py` 실행 |
| `VAPID_PUBLIC_KEY` |: | 개인 키와 함께 생성 |
| `HU_TOOLS_PORT` | `4300` | hu-tools MCP 포트 |
| `WHISPER_URL` | `http://whisper-http:8000` | STT 서비스 URL |
| `PIPER_URL` | `http://piper-http:5000` | TTS 서비스 URL |
| `ORCHESTRATOR_API_KEY` |: | 설치 프로그램이 자동 생성; 오케스트레이터와 브리지 사이의 서비스 간 토큰 (브리지는 이 토큰이 있을 때만 GUI 구성을 가져오고 알림을 수락함) |
| `CONVERSATION_API_KEY` |: | 설치 프로그램이 자동 생성; HA `/conversation` 엔드포인트 보호 (비어 있으면 = 개방) |

에이전트 구성은 `orchestrator/agents.yaml`에 있습니다: `.env`가 아닙니다.

---

## 산업 팩

특정 산업을 위한 사전 구축된 수직 패키지입니다. 각 팩에는 스킬 파일, 권장 에이전트 구성 및 MCP 참조가 포함됩니다. `install.py`를 통해 또는 수동으로 설치합니다.

| 팩 | 대상 | 주요 스킬 |
|---|---|---|
| `legal` | 법률 사무소 | 문서 검색, 계약 분석, 헝가리 법률 검색 |
| `devops` | IT/DevOps 기업 | 인시던트 분류, 런북 검색, HITL 포함 AIOps |
| `agency` | 마케팅 및 PR 에이전시 | 프로젝트 상태, 리드 자격 심사, 브리프 분석, 클라이언트 리포팅, 화면 녹화로 만드는 마케팅 영상, 제품이 스스로를 소개하는 감독형 영상 |
| `education` | 학교, 어학 학습, 사내 교육 | 힌트를 주는 암송 연습, 업로드한 자료로 교과 수업, 회사 자료로 신입 직원 온보딩, 복습 계획과 모의시험을 갖춘 시험 준비, 진행 상황 추적, 음성 세션 |
| `foundation` | 모든 기업(조합 가능) | 심층 리서치, git, 보안 리뷰, 데이터 시각화, 스킬 작성, Lean 4 증명 검증 |

**수동 설치:**
```bash
for f in industry-packs/legal/skills/*.md; do n=$(basename "$f" .md); mkdir -p "data/skills/$n"; cp "$f" "data/skills/$n/SKILL.md"; done
cp -r industry-packs/agency/skills/*/ data/skills/   # multi-file skills (e.g. marketing-video)
cat industry-packs/legal/agents.yaml
```

**설치 프로그램을 통해:** `python3 install.py` → 수정 → 산업 팩 선택.

직접 팩을 만들려면 `industry-packs/_template/`를 복사하고 `pack.yaml`을 채우세요.

---

## CRM 통합

CRM MCP(`mcps/crm/`)는 교체 가능한 어댑터 아키텍처를 통해 여러 CRM 시스템에 통합 인터페이스를 제공합니다. 에이전트는 백엔드에 관계없이 동일한 도구를 사용합니다.

**지원 어댑터:**

| 어댑터 | 시스템 | 유형 |
|---|---|---|
| `minicrm` | MiniCRM (헝가리 시장 선도) | 전체 |
| `hubspot` | HubSpot CRM | 전체 |
| `pipedrive` | Pipedrive | 전체 |
| `billingo` | Billingo 인보이싱 | 읽기 전용 |
| `szamlazzhu` | Számlázz.hu 인보이싱 | 읽기 전용 |
| `salesautopilot` | SalesAutopilot (헝가리 마케팅 자동화) | 전체 |

**사용 가능한 도구:** `search_entities`, `get_entity`, `create_entity`, `update_entity`, `add_note`, `get_timeline`, `link_entities`, `get_related`, `emit_event`, `list_entity_types`

**빠른 시작:**
```env
CRM_ADAPTER=minicrm
MINICRM_SYSTEM_ID=12345
MINICRM_API_KEY=your-key
```

```bash
docker compose --profile crm up -d
```

에이전트에 CRM 액세스를 부여하려면 `agents.yaml`의 에이전트 `tools:` 목록에 `crm`을 추가하세요.

---

## jog.gov.hu MCP: 헝가리 법률 검색

jog.gov.hu MCP(`mcps/jog-hu/`)는 두 가지 배포 모드로 AI 에이전트에 헝가리 법률 정보를 제공합니다:

**Docker 모드** (항상 작동, Playwright 불필요):

| 도구 | 설명 |
|---|---|
| `search_njt_laws(keywords)` | njt.jog.gov.hu에서 키워드 검색: 일치하는 법률 제목과 URL 반환 |
| `get_law_text(law_id, section)` | njt.hu에서 전체 또는 부분 법률 텍스트 (예: `"2012. évi I. törvény"`, 섹션 `"69"`) |
| `list_recent_laws(category, days)` | Magyar Közlöny RSS 피드에서 최근 법률 |

**호스트 모드** (AI 기반 검색, 호스트 머신에서 `host_server.py` 실행 필요):

| 도구 | 설명 |
|---|---|
| `search_law(question)` | 자연어 질문 → AI 답변 + 인용된 법률 참조 (jog.gov.hu) |

reCAPTCHA v3는 주로 **IP 평판**을 기준으로 세션을 평가합니다. Docker 컨테이너 IP와 클라우드/VPS 서버 IP는 데이터센터 대역으로 분류되어 낮은 신뢰 점수를 받습니다: 브라우저 지문 패치 여부와 관계없이 동일합니다. **일반 가정 또는 사무실 네트워크**의 IP를 사용하는 머신은 통과에 충분히 높은 점수를 받습니다. 그래픽 디스플레이는 **필요하지 않습니다:** 브라우저는 헤드리스로 실행되며 디스플레이는 무관합니다.

**빠른 시작 (Docker 도구, 항상 작동):**
```bash
docker compose --profile jog-hu up -d
```

**호스트 서버 시작 (AI 검색, 일반 가정/사무실 IP 필요):**
```bash
# 작동하는 환경: 가정/사무실 데스크톱 또는 노트북 (Windows, macOS, Linux)
# 작동하지 않는 환경: 클라우드/VPS 서버 (데이터센터 IP는 reCAPTCHA에 의해 차단됨)
# 그래픽 디스플레이 불필요: 헤드리스로 실행됨

pip install mcp fastmcp httpx playwright playwright-stealth
playwright install chromium

python3 mcps/jog-hu/host_server.py --background   # 데몬 시작, 포트 4312
python3 mcps/jog-hu/host_server.py --stop          # 데몬 중지
```

**`mcps.yaml`에 추가:**
```yaml
- name: jog-hu
  url: http://jog-hu-mcp:4302/mcp/
  description: Hungarian legal search (njt.hu)

# 선택 사항: host_server.py가 실행 중인 경우에만:
- name: jog-hu-host
  url: http://host.docker.internal:4312/mcp/
  description: Hungarian legal AI search (jog.gov.hu)
```

에이전트에 법률 검색 액세스를 부여하려면 `agents.yaml`의 에이전트 `tools:` 목록에 `jog-hu` (선택적으로 `jog-hu-host`도)를 추가하세요.
