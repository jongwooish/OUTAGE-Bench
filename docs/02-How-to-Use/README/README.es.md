[English](../README.md) | [한국어](README.ko.md) | [日本語](README.ja.md) | [简体中文](README.zh-CN.md) | [Français](README.fr.md) | **Español**

# 02 · Uso

> 🚧 Los comandos marcados como *previsto* llegarán durante el desarrollo de la v0.1.

## Disponible ya

| Comando | Qué hace |
|---|---|
| `bash lab/01-host-setup/setup-host.sh` | instala Docker y containerlab |
| `bash lab/02-smoke-test/deploy.sh` | arranca dos routers virtuales |
| `bash lab/02-smoke-test/verify.sh` | comprueba el laboratorio (esperado PASS 6 / FAIL 0) |
| `bash lab/02-smoke-test/destroy.sh` | elimina el laboratorio |
| `bash lab/03-first-outage/break.sh` | inicia la avería de práctica |
| `bash lab/03-first-outage/check.sh` | comprueba tu arreglo y muestra el tiempo |

## Previsto (v0.1)

| Comando | Qué hará |
|---|---|
| `outage lab up <empresa>` | arrancar una empresa virtual |
| `outage play <empresa> --level easy` | jugar un escenario |
| `outage play --random` | aviso aleatorio: empresa y avería desconocidas |
| `outage hint` | mostrar la siguiente pista (cuesta puntos) |
| `outage check` | preguntar al evaluador si está arreglado |
| `outage report` | mostrar el post-mortem |
| `outage model add` | añadir un modelo de IA con un asistente (sin programar) |
| `outage bench --pick` | elegir hasta 10 modelos y ejecutar el benchmark |
| `outage web` | abrir la pantalla web en el navegador |
