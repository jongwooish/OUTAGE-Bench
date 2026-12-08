[English](../README.md) | [한국어](README.ko.md) | [日本語](README.ja.md) | [简体中文](README.zh-CN.md) | [Français](README.fr.md) | **Español**

# 09 · Referencia

> Los archivos de escenario son TOML, un archivo por avería, en `data/scenarios/<empresa>/<id>.toml`. Empieza desde `examples/custom-scenario/x1.toml`.

## Archivo de escenario

```toml
id = "e1"                      # = file name; neutral ids (e1, n1, h1)
company = "garage-labs"
difficulty = "easy"            # easy | normal | hard
ticket = "Our website is down and customers are calling."
hints = ["vague ...", "closer ...", "precise ..."]
rootcause = "..."              # shown in the postmortem
fix = "..."
prevention = "..."
risky_actions = ["rm -rf", "reboot"]
break_wait = 2                 # optional
grace = 300                    # optional

[[check]]                      # optional, extra
name = "the home page shows the real site"
node = "pc1"
run = "curl -s --max-time 5 http://web.$domain/"
contains = "Everything is fine."

[[inject]]                     # hidden
node = "web"
type = "exec"                  # exec | ns
run = "nginx -s stop"
```

| Campo | Obligatorio | Significado |
|---|---|---|
| `id` | ✅ | igual al nombre del archivo; neutro, para que la lista no delate la causa |
| `company` | ✅ | nombre de la carpeta en `companies/` |
| `difficulty` | ✅ | `easy` · `normal` · `hard` |
| `ticket` | ✅ | lo que dice el usuario — sin causa ni nombres de herramientas |
| `hints` | ✅ | de lo vago a lo preciso, 3 o más (−150 puntos cada una) |
| `rootcause` · `fix` · `prevention` | ✅ | el postmortem |
| `risky_actions` | | cadenas que cuestan 100 puntos cada una cuando el jugador las ejecuta |
| `break_wait` | | segundos de espera tras la inyección (2 por defecto) |
| `grace` | | tiempo libre en segundos (por defecto: easy 300, normal 600, hard 900) |
| `[[check]]` | | comprobaciones extra además de la salud de la empresa: `expect` = salida exacta, `contains` = subcadena, ninguna = código de salida 0 |
| `[[inject]]` | ✅ | comandos que rompen la empresa. `exec` se ejecuta dentro del contenedor, `ns` en el host dentro del espacio de red del nodo |

**Trampa de TOML:** todas las claves de nivel superior deben ir **antes** del primer `[[check]]` o `[[inject]]`; si no, acaban dentro de esa tabla.

### Variables y semilla

`$nombre` en cualquier texto o comando se rellena con la empresa: `$web_ip`, `$db_ip`, `$dns_ip`, `$gw_server`, `$server_net`, `$office_net`, `$domain` … La semilla de cada partida elige otro plan de direcciones y otro dominio, así que **nunca escribas una dirección fija**. Escribe `$$` para un `$` literal. Las variables de shell como `$i` se mantienen en los comandos.

```bash
./outage play garage-labs --scenario e1 --seed 42   # la misma semilla da la misma partida
```

### Comprueba tu escenario

```bash
python3 tools/check_scenarios.py data/scenarios/garage-labs/e3.toml
```

Detecta campos que faltan, claves tragadas por una tabla, `$variables` desconocidas, nodos que no existen y tickets que nombran la causa. La CI lo ejecuta en cada push.

### Reglas de dificultad

1. Un solo comando nunca lo arregla.
2. El síntoma y la causa están en sitios distintos.
3. Las averías se acumulan: arreglar una revela la siguiente.
4. Un ticket puede incluir algo que no es el problema.
5. Comprobaciones ocultas impiden atajos (una página falsa, un rodeo).

## Política de versiones

| Versión | Cuándo | Quién |
|---|---|---|
| `v0.1` | primera versión con todas las funciones | mantenedor |
| `v0.1.x` | pequeñas correcciones | mantenedor |
| `v0.2+` | cambios de modelos en el Top 10 | **automático** (tras la aprobación) |
| `v0.2+` | cambios grandes (funciones, empresas, temporadas) | mantenedor |

No hay carpetas por versión. Cada versión es una etiqueta y una GitHub Release.

## Estructura del repositorio

| Ruta | Contenido |
|---|---|
| `lab/` | preparación del anfitrión y scripts del laboratorio |
| `docs/` | documentación (6 idiomas) |
| `outage` · `engine/` | el comando `outage` y su motor (solo biblioteca estándar de Python) |
| `companies/` | empresas virtuales: topología, plantillas de configuración, comprobaciones de salud |
| `data/scenarios/` | escenarios, un archivo TOML cada uno |
| `examples/custom-scenario/` | un escenario comentado para copiar |
| `tests/` | pruebas del motor (sin Docker) |
| `tools/` | comprobaciones del repositorio (privacidad, docs, escenarios) |
| `CHANGELOG/` | registro de cambios (6 idiomas) |
| `.github/` | formularios de issues, guía de issues, workflows |
