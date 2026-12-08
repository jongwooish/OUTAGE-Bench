[English](../README.md) | [한국어](README.ko.md) | [日本語](README.ja.md) | [简体中文](README.zh-CN.md) | [Français](README.fr.md) | **Español**

# 04 · Conceptos

## En una frase
Construir la red de una empresa, romperla a propósito, dejar que personas e IA la arreglen en las mismas condiciones y publicar quién lo hace mejor.

## La analogía del centro de examen de mecánica

| Centro de examen | OUTAGE-Bench |
|---|---|
| 🚗 coche de examen | empresa virtual |
| 🃏 tarjeta de avería ("desconectar un cable") | escenario |
| 🧑‍⚖️ examinador que deja el coche como nuevo y luego lo rompe | motor |
| 🔍 inspector que intenta arrancar el coche | evaluador |
| 📹 cámara de vigilancia | registrador (cada comando queda registrado) |
| 🧰 caja de herramientas del robot | 4 herramientas MCP para la IA |
| 📋 tablón de anuncios | clasificación |

## Ideas clave

**Benchmark** — todos los jugadores reciben la misma empresa, la misma avería y el mismo evaluador. Solo así se pueden comparar las puntuaciones.

**Aislamiento** — las IA actúan solo dentro de la empresa virtual. No pueden tocar el anfitrión ni Internet.

**Semilla** — como la semilla de un mundo en un videojuego: la misma semilla crea siempre el mismo problema. Todos los modelos de una temporada usan las mismas semillas; las personas que practican reciben una nueva cada vez.

**Versiones fijas** — los resultados siempre indican el ID exacto del modelo, nunca un alias como `latest`.

**Registro público** — los resultados son archivos JSON en este repositorio. Cualquiera puede leerlos; los nuevos resultados llegan mediante pull requests revisadas.

**Automatización** — cuando aparece un nuevo modelo o versión, el repositorio lo detecta, ejecuta el benchmark tras la aprobación, actualiza el Top 10 y publica una nueva versión.
