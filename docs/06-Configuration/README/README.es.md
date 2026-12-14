[English](../README.md) | [한국어](README.ko.md) | [日本語](README.ja.md) | [简体中文](README.zh-CN.md) | [Français](README.fr.md) | **Español**

# 06 · Configuration

Paso a paso, desde un PC vacío hasta tu primera avería de práctica.

## Paso 1 · Crear la VM

VMware Workstation → **Create a New Virtual Machine**

| Elemento | Valor |
|---|---|
| Instalador | ISO Debian 13 netinst (amd64) |
| CPU | 4 o más |
| Memoria | 8 GB o más (16 GB recomendados) |
| Disco | 60 GB o más |
| Red | NAT |

Después abre **VM Settings → Processors** y activa **Virtualize Intel VT-x/EPT or AMD-V/RVI**. Todavía no hace falta, pero los futuros nodos Windows Server lo usarán.

**Esto es lo que deberías ver:**

![VMware VM settings](../../assets/screenshots/m1-00-01-vm-resources.png)

## Paso 2 · Instalar Debian 13

- **Deja vacía la contraseña de root.** Así el primer usuario recibe `sudo` automáticamente.
  (Si pusiste una contraseña de root, no pasa nada: los scripts del laboratorio también funcionan como `root`.)
- Se recomienda la imagen pequeña **netinst**. Si instalas desde una imagen DVD/BD, queda una fuente de paquetes `cdrom:`; `setup-host.sh` la desactiva por ti.
- En *Software selection* elige **SSH server** y **standard system utilities**. El escritorio es opcional.

Tras la instalación, inicia sesión y comprueba:

```bash
grep -E 'PRETTY_NAME|VERSION_CODENAME' /etc/os-release   # Debian 13 / trixie
sudo whoami                                             # root
ip -br a                                                # la dirección IP de la VM
```

**Esto es lo que deberías ver:**

![Debian 13 login with nproc and free](../../assets/screenshots/m1-00-02-vm-specs.png)

## Paso 3 · Obtener OUTAGE-Bench

```bash
sudo apt-get install -y git
git clone https://github.com/jongwooish/OUTAGE-Bench.git
cd OUTAGE-Bench
```

> Consejo: puedes trabajar desde tu PC por SSH: `ssh <usuario>@<IP-de-la-VM>`

**Esto es lo que deberías ver:**

![git clone](../../assets/screenshots/m1-00-03-git-clone.png)

## Paso 4 · Instalar Docker y containerlab

```bash
bash lab/01-host-setup/setup-host.sh
```

| Orden | Qué hace el script |
|---|---|
| 1 | instala herramientas básicas (curl, jq, git, tcpdump, dig …) |
| 2 | instala **Docker Engine** desde el repositorio oficial de Docker (firmado) |
| 3 | añade tu usuario al grupo `docker` |
| 4 | instala **containerlab** desde el repositorio apt oficial de containerlab |
| 5 | descarga la imagen del router FRR |
| 6 | muestra un resumen de versiones |

> El repositorio de containerlab se añade con `[trusted=yes]`, tal como indica la guía oficial de instalación de containerlab. Significa que no se verifica la firma del repositorio. El repositorio de Docker sí se verifica con su clave de firma.

**Cierra sesión y vuelve a entrar**, y luego comprueba:

```bash
docker run --rm hello-world   # funciona sin sudo
containerlab version
```

**Esto es lo que deberías ver:**

![setup-host.sh summary](../../assets/screenshots/m1-00-04-setup-rerun.png)

## Paso 5 · Prueba de humo (dos routers, OSPF)

```
   [ r1 ]  lo 1.1.1.1                    [ r2 ]  lo 2.2.2.2
      eth1 10.0.12.1/30 ─────────────── eth1 10.0.12.2/30
                      OSPF area 0
```

```bash
bash lab/02-smoke-test/deploy.sh
bash lab/02-smoke-test/verify.sh
```

| # | Comprobación |
|---|---|
| 1 | los dos contenedores están en marcha |
| 2 | el estado del vecino OSPF es **Full** |
| 3 | cada router aprendió la loopback del otro por OSPF |
| 4 | el ping 1.1.1.1 → 2.2.2.2 funciona |

Resultado esperado: **PASS 6 / FAIL 0**. Esta comprobación es una versión en miniatura del evaluador de OUTAGE-Bench.

Mirar dentro de un router:

```bash
sudo docker exec -it clab-outage-smoke-r1 vtysh
show ip ospf neighbor
show ip route
```

**Esto es lo que deberías ver:**

![smoke test deploy](../../assets/screenshots/m1-00-05-deploy.png)

![verify.sh PASS 6 / FAIL 0](../../assets/screenshots/m1-00-06-verify-pass.png)

## Paso 6 · Tu primera avería

```bash
bash lab/03-first-outage/break.sh   # llega un ticket
# encuentra la causa y arréglala
bash lab/03-first-outage/check.sh   # ¿recuperado? ¿cuánto tardaste?
```

Pistas: `lab/03-first-outage/hints.md` · Respuesta (después de recuperar): `lab/03-first-outage/answer.md`

Empezar de nuevo desde un estado limpio: `bash lab/02-smoke-test/deploy.sh` (vuelve a desplegar con `--reconfigure`).

## Paso 7 · Limpiar

```bash
bash lab/02-smoke-test/destroy.sh
```

**Esto es lo que deberías ver:**

![smoke test destroyed](../../assets/screenshots/m1-00-07-destroy.png)

## Paso 8 · Tu primera empresa: Garage Labs

```
[pc1] 10.0.1.10 ── [gw] ── [sw] ──┬── [web] 10.0.2.10  nginx
 LAN de oficina    router  switch ├── [dns] 10.0.2.53  BIND9 (garage.lan)
                                  └── [db]  10.0.2.20  PostgreSQL
```

```bash
./outage lab up garage-labs           # la primera vez descarga 4 imágenes (unos minutos)
```

Esperado: `Health: 4/4`.

Juega un escenario. Ejecuta los comandos **de uno en uno** y espera a que termine cada uno:

```bash
./outage play garage-labs --level easy
./outage check                         # muestra qué comprobaciones están en rojo
./outage shell pc1                     # investiga y arréglalo
./outage hint                          # solo si te atascas (−150)
./outage check                         # RECOVERED! → puntuación y rango
./outage report                        # postmortem: causa, arreglo, prevención
./outage lab down
```

¿Algo salió mal? → [08 Solución de problemas](../../../docs/08-Troubleshooting/README/README.es.md)

**Esto es lo que deberías ver:**

![lab up garage-labs Health 4/4](../../assets/screenshots/m1-01-03-lab-up-health-4of4.png)

## Paso 9 · Todas las empresas, y mantenerse al día

Construye cada empresa una vez para ver que arranca sana. Basta con una a la vez: `./outage lab down <empresa>` libera la memoria.

```bash
./outage lab up nightshift-corp
```

![Nightshift Corp. Health 6/6](../../assets/screenshots/m5-01-01-nightshift-lab-up.png)

```bash
./outage lab down nightshift-corp
```

```bash
./outage lab up maple-high
```

![Maple High Health 7/7](../../assets/screenshots/m5-03-01-maple-high-lab-up.png)

Más adelante, `git pull` trae nuevas empresas y arreglos:

```bash
git pull
```

![git pull](../../assets/screenshots/m1-01-02-pull-31-files.png)

![git pull, new scenarios](../../assets/screenshots/m1-02-01-pull-harder-scenarios.png)

Revisa de vez en cuando el espacio libre: las imágenes y los laboratorios ocupan sitio:

```bash
df -h /
```

![df -h](../../assets/screenshots/m1-00-08-disk.png)
