[English](../README.md) | [한국어](README.ko.md) | [日本語](README.ja.md) | [简体中文](README.zh-CN.md) | [Français](README.fr.md) | **Español**

# 07 · Benchmark

> 🚧 El benchmark de IA llegará durante el desarrollo de la v0.1. Esta página explica las reglas.

## Ligas

| Liga | Compara |
|---|---|
| 🧠 Liga de modelos (principal) | modelos con las mismas herramientas y reglas |
| 🧑‍💻 Liga humana | personas — la referencia que da sentido a las puntuaciones de la IA |
| 🛠 Liga de agentes (más adelante) | productos completos como agentes de programación, conectados por MCP |

El récord del propio diseñador de los escenarios se muestra como *récord de referencia*, porque ya conoce las respuestas.

## Top 10 recomendado

- Los diez modelos con **mejor puntuación en OUTAGE-Bench**.
- Una nueva versión de un modelo que ya está en la lista sustituye a la anterior.
- Un modelo nuevo entra si queda dentro del top 10; el 11.º sale. Si no, solo se registra su resultado.
- Los resultados antiguos nunca se borran.

## Elegir modelos

- Marca modelos del Top 10 recomendado y añade los tuyos — **hasta 10 por ejecución**.
- Solo se piden las claves de los proveedores elegidos, o una única clave de OpenRouter para todos.
- Los modelos locales (Ollama, LM Studio) no necesitan clave.
- Antes de empezar se muestra el número previsto de ejecuciones.

## Versiones fijas

- Solo IDs fijos (con versión o fecha). Los alias como `latest` se sustituyen por el ID real.
- Cada resultado registra: proveedor, ID del modelo, ajustes, punto de acceso, fecha, versión de OUTAGE-Bench, paquete de escenarios (+hash), semilla, empresa, escenario y puntuaciones.
- Las puntuaciones solo se comparan dentro del mismo paquete de escenarios.

## Automatización de nuevos modelos

```
detección diaria → clasificación (nueva versión / nuevo modelo) → pull request
→ aprobación del mantenedor → prueba (3 escenarios fáciles) → ejecución completa
→ Top 10 actualizado → versión menor +1 → registro de cambios en 6 idiomas → release → clasificación
```

## Insignias de confianza

| Insignia | Significado |
|---|---|
| ✅ Oficial | ejecutado por la automatización oficial |
| 🔁 Reproducido | resultado de la comunidad repetido oficialmente con un resultado parecido |
| 🟡 Comunidad | superó las comprobaciones automáticas, aún sin reproducir |
