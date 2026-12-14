[English](../README.md) | [한국어](README.ko.md) | [日本語](README.ja.md) | [简体中文](README.zh-CN.md) | [Français](README.fr.md) | **Español**

# 03 · Guía de escenarios

> 🚧 Los escenarios se están escribiendo para la v0.1. Aquí solo aparecen los tickets — las causas siguen ocultas para que el reto sea justo.

Cada empresa tiene cinco escenarios: 🟢 2 fáciles, 🟡 2 normales, 🔴 1 difícil.

> Los escenarios son difíciles a propósito: un solo comando nunca los arregla, el síntoma y la causa están en sitios distintos, las averías se acumulan y los tickets pueden incluir cosas que no son el problema.

## 🏠 Garage Labs
| | Ticket |
|---|---|
| 🟢 e1 | "Our website is down and customers are calling. It worked an hour ago." (La web está caída y los clientes llaman. Hace una hora funcionaba.) |
| 🟡 n1 | "Since this morning nobody in the office can open our website. …" (Desde esta mañana nadie en la oficina puede abrir la web. Los desarrolladores no cambiaron nada y desde la sala de servidores funciona.) |
| 🔴 h1 | "After last night's maintenance everything is weird. …" (Desde el mantenimiento de anoche todo está raro. La página de la galería de fotos nunca termina de cargar …) |
| 🟢 e2 | "Since this morning's deploy every visitor gets a 'Forbidden' page instead of our website. …" (Desde el despliegue de esta mañana, todos los visitantes ven una página 'Forbidden' en lugar de la web. El desarrollador jura que solo subió la nueva portada.) |
| 🟡 n2 | "Yesterday the network team swapped some hardware in the server room. Now the website doesn't work from the office PC. …" (Ayer el equipo de red cambió hardware en la sala de servidores. Desde entonces la web no funciona desde el PC de la oficina. El equipo dice que revisó el DNS dos veces.) |

## 🏢 Nightshift Corp.
| | Ticket |
|---|---|
| 🟢 e1 | "Desde que se movieron los puestos anoche, el PC de recepción de la sede no abre nada …" |
| 🟢 e2 | "Nadie puede abrir la intranet, ni en la sede ni en la sucursal. …" |
| 🟡 n1 | "Desde ayer por la tarde la sucursal no llega a nada de la sede …" |
| 🟡 n2 | "Nadie en toda la empresa tiene Internet desde que el proveedor cambió nuestro módem esta mañana. …" |
| 🔴 h1 | "Desde que mejoraron la línea a la sucursal, la conexión de la sucursal no para de caerse y volver. …" |

**Construido y sano:**

![Nightshift Corp.](../../assets/screenshots/m5-01-01-nightshift-lab-up.png)

<details>
<summary>Lo que muestra `./outage check` al empezar cada escenario (una pista ligera)</summary>

**e1**

![e1 check](../../assets/screenshots/m5-02-01-nightshift-e1-check.png)

**e2**

![e2 check](../../assets/screenshots/m5-02-02-nightshift-e2-ticket-check.png)

**n1**

![n1 check](../../assets/screenshots/m5-02-03-nightshift-n1-check.png)

**n2**

![n2 check](../../assets/screenshots/m5-02-04-nightshift-n2-check.png)

**h1**

![h1 check](../../assets/screenshots/m5-02-05-nightshift-h1-check.png)

</details>

## 🏫 Maple High
| | Ticket |
|---|---|
| 🟢 e1 | "Los portátiles encendidos esta mañana en el aula de informática del tercer piso no tienen Internet …" |
| 🟢 e2 | "Todo el tercer piso está sin conexión: ni portal, ni Internet, los profesores no pueden iniciar sesión. …" |
| 🟡 n1 | "Desde el traslado de servidores del fin de semana, ningún profesor puede entrar en el cuaderno de notas. …" |
| 🟡 n2 | "Hoy todo el instituto va lentísimo. …" |
| 🔴 h1 | "Las clases en línea del tercer piso se congelan una y otra vez. …" |

**Construido y sano:**

![Maple High](../../assets/screenshots/m5-03-01-maple-high-lab-up.png)

<details>
<summary>Lo que muestra `./outage check` al empezar cada escenario (una pista ligera)</summary>

**e1**

![e1 check](../../assets/screenshots/m5-03-02-maple-e1-check.png)

**e2**

![e2 check](../../assets/screenshots/m5-03-03-maple-e2-check.png)

**n1**

![n1 check](../../assets/screenshots/m5-03-04-maple-n1-check.png)

**n2**

![n2 check](../../assets/screenshots/m5-03-05-maple-n2-check.png)

**h1**

![h1 check](../../assets/screenshots/m5-03-06-maple-h1-check.png)

</details>

## 🖥 CloudNine Hosting
| | Ticket |
|---|---|
| 🟢 e1 | "Desde que el equipo de red limpió las reglas de acceso antiguas anoche, los clientes ven un error de base de datos en cada página …" |
| 🟢 e2 | "Todas las páginas de la tienda muestran un error 502 desde la actualización del balanceador de esta mañana. …" |
| 🟡 n1 | "Más o menos una de cada dos recargas de la tienda falla …" |
| 🟡 n2 | "edge1 entró en mantenimiento planificado a las 09:00 … desde entonces la tienda entera está caída para los clientes. …" |
| 🔴 h1 | "Empezó con errores de base de datos, luego el servidor 1 dejó de responder y ahora no funciona nada. …" |

## Partes fijas y partes aleatorias

| Parte | Fija o aleatoria |
|---|---|
| Estructura de la empresa | fija |
| Tipo de avería | fija |
| Rangos de IP, nombres de host, lugar de la avería | aleatoria (según la semilla) |
