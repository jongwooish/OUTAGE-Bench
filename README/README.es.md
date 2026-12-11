[English](../README.md) | [한국어](README.ko.md) | [日本語](README.ja.md) | [简体中文](README.zh-CN.md) | [Français](README.fr.md) | **Español**

# 🚨 OUTAGE-Bench

### Son las 3 de la madrugada. El buscapersonas no para de sonar. ¿Quién lo arregla primero?

> 🚧 **En desarrollo — preparando la v0.1.**
> Hoy puedes jugar a Garage Labs (5 escenarios difíciles), hacer que modelos de IA resuelvan las mismas averías y enviar los resultados a la clasificación. Mira el **inicio rápido** más abajo.

🏆 **Clasificación:** [https://jongwooish.github.io/OUTAGE-Bench/](https://jongwooish.github.io/OUTAGE-Bench/)

**OUTAGE-Bench** es un **simulador de averías de infraestructura y un benchmark para IA**.
Construye la red de una empresa virtual, **rompe algo a propósito** y deja que personas y modelos de IA intenten repararlo en las mismas condiciones.

- 🧑‍💻 **Para las personas:** un campo de prácticas de guardia — cronómetro, puntuación, rango y post-mortem automático.
- 🤖 **Para los modelos de IA:** un examen — el mismo ticket, las mismas herramientas y el mismo evaluador para todos los modelos, con una clasificación pública.

## 🧭 Cómo funciona

```
 ① Empresa virtual   routers, switches, web, DNS, BD ... (containerlab)
 ② Escenario         qué romper y cómo comprobarlo (un archivo YAML por avería)
 ③ Motor             reiniciar → inyectar la avería → iniciar el cronómetro
 ④ Ticket            "La web no abre"  ← es todo lo que recibe el jugador
 ⑤ Jugador           una persona (SSH) o una IA (4 herramientas MCP)
 ⑥ Evaluador         ¿de verdad está arreglado? → parar el cronómetro
 ⑦ Resultado         puntuación, rango, post-mortem → clasificación
```

## 🏢 Las cuatro empresas

| Empresa | Tamaño | Tema |
|---|---|---|
| 🏠 Garage Labs | startup pequeña | servidores y servicios |
| 🏢 Nightshift Corp. | sede + sucursal | enrutamiento y conmutación |
| 🏫 Maple High | instituto | DHCP, VLAN, directorio |
| 🖥 CloudNine Hosting | centro de datos | redundancia y fallos en cascada |

Cinco escenarios por empresa (2 fáciles, 2 normales, 1 difícil), **20 en total**. La estructura de cada empresa es fija; los detalles como rangos de IP, nombres de host y el lugar exacto de la avería cambian según una **semilla (seed)**, así que no se pueden memorizar las respuestas.

## 📊 Puntuación

✅ recuperado · ⏱ tiempo · 🔍 número de comandos · ⚠️ **acciones arriesgadas** (penalización) · 🧠 acierto en la causa raíz · 💰 coste por escenario (IA)

Arreglar la avería rompiendo otra cosa no es una victoria limpia. OUTAGE-Bench detecta el "lo arreglé, pero de forma peligrosa".

## 🤖 Modelos de IA

- **Top 10 recomendado:** los diez modelos con mejor puntuación en el propio OUTAGE-Bench. Se actualiza automáticamente cuando salen nuevos modelos o versiones.
- **Trae tu propio modelo:** añade cualquier modelo con un asistente o la pantalla web — sin programar. Los modelos locales (Ollama, LM Studio) se detectan automáticamente.
- Elige **hasta 10 modelos por ejecución** y compáralos lado a lado.
- Cada resultado registra el **ID exacto y fijo del modelo**, los ajustes, la fecha y la versión del paquete de escenarios. Nunca se usan alias como `latest`.

## 🚀 Inicio rápido (disponible ya)

Necesitas VMware Workstation y una VM con Debian 13 (4 vCPU, 8 GB de RAM, 60 GB de disco o más).

```bash
git clone https://github.com/jongwooish/OUTAGE-Bench.git
cd OUTAGE-Bench
bash lab/01-host-setup/setup-host.sh   # Docker + containerlab
# cierra sesión y vuelve a entrar, luego:
bash lab/02-smoke-test/deploy.sh        # dos routers virtuales
bash lab/02-smoke-test/verify.sh        # esperado: PASS 6 / FAIL 0
bash lab/03-first-outage/break.sh       # tu primera avería
```

Después construye tu primera empresa virtual y juega:

```bash
./outage lab up garage-labs            # esperado: Health 4/4
./outage play garage-labs --level easy # llega un ticket
./outage check                         # ¿arreglado?
```

Guía paso a paso: [Configuration](../docs/06-Configuration/README/README.es.md)

## 🗺 Hoja de ruta

| Etapa | Contenido | Estado |
|---|---|---|
| M0 | Esqueleto del repositorio, base del laboratorio | ✅ terminado |
| M1 | Motor del laboratorio + Garage Labs + CLI para personas | ✅ terminado |
| M2 | Formato de escenarios, semillas, puntuación, post-mortem + 5 escenarios | ✅ terminado |
| M3 | Conexión de IA (MCP), asistente de configuración, detección de IA local, hasta 10 modelos | 🟢 en curso |
| M4 | Pantalla web, envío de resultados, clasificación, visor de repeticiones | 🟢 en curso |
| M5 | Las otras 3 empresas + 15 escenarios + alertas reales | ⬜ |
| M6 | Automatización de nuevos modelos, primera ejecución oficial → **lanzamiento v0.1** | ⬜ |

## 🏷 Versiones

Las versiones se separan **solo con GitHub Releases** (sin carpetas por versión).

- `v0.1` — primera versión con todas las funciones
- `v0.1.1`, `v0.1.2` … — pequeñas correcciones
- `v0.2`, `v0.3` … — cambios de modelos (**automáticos**) o cambios grandes

## 📚 Documentación

| | |
|---|---|
| [01 Primeros pasos](../docs/01-Get-Started/README/README.es.md) | [06 Configuration](../docs/06-Configuration/README/README.es.md) |
| [02 Uso](../docs/02-How-to-Use/README/README.es.md) | [07 Benchmark](../docs/07-Bench/README/README.es.md) |
| [03 Guía de escenarios](../docs/03-Scenario-Guide/README/README.es.md) | [08 Solución de problemas](../docs/08-Troubleshooting/README/README.es.md) |
| [04 Conceptos](../docs/04-Concepts/README/README.es.md) | [09 Referencia](../docs/09-Reference/README/README.es.md) |
| [05 Arquitectura](../docs/05-Architecture/README/README.es.md) | [Registro de cambios](../CHANGELOG/README/README.es.md) |

## 🛡 Seguridad

Los jugadores de IA ejecutan comandos **solo dentro de la empresa virtual aislada**. El laboratorio está separado del anfitrión y de Internet, y los comandos están limitados en alcance, tiempo y cantidad.

## 👤 Autor

Escenarios diseñados por **Jongwoo Yun** — Gold Medalist, IT Network Systems, 2026 Gyeonggi Provincial Skills Competition (South Korea)
(medalla de oro, Sistemas de Redes TI, Concurso de Habilidades 2026 de la provincia de Gyeonggi, Corea del Sur)

## 📄 Licencia

[MIT](../LICENSE)

## 📝 Cómo escribir una issue

¿Encontraste un bug, tienes una idea de escenario o quieres que se pruebe un modelo? Abre una issue, ayuda muchísimo.

**1. Busca primero.** Revisa las [issues existentes](https://github.com/jongwooish/OUTAGE-Bench/issues) por si alguien ya lo informó.

**2. Elige el formulario adecuado.** Ve a **Issues → New issue** y elige uno:

| Formulario | Cuándo |
|---|---|
| 🐞 Bug report | algo no funciona como dice la documentación |
| 🧩 Scenario idea | quieres proponer un escenario de avería |
| 🤖 Model test request | quieres que se pruebe un modelo pero no puedes ejecutarlo tú |
| 📊 Result submission | quieres tu resultado del benchmark en la clasificación |
| 🧑‍💻 Human record | quieres tu récord en la liga humana |

**3. Escribe un título claro.** `[área] qué pasó` — por ejemplo `[lab/02-smoke-test] verify.sh muestra que OSPF no llega a Full`.

**4. Incluye lo necesario para reproducirlo** (en un bug):
- el comando que ejecutaste y el mensaje de error **completo** (copia el texto, no solo una captura)
- lo que esperabas que pasara
- tu entorno:

```bash
grep PRETTY_NAME /etc/os-release
nproc; free -h | head -n2
docker --version
containerlab version | head -n 8
```

**5. Añade capturas si ayudan.** Difumina antes cualquier dato personal.

**6. Un problema por issue.** Dos problemas distintos → dos issues.

> ⚠️ **Nunca pegues** claves de API, contraseñas, tokens ni las direcciones IP reales de tu red. Las direcciones del laboratorio como `10.0.12.1` no son problema.
> Problemas de seguridad: no abras una issue pública — consulta [SECURITY.md](../.github/SECURITY.md).

Más detalles: [Guía de issues](../.github/issue-guide/README/README.es.md)
