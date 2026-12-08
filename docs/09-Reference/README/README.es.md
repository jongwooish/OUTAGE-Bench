[English](../README.md) | [한국어](README.ko.md) | [日本語](README.ja.md) | [简体中文](README.zh-CN.md) | [Français](README.fr.md) | **Español**

# 09 · Referencia

> 🚧 Borrador. Los nombres de los campos se fijarán durante el desarrollo de la v0.1.

## Archivo de escenario (borrador)

Un archivo YAML describe una avería.

```yaml
id: garage-labs/dns-typo
difficulty: easy
requires: [dns]
ticket: "No consigo acceder a nuestra dirección interna."
inject:         # lo ejecuta el motor en silencio
  - node: dns
    run: "<insertar una errata en el archivo de zona> && rndc reload"
randomize: [hostname, typo_position]
check:          # la prueba del evaluador
  - node: pc1
    run: "dig +short web.garage.lan"
    expect: "{{ web_ip }}"
risky_actions:  # penalizaciones
  - "systemctl stop named"
hints:
  - "Comprueba si funciona la resolución de nombres."
  - "Valida la sintaxis del archivo de zona."
  - "Mira el número de línea que indica named-checkzone."
rootcause: "Una errata en el archivo de zona impidió que la zona se cargara (SERVFAIL)."
postmortem:
  prevention: "Ejecutar named-checkzone automáticamente antes de desplegar cambios de zona."
```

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
| `tools/` | comprobaciones del repositorio (privacidad, documentación) |
| `CHANGELOG/` | registro de cambios (6 idiomas) |
| `.github/` | formularios de issues, guía de issues, workflows |
