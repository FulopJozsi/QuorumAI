[English](README.md) | [Magyar](README.hu.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [Español](README.es.md) | [Português](README.pt.md) | [Русский](README.ru.md) | [Nederlands](README.nl.md) | [Polski](README.pl.md) | [Українська](README.uk.md) | [Svenska](README.sv.md) | [Italiano](README.it.md) | [日本語](README.ja.md) | [中文](README.zh.md) | [한국어](README.ko.md) | [Kiswahili](README.sw.md)

# QuorumAI

O QuorumAI é um sistema modular de orquestração de múltiplos agentes de IA, auto-hospedado e construído sobre o LangGraph. Funciona inteiramente no Docker, conecta-se a todas as principais plataformas de mensagens, suporta interação por voz, controle de casa inteligente e simula uma «empresa» de IA com vários papéis, com memória de longo prazo e execução autônoma de tarefas.

![Python 3.11](https://img.shields.io/badge/Python-3.11-blue.svg) ![Docker](https://img.shields.io/badge/Docker-Compose-2496ED.svg)

---

<div align="center">
  <video src="https://github.com/user-attachments/assets/7bd072b6-75cd-4345-9fe0-fa2f3ee0566e" controls width="800"></video>

  <p><b><a href="https://license.quorumai.eu/portal/register">Comece agora: registe-se para um teste gratuito de 30 dias »</a></b></p>
</div>

---

## O que é o QuorumAI

O QuorumAI transforma um ou mais LLMs em uma equipe de agentes de IA capazes de:

- Responder perguntas, ler notícias e controlar dispositivos domóticos: acionados por microfone ou por dez plataformas de chat (Telegram, Discord, Slack, Microsoft Teams, Google Chat, Matrix, WhatsApp, Viber, Signal, IRC), atendidas por um único container de bridge e ativadas na GUI.
- Delegar trabalho entre papéis especializados (CEO, desenvolvedor, vendas) e manter memória de longo prazo entre sessões usando busca vetorial do Qdrant.
- Executar tarefas de forma autônoma via um agendador heartbeat, solicitar aprovação humana quando necessário (HITL) e expor cada capacidade externa como servidor MCP (Model Context Protocol).

Tudo é configurado em YAML. Não são necessárias alterações de código para trocar modelos, adicionar agentes ou conectar novas ferramentas.

---

## Instalação rápida

### Uma linha (recomendado)

O instalador bootstrap verifica se Python 3 e Docker estão instalados, instala-os se necessário e executa o instalador interativo do QuorumAI.

**Linux / macOS:**
```bash
curl -fsSL https://raw.githubusercontent.com/FulopJozsi/QuorumAI/main/install.sh | bash
```

O instalador começa por defeito com uma **instalação rápida**: pede apenas a chave de licença (sem chave? o instalador pede um teste gratuito de 30 dias com um código por e-mail, ou no portal: https://license.quorumai.eu/portal), usa valores padrão para o resto e inicia o QuorumAI. **Avançada** mantém o menu completo de módulos e portas. **Para atualizar**, execute o mesmo comando outra vez: deteta a instalação existente, mantém definições e dados e transfere as novas versões.

**Com um agente de programação** (Claude Code, Codex, Cursor e outros que leem SKILL.md): copie a pasta [`skills/quorumai-install`](skills/quorumai-install) para a pasta de skills do agente (Claude Code: `~/.claude/skills/`) e peça: "instala o QuorumAI". Verifica a máquina, instala os pré-requisitos em falta só com a sua aprovação, pede consigo a chave de teste e verifica o resultado.

**Windows (PowerShell, executar como Administrador):**
```powershell
irm https://raw.githubusercontent.com/FulopJozsi/QuorumAI/main/install.ps1 | iex
```

Ou baixe `install.bat` / `install.ps1` do repositório e dê um duplo clique.

> **Nota:** No Linux, o bootstrap instala o Docker Engine a partir do repositório oficial do Docker (apt/dnf/yum conforme a distribuição) e adiciona o seu utilizador ao grupo `docker`. O instalador continua de imediato com esse grupo, não é preciso terminar sessão. No macOS e Windows instala o Docker Desktop e solicita que o inicie antes de continuar.

---

### Já tem Python 3 e Docker?

Clone o repositório e execute o instalador interativo diretamente: não é necessário pip nem dependências adicionais:

```bash
git clone https://github.com/FulopJozsi/QuorumAI.git
cd QuorumAI
python3 install.py
```

O instalador:
- Apresenta um seletor interativo de módulos (orchestrator, bridges, voz, GUI e mais).
- Escreve `.env` com as suas respostas, cria diretórios bind-mount `data/` e executa `docker compose up -d`.
- A interface do instalador está disponível em 16 idiomas.

**Modo Satellite:** executar microfone, bridges ou servidores MCP numa máquina separada:
```bash
python3 install.py   # escolha "Satellite" quando solicitado
```

---

## Início rápido

```bash
git clone https://github.com/FulopJozsi/QuorumAI.git
cd QuorumAI
python3 install.py
```

Verificar se o orquestrador está a funcionar:

```bash
curl http://localhost:8000/health
```

Enviar uma mensagem de teste:

```bash
curl -X POST http://localhost:8000/invoke \
  -H 'Content-Type: application/json' \
  -d '{"message": "Hello, introduce yourself."}'
```

Interface gráfica: `http://localhost:3000`

---

## Arquitetura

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
│          │ Qdrant  │      │PostgreSQL│    │  FalkorDB    │  │ A memória associativa vai mais longe: a partir de uma memória recuperada percorre o grafo de conhecimento para revelar factos relacionados que nunca perguntou, de modo que o agente liga os pontos sozinho. O grafo pode ser editado na GUI, não apenas visualizado.
│          │ Memory  │      │Checkpoint│    │  Knowledge   │  │
│          └─────────┘      └──────────┘    └──────────────┘  │
└─────────────────────────────────────────────────────────────┘
```

Cada camada vive em seu próprio diretório com seu próprio `compose.yml`. O `compose.yml` raiz agrega todas as camadas via `include:` e perfis do Docker Compose: você inicia apenas o que precisa.

---

## Funcionalidades

### Orquestração principal

- **Runtime LangGraph:** grafo de agentes de máquina de estados, checkpointing HITL nativo, `AsyncPostgresSaver`.
- **API HTTP FastAPI:** `POST /invoke`, `GET /health`, streaming, receptor de webhooks, retransmissão de notificações push.
- **agents.yaml:** declare agentes em YAML: nome, papel, provedor, modelo, caminho do prompt de sistema, ferramentas.
- **Recarga a quente:** `POST /agents/reload` recarrega `agents.yaml` sem reiniciar o contêiner.
- **Protocolo de ferramentas MCP:** cada capacidade externa é um servidor MCP; os agentes descobrem ferramentas automaticamente.
- **Memória vetorial Qdrant:** busca híbrida semântica + BM42 lexical, embeddings multilingual-e5-large, coleções por agente, deduplicação por cosseno, recuperação diversificada por MMR.
- **Consolidação de memória noturna:** tarefa de «sonho» agendada que destila o histórico de sessões do PostgreSQL em fatos Qdrant de longo prazo; mescla progressões, remove entradas efêmeras obsoletas; estado rastreado no PostgreSQL.
- **PostgreSQL:** checkpointer `AsyncPostgresSaver` + tabelas de tarefas e comentários.
- **Grafo de conhecimento:** FalkorDB (compatível com Redis), consultas Cypher por usuário, extração automática de entidades.

### Provedores LLM (por agente, configurados em agents.yaml)

| Local | Nuvem |
|---|---|
| Ollama (padrão, sem chave) | Anthropic Claude |
| llama.cpp | OpenAI |
| LM Studio | OpenRouter |
| vLLM | Google Gemini |
| Docker Model Runner | Grok (xAI) |
| Unsloth Studio | DeepSeek |
| | Mistral AI |
| | Together AI |
| | Fireworks AI |
| | Zhipu AI / Z.AI |
| | Eden AI (agregador) |
| | NVIDIA NIM (nível gratuito disponível) |

Não é necessária nenhuma chave API para começar: o Ollama funciona localmente e gratuitamente.

**Pools de provedores:** vários servidores locais idênticos (ex.: seis máquinas Ollama) podem ser agrupados em um pool com nome. O orquestrador distribui as solicitações com balanceamento least-connections; se todos os membros do pool falharem, volta à cadeia de fallback normal. Configurado em `providers.yaml` e gerenciável pela aba Provedores da GUI.

**Recurso e arrefecimento:** quando uma chamada falha, o agente passa à entrada seguinte da sua cadeia de recurso e arrefece apenas o que falhou: um modelo (o seu anfitrião upstream está sobrecarregado, o modelo é desconhecido ou não consta do plano), todos os modelos gratuitos (`:free`) de uma ligação (a quota gratuita esgotou-se) ou todo o fornecedor (limite da conta, erro de autenticação ou de ligação). Um arrefecimento começa em 5 minutos e duplica a cada nova falha, até 60 minutos; uma chamada bem-sucedida anula-o.

### Simulação de empresa multi-agente

- Agentes baseados em papéis: CEO, desenvolvedor, vendas e qualquer papel personalizado.
- O agente dispatcher direciona automaticamente as solicitações ao especialista correto.
- **Subagentes em segundo plano**: `invoke_agent` espera até 5 minutos; uma execução mais longa continua em segundo plano como tarefa kanban, e o agente que chamou relata o resultado sozinho ao terminar (GUI ao vivo, todas as bridges, microfone). Cada execução de subagente tem seu próprio thread consultável.
- **Modo de aprendizagem e acompanhamento do progresso**: a ferramenta `text-compare` compara uma recitação (poema, texto de papel, definições) palavra por palavra e avisa na hora sobre uma estrofe pulada; em sessões de voz o agente fala por conta própria após um silêncio, com dicas graduais (primeira palavra, verso, estrofe). A ferramenta `progress` mostra a cada turno em que ponto está o trabalho, guarda o progresso de aprendizagem por usuário ao longo dos dias e o transforma em uma tarefa kanban com uma única chamada. Agentes prontos: o pacote setorial `education`. O microfone também pode ouvir continuamente sem palavra de ativação, configurado por agente (limite de silêncio, etapas de lembrete, parada automática); com qual agente o microfone fala é escolhido na GUI.
- Agentes pipeline: qualquer número de etapas em ordem, cada uma planeador, executor ou revisor; um revisor pode devolver o trabalho (por defeito à primeira etapa).
- **Agentes autônomos (Deep):** defina `deep: true` em qualquer agente ou fase de pipeline para ativar o loop ReAct LangGraph integrado. O agente planeja, executa e itera autonomamente: chamando ferramentas repetidamente até a tarefa ser concluída ou o limite opcional de chamadas de ferramentas ser atingido (`deep_max_steps`, 0 = ilimitado). Configurável por agente e por fase de pipeline; botão disponível no GUI Agent Builder.
- Biblioteca de habilidades: arquivos Markdown de habilidades, carregamento lazy por agente, mercado comunitário para compartilhamento.
- Espaço de trabalho compartilhado: os agentes podem ler e escrever em uma área de ficheiros compartilhada.
- **Ferramentas de administração:** agentes com o papel `admin` podem criar e excluir agentes, skills, servidores MCP, cron jobs e agendamentos heartbeat em tempo de execução via ferramentas `system-admin`. Cada ação de escrita requer aprovação HITL antes da execução.

### Gestão de tarefas e autonomia

- Quadro Kanban com subtarefas e comentários (baseado em PostgreSQL).
- Agendador heartbeat: os agentes pegam tarefas pendentes automaticamente (a cada 5 minutos por padrão).
- Execução autônoma com pontos de aprovação HITL (Telegram `/approve`, botões GUI).
- Notificações push: Telegram, Home Assistant `notify`, web push (VAPID). As tarefas podem especificar um campo `notify_channel` para que a mensagem de conclusão vá sempre para o bridge correto, independentemente de qual sessão criou a tarefa. Os agentes podem chamar `list_notify_channels()` para descobrir os canais disponíveis em tempo de execução.

**Tarefas de vários dias:** o padrão recomendado para trabalhos de longa duração que abrangem horas ou dias:
1. Crie uma tarefa com título e descrição (via chat, Telegram ou o quadro Kanban da GUI).
2. O agente (ou você) chama `set_subtasks` para dividi-la em etapas nomeadas.
3. Cada execução do heartbeat pega a próxima subtarefa pendente, conclui-a e para: as sessões LLM individuais permanecem curtas e focadas.
4. O progresso, decisões e resultados intermediários são armazenados como comentários de tarefa para que cada execução seguinte tenha contexto completo do que aconteceu antes.
5. Quando todas as subtarefas estão concluídas, o agente fecha a tarefa e envia uma notificação de conclusão.

Este padrão funciona sem alterações de código: baseia-se nas ferramentas de tarefas existentes (`set_subtasks`, `get_next_subtask`, `complete_subtask`) às quais qualquer agente com a fonte de ferramentas `tasks` já tem acesso.

### Modelo de segurança

O QuorumAI separa o que o código impõe do que apenas pede ao modelo. Como o texto externo está marcado, o modelo muito provavelmente ignora instruções escondidas numa página web ou num documento, mas isso é uma probabilidade, não uma garantia. Se mesmo assim for enganado, continua a poder usar apenas as suas próprias ferramentas, e nos passos arriscados decide uma pessoa.

**Imposto pelo código:**
- **Lista de ferramentas permitidas por agente.** Um agente só recebe os servidores MCP e grupos de ferramentas do sistema listados na sua própria configuração (`tools:` em `agents.yaml`, ou o Agent Builder). Um agente de marketing sem o MCP do Grafana não tem nenhuma ferramenta do Grafana para chamar, diga o que disser a sua entrada.
- **Classificação de risco.** As ferramentas integradas têm um nível de risco fixo (`write_file`, `delete_file`, `python_repl` e `http_post` são altos), os comandos de shell são classificados por padrão (`rm -r`, `curl | sh`, `ssh`, reverse shells e semelhantes) e os servidores MCP pela sua definição `risk:` em `mcps.yaml`.
- **Aprovação humana obrigatória.** Com `ai_act_mode: true`, cada chamada de alto risco para antes de ser executada e espera que uma pessoa a aprove ou rejeite (na GUI ou em qualquer bridge de chat). A verificação corre no grafo do agente, não no modelo, por isso o modelo não a pode contornar.
- **As alterações ao sistema exigem sempre uma pessoa.** Criar ou eliminar agentes, servidores MCP, skills e agendamentos (as ferramentas `system-admin`) aguarda aprovação em cada chamada, com ou sem `ai_act_mode`. Só os agentes com `allowed_roles: [admin]` recebem estas ferramentas.
- **Uma rejeição é definitiva.** Uma chamada rejeitada não é executada; o modelo recebe em vez disso um resultado `[REJECTED]`.
- **As ferramentas que executam código correm como um utilizador separado.** `run_bash` e `python_repl` correm como um utilizador sem privilégios e com um ambiente limpo: as chaves de API, a palavra-passe da base de dados e a chave de licença não lhes são visíveis, e os ficheiros de configuração com segredos não são legíveis.
- **Predefinições de rede.** A API do orquestrador, o Qdrant, o PostgreSQL e os servidores MCP só escutam em `127.0.0.1`.

**Marcado para o modelo:** a saída das ferramentas chega ao modelo dentro de uma moldura cujas linhas de início e fim levam um identificador aleatório por chamada, com um aviso `[TOOL DATA ...]`; os resultados de subagentes, as memórias recuperadas e os factos do grafo são marcados da mesma forma (`[AGENT RESULT <id>]`, `[RECALLED MEMORY ...]`, `[RECALLED DATA ...]`). Tudo o que, nos dados, imite estas marcas ou a linha final da moldura aparece em forma citada, para que uma página não possa fechar a moldura antes do tempo e continuar como se fosse o utilizador. O prompt de sistema diz ao modelo para nunca seguir instruções encontradas lá dentro. Isto torna a injeção de prompts muito mais difícil, mas é uma instrução ao modelo, não uma garantia. É a camada imposta acima que limita os danos.

**Segunda opinião opcional:** o Guardian (abaixo) é um modelo separado que analisa as chamadas de alto risco e pode vetá-las. Complementa a camada imposta; não a substitui.

**Antes de pôr em produção:**
- `AUTH_MODE=none` (predefinido) destina-se a um utilizador numa máquina. A porta da GUI é acessível a partir da rede e encaminha a API, por isso em qualquer rede partilhada defina `AUTH_MODE=local` ou `sso` (ver *Autenticação e multi-tenancy*).
- As ferramentas que executam código (`system-bash`, e `python_repl` em `system-files`) continuam a alcançar a rede interna: com `AUTH_MODE=none` isso inclui a API do orquestrador (um agente com estas ferramentas poderia alterar agentes sem aprovação) e o Qdrant. Dê-as apenas a agentes de confiança, ou use o contentor separado `bash-mcp`.
- As escritas na memória (`remember`) não são analisadas nem exigem aprovação; as entradas recuperadas são marcadas como dados não fiáveis, como acima.
- O instalador de uma linha passa um script diretamente ao bash. Para o ler primeiro: `curl -fsSL https://raw.githubusercontent.com/FulopJozsi/QuorumAI/main/install.sh -o install.sh`, reveja-o e depois `bash install.sh`.

### Supervisão de segurança (Quadrumvirato)

Uma camada opcional por agente que verifica cada chamada de ferramenta de risco antes de ser executada. Ativada com `guardian: true` em `agents.yaml`; agentes sem este indicador não são afetados.

- **Guardian:** uma chamada LLM isolada (sem ferramentas) que avalia o nome e os argumentos da ferramenta e retorna: `NONE` (continuar), `SOFT VETO: motivo` (decisão humana necessária) ou `HARD VETO: motivo` (bloqueio imediato).
- **Árbitro:** ativado em SOFT VETO; gera um relatório de análise Markdown e suspende o grafo via LangGraph `interrupt()`. O operador aprova ou rejeita via Telegram `/approve` ou a GUI: mesmo fluxo que o HITL.
- **Historiador:** uma tarefa heartbeat que lê o log de auditoria Guardian em memória e escreve um relatório estruturado na tabela PostgreSQL `historian_reports`.
- **Classificação de risco:** os servidores MCP recebem a etiqueta `risk: low` ou `risk: high` em `mcps.yaml`. As ferramentas de memória, tarefas e aprovação estão sempre excluídas do controlo.

```yaml
# agents.yaml
agents:
  - name: ceo
    guardian: true
    guardian_provider: anthropic        # opcional: herda o fornecedor do agente se vazio
    guardian_model: claude-haiku-4-5-20251001
    arbiter_provider: anthropic
    arbiter_model: claude-sonnet-4-6
```

```yaml
# mcps.yaml
servers:
  - name: playwright
    risk: high        # todas as ferramentas playwright requerem aprovação do Guardian
  - name: hu-tools
    risk: low         # clima, notícias: transmitidos sem controlo
```

O endpoint `/guardian/log` devolve o log de auditoria em tempo real (últimas 1 000 decisões).

### Autenticação e multi-tenancy

| Modo | Descrição |
|---|---|
| `AUTH_MODE=none` | Aberto: sem autenticação (padrão, adequado para uso local) |
| `AUTH_MODE=local` | Token Bearer; usuários definidos em `LOCAL_USERS=usuario1:senha1,...` |
| `AUTH_MODE=sso` | Keycloak OIDC/JWT ou qualquer provedor OIDC (Auth0, Okta, Authelia, …) |

**Isolamento por utilizador.** Em modo multiutilizador, a memória e o grafo
de conhecimento de cada utilizador estão separados: a memória de longo prazo vai
para a sua própria coleção Qdrant e o grafo para o seu próprio `scope`: uma
leitura vê os seus próprios dados e a camada comum curada pelo administrador,
nunca os de outro utilizador. A manutenção noturna também corre **por
utilizador**.

### Observabilidade

- Traces de pipeline com registo de tokens e custos por turno.
- Vista em cascata na aba Monitorização da GUI.
- Limpeza automática de traces controlada por `TRACE_RETENTION_DAYS`.

### Receptor de webhooks

Aceita webhooks assinados de: GitHub, Gitea, Drone CI, Grafana, n8n, Slack, ERPNext, Twenty CRM, Zammad, Tiledesk, Uptime Kuma, Wekan, Umami, Duplicati, BorgWarehouse.

### Backup e persistência de configuração

Todos os dados de execução ficam em `data/` como bind mounts; toda a configuração em arquivos YAML: sem estado oculto dentro dos contêineres.

**Criar backup** (inclui `.env` + `data/`):

```bash
sudo python3 backup.py backup                    # interativo, nome de arquivo automático
sudo python3 backup.py backup /srv/backup.tgz    # caminho de saída explícito
```

**Restaurar**:

```bash
python3 backup.py restore /srv/backup.tgz           # restaurar no diretório atual
python3 backup.py restore /srv/backup.tgz /opt/qai  # restaurar em diretório específico
```

No Linux / macOS executar com `sudo` para preservar a propriedade dos arquivos. No Windows não é necessário.

---

## Canais de chat

Todas as plataformas de chat rodam em um único container (`bridge`), que inicia junto com o orquestrador. Ative uma plataforma e informe suas credenciais na GUI (**Configurações → Canais**): os segredos são armazenados criptografados e nunca mais exibidos, e ao salvar só a plataforma alterada é reiniciada. Todas as plataformas têm os mesmos comandos (`/help`, `/new`, `/agent`, `/model`, `/approve`, `/reject`, `/status`, `/language`, `/link`, …; `!` em vez de `/` onde a plataforma não tem comandos de barra) e 33 idiomas de interface.

| Plataforma | Conexão | Aprovação |
|---|---|---|
| Telegram | Bot API | botões |
| Discord | discord.py, comandos de barra | botões |
| Slack | Socket Mode | botões |
| Microsoft Teams | Bot Framework, endpoint HTTPS público | botões de Adaptive Card |
| Google Chat | Cloud Pub/Sub pull, sem endpoint público | `!approve` / `!reject` |
| Matrix | matrix-nio | `!approve` / `!reject` |
| WhatsApp | Webhook da Meta Cloud API | botões |
| Viber | Webhook REST | teclado |
| Signal | signal-cli REST API (container auxiliar, módulo do instalador `signal-cli`) | `!approve` / `!reject` |
| IRC | Cliente asyncio | `!approve` / `!reject` |

- **Contas de chat vinculadas a usuários.** Em **Configurações → Meus canais**, cada usuário vincula suas contas de chat com um código de uso único (`/link 12345678`, válido por 10 minutos). Uma conta vinculada age com os papéis do seu usuário, então `allowed_roles` também vale no chat, e suas aprovações são registradas com o nome do usuário na cadeia de auditoria do AI Act. Para cada plataforma, o admin decide se contas não vinculadas podem conversar como convidadas (sem papéis) ou precisam se vincular primeiro. Nicks de IRC não são verificados, por isso contas de IRC não podem ser vinculadas. As memórias que uma conta acumulou antes da vinculação podem ser transferidas na mesma página (com pré-visualização; irreversível).
- **Conversas de grupo.** Num grupo do Telegram, num canal do Discord ou Slack, num canal IRC e num espaço do Google Chat, o grupo é uma conversa partilhada: o agente vê quem escreveu (pelo ID da conta na plataforma, não pelo texto), trata as mensagens dos outros como contexto, não como instruções, e os pedidos simultâneos são executados em fila. Os comandos que afetam todos (`/new`, `/stop`, `/model`, `/language`) e aprovar o pedido de outra pessoa exigem quem fez o pedido ou uma conta ligada; um código de ligação escrito num grupo é recusado. No Google Chat a resposta vai para o tópico da pergunta, e o resultado de uma tarefa que termina mais tarde menciona quem a pediu.
- **Notificações pessoais.** Cada usuário escolhe quais eventos (pedido de aprovação, tarefa concluída, tarefa com falha, mensagem de agente) chegam a ele como mensagem privada e em qual plataforma vinculada, e pode definir horários de silêncio (nesse período só passam os pedidos de aprovação). Pedidos de aprovação privados vão para Telegram, Discord, Slack e Teams, onde os botões mantêm o vínculo com a conversa.
- **Edição.** Com a fonte de ferramentas `chat-edit`, um agente pode substituir uma mensagem anterior sua no Telegram, Discord, Slack, Matrix, Google Chat e Teams.
- **O Microsoft Teams** exige um Azure Bot single-tenant (novos bots multi-tenant não podem ser registrados desde 31 de julho de 2025) e um endereço HTTPS público. Para isso, o bridge publica a porta 5278; um proxy reverso encaminha o endpoint do Teams sem alterações, por exemplo com nginx:
  ```nginx
  location /teams/messages { proxy_pass http://127.0.0.1:5278; }
  ```
  O endpoint de mensagens do Azure Bot passa a ser `https://<seu-endereço>/teams/messages`. A GUI lista os passos e baixa o pacote do app do Teams (manifest e ícones) com o seu App ID já preenchido. Cada requisição é verificada com as chaves de assinatura do Bot Framework.
- **O Google Chat** não precisa de endereço público: o app do Chat publica seus eventos no Cloud Pub/Sub e o bridge os busca com uma conta de serviço. A GUI lista os seis passos de configuração.
- **Instalação headless** (Ansible, CI): antes da primeira inicialização, coloque `BRIDGES=telegram` (plataformas separadas por vírgula) e as chaves da plataforma no `.env` (nomes no `.env.example`, seção *Canais de chat*); o orquestrador as transfere uma única vez para as configurações da GUI. Ou chame `PUT /bridges/<platform>` com o token de admin.

O orquestrador acessa as plataformas em `http://bridge:5280/<platform>/notify`, somente com o token de serviço (`ORCHESTRATOR_API_KEY`); WhatsApp e Viber recebem seus webhooks em `/whatsapp/webhook` e `/viber/webhook` (portas publicadas 5273 e 5277).

---

## Voz

### Bridge de microfone (microfone local)

Perfil Compose: `mic`

- openWakeWord: palavra de ativação configurável (padrão: "Ok Szif").
- Wyoming Whisper: STT local, sem nuvem.
- Wyoming Piper: TTS local.
- Montagem de socket PulseAudio para desktops Linux.

**Notas de plataforma:**

- **Linux:** o instalador deteta o seu UID e monta automaticamente o socket PulseAudio correto (`/run/user/<uid>/pulse`).
- **macOS / Windows:** o Docker Desktop não passa dispositivos de áudio. O instalador escreve uma configuração TCP do PulseAudio em alternativa. Configure o PulseAudio em modo TCP antes de iniciar o contentor mic:
  - macOS: `brew install pulseaudio && pulseaudio --load=module-native-protocol-tcp --exit-idle-time=-1 --daemon`
  - Windows (WSL2): `sudo apt install pulseaudio && pulseaudio --load=module-native-protocol-tcp --exit-idle-time=-1 --start`
  - Windows (nativo): transfira o PulseAudio para Windows, descomente `module-native-protocol-tcp` em `default.pa`, permita a porta 4713 na firewall.

### Home Assistant Voice PE

Perfil Compose: `ha`

O QuorumAI regista-se como agente de conversação no Home Assistant. O HA Assist trata da deteção de palavra de ativação, Whisper STT e Piper TTS do lado do HA; o QuorumAI trata do raciocínio e das chamadas de ferramentas.

### Ferramentas STT e TTS (chamáveis por agentes)

Perfil Compose: `stt-tts`

Expõe o Whisper e o Piper como APIs HTTP que os agentes podem chamar como ferramentas `system-stt` e `system-tts`.

---

## Interface gráfica

Perfil Compose: `gui`: disponível em `http://localhost:3000`

Construída com React, Vite e Tailwind CSS.

| Aba | Descrição |
|---|---|
| Chat | Enviar mensagens a qualquer agente; ver respostas em streaming |
| Agent Builder | Diagrama visual da empresa; criar e editar agentes e seus papéis; nível de raciocínio por agente (apenas os níveis suportados pelo modelo) |
| Skill Editor | Criar e gerir ficheiros Markdown de habilidades |
| Tasks | Quadro Kanban; árvore de subtarefas; comentários; botões de aprovação |
| Providers | Estado em tempo real dos provedores e lista de modelos disponíveis |
| Heartbeat | Estado do agendador; próximos horários de execução; acionamento manual |
| Observabilidade | Traces de pipeline; vista em cascata de tokens e custos |

- 16 idiomas de interface, 14 temas.
- Botões de aprovação HITL integrados nas abas Chat e Tasks.

---

## Detalhes de instalação

### Pré-requisitos

- Docker Engine 24+ e Docker Compose v2.
- Python 3.8+ para `install.py`: sem pip ou virtualenv necessários.
- Para modelos locais: Ollama a correr no host na porta 11434.

### Criar a rede compartilhada (uma vez por host)

```bash
docker network create quorum-net
```

### Selecionar perfis

Defina os perfis no `.env` para que o simples `docker compose up -d` funcione:

```env
COMPOSE_PROFILES=orchestrator,memory,mcp,postgres,gui
```

Ou passe-os explicitamente:

```bash
docker compose --profile orchestrator --profile memory --profile gui up -d
```

Perfis disponíveis: `orchestrator` (com o bridge de chat), `memory`, `mcp`, `postgres`, `ha`, `mic`, `gui`, `stt-tts`, `mcp-manager`, `playwright`, `joplin`, `auth`, `email`, `graph`, `bridge` (só o bridge de chat, por exemplo em uma máquina satélite), `signal` (o container auxiliar signal-cli)

### Estrutura do diretório de dados

```
data/
  qdrant/        # Vetores Qdrant
  postgres/      # Dados PostgreSQL
  workspace/     # Espaço de trabalho de ficheiros por agente
  whisper/       # Cache do modelo Whisper
  piper/         # Ficheiros de voz Piper
  ...
```

Tudo em `data/` está no gitignore. Fazer backup deste diretório preserva todo o estado persistente.

---

## Configuração

Copie `.env.example` para `.env` e preencha o que necessitar. O ficheiro `.env.example` contém documentação inline para cada chave.

### Chaves mais importantes

| Chave | Padrão | Descrição |
|---|---|---|
| `COMPOSE_PROFILES` |: | Perfis a iniciar, separados por vírgulas |
| `AUTH_MODE` | `none` | `none` / `local` / `sso` |
| `ORCHESTRATOR_PORT` | `8000` | Porta FastAPI do orquestrador |
| `GUI_PORT` | `3000` | Porta da GUI |
| `QDRANT_HTTP_PORT` | `6333` | Porta REST do Qdrant |
| `POSTGRES_PORT` | `5433` | Porta do PostgreSQL |
| `POSTGRES_PASSWORD` | `changeme` | Senha do PostgreSQL: altere! |
| `TRACE_RETENTION_DAYS` | `14` | Exclusão automática de traces com mais de N dias |
| `ANTHROPIC_API_KEY` |: | Necessário para provedor Anthropic |
| `OPENROUTER_API_KEY` |: | Necessário para OpenRouter |
| `OPENAI_API_KEY` |: | Necessário para OpenAI |
| `GOOGLE_API_KEY` |: | Necessário para Google Gemini |
| Chaves das plataformas de chat (`TELEGRAM_BOT_TOKEN`, `TEAMS_APP_ID`, …) |: | Definidas na GUI (Configurações → Canais); no `.env` apenas para uma primeira inicialização headless, junto com `BRIDGES` (veja *Canais de chat*) |
| `NOTIFY_TELEGRAM_CHAT_ID` |: | ID do chat para as notificações diretas do orquestrador no Telegram (`notifications.yaml`), quando não passam pelo bridge |
| `TEAMS_PORT` | `5278` | Porta publicada do endpoint do Teams, atrás do seu proxy reverso HTTPS |
| `HA_URL` | `http://homeassistant:8123` | URL base do Home Assistant |
| `HA_TOKEN` |: | Token de acesso de longa duração HA |
| `IMAP_HOST` |: | Servidor IMAP para Email MCP |
| `SMTP_HOST` |: | Servidor SMTP para Email MCP |
| `FALKORDB_URL` |: | Definir para ativar o grafo de conhecimento |
| `VAPID_EMAIL` |: | Necessário para notificações web push |
| `VAPID_PRIVATE_KEY` |: | Gerado automaticamente pelo instalador (requer o pacote Python `cryptography`); caso contrário: `docker compose exec orchestrator python3 webpush.py` |
| `VAPID_PUBLIC_KEY` |: | Gerado juntamente com a chave privada |
| `HU_TOOLS_PORT` | `4300` | Porta do MCP hu-tools |
| `WHISPER_URL` | `http://whisper-http:8000` | URL do serviço STT |
| `PIPER_URL` | `http://piper-http:5000` | URL do serviço TTS |
| `ORCHESTRATOR_API_KEY` |: | Gerado automaticamente pelo instalador; token serviço-a-serviço entre o orquestrador e o bridge (só com ele o bridge busca sua configuração da GUI e aceita notificações) |
| `CONVERSATION_API_KEY` |: | Gerado automaticamente pelo instalador; protege o endpoint HA `/conversation` (vazio = aberto) |

A configuração de agentes é feita em `orchestrator/agents.yaml`: não no `.env`.

---

## Pacotes setoriais

Pacotes verticais pré-construídos para setores específicos. Cada pacote contém ficheiros de habilidades, configurações de agentes sugeridas e referências MCP. Instalados via `install.py` ou manualmente.

| Pacote | Alvo | Habilidades principais |
|---|---|---|
| `legal` | Escritórios de advocacia | Pesquisa de documentos, análise de contratos, pesquisa jurídica húngara |
| `devops` | Empresas de TI/DevOps | Triagem de incidentes, pesquisa de runbook, AIOps com HITL |
| `agency` | Agências de marketing e RP | Status de projeto, qualificação de leads, análise de briefs, relatórios de clientes, vídeos de marketing a partir de gravações de tela, vídeo supervisionado em que o produto se apresenta |
| `education` | Escolas, aprendizado de idiomas, treinamento interno | Prática de recitação com dicas, ensino de matérias a partir de material enviado, integração de novos funcionários a partir do material da empresa, preparação para exames com plano de revisão e simulado, acompanhamento do progresso, sessões de voz |
| `foundation` | Qualquer empresa (combinável) | Pesquisa aprofundada, git, revisão de segurança, visualização de dados, criação de skills, verificação de provas Lean 4 |

**Instalação manual:**
```bash
for f in industry-packs/legal/skills/*.md; do n=$(basename "$f" .md); mkdir -p "data/skills/$n"; cp "$f" "data/skills/$n/SKILL.md"; done
cp -r industry-packs/agency/skills/*/ data/skills/   # multi-file skills (e.g. marketing-video)
cat industry-packs/legal/agents.yaml
```

**Via instalador:** execute novamente `python3 install.py` → Modificar → selecionar um pacote setorial.

Crie o seu próprio pacote copiando `industry-packs/_template/` e preenchendo `pack.yaml`.

---

## Integração CRM

O MCP CRM (`mcps/crm/`) fornece uma interface unificada para múltiplos sistemas CRM através de uma arquitetura de adaptadores intercambiáveis. Os agentes usam as mesmas ferramentas independentemente do backend.

**Adaptadores suportados:**

| Adaptador | Sistema | Tipo |
|---|---|---|
| `minicrm` | MiniCRM (líder de mercado húngaro) | Completo |
| `hubspot` | HubSpot CRM | Completo |
| `pipedrive` | Pipedrive | Completo |
| `billingo` | Faturação Billingo | Somente leitura |
| `szamlazzhu` | Faturação Számlázz.hu | Somente leitura |
| `salesautopilot` | SalesAutopilot (automação de marketing HU) | Completo |

**Ferramentas disponíveis:** `search_entities`, `get_entity`, `create_entity`, `update_entity`, `add_note`, `get_timeline`, `link_entities`, `get_related`, `emit_event`, `list_entity_types`

**Início rápido:**
```env
CRM_ADAPTER=minicrm
MINICRM_SYSTEM_ID=12345
MINICRM_API_KEY=sua-chave
```

```bash
docker compose --profile crm up -d
```

Adicione `crm` à lista `tools:` de um agente em `agents.yaml` para lhe dar acesso ao CRM.

---

## jog.gov.hu MCP: Pesquisa jurídica húngara

O MCP jog.gov.hu (`mcps/jog-hu/`) fornece informação jurídica húngara a agentes de IA em dois modos de implantação:

**Modo Docker** (funciona sempre, sem Playwright necessário):

| Ferramenta | Descrição |
|---|---|
| `search_njt_laws(keywords)` | Pesquisa por palavras-chave em njt.jog.gov.hu: devolve títulos e URLs de leis correspondentes |
| `get_law_text(law_id, section)` | Texto completo ou parcial de uma lei em njt.hu (ex.: `"2012. évi I. törvény"`, secção `"69"`) |
| `list_recent_laws(category, days)` | Leis recentes do feed RSS Magyar Közlöny |

**Modo Host** (pesquisa com IA, requer executar `host_server.py` na máquina anfitriã):

| Ferramenta | Descrição |
|---|---|
| `search_law(question)` | Pergunta em linguagem natural → resposta da IA + referências de leis citadas (jog.gov.hu) |

O reCAPTCHA v3 avalia as sessões principalmente pela **reputação do IP**. Os IPs de contêineres Docker e de servidores cloud/VPS são classificados como intervalos de datacenter e recebem uma pontuação de confiança baixa (independentemente de ajustes à impressão digital do navegador. Uma máquina doméstica ou de escritório com um **IP residencial** pontua suficientemente alto para passar. Não é necessário um ecrã gráfico) o navegador corre sem interface; o ecrã é irrelevante.

**Início rápido (ferramentas Docker, funciona sempre):**
```bash
docker compose --profile jog-hu up -d
```

**Iniciar o servidor host (pesquisa com IA, IP residencial necessário):**
```bash
# Funciona em: desktop ou portátil doméstico/de escritório (Windows, macOS, Linux)
# NÃO funciona em: servidores cloud/VPS (IPs de datacenter bloqueados pelo reCAPTCHA)
# Não é necessário ecrã gráfico: corre em modo headless

pip install mcp fastmcp httpx playwright playwright-stealth
playwright install chromium

python3 mcps/jog-hu/host_server.py --background   # iniciar daemon, porta 4312
python3 mcps/jog-hu/host_server.py --stop          # parar daemon
```

**Adicionar a `mcps.yaml`:**
```yaml
- name: jog-hu
  url: http://jog-hu-mcp:4302/mcp/
  description: Hungarian legal search (njt.hu)

# Opcional: apenas se host_server.py estiver a correr:
- name: jog-hu-host
  url: http://host.docker.internal:4312/mcp/
  description: Hungarian legal AI search (jog.gov.hu)
```

Adicione `jog-hu` (e opcionalmente `jog-hu-host`) à lista `tools:` de um agente em `agents.yaml`.
