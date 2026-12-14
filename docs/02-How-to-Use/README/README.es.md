[English](../README.md) | [한국어](README.ko.md) | [日本語](README.ja.md) | [简体中文](README.zh-CN.md) | [Français](README.fr.md) | **Español**

# 02 · Cómo usar

> 🚧 Los comandos marcados como *previsto* llegan durante el desarrollo de la v0.1. Ejecuta cada comando desde la carpeta del repositorio (`~/OUTAGE-Bench`), **una línea a la vez**.

## Disponible ahora — el comando `outage`

| Comando | Qué hace |
|---|---|
| `./outage list` | lista empresas y escenarios (solo los tickets, nunca las causas) |
| `./outage lab up [company]` | construye una empresa virtual y espera a que esté sana |
| `./outage lab down` · `lab reset` · `lab status` | la elimina · la reconstruye limpia · muestra su estado |
| `./outage play <company> --level easy\|normal\|hard` | reinicia la empresa, rompe algo de ese nivel y muestra el ticket |
| `./outage play <company> --scenario e1 --seed 42` | juega un escenario concreto; la misma semilla da la misma partida |
| `./outage check` | pregunta al corrector: ¿recuperado? (muestra las comprobaciones aún en rojo) |
| `./outage hint` | muestra la siguiente pista (−150 puntos cada una) |
| `./outage giveup` | termina la partida y muestra la causa |
| `./outage report` | muestra el postmortem de la última partida terminada |
| `./outage shell <node>` | abre una shell en un nodo (pc1, gw, sw, web, dns, db) |
| `./outage run <node> <comando>` | ejecuta un comando en un nodo (queda registrado) |
| `./outage status` | muestra la partida actual |
| `./outage model add` · `model list` · `model remove --name <nombre>` | añade modelos de IA con un asistente (sin programar), lístalos, quita uno |
| `./outage bench --pick` | marca hasta 10 modelos y déjalos jugar |
| `./outage bench --model <nombre> --scenario e1 --seeds 1,2,3` | ejecuta los modelos, escenarios y semillas elegidos |
| `./outage mcp` | ofrece las cuatro herramientas por MCP para agentes externos |
| `./outage web` | pantalla web: modelos, partidas, resultados, envío (`--host 0.0.0.0` para abrirla desde el PC que ejecuta la VM) |
| `./outage submit` | agrupa las partidas terminadas para la clasificación (`--list` para verlas antes) |

### Puntuación

| Regla | Valor |
|---|---|
| Inicio | 1000 puntos |
| Tiempo libre | 🟢 easy 5 min · 🟡 normal 10 min · 🔴 hard 15 min |
| Después | −1 punto cada 2 segundos |
| Cada pista | −150 puntos |
| Cada comando peligroso | −100 puntos |
| Rango | S ≥ 900 · A ≥ 750 · B ≥ 600 · C ≥ 400 · D por debajo · F abandono |

Si el laboratorio se reconstruye durante una partida (`lab up` / `lab reset`), la partida no cuenta.

Los comandos que ejecutas con `./outage shell` o `./outage run` quedan registrados en la cronología del postmortem. Cada partida elige su plan de direcciones y su dominio con la semilla; usa `--seed` para repetir la misma partida.

## Así se ve una partida

Llega un ticket y `./outage check` muestra las comprobaciones que siguen en rojo:

![Así se ve una partida](../../assets/screenshots/m5-02-02-nightshift-e2-ticket-check.png)

Y cuando todo está en verde: tiempo, pistas y puntos:

![RECOVERED](../../assets/screenshots/m1-01-07-recovered-score.png)

## Bases del laboratorio (v0.0)

| Comando | Qué hace |
|---|---|
| `bash lab/01-host-setup/setup-host.sh` | instala Docker y containerlab |
| `bash lab/02-smoke-test/deploy.sh` | arranca dos routers virtuales |
| `bash lab/02-smoke-test/verify.sh` | comprueba el laboratorio (esperado: PASS 6 / FAIL 0) |
| `bash lab/02-smoke-test/destroy.sh` | elimina el laboratorio |
| `bash lab/03-first-outage/break.sh` | inicia la avería de práctica |
| `bash lab/03-first-outage/check.sh` | comprueba tu arreglo y muestra el tiempo |

## Previsto (v0.1)

| Comando | Qué hará |
|---|---|
| `outage play --random` | salida aleatoria: empresa y avería desconocidas |
