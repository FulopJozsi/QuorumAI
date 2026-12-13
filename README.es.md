[English](README.md) | [Magyar](README.hu.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [Español](README.es.md) | [Português](README.pt.md) | [Русский](README.ru.md) | [Nederlands](README.nl.md) | [Polski](README.pl.md) | [Українська](README.uk.md) | [Svenska](README.sv.md) | [Italiano](README.it.md) | [日本語](README.ja.md) | [中文](README.zh.md) | [한국어](README.ko.md) | [Kiswahili](README.sw.md)

# QuorumAI

QuorumAI es un sistema modular de orquestación de agentes de IA, auto-alojado y construido sobre LangGraph. Funciona completamente en Docker, se conecta a todas las plataformas de mensajería principales, admite interacción por voz, control del hogar inteligente y simula una «empresa» IA de múltiples roles con memoria a largo plazo y ejecución autónoma de tareas.

![Python 3.11](https://img.shields.io/badge/Python-3.11-blue.svg) ![Docker](https://img.shields.io/badge/Docker-Compose-2496ED.svg)

---

<div align="center">
  <video src="https://github.com/user-attachments/assets/7bd072b6-75cd-4345-9fe0-fa2f3ee0566e" controls width="800"></video>

  <p><b><a href="https://license.quorumai.eu/portal/register">Empieza ahora: regístrate para una prueba gratuita de 30 días »</a></b></p>
</div>

---

## ¿Qué es QuorumAI?

QuorumAI convierte uno o más LLM en un equipo de agentes de IA capaces de:

- Responder preguntas, leer noticias y controlar dispositivos domóticos: activados desde un micrófono o desde diez plataformas de chat (Telegram, Discord, Slack, Microsoft Teams, Google Chat, Matrix, WhatsApp, Viber, Signal, IRC), atendidas por un único contenedor bridge y activadas desde la GUI.
- Delegar trabajo entre roles especializados (CEO, desarrollador, ventas) y mantener memoria a largo plazo entre sesiones mediante búsqueda vectorial de Qdrant.
- Ejecutar tareas de forma autónoma mediante un programador heartbeat, solicitar aprobación humana cuando sea necesario (HITL) y exponer cada capacidad externa como servidor MCP (Model Context Protocol).

Todo se configura en YAML. No se necesitan cambios de código para cambiar modelos, agregar agentes o conectar nuevas herramientas.

---

## Instalación rápida

### Una línea (recomendado)

El instalador bootstrap comprueba si Python 3 y Docker están instalados, los instala si faltan y luego ejecuta el instalador interactivo de QuorumAI.

**Linux / macOS:**
```bash
curl -fsSL https://raw.githubusercontent.com/FulopJozsi/QuorumAI/main/install.sh | bash
```

El instalador empieza por defecto con una **instalación rápida**: solo pide la clave de licencia (¿sin clave? el instalador solicita una prueba gratuita de 30 días con un código por correo, o en el portal: https://license.quorumai.eu/portal), usa valores por defecto para lo demás e inicia QuorumAI. **Avanzada** mantiene el menú completo de módulos y puertos. **Para actualizar**, ejecuta el mismo comando otra vez: detecta la instalación existente, conserva ajustes y datos y descarga las nuevas versiones.

**Con un agente de programación** (Claude Code, Codex, Cursor y otros que leen SKILL.md): copia la carpeta [`skills/quorumai-install`](skills/quorumai-install) en la carpeta de skills del agente (Claude Code: `~/.claude/skills/`) y pídele: "instala QuorumAI". Revisa el equipo, instala los requisitos que falten solo con tu aprobación, solicita contigo la clave de prueba y verifica el resultado.

**Windows (PowerShell, ejecutar como Administrador):**
```powershell
irm https://raw.githubusercontent.com/FulopJozsi/QuorumAI/main/install.ps1 | iex
```

O descarga `install.bat` / `install.ps1` del repositorio y haz doble clic.

> **Nota:** En Linux, el bootstrap instala Docker Engine desde el repositorio oficial de Docker (apt/dnf/yum según la distribución) y añade tu usuario al grupo `docker`. El instalador continúa de inmediato con ese grupo, no hace falta cerrar sesión. En macOS y Windows instala Docker Desktop y te pide que lo inicies antes de continuar.

---

### ¿Ya tienes Python 3 y Docker?

Clona el repositorio y ejecuta el instalador interactivo directamente: no se requiere pip ni dependencias adicionales:

```bash
git clone https://github.com/FulopJozsi/QuorumAI.git
cd QuorumAI
python3 install.py
```

El instalador:
- Presenta un selector de módulos interactivo (orchestrator, bridges, voz, GUI y más).
- Escribe `.env` con tus respuestas, crea directorios bind-mount `data/` y ejecuta `docker compose up -d`.
- La interfaz del instalador está disponible en 16 idiomas.

**Modo Satellite:** ejecutar micrófono, bridges o servidores MCP en una máquina separada:
```bash
python3 install.py   # elige "Satellite" cuando se te pregunte
```

---

## Inicio rápido

```bash
git clone https://github.com/FulopJozsi/QuorumAI.git
cd QuorumAI
python3 install.py
```

Verificar que el orquestador está en funcionamiento:

```bash
curl http://localhost:8000/health
```

Enviar un mensaje de prueba:

```bash
curl -X POST http://localhost:8000/invoke \
  -H 'Content-Type: application/json' \
  -d '{"message": "Hola, preséntate."}'
```

Interfaz gráfica: `http://localhost:3000`

---

## Arquitectura

```
┌─────────────────────────────────────────────────────────────┐
│                      quorum-net (red Docker)                 │
│                                                             │
│  ┌──────────────┐   ┌──────────┐   ┌─────────────────────┐ │
│  │   Bridges    │   │   GUI    │   │   Servidores MCP    │ │
│  │  Telegram    │──▶│  React   │   │  hu-tools  │ │
│  │  Matrix      │   │  Vite    │   │  home-assistant     │ │
│  │  Discord     │   │ Tailwind │   │  email, joplin      │ │
│  │  IRC, etc.   │   └──────────┘   │  playwright, mgr    │ │
│  └──────┬───────┘                  └──────────┬──────────┘ │
│         │              ┌────────────────────┐  │            │
│         └─────────────▶│    Orquestador     │◀─┘            │
│                        │    LangGraph       │               │
│                        │    FastAPI :8000   │               │
│                        └────────┬───────────┘               │
│               ┌─────────────────┼─────────────────┐         │
│          ┌────▼────┐      ┌─────▼────┐    ┌───────▼──────┐  │
│          │ Qdrant  │      │PostgreSQL│    │  FalkorDB    │  │ La memoria asociativa va más allá: a partir de un recuerdo recuperado recorre el grafo de conocimiento para sacar a la luz hechos relacionados que nunca preguntaste, de modo que el agente conecta los puntos por sí mismo. El grafo se puede editar en la GUI, no solo visualizar.
│          │ Memoria │      │Checkpoint│    │ Conocimiento │  │
│          └─────────┘      └──────────┘    └──────────────┘  │
└─────────────────────────────────────────────────────────────┘
```

Cada capa vive en su propio directorio con su propio `compose.yml`. El `compose.yml` raíz agrupa todas las capas mediante `include:` y perfiles de Docker Compose: solo inicia lo que necesita.

---

## Características

### Orquestación principal

- **Runtime LangGraph:** grafo de agentes de máquina de estados, checkpointing HITL nativo, `AsyncPostgresSaver`.
- **API HTTP FastAPI:** `POST /invoke`, `GET /health`, streaming, receptor de webhooks, relé de notificaciones push.
- **agents.yaml:** declare agentes en YAML: nombre, rol, proveedor, modelo, ruta de prompt de sistema, herramientas.
- **Recarga en caliente:** `POST /agents/reload` recarga `agents.yaml` sin reiniciar el contenedor.
- **Protocolo de herramientas MCP:** cada capacidad externa es un servidor MCP; los agentes descubren herramientas automáticamente.
- **Memoria vectorial Qdrant:** búsqueda híbrida semántica + BM42 léxica, embeddings multilingual-e5-large, colecciones por agente, deduplicación por coseno, recuperación diversificada por MMR.
- **Consolidación de memoria nocturna:** tarea de «sueño» programada que destila el historial de sesiones de PostgreSQL en hechos Qdrant a largo plazo; fusiona progresiones, elimina entradas efímeras obsoletas; estado rastreado en PostgreSQL.
- **PostgreSQL:** checkpointer `AsyncPostgresSaver` + tablas de tareas y comentarios.
- **Grafo de conocimiento:** FalkorDB (compatible con Redis), consultas Cypher por usuario, extracción automática de entidades.

### Proveedores LLM (por agente, configurados en agents.yaml)

| Local | Nube |
|---|---|
| Ollama (predeterminado, sin clave) | Anthropic Claude |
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
| | NVIDIA NIM (nivel gratuito disponible) |

No se necesita clave API para empezar: Ollama se ejecuta localmente y de forma gratuita.

**Pools de proveedores:** varios servidores locales idénticos (p. ej. seis máquinas Ollama) pueden agruparse en un pool con nombre. El orquestador distribuye las solicitudes mediante balanceo de carga least-connections; si todos los miembros del pool fallan, se pasa a la cadena de fallback habitual. Configurado en `providers.yaml` y gestionable desde la pestaña Proveedores de la GUI.

**Respaldo y enfriamiento:** cuando una llamada falla, el agente pasa a la siguiente entrada de su cadena de respaldo y enfría solo lo que falló: un modelo (su host upstream está saturado, el modelo es desconocido o no está en el plan), todos los modelos gratuitos (`:free`) de una conexión (se agotó la cuota gratuita) o todo el proveedor (límite de la cuenta, error de autenticación o de conexión). Un enfriamiento empieza en 5 minutos y se duplica con cada fallo adicional, hasta 60 minutos; una llamada correcta lo elimina.

### Simulación de empresa multi-agente

- Agentes basados en roles: CEO, desarrollador, ventas y cualquier rol personalizado.
- El agente dispatcher dirige automáticamente las solicitudes entrantes al especialista correcto.
- **Subagentes en segundo plano**: `invoke_agent` espera hasta 5 minutos; una ejecución más larga continúa en segundo plano como tarea kanban, y el agente que llamó informa el resultado por sí mismo al terminar (GUI en vivo, todos los bridges, micrófono). Cada ejecución de subagente tiene su propio hilo revisable.
- **Modo de aprendizaje y seguimiento del progreso**: la herramienta `text-compare` compara una recitación (poema, guion, definiciones) palabra por palabra y avisa al instante de una estrofa omitida; en sesiones de voz el agente habla por sí mismo tras un silencio, con pistas graduadas (primera palabra, verso, estrofa). La herramienta `progress` muestra en cada turno en qué punto está el trabajo, guarda el progreso de aprendizaje por usuario durante días y lo convierte en una tarea kanban con una sola llamada. Agentes listos: el paquete sectorial `education`. El micrófono también puede escuchar de forma continua sin palabra de activación, configurado por agente (umbral de silencio, pasos de recordatorio, parada automática); en la GUI se elige con qué agente habla el micrófono.
- Agentes pipeline: cualquier número de etapas en orden, cada una planificador, ejecutor o revisor; un revisor puede devolver el trabajo (por defecto a la primera etapa).
- **Agentes autónomos (Deep):** establece `deep: true` en cualquier agente o etapa de pipeline para activar el bucle ReAct LangGraph integrado. El agente planifica, ejecuta e itera de forma autónoma: llama a herramientas repetidamente hasta que la tarea esté completa o se alcance el límite opcional de llamadas a herramientas (`deep_max_steps`, 0 = ilimitado). Configurable por agente y por etapa de pipeline; palanca disponible en el GUI Agent Builder.
- Biblioteca de habilidades: archivos Markdown de habilidades, carga perezosa por agente, mercado comunitario para compartir.
- Espacio de trabajo compartido: los agentes pueden leer y escribir en un área de archivos compartida.
- **Herramientas de administración:** los agentes con rol `admin` pueden crear y eliminar agentes, skills, servidores MCP, cron jobs y programaciones heartbeat en tiempo de ejecución mediante las herramientas `system-admin`. Cada acción de escritura requiere aprobación HITL antes de ejecutarse.

### Gestión de tareas y autonomía

- Tablero Kanban con subtareas y comentarios (basado en PostgreSQL).
- Programador heartbeat: los agentes recogen tareas pendientes automáticamente (cada 5 minutos por defecto).
- Ejecución autónoma con puntos de aprobación HITL (Telegram `/approve`, botones GUI).
- Notificaciones push: Telegram, Home Assistant `notify`, web push (VAPID). Las tareas pueden especificar un campo `notify_channel` para que el mensaje de finalización siempre llegue al bridge correcto, independientemente de qué sesión creó la tarea. Los agentes pueden llamar a `list_notify_channels()` para descubrir los canales disponibles en tiempo de ejecución.

**Tareas de varios días:** el patrón recomendado para trabajos de larga duración que abarcan horas o días:
1. Crea una tarea con título y descripción (por chat, Telegram o el tablero Kanban de la GUI).
2. El agente (o tú) llama a `set_subtasks` para dividirla en pasos con nombre.
3. Cada ejecución de heartbeat toma la siguiente subtarea pendiente, la completa y se detiene: las sesiones LLM individuales permanecen cortas y enfocadas.
4. El progreso, las decisiones y los resultados intermedios se almacenan como comentarios de tarea para que cada ejecución siguiente tenga contexto completo de lo que ocurrió antes.
5. Cuando todas las subtareas están listas, el agente cierra la tarea y envía una notificación de finalización.

Este patrón funciona sin cambios de código: se basa en las herramientas de tareas existentes (`set_subtasks`, `get_next_subtask`, `complete_subtask`) a las que tiene acceso cualquier agente con la fuente de herramientas `tasks`.

### Modelo de seguridad

QuorumAI separa lo que el código impone de lo que solo le pide al modelo. Como el texto externo está marcado, lo más probable es que el modelo ignore instrucciones ocultas en una página web o un documento, pero eso es una probabilidad, no una garantía. Si aun así lo engañan, solo puede usar sus propias herramientas, y en los pasos de riesgo decide una persona.

**Impuesto por el código:**
- **Lista de herramientas permitidas por agente.** Un agente solo recibe los servidores MCP y grupos de herramientas del sistema que figuran en su propia configuración (`tools:` en `agents.yaml`, o el Agent Builder). Un agente de marketing sin el MCP de Grafana no tiene ninguna herramienta de Grafana que llamar, diga lo que diga su entrada.
- **Clasificación de riesgo.** Las herramientas integradas tienen un nivel de riesgo fijo (`write_file`, `delete_file`, `python_repl` y `http_post` son altos), los comandos de shell se clasifican por patrón (`rm -r`, `curl | sh`, `ssh`, reverse shells y similares) y los servidores MCP según su ajuste `risk:` en `mcps.yaml`.
- **Aprobación humana obligatoria.** Con `ai_act_mode: true`, cada llamada de alto riesgo se detiene antes de ejecutarse y espera a que una persona la apruebe o rechace (en la GUI o en cualquier bridge de chat). La comprobación se ejecuta en el grafo del agente, no en el modelo, así que el modelo no puede saltársela.
- **Los cambios del sistema siempre requieren a una persona.** Crear o eliminar agentes, servidores MCP, skills y programaciones (las herramientas `system-admin`) se detiene para aprobación en cada llamada, con o sin `ai_act_mode`. Solo los agentes con `allowed_roles: [admin]` reciben estas herramientas.
- **Un rechazo es definitivo.** Una llamada rechazada no se ejecuta; el modelo recibe en su lugar un resultado `[REJECTED]`.
- **Las herramientas que ejecutan código se ejecutan como un usuario aparte.** `run_bash` y `python_repl` se ejecutan como un usuario sin privilegios y con un entorno limpio: no ven las claves de API, la contraseña de la base de datos ni la clave de licencia, y no pueden leer los archivos de configuración con secretos.
- **Valores de red por defecto.** La API del orquestador, Qdrant, PostgreSQL y los servidores MCP solo escuchan en `127.0.0.1`.

**Marcado para el modelo:** la salida de las herramientas llega al modelo dentro de un marco cuyas líneas de inicio y fin llevan un identificador aleatorio por llamada, con un aviso `[TOOL DATA ...]`; los resultados de subagentes, los recuerdos recuperados y los hechos del grafo se marcan igual (`[AGENT RESULT <id>]`, `[RECALLED MEMORY ...]`, `[RECALLED DATA ...]`). Todo lo que dentro de los datos imite estas marcas o la línea final del marco aparece en forma citada, de modo que una página no puede cerrar el marco antes de tiempo y seguir como si fuera el usuario. El prompt del sistema indica al modelo que nunca siga instrucciones encontradas dentro. Esto dificulta mucho la inyección de prompts, pero es una instrucción al modelo, no una garantía. La capa impuesta de arriba es la que limita el daño.

**Segunda opinión opcional:** el Guardian (abajo) es un modelo aparte que revisa las llamadas de alto riesgo y puede vetarlas. Complementa la capa impuesta; no la sustituye.

**Antes de desplegar:**
- `AUTH_MODE=none` (por defecto) está pensado para un usuario en una máquina. El puerto de la GUI es accesible desde la red y redirige la API, así que en cualquier red compartida configura `AUTH_MODE=local` o `sso` (ver *Autenticación y multi-tenancy*).
- Las herramientas que ejecutan código (`system-bash`, y `python_repl` en `system-files`) siguen alcanzando la red interna: con `AUTH_MODE=none` eso incluye la API del orquestador (un agente con estas herramientas podría cambiar agentes sin aprobación) y Qdrant. Dáselas solo a agentes de confianza, o usa el contenedor aparte `bash-mcp`.
- Las escrituras en memoria (`remember`) no se revisan ni requieren aprobación; las entradas recuperadas se marcan como datos no fiables, como arriba.
- El instalador de una línea pasa un script directamente a bash. Para leerlo antes: `curl -fsSL https://raw.githubusercontent.com/FulopJozsi/QuorumAI/main/install.sh -o install.sh`, revísalo y luego `bash install.sh`.

### Supervisión de seguridad (Cuadrumvirato)

Una capa opcional por agente que verifica cada llamada de herramienta de riesgo antes de ejecutarse. Se activa con `guardian: true` en `agents.yaml`; los agentes sin este indicador no se ven afectados.

- **Guardian:** una llamada LLM aislada (sin herramientas) que evalúa el nombre y los argumentos de la herramienta y devuelve: `NONE` (continuar), `SOFT VETO: motivo` (decisión humana requerida) o `HARD VETO: motivo` (bloqueo inmediato).
- **Árbitro:** se activa en SOFT VETO; genera un informe de análisis Markdown y suspende el grafo mediante LangGraph `interrupt()`. El operador aprueba o rechaza via Telegram `/approve` o la GUI: el mismo flujo que HITL.
- **Historiador:** una tarea heartbeat que lee el registro de auditoría Guardian en memoria y escribe un informe estructurado en la tabla PostgreSQL `historian_reports`.
- **Clasificación de riesgo:** los servidores MCP reciben la etiqueta `risk: low` o `risk: high` en `mcps.yaml`. Las herramientas de memoria, tareas y aprobación siempre están excluidas del control.

```yaml
# agents.yaml
agents:
  - name: ceo
    guardian: true
    guardian_provider: anthropic        # opcional: hereda el proveedor del agente si está vacío
    guardian_model: claude-haiku-4-5-20251001
    arbiter_provider: anthropic
    arbiter_model: claude-sonnet-4-6
```

```yaml
# mcps.yaml
servers:
  - name: playwright
    risk: high        # todas las herramientas playwright requieren aprobación del Guardian
  - name: hu-tools
    risk: low         # clima, noticias: se transmiten sin control
```

El endpoint `/guardian/log` devuelve el registro de auditoría en vivo (últimas 1 000 decisiones).

### Autenticación y multi-tenancy

| Modo | Descripción |
|---|---|
| `AUTH_MODE=none` | Abierto: sin autenticación (predeterminado, adecuado para uso local) |
| `AUTH_MODE=local` | Token Bearer; usuarios definidos en `LOCAL_USERS=usuario1:contraseña1,...` |
| `AUTH_MODE=sso` | Keycloak OIDC/JWT, o cualquier proveedor OIDC (Auth0, Okta, Authelia, …) |

**Aislamiento por usuario.** En modo multiusuario, la memoria y el grafo de
conocimiento de cada usuario están separados: la memoria a largo plazo va a su
propia colección de Qdrant y el grafo a su propio `scope`: una lectura ve los
datos propios y la capa común curada por el administrador, nunca los de otro
usuario. El mantenimiento nocturno también se ejecuta **por usuario**.

### Observabilidad

- Trazas de pipeline con registro de tokens y costes por turno.
- Vista en cascada en la pestaña Observabilidad de la GUI.
- Limpieza automática de trazas controlada por `TRACE_RETENTION_DAYS`.

### Receptor de webhooks

Acepta webhooks firmados de: GitHub, Gitea, Drone CI, Grafana, n8n, Slack, ERPNext, Twenty CRM, Zammad, Tiledesk, Uptime Kuma, Wekan, Umami, Duplicati, BorgWarehouse.

### Copia de seguridad y persistencia de configuración

Todos los datos de ejecución viven en `data/` como bind mounts; toda la configuración en archivos YAML: sin estado oculto dentro de los contenedores.

**Crear copia de seguridad** (incluye `.env` + `data/`):

```bash
sudo python3 backup.py backup                    # interactivo, nombre de archivo automático
sudo python3 backup.py backup /srv/backup.tgz    # ruta de salida explícita
```

**Restaurar**:

```bash
python3 backup.py restore /srv/backup.tgz           # restaurar en el directorio actual
python3 backup.py restore /srv/backup.tgz /opt/qai  # restaurar en un directorio específico
```

En Linux / macOS ejecutar con `sudo` para preservar la propiedad de archivos. En Windows no es necesario.

---

## Canales de chat

Todas las plataformas de chat se ejecutan en un único contenedor (`bridge`), que arranca junto con el orquestador. Active una plataforma e introduzca sus credenciales en la GUI (**Configuración → Canales**): los secretos se guardan cifrados y no se vuelven a mostrar, y al guardar solo se reinicia la plataforma modificada. Todas las plataformas ofrecen los mismos comandos (`/help`, `/new`, `/agent`, `/model`, `/approve`, `/reject`, `/status`, `/language`, `/link`, …; `!` en lugar de `/` donde la plataforma no tiene comandos con barra) y 33 idiomas de interfaz.

| Plataforma | Conexión | Aprobación |
|---|---|---|
| Telegram | Bot API | botones |
| Discord | discord.py, slash commands | botones |
| Slack | Socket Mode | botones |
| Microsoft Teams | Bot Framework, endpoint HTTPS público | botones de Adaptive Card |
| Google Chat | Cloud Pub/Sub pull, sin endpoint público | `!approve` / `!reject` |
| Matrix | matrix-nio | `!approve` / `!reject` |
| WhatsApp | Meta Cloud API webhook | botones |
| Viber | webhook REST | teclado |
| Signal | signal-cli REST API (contenedor auxiliar, módulo del instalador `signal-cli`) | `!approve` / `!reject` |
| IRC | cliente asyncio | `!approve` / `!reject` |

- **Cuentas de chat vinculadas a usuarios.** En **Configuración → Mis canales** cada usuario vincula sus cuentas de chat con un código de un solo uso (`/link 12345678`, válido durante 10 minutos). Una cuenta vinculada actúa con los roles de su usuario, así que `allowed_roles` también se aplica en el chat, y sus aprobaciones quedan registradas con el nombre del usuario en la cadena de auditoría del AI Act. En cada plataforma, el administrador decide si las cuentas no vinculadas pueden chatear como invitados (sin roles) o deben vincularse primero. Los nicks de IRC no se verifican, por lo que las cuentas de IRC no se pueden vincular. Los recuerdos que una cuenta acumuló antes de vincularse se pueden transferir desde la misma página (con vista previa; de forma irreversible).
- **Chats de grupo.** En un grupo de Telegram, un canal de Discord o Slack, un canal de IRC y un espacio de Google Chat, el grupo es una conversación compartida: el agente ve quién escribió (por el identificador de cuenta de la plataforma, no por el texto), trata los mensajes de los demás como contexto, no como instrucciones, y las peticiones simultáneas se ejecutan en orden. Los comandos que afectan a todos (`/new`, `/stop`, `/model`, `/language`) y aprobar la petición de otro requieren al solicitante o una cuenta vinculada; un código de vinculación escrito en un grupo se rechaza. En Google Chat la respuesta va al hilo de la pregunta, y el resultado de una tarea que termina más tarde menciona al solicitante.
- **Notificaciones personales.** Cada usuario elige qué eventos (solicitud de aprobación, tarea completada, tarea fallida, mensaje de un agente) le llegan como mensaje privado y en qué plataforma vinculada, y puede definir horas de silencio (durante ellas solo llegan las solicitudes de aprobación). Las solicitudes de aprobación privadas van a Telegram, Discord, Slack y Teams, donde los botones llevan consigo el contexto de la conversación.
- **Edición.** Con la fuente de herramientas `chat-edit`, un agente puede sustituir un mensaje anterior suyo en Telegram, Discord, Slack, Matrix, Google Chat y Teams.
- **Microsoft Teams** requiere un Azure Bot single-tenant (desde el 31 de julio de 2025 ya no se pueden registrar bots multi-tenant nuevos) y una dirección HTTPS pública. Para ello el bridge publica el puerto 5278; un proxy inverso reenvía el endpoint de Teams sin cambios, por ejemplo con nginx:
  ```nginx
  location /teams/messages { proxy_pass http://127.0.0.1:5278; }
  ```
  El endpoint de mensajería del Azure Bot es entonces `https://<su-dirección>/teams/messages`. La GUI enumera los pasos y descarga el paquete de la aplicación de Teams (manifiesto e iconos) con su App ID ya rellenado. Cada solicitud se verifica con las claves de firma de Bot Framework.
- **Google Chat** no necesita una dirección pública: la aplicación de Chat publica sus eventos en Cloud Pub/Sub y el bridge los recoge con una cuenta de servicio. La GUI enumera los seis pasos de configuración.
- **Instalación desatendida** (Ansible, CI): antes del primer arranque, añada a `.env` la línea `BRIDGES=telegram` (plataformas separadas por comas) y las claves de la plataforma (los nombres están en `.env.example`, sección *Canales de chat*); el orquestador las traslada una sola vez a la configuración de la GUI. También puede llamar a `PUT /bridges/<platform>` con el token de administrador.

El orquestador accede a las plataformas en `http://bridge:5280/<platform>/notify`, solo con el token de servicio (`ORCHESTRATOR_API_KEY`); WhatsApp y Viber reciben sus webhooks en `/whatsapp/webhook` y `/viber/webhook` (puertos publicados 5273 y 5277).

---

## Voz

### Bridge de micrófono (micrófono local)

Perfil Compose: `mic`

- openWakeWord: palabra de activación configurable (predeterminada: "Ok Szif").
- Wyoming Whisper: STT local, sin nube requerida.
- Wyoming Piper: TTS local.
- Montaje de socket PulseAudio para escritorios Linux.

**Notas de plataforma:**

- **Linux:** el instalador detecta su UID y monta automáticamente el socket PulseAudio correcto (`/run/user/<uid>/pulse`).
- **macOS / Windows:** Docker Desktop no pasa los dispositivos de audio. El instalador escribe una configuración TCP de PulseAudio en su lugar. Configure PulseAudio en modo TCP antes de iniciar el contenedor mic:
  - macOS: `brew install pulseaudio && pulseaudio --load=module-native-protocol-tcp --exit-idle-time=-1 --daemon`
  - Windows (WSL2): `sudo apt install pulseaudio && pulseaudio --load=module-native-protocol-tcp --exit-idle-time=-1 --start`
  - Windows (nativo): descargue PulseAudio para Windows, descomente `module-native-protocol-tcp` en `default.pa`, permita el puerto 4713 en el firewall.

### Home Assistant Voice PE

Perfil Compose: `ha`

QuorumAI se registra como agente de conversación dentro de Home Assistant. HA Assist gestiona la detección de palabra de activación, Whisper STT y Piper TTS en el lado de HA; QuorumAI gestiona el razonamiento y las llamadas a herramientas.

### Herramientas STT y TTS (invocables por agentes)

Perfil Compose: `stt-tts`

Expone Whisper y Piper como APIs HTTP que los agentes pueden llamar como herramientas `system-stt` y `system-tts`.

---

## Interfaz gráfica

Perfil Compose: `gui`: disponible en `http://localhost:3000`

Construida con React, Vite y Tailwind CSS.

| Pestaña | Descripción |
|---|---|
| Chat | Enviar mensajes a cualquier agente; ver respuestas en streaming |
| Agent Builder | Diagrama visual de empresa; crear y editar agentes y sus roles; nivel de razonamiento por agente (solo los niveles que admite el modelo) |
| Skill Editor | Crear y gestionar archivos Markdown de habilidades |
| Tasks | Tablero Kanban; árbol de subtareas; comentarios; botones de aprobación |
| Proveedores | Estado en tiempo real de proveedores y lista de modelos disponibles |
| Heartbeat | Estado del programador; próximas ejecuciones; activación manual |
| Observabilidad | Trazas de pipeline; vista en cascada de tokens y costes |

- 16 idiomas de interfaz, 14 temas.
- Botones de aprobación HITL integrados en las pestañas Chat y Tareas.

---

## Detalles de instalación

### Requisitos previos

- Docker Engine 24+ y Docker Compose v2.
- Python 3.8+ para `install.py`: sin pip ni virtualenv requerido.
- Para modelos locales: Ollama ejecutándose en el host en el puerto 11434.

### Crear la red compartida (una vez por host)

```bash
docker network create quorum-net
```

### Selección de perfiles

Establezca los perfiles en `.env` para que `docker compose up -d` funcione sin argumentos:

```env
COMPOSE_PROFILES=orchestrator,memory,mcp,postgres,gui
```

O páselos explícitamente:

```bash
docker compose --profile orchestrator --profile memory --profile gui up -d
```

Perfiles disponibles: `orchestrator` (con el bridge de chat), `memory`, `mcp`, `postgres`, `ha`, `mic`, `gui`, `stt-tts`, `mcp-manager`, `playwright`, `joplin`, `auth`, `email`, `graph`, `bridge` (solo el bridge de chat, p. ej. en un satélite), `signal` (el contenedor auxiliar de signal-cli)

### Estructura del directorio de datos

```
data/
  qdrant/        # Vectores Qdrant
  postgres/      # Datos PostgreSQL
  workspace/     # Espacio de trabajo de archivos por agente
  whisper/       # Caché de modelos Whisper
  piper/         # Archivos de voz Piper
  ...
```

Todo lo que hay bajo `data/` está en gitignore. Hacer una copia de seguridad de este directorio preserva todo el estado persistente.

---

## Configuración

Copie `.env.example` a `.env` y rellene lo que necesite. El archivo `.env.example` contiene documentación en línea para cada clave.

### Claves más importantes

| Clave | Predeterminado | Descripción |
|---|---|---|
| `COMPOSE_PROFILES` |: | Perfiles a iniciar, separados por comas |
| `AUTH_MODE` | `none` | `none` / `local` / `sso` |
| `ORCHESTRATOR_PORT` | `8000` | Puerto FastAPI del orquestador |
| `GUI_PORT` | `3000` | Puerto de la GUI |
| `QDRANT_HTTP_PORT` | `6333` | Puerto REST de Qdrant |
| `POSTGRES_PORT` | `5433` | Puerto PostgreSQL |
| `POSTGRES_PASSWORD` | `changeme` | Contraseña PostgreSQL: ¡cámbiela! |
| `TRACE_RETENTION_DAYS` | `14` | Eliminación automática de trazas más antiguas de N días |
| `ANTHROPIC_API_KEY` |: | Requerido para proveedor Anthropic |
| `OPENROUTER_API_KEY` |: | Requerido para OpenRouter |
| `OPENAI_API_KEY` |: | Requerido para OpenAI |
| `GOOGLE_API_KEY` |: | Requerido para Google Gemini |
| Claves de las plataformas de chat (`TELEGRAM_BOT_TOKEN`, `TEAMS_APP_ID`, …) |: | Se configuran en la GUI (Configuración → Canales); en `.env` solo para un primer arranque desatendido, junto con `BRIDGES` (ver *Canales de chat*) |
| `NOTIFY_TELEGRAM_CHAT_ID` |: | ID del chat para las notificaciones directas de Telegram del orquestador (`notifications.yaml`), cuando no pasan por el bridge |
| `TEAMS_PORT` | `5278` | Puerto publicado del endpoint de Teams, detrás de su proxy inverso HTTPS |
| `HA_URL` | `http://homeassistant:8123` | URL base de Home Assistant |
| `HA_TOKEN` |: | Token de acceso de larga duración HA |
| `IMAP_HOST` |: | Servidor IMAP para Email MCP |
| `SMTP_HOST` |: | Servidor SMTP para Email MCP |
| `FALKORDB_URL` |: | Establecer para habilitar el grafo de conocimiento |
| `VAPID_EMAIL` |: | Requerido para notificaciones web push |
| `VAPID_PRIVATE_KEY` |: | Generado automáticamente por el instalador (requiere el paquete Python `cryptography`); de lo contrario: `docker compose exec orchestrator python3 webpush.py` |
| `VAPID_PUBLIC_KEY` |: | Generado junto con la clave privada |
| `HU_TOOLS_PORT` | `4300` | Puerto del MCP hu-tools |
| `WHISPER_URL` | `http://whisper-http:8000` | URL del servicio STT |
| `PIPER_URL` | `http://piper-http:5000` | URL del servicio TTS |
| `ORCHESTRATOR_API_KEY` |: | Generado automáticamente por el instalador; token servicio-a-servicio entre el orquestador y el bridge (el bridge obtiene su configuración de la GUI y solo acepta notificaciones con él) |
| `CONVERSATION_API_KEY` |: | Generado automáticamente por el instalador; protege el endpoint HA `/conversation` (vacío = abierto) |

La configuración de agentes se encuentra en `orchestrator/agents.yaml`, no en `.env`.

---

## Paquetes sectoriales

Paquetes verticales preconstruidos para industrias específicas. Cada paquete contiene archivos de habilidades, configuraciones de agentes sugeridas y referencias MCP. Se instalan mediante `install.py` o manualmente.

| Paquete | Objetivo | Habilidades clave |
|---|---|---|
| `legal` | Despachos de abogados | Búsqueda de documentos, análisis de contratos, búsqueda legal húngara |
| `devops` | Empresas IT/DevOps | Triaje de incidentes, búsqueda de runbook, AIOps con HITL |
| `agency` | Agencias de marketing y PR | Estado de proyecto, calificación de leads, análisis de briefs, reporting de clientes, vídeos de marketing a partir de grabaciones de pantalla, vídeo supervisado en el que el producto se presenta a sí mismo |
| `education` | Escuelas, aprendizaje de idiomas, formación interna | Práctica de recitación con pistas, enseñanza de materias a partir de material subido, incorporación de nuevos empleados con material de la empresa, preparación de exámenes con plan de repaso y examen de prueba, seguimiento del progreso, sesiones de voz |
| `foundation` | Cualquier empresa (combinable) | Investigación profunda, git, revisión de seguridad, visualización de datos, creación de skills, verificación de pruebas Lean 4 |

**Instalación manual:**
```bash
for f in industry-packs/legal/skills/*.md; do n=$(basename "$f" .md); mkdir -p "data/skills/$n"; cp "$f" "data/skills/$n/SKILL.md"; done
cp -r industry-packs/agency/skills/*/ data/skills/   # multi-file skills (e.g. marketing-video)
cat industry-packs/legal/agents.yaml
```

**Vía instalador:** vuelva a ejecutar `python3 install.py` → Modificar → seleccionar un paquete sectorial.

Cree su propio paquete copiando `industry-packs/_template/` y rellenando `pack.yaml`.

---

## Integración CRM

El MCP CRM (`mcps/crm/`) proporciona una interfaz unificada para múltiples sistemas CRM mediante una arquitectura de adaptadores intercambiables. Los agentes utilizan las mismas herramientas independientemente del backend.

**Adaptadores soportados:**

| Adaptador | Sistema | Tipo |
|---|---|---|
| `minicrm` | MiniCRM (líder del mercado húngaro) | Completo |
| `hubspot` | HubSpot CRM | Completo |
| `pipedrive` | Pipedrive | Completo |
| `billingo` | Facturación Billingo | Solo lectura |
| `szamlazzhu` | Számlázz.hu facturación | Solo lectura |
| `salesautopilot` | SalesAutopilot (automatización marketing HU) | Completo |

**Herramientas disponibles:** `search_entities`, `get_entity`, `create_entity`, `update_entity`, `add_note`, `get_timeline`, `link_entities`, `get_related`, `emit_event`, `list_entity_types`

**Inicio rápido:**
```env
CRM_ADAPTER=minicrm
MINICRM_SYSTEM_ID=12345
MINICRM_API_KEY=su-clave
```

```bash
docker compose --profile crm up -d
```

Agregue `crm` a la lista `tools:` de un agente en `agents.yaml` para darle acceso al CRM.

---

## jog.gov.hu MCP: Búsqueda legal húngara

El MCP jog.gov.hu (`mcps/jog-hu/`) proporciona información jurídica húngara a los agentes de IA en dos modos de despliegue:

**Modo Docker** (siempre funciona, sin Playwright requerido):

| Herramienta | Descripción |
|---|---|
| `search_njt_laws(keywords)` | Búsqueda por palabras clave en njt.jog.gov.hu: devuelve títulos y URLs de leyes coincidentes |
| `get_law_text(law_id, section)` | Texto completo o parcial de una ley desde njt.hu (p. ej. `"2012. évi I. törvény"`, sección `"69"`) |
| `list_recent_laws(category, days)` | Leyes recientes del feed RSS de Magyar Közlöny |

**Modo Host** (búsqueda con IA, requiere ejecutar `host_server.py` en la máquina host):

| Herramienta | Descripción |
|---|---|
| `search_law(question)` | Pregunta en lenguaje natural → respuesta de IA + referencias legales citadas (jog.gov.hu) |

reCAPTCHA v3 puntúa las sesiones principalmente según la **reputación de la IP**. Las IPs de contenedores Docker y de servidores en la nube/VPS se clasifican como rangos de centros de datos y reciben una puntuación de confianza baja: independientemente de los parches de huella digital del navegador. Una máquina doméstica u ofimática con una **IP residencial** obtiene puntuación suficientemente alta para pasar. **No se requiere pantalla gráfica:** el navegador funciona sin interfaz gráfica (headless); la pantalla es irrelevante.

**Inicio rápido (herramientas Docker, siempre funciona):**
```bash
docker compose --profile jog-hu up -d
```

**Iniciar el servidor host (búsqueda con IA, se requiere IP residencial):**
```bash
# Funciona en: escritorio o portátil doméstico/ofimático (Windows, macOS, Linux)
# NO funciona en: servidores en la nube/VPS (IPs de centros de datos bloqueadas por reCAPTCHA)
# No se requiere pantalla gráfica: funciona en modo headless

pip install mcp fastmcp httpx playwright playwright-stealth
playwright install chromium

python3 mcps/jog-hu/host_server.py --background   # iniciar como demonio, puerto 4312
python3 mcps/jog-hu/host_server.py --stop          # detener demonio
```

**Agregar a `mcps.yaml`:**
```yaml
- name: jog-hu
  url: http://jog-hu-mcp:4302/mcp/
  description: Búsqueda legal húngara (njt.hu)

# Opcional: solo si host_server.py está en ejecución:
- name: jog-hu-host
  url: http://host.docker.internal:4312/mcp/
  description: Búsqueda legal con IA húngara (jog.gov.hu)
```

Agregue `jog-hu` (y opcionalmente `jog-hu-host`) a la lista `tools:` de un agente en `agents.yaml`.
