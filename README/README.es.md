<div align="center">

# 🚨 OUTAGE-Bench

### Son las 3 de la madrugada. El buscapersonas no para de sonar. ¿Quién lo arregla primero?

**Un simulador de averías de infraestructura y un benchmark de IA.** Construye una empresa virtual, rompe algo a propósito y deja que personas y modelos de IA lo arreglen con las mismas reglas.

[English](../README.md) | [한국어](README.ko.md) | [日本語](README.ja.md) | [简体中文](README.zh-CN.md) | [Français](README.fr.md) | **Español**

![Status](https://img.shields.io/badge/release-v0.1-brightgreen?style=for-the-badge) ![Python](https://img.shields.io/badge/Python-stdlib%20only-3776AB?style=for-the-badge&logo=python&logoColor=white) ![containerlab](https://img.shields.io/badge/containerlab-labs-0B7DBE?style=for-the-badge) ![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white) ![Debian](https://img.shields.io/badge/Debian-13-A81D33?style=for-the-badge&logo=debian&logoColor=white) ![VMware](https://img.shields.io/badge/Tested%20on-VMware%20Workstation-607078?style=for-the-badge&logo=vmware&logoColor=white) ![Languages](https://img.shields.io/badge/docs-6%20languages-8A2BE2?style=for-the-badge) [![License: MIT](https://img.shields.io/badge/License-MIT-2ea44f?style=for-the-badge)](../LICENSE)

[🏆 Clasificación](https://jongwooish.github.io/OUTAGE-Bench/) · [🌐 Codespaces](https://codespaces.new/jongwooish/OUTAGE-Bench?quickstart=1) · [📖 Paso a paso](../docs/10-Step-by-Step/README/README.es.md) · [Documentación](#-documentación) · [Registro de cambios](../CHANGELOG/README/README.es.md) · [Informar de un problema](https://github.com/jongwooish/OUTAGE-Bench/issues/new/choose)

</div>

<p align="center"><img src="../docs/assets/demo.gif" alt="Una partida de OUTAGE-Bench: ticket, comprobación, arreglo, RECOVERED" width="760"></p>

> 🎉 **v0.1 — la primera versión.**
> Cuatro empresas y 20 escenarios difíciles, personas y modelos de IA con las mismas reglas, una clasificación con repeticiones — en VMware, en tu navegador (Codespaces) o como app de Windows. CloudNine Hosting es nueva y sigue 🧪 en pruebas.

## Contenido

- [Elige cómo empezar](#-elige-cómo-empezar)
- [Cómo funciona](#-cómo-funciona)
- [Componentes principales](#-componentes-principales)
- [Las cuatro empresas](#-las-cuatro-empresas)
- [Puntuación](#-puntuación)
- [Modelos de IA](#-modelos-de-ia)
- [Inicio rápido](#-inicio-rápido)
- [Enviar a la clasificación](#-enviar-a-la-clasificación)
- [Documentación](#-documentación)
- [Estructura del proyecto](#-estructura-del-proyecto)
- [Hoja de ruta](#-hoja-de-ruta)
- [Seguridad](#-seguridad)
- [Cómo escribir un issue](#-cómo-escribir-un-issue)
- [Contribuir](#-contribuir)
- [Cita](#-cita)
- [Licencia y autor](#-licencia-y-autor)

---

## 🧭 Elige cómo empezar

| Quiero… | Empieza aquí | Necesitas |
|---|---|---|
| **Montarlo todo desde cero, despacio** | [📖 10 · Paso a paso](../docs/10-Step-by-Step/README/README.es.md) | un PC con 16 GB de RAM, VMware Workstation |
| Arreglar averías yo mismo, con cronómetro | [Inicio rápido](#-inicio-rápido) → [02 Uso](../docs/02-How-to-Use/README/README.es.md) | una VM Debian 13 |
| Dejar jugar a modelos de IA (también IA local gratuita) | [07 Benchmark](../docs/07-Bench/README/README.es.md) | la VM; Ollama o una clave de API |
| Conectar mi propio agente | [07 Benchmark → MCP](../docs/07-Bench/README/README.es.md) | un agente que hable MCP |
| Solo ver los resultados | [🏆 Clasificación](https://jongwooish.github.io/OUTAGE-Bench/) | un navegador |
| Jugar en el navegador, o con una app de Windows | [🌐 / 🪟 11 · Navegador y Windows](../docs/11-Browser-and-Windows/README/README.es.md) | una cuenta de GitHub, o Windows 10/11 |

## 🔄 Cómo funciona

```
 ① Empresa virtual   routers, switches, web, DNS, BD ... (containerlab)
 ② Escenario         qué romper y cómo comprobarlo (un archivo TOML por avería)
 ③ Motor             reiniciar → inyectar la avería → iniciar el cronómetro
 ④ Ticket            "La web no abre"  ← es todo lo que recibe el jugador
 ⑤ Jugador           una persona (shell) o una IA (4 herramientas, MCP)
 ⑥ Verificador       ¿de verdad está arreglado? → parar el cronómetro
 ⑦ Resultado         puntuación, rango, postmortem → clasificación
```

| Un laboratorio arrancado y sano | La pantalla web |
|---|---|
| ![Un laboratorio arrancado y sano](../docs/assets/screenshots/m5-01-01-nightshift-lab-up.png) | ![La pantalla web](../docs/assets/screenshots/m4-01-01-web-screen.png) |

## 🧩 Componentes principales

| Componente | Qué es | Dónde |
|---|---|---|
| **Empresas virtuales** | topologías de containerlab con software real: routers FRR, un switch, nginx, BIND9, PostgreSQL, PCs de oficina | [`companies/`](../companies) |
| **Escenarios** | un archivo TOML por avería: el ticket, la avería, comprobaciones ocultas, pistas y la respuesta, con direcciones generadas por semilla | [`data/scenarios/`](../data/scenarios) |
| **Motor** | el comando `outage`: construir, romper, cronometrar, comprobar, puntuar, registrar y escribir el postmortem | [`engine/`](../engine) |
| **Arnés de benchmark** | el mismo juego para la IA: cuatro herramientas, el bucle del agente, conexiones a modelos, hasta 10 modelos por tanda, un servidor MCP | [`bench/`](../bench) |
| **Pantalla web** | `./outage web`: modelos, partidas, resultados y envíos en tu navegador | [`bench/web_ui/`](../bench/web_ui) |
| **Clasificación** | resultados comprobados, reconstruidos automáticamente y publicados con la repetición de cada comando | [`data/results/`](../data/results) · [`site/`](../site) |
| **Laboratorios de práctica** | instalación del host, prueba con dos routers y una primera avería de práctica | [`lab/`](../lab) |

## 🏢 Las cuatro empresas

| Empresa | Tamaño | Enfoque | Estado |
|---|---|---|---|
| 🏠 Garage Labs | pequeña startup | servidores y servicios | ✅ jugable |
| 🏢 Nightshift Corp. | sede + sucursal | enrutamiento y conmutación | ✅ jugable |
| 🏫 Maple High | instituto | DHCP, VLAN, directorio | ✅ jugable |
| 🖥 CloudNine Hosting | centro de datos | redundancia y fallos en cascada | 🧪 en pruebas |

Cinco escenarios por empresa (2 easy, 2 normal, 1 hard), **20 en total**. La estructura de cada empresa es fija; detalles como los rangos de IP, los nombres de host y el lugar exacto de la avería cambian con una **semilla**, así que las respuestas no se pueden memorizar.

## 📊 Puntuación

| Regla | Valor |
|---|---|
| Inicio | 1000 puntos |
| Tiempo gratis | 🟢 easy 5 min · 🟡 normal 10 min · 🔴 hard 15 min |
| Después del tiempo gratis | −1 punto cada 2 segundos |
| Cada pista | −150 puntos |
| Cada comando arriesgado | −100 puntos |
| Rango | S ≥ 900 · A ≥ 750 · B ≥ 600 · C ≥ 400 · D por debajo · F rendirse |

Arreglar la avería rompiendo otra cosa no es una victoria limpia. OUTAGE-Bench detecta el "lo arreglé, pero de forma peligrosa".

## 🤖 Modelos de IA

- **Top 10 recomendado:** los diez modelos con mejor puntuación en el propio OUTAGE-Bench, actualizados cuando salen nuevos modelos o versiones.
- **Trae tu modelo:** añade cualquier modelo con un asistente o la pantalla web, sin programar. Los modelos locales (Ollama, LM Studio) se detectan solos y no cuestan nada.
- Elige **hasta 10 modelos por tanda** y compáralos lado a lado.
- Cada resultado registra el **ID exacto y fijo del modelo**, los ajustes, la fecha y la versión del paquete de escenarios. Nunca se usan alias como `latest`.

## 🚀 Inicio rápido

Necesitas una VM Debian 13 (4 vCPU, 8 GB de RAM, 60 GB de disco o más). ¿Primera vez con VMware o Debian? Sigue mejor **[10 · Paso a paso](../docs/10-Step-by-Step/README/README.es.md)**.

Ejecuta los comandos **de una línea en una línea**:

```bash
git clone https://github.com/jongwooish/OUTAGE-Bench.git
cd OUTAGE-Bench
bash lab/01-host-setup/setup-host.sh   # Docker + containerlab, luego cierra sesión y vuelve a entrar
./outage lab up garage-labs            # esperado: Health 4/4
./outage play garage-labs --level easy # llega un ticket, empieza el reloj
./outage check                         # ¿qué comprobaciones siguen en rojo?
./outage shell pc1                     # investiga y arregla
./outage report                        # postmortem
```

Deja que una IA local gratuita juegue la misma avería:

```bash
./outage model list                    # los modelos de Ollama aparecen solos
./outage bench --pick                  # marca hasta 10 modelos
./outage web --host 0.0.0.0            # o hazlo todo en tu navegador
```

## 🏆 Enviar a la clasificación

1. `./outage submit` junta tus partidas terminadas (tuyas y de tus modelos) en un solo texto. Antes de esto nada sale de tu PC.
2. Pégalo en el formulario de issue **📊 Result submission**.
3. Un bot vuelve a comprobar la puntuación, los comandos registrados y el paquete de escenarios, rechaza claves o datos privados, y abre una pull request.
4. Tras la fusión, el resultado aparece en la **[clasificación](https://jongwooish.github.io/OUTAGE-Bench/)** con una repetición.

| Insignia | Significado |
|---|---|
| ✅ Oficial | ejecutado por la automatización oficial |
| 🔁 Reproducido | un resultado de la comunidad repetido oficialmente con un resultado parecido |
| 🟡 Comunidad | pasó las comprobaciones automáticas |
| 📐 Referencia | las partidas del propio diseñador de los escenarios (sin clasificar) |

## 📚 Documentación

| Documento | Qué contiene |
|---|---|
| [01 · Primeros pasos](../docs/01-Get-Started/README/README.es.md) | qué necesitas y qué funciona hoy |
| [02 · Uso](../docs/02-How-to-Use/README/README.es.md) | todos los comandos `outage` y las reglas de puntuación |
| [03 · Guía de escenarios](../docs/03-Scenario-Guide/README/README.es.md) | empresas, escenarios y niveles de dificultad |
| [04 · Conceptos](../docs/04-Concepts/README/README.es.md) | las ideas detrás del proyecto |
| [05 · Arquitectura](../docs/05-Architecture/README/README.es.md) | cómo encajan el motor, el verificador y el benchmark |
| [06 · Configuration](../docs/06-Configuration/README/README.es.md) | la referencia corta de instalación |
| [07 · Benchmark](../docs/07-Bench/README/README.es.md) | modelos de IA, las cuatro herramientas, MCP, envíos, ligas |
| [08 · Solución de problemas](../docs/08-Troubleshooting/README/README.es.md) | problemas reales encontrados al construirlo |
| [09 · Referencia](../docs/09-Reference/README/README.es.md) | archivos, formatos y ajustes |
| [10 · Paso a paso](../docs/10-Step-by-Step/README/README.es.md) | **de un PC vacío a la clasificación, despacio, con VMware** |
| [11 · Navegador y Windows](../docs/11-Browser-and-Windows/README/README.es.md) | **GitHub Codespaces, la app de Windows y las ejecuciones oficiales** |
| [Registro de cambios](../CHANGELOG/README/README.es.md) | qué ha cambiado |

## 🗂 Estructura del proyecto

```text
OUTAGE-Bench/
├── outage            ← el comando que ejecutas
├── engine/           ← motor del juego: laboratorios, escenarios, cronómetro, verificador, puntuación, registro, postmortem, resultados
├── bench/            ← benchmark de IA: cuatro herramientas, bucle del agente, proveedores, asistente de modelos, servidor MCP, pantalla web
├── companies/        ← empresas virtuales (topologías de containerlab y configuraciones)
├── data/
│   ├── scenarios/    ← un archivo TOML por avería
│   └── results/      ← resultados aceptados de la clasificación (oficial, comunidad, humanos)
├── site/             ← páginas de la clasificación y de las repeticiones (GitHub Pages)
├── lab/              ← instalación del host, prueba de humo, primera avería de práctica
├── windows/              ← app de Windows (lanzador de PowerShell, compilado a .exe en cada release)
├── .devcontainer/        ← edición de navegador (GitHub Codespaces)
├── examples/         ← cómo escribir tu propio escenario
├── tools/            ← comprobaciones y generadores: docs, escenarios, privacidad, resultados, sitio
├── tests/            ← pruebas unitarias (solo biblioteca estándar)
├── docs/             ← documentación en 6 idiomas
├── CHANGELOG/        ← registro de cambios en 6 idiomas
└── .github/          ← formularios de issue, guía de issues, CI, bot de envíos, Pages
```

## 🗺 Hoja de ruta

| Etapa | Contenido | Estado |
|---|---|---|
| M0 | Esqueleto del repositorio, base del laboratorio | ✅ hecho |
| M1 | Motor del laboratorio + Garage Labs + CLI para personas | ✅ hecho |
| M2 | Formato de escenarios, semillas, puntuación, postmortem + 5 escenarios | ✅ hecho |
| M3 | Conexión de IA (MCP), asistente, detección de IA local, hasta 10 modelos | ✅ hecho |
| M4 | Pantalla web, envío de resultados, clasificación, visor de repeticiones | ✅ hecho |
| M5 | 3 empresas restantes + 15 escenarios + alertas reales | ✅ hecho |
| M6 | Automatización de nuevos modelos, ediciones de navegador y Windows, primera tanda oficial → **lanzamiento v0.1** | ✅ hecho |

Las versiones se publican **solo como GitHub Releases** (sin carpetas por versión): `v0.1` primer lanzamiento · `v0.1.x` pequeños arreglos · `v0.2`, `v0.3` … cambios de modelos (**automáticos**) o cambios grandes.

## 🛡 Seguridad

Los jugadores de IA ejecutan comandos **solo dentro de la empresa virtual aislada**. El laboratorio está separado del host y de internet, y los comandos están limitados en alcance, tiempo y número. Las claves de API se quedan en tu máquina y nunca se escriben en los resultados.

## 📝 Cómo escribir un issue

¿Encontraste un fallo, tienes una idea de escenario o quieres que se pruebe un modelo? Abre un issue; cualquiera de los 6 idiomas vale.

**1. Busca primero.** Revisa los [issues existentes](https://github.com/jongwooish/OUTAGE-Bench/issues) y [08 Solución de problemas](../docs/08-Troubleshooting/README/README.es.md).

**2. Elige el formulario correcto.** Ve a **Issues → New issue** y elige uno:

| Formulario | Cuándo |
|---|---|
| 🐞 Bug report | algo no funciona como está documentado |
| 🧩 Scenario idea | quieres proponer un escenario de avería |
| 🤖 Model test request | quieres que se pruebe un modelo pero no puedes ejecutarlo tú |
| 📊 Result submission | quieres tu resultado en la clasificación |
| 🧑‍💻 Human record | quieres tu propio récord en la liga humana |

**3. Escribe un título claro.** `[área] qué pasó` — por ejemplo `[lab/02-smoke-test] verify.sh muestra OSPF que no está en Full`.

**4. Incluye lo necesario para reproducirlo** (fallos):
- el comando que ejecutaste y el mensaje de error **completo** (copia el texto, no solo una captura)
- qué esperabas que pasara
- tu entorno:

```bash
grep PRETTY_NAME /etc/os-release
nproc; free -h | head -n2
docker --version
containerlab version | head -n 8
```

**5. Añade capturas si ayudan.** Difumina antes cualquier dato personal. **6. Un problema por issue.**

> ⚠️ **Nunca pegues** claves de API, contraseñas, tokens ni las IP reales de tu red. Las direcciones del laboratorio como `10.0.12.1` están bien.
> Problemas de seguridad: no abras un issue público; consulta [SECURITY.md](../.github/SECURITY.md).

Más detalles: [Guía de issues](../.github/issue-guide/README/README.es.md)

## 🤝 Contribuir

- **Ideas de escenarios** — usa el formulario 🧩 *Scenario idea*, o escribe uno con [`examples/custom-scenario`](../examples/custom-scenario) y compruébalo con `python3 tools/check_scenarios.py`.
- **Traducciones** — cada documento existe en 6 idiomas; las correcciones son bienvenidas.
- **Código** — solo Python de la biblioteca estándar. Ejecuta `python3 -m unittest`, `python3 tools/check_docs.py` y `python3 tools/privacy_check.py` antes de una pull request. Consulta [CONTRIBUTING.md](../.github/CONTRIBUTING.md).

## 📑 Cita

Si usas OUTAGE-Bench en un artículo o informe:

```bibtex
@software{outage_bench,
  author = {Yun, Jongwoo},
  title  = {OUTAGE-Bench: an infrastructure outage simulator and AI benchmark},
  year   = {2026},
  url    = {https://github.com/jongwooish/OUTAGE-Bench}
}
```

## 📄 Licencia y autor

- Código y documentación: [Licencia MIT](../LICENSE) © 2026 Jongwoo Yun.
- Construido con [containerlab](https://containerlab.dev), [FRR](https://frrouting.org), nginx, BIND9 y PostgreSQL; cada uno mantiene su propia licencia.

**Jongwoo Yun** — [@jongwooish](https://github.com/jongwooish) · escenarios diseñados por un medallista de oro, IT Network Systems, Concurso de Habilidades de la Provincia de Gyeonggi 2026 (Corea del Sur).
Mira también [Kubernetes: ONCE UPON AN ESCAPE](https://github.com/jongwooish/Kubernetes-ONCE-UPON-AN-ESCAPE), [SteamOS-Unattended](https://github.com/jongwooish/SteamOS-Unattended) y [Claude-Squeeze](https://github.com/jongwooish/Claude-Squeeze).
