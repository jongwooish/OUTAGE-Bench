[English](../README.md) | [한국어](README.ko.md) | [日本語](README.ja.md) | [简体中文](README.zh-CN.md) | [Français](README.fr.md) | **Español**

# 05 · Arquitectura

> 🚧 Diseño previsto para la v0.1. Las partes marcadas como *now* ya existen.

```
outage (CLI / pantalla web)
 ├─ lobby      crea un laboratorio privado para cada sesión
 ├─ lab        despliega, reinicia y elimina topologías de containerlab  (now: lab/)
 ├─ engine     escenario → semilla → inyección → cronómetro → juicio (solo biblioteca estándar de Python)
 ├─ checker    recoge el estado con docker exec y lo compara              (now: verify.sh)
 ├─ recorder   registra cada comando, quita nombres de usuario, rutas e IP reales
 ├─ reporter   escribe el post-mortem
 └─ web        selección de modelos, claves, ejecuciones, comparación, envío, repeticiones
bench/
 ├─ mcp-server las 4 únicas herramientas que puede usar una IA:
 │             run_command, read_ticket, read_alerts, submit_report
 ├─ providers  compatible con OpenAI / Anthropic / Gemini, listas de modelos, detección de IA local
 ├─ runner     modelos (máx. 10) × 20 escenarios × semillas
 ├─ roster     Top 10 recomendado
 ├─ watch      detecta nuevos modelos y versiones
 └─ results    resultados JSON (nunca se borran)
```

## Reglas de diseño

- **Las respuestas se quedan en el servidor.** El detalle de la avería, la causa raíz y la semilla nunca se muestran al jugador, sea persona o IA.
- **Cada sesión tiene su propio laboratorio.** Una sesión no puede afectar a otra.
- **Siempre se puede reiniciar.** Cualquier error se deshace reiniciando el laboratorio.
- **El motor solo usa la biblioteca estándar de Python.** La parte de IA (`bench/`) puede usar bibliotecas adicionales.

## Ediciones (previstas)

| Edición | Qué es |
|---|---|
| Laboratorio | VM Linux + script de instalación (jugar y benchmark) |
| OVA | VM lista para importar en VMware |
| Web | clasificación y visor de repeticiones en el navegador (solo ver) |
