[English](../README.md) | [한국어](README.ko.md) | [日本語](README.ja.md) | [简体中文](README.zh-CN.md) | [Français](README.fr.md) | **Español**

# Registro de cambios

Aquí se registran los cambios importantes. Las versiones se publican como GitHub Releases.

## [Sin publicar]

### Añadido
- Esqueleto del repositorio: README, documentación en 6 idiomas, formularios de issues, guía de issues.
- `lab/01-host-setup`: preparación del anfitrión Debian 13 (Docker Engine, containerlab, imagen FRR).
- `lab/02-smoke-test`: dos routers FRR conectados por OSPF y una comprobación automática (`verify.sh`).
- `lab/03-first-outage`: la primera avería de práctica con ticket, pistas y respuesta.
- CI: comprobación de privacidad (secretos, tokens, rutas propias de una máquina), shellcheck, YAML, reglas de documentación.
- Comando `outage` y motor: construir una empresa virtual, inyectar una avería, comprobar, pistas, puntuación, postmortem.
- Garage Labs (router, switch, web, DNS, base de datos, PC de oficina) con cinco escenarios difíciles (2 easy, 2 normal, 1 hard).
- Planes de direcciones y dominios por semilla, tiempo libre por dificultad, comprobaciones ocultas de escenario.
- Registro de comandos (`outage shell`, `outage run`) y −100 puntos por comando peligroso.
- `tools/check_scenarios.py` y `examples/custom-scenario`.
- Benchmark de IA: cuatro herramientas, bucle de agente, conexiones compatibles con OpenAI / Anthropic / Gemini, asistente de modelos, detección de IA local, `bench --pick` (hasta 10), resultados JSON, servidor MCP.
- Clasificación: un formato de resultado común, `outage submit`, bot de envío (issue → pull request comprobada), clasificación en GitHub Pages en 6 idiomas con repetición, `outage web`.
- Docs: `10 · Paso a paso` — de un PC vacío a la clasificación con VMware, despacio; README reorganizado (contenido, componentes principales, estructura del proyecto, contribuir, cita).
- Nightshift Corp.: una sede con VLAN y una sucursal por línea privada (OSPF, enlace al proveedor), 8 nodos, 5 escenarios. Descripciones de nodos para jugadores y agentes (`nodes.toml`).
