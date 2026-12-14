[English](../README.md) | [한국어](README.ko.md) | [日本語](README.ja.md) | [简体中文](README.zh-CN.md) | [Français](README.fr.md) | **Español**

# 10 · Paso a paso: de un PC vacío a la clasificación

Esta guía va despacio. Supone que nunca has usado VMware ni Debian.
Sigue las partes en orden. Cada parte termina con una **✅ Comprobación**: no sigas hasta que se cumpla.

| Parte | Qué haces | Tiempo |
|---|---|---|
| [1](#parte-1--lo-que-necesitas) | Revisar tu PC | 5 min |
| [2](#parte-2--instalar-vmware-workstation) | Instalar VMware Workstation | 10 min |
| [3](#parte-3--crear-la-máquina-virtual) | Crear la máquina virtual | 10 min |
| [4](#parte-4--instalar-debian-13) | Instalar Debian 13 | 20 min |
| [5](#parte-5--conectarte-por-ssh-desde-tu-pc) | Conectarte por SSH desde tu PC | 5 min |
| [6](#parte-6--instalar-outage-bench) | Instalar OUTAGE-Bench | 15 min |
| [7](#parte-7--resolver-tu-primera-avería) | Resolver tu primera avería | 15 min |
| [8](#parte-8--la-pantalla-web) | Usar la pantalla web desde el navegador del PC | 5 min |
| [9](#parte-9--dejar-jugar-a-una-ia-local-gratuita) | Dejar jugar a una IA local gratuita | 20 min |
| [10](#parte-10--enviar-tus-resultados-a-la-clasificación) | Enviar tus resultados a la clasificación | 5 min |
| [11](#parte-11--parar-guardar-y-volver) | Parar, guardar y volver | 2 min |

> **Regla de oro:** pega y ejecuta los comandos **de una línea en una línea**, y espera a que cada uno termine (vuelves a ver el indicador `$` o `#`). Pegar un bloque entero puede perder líneas.

---

## Parte 1 · Lo que necesitas

**Cómo funciona.** OUTAGE-Bench construye una pequeña *empresa virtual* (routers, un switch, un servidor web, DNS, una base de datos) con contenedores, rompe algo a propósito y te pide a ti —o a una IA— que lo arregles. Todo corre dentro de **una sola máquina virtual (VM) Linux** en tu PC, así que tu PC real no se toca.

```
 Tu PC (Windows)
 └── VMware Workstation
     └── VM: Debian 13           ← todo ocurre aquí
         ├── Docker + containerlab
         └── empresa virtual: pc1 · gw · sw · web · dns · db
```

| Elemento | Mínimo | Mejor |
|---|---|---|
| Memoria del PC (RAM) | 16 GB | 32 GB |
| Disco libre | 80 GB | 150 GB |
| CPU | 4 núcleos con virtualización (Intel VT-x / AMD-V) | 8 núcleos |
| Internet | necesario durante la instalación | |

**¿Está activada la virtualización?** En Windows abre **Administrador de tareas → Rendimiento → CPU** y busca **Virtualización: Habilitado**. Si dice *Deshabilitado*, activa *Intel VT-x* o *SVM (AMD-V)* en la BIOS/UEFI de tu PC.

✅ **Comprobación:** el Administrador de tareas muestra *Virtualización: Habilitado*.

---

## Parte 2 · Instalar VMware Workstation

1. Descarga **VMware Workstation Pro** para Windows desde la web de Broadcom. Es gratis para uso personal; necesitas una cuenta gratuita de Broadcom para descargarlo.
2. Ejecuta el instalador y deja las opciones por defecto. Reinicia el PC si lo pide.
3. Mientras esperas, descarga el instalador de Debian: entra en **https://www.debian.org/download** y baja la **ISO netinst para amd64** (`debian-13.x.x-amd64-netinst.iso`, unos 700 MB).

✅ **Comprobación:** VMware Workstation se abre y el archivo `.iso` está en tu carpeta *Descargas*.

---

## Parte 3 · Crear la máquina virtual

En VMware Workstation haz clic en **File → New Virtual Machine…** y responde al asistente:

| Pantalla del asistente | Elige |
|---|---|
| Type of configuration | **Typical** |
| Install from | **Installer disc image file (iso)** → *Browse…* → la `.iso` de Debian |
| Guest operating system | **Linux**, versión **Debian 12.x 64-bit** (o la *Debian* más nueva de la lista; es solo una etiqueta) |
| Virtual machine name | `OUTAGE-Bench` |
| Disk size | **80 GB**, *Store virtual disk as a single file* |

En la última pantalla haz clic en **Customize Hardware…** antes de *Finish*:

| Hardware | Valor |
|---|---|
| Memory | **8192 MB** (8 GB). Usa **12–16 GB** si piensas hacer la parte 9 (IA local) |
| Processors | **4** núcleos en total (p. ej. 1 procesador × 4 núcleos) |
| Processors → *Virtualize Intel VT-x/EPT or AMD-V/RVI* | ✔ activado (no hace falta hoy, listo para después) |
| Network Adapter | **NAT** |
| Sound card, Printer | se pueden quitar |

Haz clic en **Close → Finish**. Si VMware ofrece *Easy Install*, no se usa con Debian; no pasa nada.

**Esto es lo que deberías ver:** VM de ejemplo: 8 GB de memoria, 4 procesadores, NAT. Esta VM de prueba tiene un disco de 20 GB; 80 GB dejan sitio para todas las empresas.

![VMware VM settings](../../assets/screenshots/m1-00-01-vm-resources.png)

✅ **Comprobación:** la VM `OUTAGE-Bench` aparece en la biblioteca de la izquierda con 8 GB de memoria, 4 procesadores, 80 GB de disco y NAT.

---

## Parte 4 · Instalar Debian 13

Haz clic en **Power on this virtual machine**. Haz clic dentro de la ventana de la VM para escribir en ella; pulsa **Ctrl + Alt** para recuperar el ratón.

Recorre el instalador así (flechas para moverte, **Espacio** para marcar, **Intro** para continuar):

| Pantalla del instalador | Respuesta |
|---|---|
| Menú de arranque | **Graphical install** |
| Idioma / Ubicación / Teclado | a tu elección |
| Hostname | `outage` (cualquier nombre sirve) |
| Domain name | déjalo **vacío** |
| Root password | déjalo **vacío** → tu usuario recibe `sudo` automáticamente |
| Full name / Username | p. ej. `player` — recuérdalo |
| Password | elige una y recuérdala |
| Partitioning | **Guided – use entire disk** → el único disco → **All files in one partition** → **Finish partitioning** → **Yes** |
| Gestor de paquetes | un espejo de tu país → `deb.debian.org` sirve → proxy **vacío** |
| Popularity contest | **No** |
| Software selection | ☐ *Debian desktop environment* (desmarcar, no hace falta) · ☑ **SSH server** · ☑ **standard system utilities** |
| Instalar GRUB | **Yes** → `/dev/sda` |
| Installation complete | **Continue** — la VM se reinicia |

Tras el reinicio verás un inicio de sesión en modo texto. Escribe tu usuario y tu contraseña (la contraseña no se ve mientras escribes; es normal).

Busca la dirección IP de la VM y apúntala:

```bash
ip -br a
```

Mira la línea que no es `lo`, por ejemplo `ens33  UP  192.168.126.135/24`. La IP es la parte antes de `/24` (aquí `192.168.126.135`).

**Esto es lo que deberías ver:**

![Debian 13 login with nproc and free](../../assets/screenshots/m1-00-02-vm-specs.png)

✅ **Comprobación:** `sudo whoami` muestra `root` y tienes apuntada la IP de la VM.

---

## Parte 5 · Conectarte por SSH desde tu PC

Escribir en la ventana de VMware funciona, pero copiar y pegar es mucho más fácil desde la terminal de tu propio PC.

1. En Windows abre **Terminal** (o PowerShell).
2. Conéctate (con tu usuario y la IP de la parte 4):

```bash
ssh player@192.168.126.135
```

3. La primera vez pregunta `Are you sure you want to continue connecting?` → escribe `yes` y luego tu contraseña.

A partir de ahora, **todos los comandos de esta guía se ejecutan en esta ventana SSH**, dentro de la VM.

> 💡 **Haz una instantánea ahora.** En VMware: **VM → Snapshot → Take Snapshot…**, llámala `clean Debian`. Si algo sale muy mal más tarde, vuelves a este punto en segundos.

✅ **Comprobación:** el indicador de la terminal se parece a `player@outage:~$`.

---

## Parte 6 · Instalar OUTAGE-Bench

**6-1 · Descargar el proyecto**

```bash
sudo apt-get install -y git
```

```bash
git clone https://github.com/jongwooish/OUTAGE-Bench.git
```

```bash
cd OUTAGE-Bench
```

**6-2 · Instalar Docker y containerlab** (un solo script lo hace todo; tarda unos minutos)

```bash
bash lab/01-host-setup/setup-host.sh
```

Instala las herramientas básicas, Docker Engine (desde el repositorio firmado de Docker) y containerlab, te añade al grupo `docker` y al final muestra un resumen de versiones.

**6-3 · Cerrar sesión y volver a entrar** — hace falta para que el nuevo grupo `docker` funcione.

```bash
exit
```

```bash
ssh player@192.168.126.135
```

```bash
cd OUTAGE-Bench
```

**6-4 · Probar el laboratorio con dos routers virtuales**

```bash
docker run --rm hello-world
```

```bash
bash lab/02-smoke-test/deploy.sh
```

```bash
bash lab/02-smoke-test/verify.sh
```

```bash
bash lab/02-smoke-test/destroy.sh
```

**6-5 · Construir la primera empresa virtual, Garage Labs** (la primera vez descarga 4 imágenes, unos minutos)

```bash
./outage lab up garage-labs
```

```
[pc1] ── [gw] ── [sw] ──┬── [web]  nginx
 oficina  router  switch ├── [dns]  BIND9
                         └── [db]   PostgreSQL
```

**Esto es lo que deberías ver:**

![setup-host.sh summary](../../assets/screenshots/m1-00-04-setup-rerun.png)

![verify.sh PASS 6 / FAIL 0](../../assets/screenshots/m1-00-06-verify-pass.png)

![lab up garage-labs Health 4/4](../../assets/screenshots/m1-01-03-lab-up-health-4of4.png)

✅ **Comprobación:** `hello-world` muestra *Hello from Docker!*, `verify.sh` muestra **PASS 6 / FAIL 0** y `lab up` termina con **Health: 4/4**.

> 💡 Haz otra instantánea: `OUTAGE-Bench installed`.

---

## Parte 7 · Resolver tu primera avería

**7-1 · Empezar una partida.** Reinicia la empresa, rompe algo y te muestra un ticket. **El reloj empieza ahora.**

```bash
./outage play garage-labs --level easy
```

Lee el ticket con atención: describe lo que ven los usuarios, nunca la causa.

**7-2 · Preguntar al verificador qué está en rojo.**

```bash
./outage check
```

Lista las comprobaciones de salud y cuáles fallan. Cuando todo esté en verde, has ganado.

**7-3 · Investigar.** Abre una shell en un nodo. Los nodos son `pc1`, `gw`, `sw`, `web`, `dns` y `db`.

```bash
./outage shell pc1
```

Ahora estás *dentro* de ese nodo. Sigue el problema con las herramientas habituales de Linux, por ejemplo `ip a`, `ip route`, `ping`, `dig`, `curl`. Escribe `exit` para volver a la VM y luego abre el siguiente nodo sospechoso.

> Trabaja como un ingeniero de guardia: empieza por lo que ve el usuario (`pc1`) y sigue el camino paso a paso (router → switch → servidor). Cada comando que ejecutas con `shell` o `run` queda registrado para el postmortem.

**7-4 · Arreglarlo** en el nodo donde encontraste la causa, y volver a comprobar:

```bash
./outage check
```

Cuando diga **RECOVERED!**, el reloj se para y obtienes tu puntuación y tu rango.

**¿Atascado?**

| Comando | Qué hace | Coste |
|---|---|---|
| `./outage hint` | muestra la siguiente pista | −150 puntos cada una |
| `./outage giveup` | termina la partida y muestra la causa | rango F |
| `./outage status` | muestra la partida actual y el tiempo | gratis |

**7-5 · Leer el postmortem** — causa, arreglo, cronología y prevención:

```bash
./outage report
```

**Cómo funcionan los puntos:** empiezas con 1000. easy te da 5 minutos gratis (normal 10, hard 15); después pierdes 1 punto cada 2 segundos. Las pistas cuestan 150 y los comandos arriesgados (por ejemplo borrar a ciegas) cuestan 100. Rango: S ≥ 900 · A ≥ 750 · B ≥ 600 · C ≥ 400 · D por debajo.

Después prueba `--level normal` y `--level hard`. `./outage list` muestra todos los escenarios. `--seed 42` repite exactamente la misma partida.

**Esto es lo que deberías ver:**

![a ticket arrives](../../assets/screenshots/m1-02-02-e1-ticket.png)

<details>
<summary><b>Spoiler:</b> una partida completa, pantalla a pantalla (Garage Labs h1)</summary>

Llega el ticket.

![Llega el ticket](../../assets/screenshots/m1-02-08-h1-ticket.png)

`./outage check`: pasan 3 de 5 comprobaciones.

![/outage check`: pasan 3 de 5 comprobaciones](../../assets/screenshots/m1-02-09-h1-check-3of5.png)

Una avería arreglada: 4 de 5.

![Una avería arreglada: 4 de 5](../../assets/screenshots/m1-02-10-h1-mtu-fixed.png)

Segunda avería arreglada: sigue en 4 de 5, hay una tercera.

![Segunda avería arreglada: sigue en 4 de 5, hay una tercera](../../assets/screenshots/m1-02-11-h1-dns-fixed.png)

Todo arreglado: RECOVERED, con tiempo y puntos.

![Todo arreglado: RECOVERED, con tiempo y puntos](../../assets/screenshots/m1-02-12-h1-recovered.png)

El postmortem y `lab down`.

![El postmortem y `lab down](../../assets/screenshots/m1-02-13-h1-report-lab-down.png)

</details>

✅ **Comprobación:** viste **RECOVERED!** (o te rendiste) y `./outage report` muestra el postmortem.

---

## Parte 8 · La pantalla web

Todo lo anterior también se puede hacer en un navegador de tu PC.

```bash
./outage web --host 0.0.0.0
```

Muestra una dirección como:

```
OUTAGE-Bench web is running. Open:

  http://192.168.126.135:8765/?token=K7Q2M9XW4P
```

1. Copia la dirección **completa**, incluido `?token=…`, en el navegador de tu PC (Chrome, Edge …).
2. El token es la contraseña de esta pantalla. Escríbelo exactamente; cambia cada vez que inicias `web`.
3. Mantén abierta la ventana SSH mientras la usas. Pulsa **Ctrl + C** en ella para parar la pantalla web.

La pantalla web muestra tus modelos, inicia partidas de IA, lista resultados y prepara un envío para la clasificación.

**Esto es lo que deberías ver:**

![the web screen in a browser](../../assets/screenshots/m4-01-01-web-screen.png)

✅ **Comprobación:** la página de OUTAGE-Bench se abre en el navegador de tu PC.

---

## Parte 9 · Dejar jugar a una IA local gratuita

No necesitas una clave de API de pago. **Ollama** ejecuta gratis un modelo pequeño dentro de la VM. Es más lento que un modelo en la nube, pero no cuesta nada.

> Primero dale más memoria a la VM: apágala (`sudo poweroff`), pon **Memory en 12–16 GB** en *VM Settings* y vuelve a encenderla.

**9-1 · Instalar Ollama y descargar un modelo pequeño** (unos 2,5 GB)

```bash
curl -fsSL https://ollama.com/install.sh | sh
```

```bash
ollama pull qwen3:4b
```

**9-2 · Comprobar que OUTAGE-Bench lo ve.** Los modelos locales se detectan solos: sin clave y sin asistente.

```bash
./outage model list
```

Deberías ver `qwen3:4b (Ollama)` marcado como listo (ready).

**9-3 · Dejar que juegue un escenario**

```bash
./outage bench --model qwen3:4b --scenario e1 --seeds 1
```

Muestra cuántas partidas van a empezar y pregunta `Start? [y/N]` → escribe `y`.

O elige de una lista con `./outage bench --pick`, o pulsa **Run** en la pantalla web.

La IA recibe el mismo ticket y solo cuatro herramientas: leer el ticket, leer las alertas, ejecutar un comando en un nodo y enviar un informe. Juega con las mismas reglas y la misma puntuación que tú. Una partida se detiene tras 60 llamadas a herramientas o 30 minutos.

> Los modelos en la nube, de pago o gratuitos (Anthropic, OpenAI, Gemini, GitHub Models, Groq, OpenRouter …), se añaden con `./outage model add`. Las claves se quedan solo en tu máquina. Consulta [07 Bench](../../07-Bench/README/README.es.md).

**Esto es lo que deberías ver:**

![model list with an Ollama model ready](../../assets/screenshots/m3-01-01-model-list-ollama-ready.png)

✅ **Comprobación:** la partida termina con una línea de resultado (recuperado o no, tiempo, puntos).

---

## Parte 10 · Enviar tus resultados a la clasificación

Cada partida terminada —tuya y de tus modelos— se guarda en la VM. **No se envía nada hasta que tú lo decidas.**

1. Prepara el texto del envío:

```bash
./outage submit
```

(`./outage submit --list` muestra antes lo que se enviaría; la pantalla web tiene un botón **Make a submission**.)

2. Copia todo el texto que imprime.
3. En GitHub, abre el repositorio → **Issues → New issue → 📊 Result submission**, pega el texto en el formulario y envíalo.
4. Un bot vuelve a comprobarlo todo (puntuación, comandos registrados, sin claves ni datos privados) y abre una pull request. Cuando el mantenedor la fusiona, tu resultado aparece en **[la clasificación](https://jongwooish.github.io/OUTAGE-Bench/)** con una repetición de cada comando.

**Esto es lo que deberías ver:**

![the bot comment and the pull request](../../assets/screenshots/m4-01-02-bot-comment-and-pr.png)

✅ **Comprobación:** el bot comenta en tu issue que los resultados pasaron las comprobaciones.

---

## Parte 11 · Parar, guardar y volver

**Parar por hoy:**

```bash
./outage lab down
```

```bash
sudo poweroff
```

**Volver más tarde:** enciende la VM en VMware, conéctate por SSH (parte 5) y luego:

```bash
cd OUTAGE-Bench
```

```bash
git pull
```

```bash
./outage lab up garage-labs
```

`git pull` trae los escenarios y arreglos más recientes.

---

## Cuando algo sale mal

| Lo que ves | Qué hacer |
|---|---|
| `permission denied ... docker.sock` | No cerraste y abriste sesión después de la instalación (6-3). Hazlo ahora. |
| `ssh: connect ... timed out` | La VM está apagada o la IP cambió. Ejecuta `ip -br a` en la ventana de VMware. |
| Faltan líneas después de pegar | Pega **de una línea en una línea**. |
| La página web no abre en tu PC | ¿La iniciaste con `--host 0.0.0.0`? ¿La IP es la de la VM? ¿Está completa la parte `?token=…`? |
| `Health` no es 4/4 | Ejecuta `./outage lab reset`. |
| El disco está lleno | `df -h` para verlo; `docker system prune` libera imágenes antiguas. |
| Cualquier otra cosa | Vuelve a una instantánea o consulta [08 Solución de problemas](../../08-Troubleshooting/README/README.es.md). |

Más: [02 Cómo usar](../../02-How-to-Use/README/README.es.md) (todos los comandos) · [07 Bench](../../07-Bench/README/README.es.md) (modelos de IA)
