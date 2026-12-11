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

¿Sigues atascado? Abre un 🐞 Bug report: [guía de issues](../../../.github/issue-guide/README/README.es.md)
