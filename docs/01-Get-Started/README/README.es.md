[English](../README.md) | [한국어](README.ko.md) | [日本語](README.ja.md) | [简体中文](README.zh-CN.md) | [Français](README.fr.md) | **Español**

# 01 · Primeros pasos

> 🚧 OUTAGE-Bench está preparando la v0.1. Esta página describe lo que ya puedes hacer.

## Lo que necesitas

| Elemento | Mínimo | Recomendado |
|---|---|---|
| Virtualización | VMware Workstation | VMware Workstation |
| SO invitado | Debian 13 (amd64) | Debian 13 (amd64) |
| CPU | 4 vCPU | 6–8 vCPU |
| Memoria | 8 GB | 16 GB |
| Disco | 60 GB | 100 GB |
| Red | NAT con acceso a Internet | NAT con acceso a Internet |

> Probado: la prueba de humo funcionó en una VM con solo 2 vCPU y 2 GB de RAM (Debian 13.2, Docker 29.10, containerlab 0.83). Las empresas completas necesitarán el mínimo de arriba.

## Lo que funciona hoy

1. **Preparación del anfitrión** — Docker Engine y containerlab en Debian 13.
2. **Prueba de humo** — dos routers virtuales que hablan OSPF, comprobados automáticamente.
3. **Primera avería** — una pequeña avería de práctica con ticket, pistas y respuesta.

## Siguiente

- ¿Primera vez con VMware o Debian? Empieza aquí, despacio: [10 · Paso a paso](../../../docs/10-Step-by-Step/README/README.es.md)
- Sigue la guía paso a paso: [06 Configuration](../../../docs/06-Configuration/README/README.es.md)
- Conoce las ideas del proyecto: [04 Conceptos](../../../docs/04-Concepts/README/README.es.md)
