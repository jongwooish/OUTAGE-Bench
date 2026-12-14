[English](../README.md) | [한국어](README.ko.md) | [日本語](README.ja.md) | [简体中文](README.zh-CN.md) | [Français](README.fr.md) | **Español**

# 08 · Solución de problemas

Aquí se recogen los problemas encontrados al construir OUTAGE-Bench. Se añadirán capturas de pantalla a medida que avance el proyecto.

| Síntoma | Qué comprobar |
|---|---|
| `Could not read the Docker repository` | Si el repositorio oficial de Docker ofrece Debian 13 (trixie) para tu arquitectura. Ejecuta `sudo apt-get update` y lee el error completo. |
| Una línea roja `[x]` con caracteres rotos (`♦`) justo al iniciar `setup-host.sh` | Un paquete antiguo se negaba a ejecutarse como `root`, y la consola de texto no puede mostrar caracteres que no sean ingleses. Usa los scripts actuales (funcionan como `root` o con un usuario sudo y muestran mensajes en inglés). |
| `E: The repository 'cdrom://[Debian GNU/Linux ...]' does not have a Release file.` | Debian se instaló desde una imagen DVD/BD y quedó una fuente `cdrom:` en `/etc/apt/sources.list`. El `setup-host.sh` actual la desactiva y añade el espejo oficial automáticamente. Para arreglarlo a mano: comenta la línea `deb cdrom:`, añade fuentes de una línea como `deb http://deb.debian.org/debian trixie main contrib non-free non-free-firmware` si no hay ninguna, y ejecuta `apt-get update`. |
| `E: Malformed entry 1 in sources file /etc/apt/sources.list.d/debian.sources (URI)` | El archivo `.sources` se escribió o pegó con una errata o con espacios al inicio de línea. Bórralo y usa el formato de una línea `deb http://...` en `/etc/apt/sources.list`. Pega los comandos por SSH en lugar de en la consola de VMware. |
| `usermod: user '' does not exist` al instalar containerlab (como `root`) | No es grave. El paquete de containerlab intenta añadir al usuario que lo instala al grupo `clab_admins`; como `root`, ese usuario no existe. `root` puede usar containerlab igualmente. |
| `./outage: No such file or directory` | Ejecútalo desde la carpeta del repositorio (`cd ~/OUTAGE-Bench`) y haz `git pull` para tener la última versión. |
| `RECOVERED` a los 0 segundos, o un arreglo parece ejecutarse antes de la comprobación | Pegaste varias líneas a la vez. Ejecuta los comandos de uno en uno y espera a que termine cada uno. |
| `bind() to 0.0.0.0:80 failed (98: Address in use)` al arrancar nginx | nginx ya está en marcha. Compruébalo con `ps` antes de arrancarlo otra vez. |
| `The lab was rebuilt during the game … does not count` | Se ejecutó `lab up` o `lab reset` durante una partida, lo que reinicia la avería. Empieza el escenario de nuevo. |
| `./outage lab up` termina con `Health: 3/4` o menos | Espera un minuto y ejecuta `./outage check`. Si sigue en rojo, ejecuta `./outage lab reset`. |
| `permission denied ... docker.sock` | No volviste a iniciar sesión después de `setup-host.sh`. Cierra sesión y vuelve a entrar, o reinicia. |
| No se puede descargar la imagen de FRR | La VM necesita acceso a Internet (NAT). Prueba `ping -c 3 1.1.1.1`, después `docker pull quay.io/frrouting/frr:10.4.1` y lee el error. |
| `containerlab: command not found` | Vuelve a ejecutar `lab/01-host-setup/setup-host.sh` y revisa su resumen. |
| OSPF nunca llega a Full | Espera hasta un minuto y luego ejecuta `sudo docker logs clab-outage-smoke-r1`. |
| `verify.sh` muestra FAIL justo después del despliegue | OSPF necesita de 10 a 40 segundos. Vuelve a ejecutar `verify.sh`. |

## Capturas de problemas reales

### `./outage: No such file or directory`

La nueva versión aún no estaba en GitHub, así que `git pull` dijo *Already up to date*. Vuelve a hacer pull cuando esté publicada.

![./outage: No such file or directory](../../assets/screenshots/m1-01-01-pull-not-pushed.png)

### `RECOVERED` a los 0 segundos

Se pegaron varias líneas a la vez y el arreglo se ejecutó antes de la primera comprobación. Ejecuta una línea cada vez.

![RECOVERED` a los 0 segundos](../../assets/screenshots/m1-02-07-recovered-0s-error.png)

### `bind() ... failed (98: Address in use)`

nginx se arrancó una segunda vez cuando ya estaba en marcha.

![bind() ... failed (98: Address in use)](../../assets/screenshots/m1-02-03-nginx-address-in-use.png)

## Problemas encontrados al crear los escenarios

> ⚠️ Estos casos muestran las respuestas de escenarios de Garage Labs. Ábrelos solo después de jugar, o si te encuentras el mismo problema en tu propio escenario.

<details>
<summary><b>Spoiler:</b> El arreglo correcto no funcionaba: la MTU por defecto de containerlab es 9500 (Garage Labs h1)</summary>

Se aplicó la respuesta (`ip link set eth2 mtu 1500`), pero la comprobación se quedó en 4/5. containerlab crea los enlaces con MTU **9500** si no se indica otra, así que un puerto a 1500 entre puertos a 9500 seguía tirando las tramas grandes.

![stuck at 4/5](../../assets/screenshots/m1-02-05-h1-not-recovered-error.png)

![eth1/3/4 MTU 9500](../../assets/screenshots/m1-02-06-h1-mtu-9500-cause.png)

Ahora cada enlace de cada topología fija `mtu: 1500`. Haz lo mismo si creas tu propia empresa.

</details>

<details>
<summary><b>Spoiler:</b> Recuperado demasiado pronto: un camino que rodeaba el laboratorio por la red de gestión (Garage Labs n2)</summary>

El juego decía RECOVERED antes del arreglo real. Los contenedores tenían también una interfaz de gestión (eth0) de containerlab, y el tráfico simplemente rodeaba el camino roto por ahí.

![3/4 before the fix](../../assets/screenshots/m2-01-04-n2-check-3of4-error.png)

![recovered too early](../../assets/screenshots/m2-01-05-n2-recovered-too-early-error.png)

![traffic left through eth0](../../assets/screenshots/m2-01-06-n2-curl-via-mgmt-cause.png)

![isolated lab, 4/4](../../assets/screenshots/m2-01-08-lab-up-isolated-4of4.png)

El arreglo real después, paso a paso:

![n2-check-2of4](../../assets/screenshots/m2-01-09-n2-check-2of4.png)

![n2-arp-permanent](../../assets/screenshots/m2-01-07-n2-arp-permanent.png)

![n2-arp-fixed-3of4](../../assets/screenshots/m2-01-10-n2-arp-fixed-3of4.png)

![n2-recovered](../../assets/screenshots/m2-01-11-n2-recovered.png)

Ahora el eth0 de cada nodo se apaga después de construir el laboratorio, así que los nodos solo hablan por la red de la empresa. La última imagen muestra el laboratorio aislado y sano.

</details>

<details>
<summary><b>Spoiler:</b> Corregí el archivo, pero la comprobación sigue en rojo (Garage Labs e2)</summary>

Se corrigió un archivo de configuración, pero nada cambió. Los servicios leen sus archivos al arrancar o al recargar: un archivo editado no hace nada hasta entonces.

![3/5 at the start](../../assets/screenshots/m2-01-01-e2-check-3of5.png)

![file edited, still 3/5](../../assets/screenshots/m2-01-02-e2-file-only-still-3of5.png)

![recovered after the reload](../../assets/screenshots/m2-01-03-e2-recovered.png)

La misma lección en Garage Labs n1, y el postmortem que escribe el registro:

![n1: rndc reload, recovered](../../assets/screenshots/m1-02-04-n1-verified.png)

![postmortem](../../assets/screenshots/m2-02-01-e2-seed7-report-recorder.png)

Después de editar una configuración, recarga o reinicia el servicio (`rndc reload`, `nginx -s reload`, `maple-dhcpd restart` …) y vuelve a ejecutar `./outage check`.

</details>

<details>
<summary><b>Spoiler:</b> Pantallas completas de los dos problemas anteriores</summary>

Las pantallas completas de la recuperación en 0 segundos y del error de nginx, con los comandos ejecutados.

![0-second recovery, full screen](../../assets/screenshots/m1-02-07-h1-zero-seconds-error.png)

![nginx Address in use, full screen](../../assets/screenshots/m1-02-03-e1-not-broken-error.png)

</details>

¿Sigues atascado? Abre un 🐞 Bug report: [guía de issues](../../../.github/issue-guide/README/README.es.md)
