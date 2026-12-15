# Programación didáctica · CyR 1º ESO

**Curso:** 2026-27 · IES Jiménez de Quesada · Profesor: Manuel Alonso Herrera

## Distribución temporal

CyR de 1º ESO tiene **2 sesiones semanales**. Cada trimestre cubre un bloque
distinto:

| Evaluación | Trimestre | Sesiones escritas |
|---|---|---|
| 1.ª evaluación | T1 Scratch | 20 |
| 2.ª evaluación | T2 micro:bit | 15 troncales + 12 ampliaciones |
| 3.ª evaluación | T3 Ciberseguridad | 18 |

> **Las 20 sesiones no llenan el trimestre, y es a propósito.** A 2 sesiones
> por semana son unas 10 semanas, y el primero da para unas 13. Esas clases de
> más son el colchón de las sesiones que se comen dos clases —la S09 del quiz y
> la S12 de la carretera son las candidatas—: no hay que llegar a la S20
> «porque tocaba».

### El proyecto final: el Arkanoid (S16-S19)

El mismo juego para todos, en cuatro sesiones incrementales sobre el mismo archivo.
Tres apartados por sesión con la escala 5/8/10: el N.1 dibujado entero, el N.2 dibujado
con huecos de número que deciden ellos y el N.3 con las piezas dibujadas pero sueltas y
desordenadas. Y algún «Tú decides» (fondo, música, colores) en cada sesión.

| Sesión | Qué se añade |
|---|---|
| S16 · El muro | Pala, pelota, música y muro de tres filas con clones (Button3) |
| S17 · Rompe los ladrillos | Explosión, puntos, pelota camaleónica y ladrillos duros |
| S18 · Vidas y cuenta atrás | Tres vidas con sonido, corazones y «3, 2, 1… ¡YA!» |
| S19 · Tres niveles | Niveles con su fondo (más rápida, pala más pequeña), victoria y récord |

Cada sesión es una tarea de Moodle y se califica sólo por lo de ese día. No hay
archivo de partida: quien falta un día lo recupera en casa con la página de la sesión.

### La sesión de depuración (S20, la última)

Un Arkanoid con cinco fallos, en un `.sb3` que el alumnado se descarga. No enseña
bloques nuevos; enseña a encontrar un fallo sin tocar cosas al azar.

### Los juegos

En `t1-scratch/juegos/`, con sus guías en PDF en `t1-scratch/materiales/guias-juegos/`:

- **Ya hechos en clase**: carreras (S10), pong (S14 y S15) y el Arkanoid (S16-S19).
- **Para seguir por cuenta propia, dibujados**: Space Invaders y Esquivar lo que cae.
- **Cinco son ampliación** para quien quiera seguir por su cuenta: tres en
  raya, naves, bomb-jack, carrera de autos y cumpleaños feliz.

> **Las once guías en PDF están hechas con Scratch 2**, igual que el cuadernillo,
> y sus bloques son capturas: no se pueden corregir con una nota. Se enlazan como
> consulta y con aviso, nunca como material de trabajo.

## Listado de trimestres

| # | Slug | Título | Sesiones | Estado del material |
|---|---|---|---|---|
| T1 | `t1-scratch` | Scratch | 20 | **Completo**: hub, índice, presentación y las 20 sesiones. Se generan desde `generadores-t1/` |
| T2 | `t2-microbit` | micro:bit | 15 (+12) | **Completo**: hub, índice y 30 páginas de reto con bloques dibujados. Se generan desde `generadores-t2/`, presentación incluida |
| T3 | `t3-ciberseguridad` | Ciberseguridad | 18 | **Completo**: hub «Academia Cyber-IES», 18 sesiones de seis bloques y 10 retos. Escrito a mano; se comprueba con `pruebas-t3/` |

## Estructura interna de T3 Ciberseguridad

T3 no se parece a T1 ni a T2: no es una sesión que se lee, es una **«Academia Cyber-IES»** que
el alumnado recorre por parejas, con su progreso guardado en el navegador.

- `index.html` — el hub de la Academia.
- `sesiones/sNN.html` (18, con `s12-alt` como alternativa a la S12) — cada sesión son **seis
  bloques** que se recorren en orden: misión, teoría, entrenamiento, juego o reto, informe e
  insignia. Cada una lleva su `sNN.js` con sus preguntas y su corrección.
- `retos/*.html` (10) — los retos grandes, que se abren en pestaña nueva desde su sesión:
  escape room, tribunal digital, caso OSINT, torneo de deepfakes, tienda falsa, examen final…
- `assets/js/academia.js` y `assets/css/academia.css` — el motor común: identidad de la pareja,
  progreso en `localStorage`, navegación entre bloques, diploma en PNG, y el archivo de parejas
  para ordenadores compartidos.
- `progreso.html` — el panel donde la pareja ve sus insignias.
- `materiales/cuadernillo-ciberseguridad-1eso.pdf` — el cuadernillo imprimible.
- `cuadernillo.html` y `sesiones/index.html` — páginas viejas que sólo redirigen al hub.
- `_academia-v3/` — la fuente editable, privada; **Moodle es un enlace externo**, ya no hay
  página local.
- Se edita **a mano** (no hay generador) y por eso tiene su propio test:
  `documentacion/pruebas-t3/` (`node test_academia.js`).

## Orden de los trimestres (curso 2026-27)

Desde diciembre de 2026 el orden es **T1 Scratch, T2 Ciberseguridad, T3 micro:bit**. Las carpetas
conservan su nombre (`t2-microbit`, `t3-ciberseguridad`) para no romper direcciones; el orden se ve
en la portada y en las situaciones de aprendizaje de Moodle. El 2.º trimestre tiene 20 clases
(martes y miércoles, del 12 de enero al 17 de marzo de 2027) para las 18 sesiones.

## Misiones extra de Ciberseguridad (voluntarias)

Ocho misiones en `trimestres/t3-ciberseguridad/extra/` (m01–m08), enlazadas desde el índice de la
Academia, apartado «Misiones extra». Son voluntarias y para todo el grupo: el que termina antes la
sesión o quiere ir más allá. Son también el **programa de profundización** del alumno que lo pidió.

| Misión | Tema | Tras |
|---|---|---|
| M1 | ¿Cuánto se tarda en romper una contraseña? (combinaciones, fuerza bruta) | S02 |
| M2 | El cifrado César | S02 |
| M3 | Romper un código contando letras (análisis de frecuencias) | S03 |
| M4 | Leer una URL como un experto | S03 |
| M5 | Las apps que piden demasiado (permisos) | S07 |
| M6 | Me han robado la cuenta (plan de rescate) | S10 |
| M7 | Rescate digital (ransomware y copias de seguridad) | S17 |
| M8 | Diseña una misión para tu clase | S18 |

Cada misión: lo que hay que saber, un simulador, un reto autocorregido, un informe y la insignia
PNG con la puntuación. Se entregan en **una sola tarea opcional de Moodle** («Misiones extra»), sin
calificación propia: suben nota a criterio del profesor y nunca restan. Se generan con
`documentacion/generadores-extra/gen_extra.py`; las soluciones están en `_soluciones/extra-soluciones.md`.

## Criterios de evaluación

Pendientes de concretar según los descriptores LOMLOE de Andalucía para
Computación y Robótica 1º ESO. Anotar en cada `<details class="criterios">`.

## Estándares y competencias

Competencias clave LOMLOE relacionadas:
- **Competencia digital (CD)** — núcleo de la asignatura
- **Competencia matemática y en STEM** — pensamiento computacional
- **Competencia en aprender a aprender (CAA)** — depuración, autorrevisión
- **Competencia ciudadana (CC)** — privacidad, ética digital, ciberseguridad
