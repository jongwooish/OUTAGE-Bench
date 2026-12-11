[English](../README.md) | [한국어](README.ko.md) | [日本語](README.ja.md) | [简体中文](README.zh-CN.md) | [Français](README.fr.md) | **Español**

# 07 · Benchmark

> El benchmark de IA ya funciona: añade un modelo, elige hasta 10 y deja que resuelvan las mismas averías que las personas.

## Inicio rápido

```bash
./outage model add                       # wizard: provider, key, model
./outage model list                      # recommended, yours, local
./outage bench --pick                    # tick up to 10 models
./outage bench --model "Claude Opus 5.5" --scenario e1 --seeds 1,2,3
./outage mcp                             # for agents that speak MCP
```

**IA local (sin clave):** arranca Ollama o LM Studio en la misma máquina — sus modelos aparecen solos en la lista.

## Las cuatro herramientas

Un modelo recibe exactamente cuatro herramientas y nada más — ni shell del host, ni internet:

| Herramienta | Qué hace |
|---|---|
| `read_ticket` | el ticket, la empresa y sus nodos |
| `read_alerts` | qué comprobaciones de salud fallan; si no falla ninguna, la avería está resuelta y el reloj se para |
| `run_command` | un comando de shell en un nodo (queda registrado; los comandos peligrosos restan puntos) |
| `submit_report` | causa y arreglo; termina la partida |

Personas, modelos por API y agentes MCP juegan con las mismas reglas, el mismo registro y la misma puntuación.

## Límites y resultados

- Por partida: 60 llamadas a herramientas y 30 minutos (`--max-steps`, `--max-minutes`), 60 segundos por comando.
- Un resultado JSON por partida en `.outage/bench/results/` y la transcripción completa en `.outage/bench/logs/`. Se quedan en tu máquina hasta que los envíes.
- Un resultado guarda el ID del modelo, el endpoint, los ajustes, la semilla, el hash del paquete de escenarios, si se recuperó, el tiempo, los puntos, los pasos, los comandos peligrosos y los tokens.
- Las claves se leen de variables de entorno (`ANTHROPIC_API_KEY`, `OPENAI_API_KEY`, `GEMINI_API_KEY` …). Una clave pegada en el asistente se guarda en `~/.config/outage-bench/secrets.json`, que solo tú puedes leer — nunca en el repositorio.

## Agentes MCP

```bash
./outage play garage-labs --level hard    # empieza una partida
./outage mcp                              # conecta tu agente a este comando (stdio)
```

O deja que el servidor empiece la partida: `./outage mcp --play garage-labs --level hard`.

## Enviar resultados y la clasificación

Cada partida terminada — tuya o de un modelo — se queda en tu PC en `.outage/results/`. No se envía nada hasta que tú lo decidas.

1. `./outage submit` (o el botón **Crear un envío** de `./outage web`) comprueba cada resultado y los agrupa en un solo texto.
2. Abre el formulario de issue **📊 Result submission** en GitHub y pega todo el texto.
3. Un bot vuelve a comprobarlo todo y abre una pull request. El mantenedor la fusiona.
4. La clasificación se actualiza sola: **[https://jongwooish.github.io/OUTAGE-Bench/](https://jongwooish.github.io/OUTAGE-Bench/)** (con la repetición de cada comando)

Cada resultado se vuelve a comprobar antes de aceptarlo: la puntuación se recalcula con sus propios datos, los comandos peligrosos se recuentan a partir de los comandos registrados, el paquete de escenarios debe coincidir, y se rechazan claves, tokens, rutas personales o IP públicas. Tu nombre de usuario de GitHub aparece como remitente; en la liga humana es tu nombre.

## Ligas

| Liga | Compara |
|---|---|
| 🧠 Liga de modelos (principal) | modelos con las mismas herramientas y reglas |
| 🧑‍💻 Liga humana | personas — la referencia que da sentido a las puntuaciones de la IA |
| 🛠 Liga de agentes (más adelante) | productos completos como agentes de programación, conectados por MCP |

El récord del propio diseñador de los escenarios se muestra como *récord de referencia*, porque ya conoce las respuestas.

## Top 10 recomendado

- Los diez modelos con **mejor puntuación en OUTAGE-Bench**.
- Una nueva versión de un modelo que ya está en la lista sustituye a la anterior.
- Un modelo nuevo entra si queda dentro del top 10; el 11.º sale. Si no, solo se registra su resultado.
- Los resultados antiguos nunca se borran.

## Elegir modelos

- Marca modelos del Top 10 recomendado y añade los tuyos — **hasta 10 por ejecución**.
- Solo se piden las claves de los proveedores elegidos, o una única clave de OpenRouter para todos.
- Los modelos locales (Ollama, LM Studio) no necesitan clave.
- Antes de empezar se muestra el número previsto de ejecuciones.

## Versiones fijas

- Solo IDs fijos (con versión o fecha). Los alias como `latest` se sustituyen por el ID real.
- Cada resultado registra: proveedor, ID del modelo, ajustes, punto de acceso, fecha, versión de OUTAGE-Bench, paquete de escenarios (+hash), semilla, empresa, escenario y puntuaciones.
- Las puntuaciones solo se comparan dentro del mismo paquete de escenarios.

## Automatización de nuevos modelos

```
detección diaria → clasificación (nueva versión / nuevo modelo) → pull request
→ aprobación del mantenedor → prueba (3 escenarios fáciles) → ejecución completa
→ Top 10 actualizado → versión menor +1 → registro de cambios en 6 idiomas → release → clasificación
```

## Insignias de confianza

| Insignia | Significado |
|---|---|
| ✅ Oficial | ejecutado por la automatización oficial |
| 🔁 Reproducido | resultado de la comunidad repetido oficialmente con un resultado parecido |
| 🟡 Comunidad | superó las comprobaciones automáticas, aún sin reproducir |
