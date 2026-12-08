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
| `permission denied ... docker.sock` | No volviste a iniciar sesión después de `setup-host.sh`. Cierra sesión y vuelve a entrar, o reinicia. |
| No se puede descargar la imagen de FRR | La VM necesita acceso a Internet (NAT). Prueba `ping -c 3 1.1.1.1`, después `docker pull quay.io/frrouting/frr:10.4.1` y lee el error. |
| `containerlab: command not found` | Vuelve a ejecutar `lab/01-host-setup/setup-host.sh` y revisa su resumen. |
| OSPF nunca llega a Full | Espera hasta un minuto y luego ejecuta `sudo docker logs clab-outage-smoke-r1`. |
| `verify.sh` muestra FAIL justo después del despliegue | OSPF necesita de 10 a 40 segundos. Vuelve a ejecutar `verify.sh`. |

¿Sigues atascado? Abre un 🐞 Bug report: [guía de issues](../../../.github/issue-guide/README/README.es.md)
