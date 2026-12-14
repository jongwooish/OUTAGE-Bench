[English](../README.md) | [한국어](README.ko.md) | [日本語](README.ja.md) | [简体中文](README.zh-CN.md) | [Français](README.fr.md) | **Español**

# 11 · Ediciones de navegador y Windows

OUTAGE-Bench rompe servidores Linux reales, así que siempre hay una máquina Linux funcionando en algún sitio. Estas dos ediciones la ponen donde te resulta más fácil:

| Edición | Dónde corre Linux | Necesitas | Ideal para |
|---|---|---|---|
| 🌐 **Navegador** (GitHub Codespaces) | una máquina en la nube de GitHub | una cuenta de GitHub y un navegador | probarlo en 5 minutos, en cualquier ordenador |
| 🪟 **App de Windows** | WSL 2 en tu PC | Windows 10/11, virtualización activada, permisos de administrador una vez | jugar sin conexión en tu PC |
| 🖥 VMware (la forma clásica) | una VM en tu PC | consulta [10 · Paso a paso](../../10-Step-by-Step/README/README.es.md) | control total, instantáneas |

Las partidas, la puntuación y la clasificación son iguales en todas las ediciones.

---

## 🌐 Edición de navegador (GitHub Codespaces)

[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/jongwooish/OUTAGE-Bench?quickstart=1)

1. Pulsa el botón de arriba (o el del README) e inicia sesión en GitHub.
2. Deja la máquina sugerida (4 núcleos) y pulsa **Create codespace**. El primer arranque tarda unos minutos; VS Code se abre en tu navegador.
3. El terminal de abajo muestra una breve bienvenida. Ejecuta una línea cada vez:

```bash
./outage lab up garage-labs
```

```bash
./outage play garage-labs --level easy
```

4. **Pantalla web:** ejecuta `./outage web --host 0.0.0.0`, abre la pestaña **PORTS**, pulsa el globo junto al puerto **8765** y añade a la dirección la parte `?token=...` que muestra el terminal.

**Coste.** Codespaces se cobra a *tu* cuenta de GitHub, no a este proyecto. Las cuentas personales tienen una cantidad mensual gratuita de horas de núcleo y almacenamiento; cuando se agota, los codespaces se detienen hasta el mes siguiente salvo que fijes un límite de gasto. Detén el codespace en los descansos (*Codespaces → … → Stop*): una máquina de 4 núcleos consume 4 horas de núcleo por hora.

**Límites.** Codespaces no tiene virtualización anidada; OUTAGE-Bench no la necesita. Si una empresa con VLAN (Nightshift Corp., Maple High) no arranca sana en un codespace, quizá al kernel de la máquina en la nube le falte un módulo: usa la app de Windows o VMware para esas.

---

## 🪟 App de Windows

La app es un pequeño lanzador. Prepara WSL 2 (Linux dentro de Windows), instala allí Debian, Docker y containerlab, y abre la pantalla web en tu navegador. Si la vuelves a ejecutar, solo hace lo que aún falta.

1. Descarga **OUTAGE-Bench.exe** de la última [Release](https://github.com/jongwooish/OUTAGE-Bench/releases). (¿Prefieres un script? También va `OUTAGE-Bench.ps1`: es el mismo código.)
2. Comprueba la descarga con `SHA256SUMS.txt` de la misma release (PowerShell: `Get-FileHash .\OUTAGE-Bench.exe`).
3. **Solo la primera vez:** clic derecho → **Ejecutar como administrador**. Si falta WSL, se instala y Windows pide reiniciar. Tras reiniciar, abre la app otra vez (a partir de ahí basta con doble clic).
4. Espera mientras se instalan Debian, Docker y containerlab (5-10 minutos la primera vez).
5. Tu navegador abre `http://localhost:8765/?token=...`: la pantalla web. Mantén abierta la ventana de la app mientras juegas; ciérrala para parar.

**Windows SmartScreen** puede avisar porque la app no está firmada. Pulsa *Más información → Ejecutar de todas formas* solo si la suma de comprobación coincide con la release.

**La línea de comandos en lugar de la pantalla web:**

```powershell
.\OUTAGE-Bench.exe -Shell
```

abre una shell de Linux en OUTAGE-Bench, donde funcionan todos los comandos `./outage` de las demás guías.

**Antes de empezar:**

| Comprobación | Cómo |
|---|---|
| La virtualización está activada | Administrador de tareas → Rendimiento → CPU → *Virtualización: Habilitado* |
| Memoria | 16 GB de RAM recomendados (WSL usa lo que necesitan los laboratorios) |
| Disco | unos 20 GB libres |

**Cuando algo sale mal**

| Lo que ves | Qué hacer |
|---|---|
| "WSL is not installed yet ... Run as administrator" | Ejecuta la app una vez como administrador y reinicia Windows. |
| "Could not install Debian" | Activa la virtualización en la BIOS/UEFI; reinicia y vuelve a intentarlo. |
| A step failed inside Linux | Ejecuta `OUTAGE-Bench.exe -Shell` y lee el mensaje; [08 Solución de problemas](../../08-Troubleshooting/README/README.es.md) cubre la parte de Linux. |
| El navegador no muestra nada | Espera unos segundos y recarga; la dirección debe incluir `?token=`. |

---

## ✅ Ejecuciones oficiales (mantenedores)

El workflow **official-bench** (pestaña Actions → *official-bench* → *Run workflow*) hace jugar a modelos de IA en un runner alojado por GitHub y abre una pull request con los resultados en `data/results/official/` (✅ en la clasificación).

- Modelos gratuitos: GitHub Models mediante el token propio del workflow. La lista está en [`bench/official.toml`](../../../bench/official.toml) y se comprueba con el catálogo real al ejecutarse.
- Los modelos de pago de [`bench/roster.toml`](../../../bench/roster.toml) participan solo si su clave está como secreto de Actions (`ANTHROPIC_API_KEY`, `OPENAI_API_KEY`, ...). Las claves nunca entran en el repositorio.
- También se ejecuta una vez al mes en Garage Labs con los modelos gratuitos. Las transcripciones quedan adjuntas a cada ejecución durante 30 días.

Más: [07 Benchmark](../../07-Bench/README/README.es.md) · [10 · Paso a paso](../../10-Step-by-Step/README/README.es.md)
