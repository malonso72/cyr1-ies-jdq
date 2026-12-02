# Decisiones que he tomado por mi cuenta · T1 Scratch

Me dijiste que tirara del tirón y que en caso de duda decidiera yo. Esto es todo lo que he
decidido sin preguntar, para que lo revises de una sentada. Cada una lleva el porqué y, si te
parece mal, lo que costaría deshacerla.

---

## 1. Los títulos de las 20 sesiones no se han tocado

**Qué he hecho:** he reescrito el contenido entero de s01–s20, pero los títulos son
exactamente los que ya tenías.

**Por qué:** no sé qué tienes escrito en Moodle. Cambiar un título rompería la correspondencia
entre lo que el alumno ve allí y lo que ve aquí, y eso es peor que un título mejorable.

**Deshacer:** trivial, es un diccionario en el generador.

## 2. S04 conserva el título «Condicionales I» pero lo desmiente en la propia página

**Qué he hecho:** la sesión empieza con un aviso que dice, con esas palabras, que ahí todavía
no hay ningún `si… entonces`, que lo de hoy es `repetir hasta que` y que el nombre viene del
cuadernillo antiguo.

**Por qué:** es el defecto que encontré en la auditoría —el ejercicio 4 se llama «Condicionales I»
y no tiene ningún condicional— y no quería ni perpetuarlo en silencio ni romperte la
numeración. Decírselo al alumno cuesta tres líneas y le evita la confusión.

**Alternativa si no te convence:** renombrarla «Condicionales I: repetir hasta que».

## 3. El piloto `ejercicios/ej05.html` se ha absorbido dentro de `s05.html` y se ha borrado

**Qué he hecho:** el contenido está íntegro en la sesión 5. La carpeta `ejercicios/` ya no existe.

**Por qué:** mantener las dos habría sido duplicar el mismo material, y al alumno le ahorra un
clic: entra desde Moodle y ya está en la página de trabajo. Nunca llegó a estar en el repo (era
un archivo sin seguimiento), así que no se ha perdido nada del historial.

## 4. El cuadernillo pasa a consulta, con la página exacta

**Qué he hecho:** ninguna sesión abre ya el PDF de 6 MB por la página 1. Las sesiones 01–11
enlazan `#page=N` a su página concreta; las 12–20 no lo enlazan porque no tienen equivalente.

**Cómo he sacado los números de página:** extrayendo el texto del PDF página a página, no a ojo.
La correspondencia es: S01→4, S02→7, S03→9, S04→10, S05→11, S06→12, S07→13, S08→14, S09→15,
S10→16, S11→17.

**En el hub** la tarjeta ya no dice «PDF imprimible para alumnado» sino que avisa de que es
antiguo y de que varios bloques no se llaman así.

## 5. El tambor desaparece

**Qué he hecho:** donde el cuadernillo usaba `tocar tambor (38) durante (2) pulsos` he puesto
`iniciar sonido`.

**Por qué:** el tambor es de la extensión **Música**, que no está en la paleta hasta que la
añades a mano, y además ya no se mide en pulsos sino en compases. Meter una extensión en la
sesión 3, sólo para hacer un ruido, es fricción a cambio de nada.

## 6. El quiz de la S09 suma en vez de multiplicar, y enseña los números con `mostrar variable`

**Qué he hecho:** en vez de construir la pregunta con dos `unir` anidados, el programa muestra
las dos variables en el escenario y pregunta «¿Cuánto suman?».

**Por qué:** el `unir` dentro de `unir` es un salto de dificultad grande para 1º de ESO y
además hacía el bloque tan ancho que no se leía a media pantalla. De paso entra
`mostrar variable`, que está en la paleta y no aparecía en ninguna sesión.

## 7. La entrega de la S17 no es un `.sb3`

**Qué he hecho:** en la sesión de diseño se entrega la ficha de nueve puntos escrita en Moodle.

**Por qué:** ese día no se programa, y pedir un archivo de proyecto obligaría a fabricar algo
vacío sólo para cumplir el trámite.

## 8. Correcciones de coherencia en el hub del trimestre

Tres frases decían cosas que no se corresponden con cómo trabajáis:

| Decía | Dice ahora | Motivo |
|---|---|---|
| «Compartir y comentar proyectos en la comunidad Scratch» | «Descargar el proyecto en un `.sb3` y entregarlo en Moodle» | Trabajáis **sin cuenta**: no hay comunidad a la que subir nada |
| «Variables, listas y mensajes» | «Variables y mensajes entre objetos» | Las listas no se tocan en ninguna de las 20 sesiones |
| «Cada semana se trabaja sobre un mini-reto del cuadernillo» | El flujo real: leer un programa, contestar, hacer la actividad, entregar | El cuadernillo ya no es el material de trabajo |

También he añadido un botón **Abrir Scratch** el primero de los recursos.

## 9. `presentacion.html`: higiene sin tocar el diseño

Era la única página de T1 con dos `h1`, sin `<main>` y sin metadatos. Le he puesto description,
canonical, Open Graph y favicon, he convertido el segundo `h1` en `h2` **con exactamente el mismo
tamaño y aspecto**, la he envuelto en `<main>` y he dado nombre accesible a las flechas de
navegación.

**Lo que no le he puesto, a propósito:** el enlace «saltar al contenido». Es una presentación a
pantalla completa sin navegación repetida, así que no hay nada que saltar, y añadirlo sería
cumplir un checklist en vez de resolver un problema. Es la única marca que queda en la auditoría
de T1 y está ahí a sabiendas.

## 10. No he tocado nada fuera de T1

Ni T2, ni T3, ni el `node_modules` del repo, ni el `s02.js` duplicado de Ciberseguridad.
Me dijiste que sólo lo de Scratch.

## 11. No he hecho push

Los cinco commits están en local. El push lo haces tú desde GitHub Desktop cuando lo hayas visto.

---

# De propina: tres defectos más del cuadernillo

Salieron al extraer el texto para localizar las páginas. No afectan al material nuevo, pero
explican confusiones que habrás visto en clase:

1. **No existe el «ejercicio 3».** La página 9 es el ejercicio 2 y la 10 ya es el ejercicio 4.
   Tu sesión 3 decía «Cuadernillo: ejercicios 2 y 3», y ese ejercicio 3 nunca ha estado ahí.
2. **Hay dos ejercicios distintos numerados como «12».** El de la página 18 (esquivar pelotas
   que caen) y el de la 19 (el fantasma que persigue). Son juegos diferentes con el mismo número.
3. **La numeración de las secciones está mal en tres sitios:** «17 Variables I» donde debería
   poner 7, y dos secciones numeradas «8» seguidas (Variables II y Juegos I).

---

# Qué te toca a ti ahora

1. **Abrir dos o tres sesiones** con Scratch al lado, a media pantalla, y decirme si el tono y la
   longitud te valen para 1º de ESO. Te recomiendo la **S09** (la más densa), la **S12** (la de
   los bloques más largos) y la **S18** (el kit de piezas).
2. **Mirar las cuatro decisiones que más te podrían chirriar:** la 2 (el aviso de S04), la 3
   (borrar `ejercicios/`), la 6 (sumas en vez de multiplicaciones) y la 9 (el skip-link que no he
   puesto).
3. **Hacer push** desde GitHub Desktop si te parece bien.

---

# Segunda tanda · revisión de las 20 sesiones (sept-2026)

Me dijiste otra vez que tirara adelante y aplicara mi criterio. Esto es lo que he
decidido yo, en la ronda que arregla lo que encontró la revisión
(`REVISION_T1_SESIONES.md`). Mismo trato: el porqué, y qué costaría deshacerlo.

## 12. El balón de la S11 gana un segundo programa, no se le mete la colocación dentro del `al recibir`

**Por qué:** si la colocación va dentro del `al recibir (patada)`, el balón da un salto
justo en el momento del chute y se ve feo. Con un `al hacer clic en 🏳` propio, el balón se
coloca antes de empezar y el chute es limpio. De paso el alumno ve que **un objeto puede
tener varios programas**, que es lo que va a necesitar en el proyecto final.

**Deshacer:** trivial, es la lista `C11` del generador.

## 13. El umbral del Pong baja a −155, y desaparece la alternativa del rebote selectivo

**Por qué:** −170 sólo salta si la pelota es pequeña; con una más grande la partida no
acaba nunca. Con la pala en −140, a −155 la pelota ya ha pasado de largo y se detecta
siempre, antes de llegar al borde. Y he quitado lo de «cambia el rebote por uno que sólo
mire los lados y el techo» porque **eso no es un bloque**: montarlo pide condicionales
sobre `posición x` que no se enseñan.

**Si no te convence:** el número está en `FIN16`, en un sitio.

## 14. La rúbrica se publica al final de la ficha de diseño de la S17, no como sección aparte

**Por qué:** como sección propia habría dejado la S17 con seis, y el trimestre entero
acaba de quedar con «Comprueba» en el 3 y «Tu actividad» en el 4. Y donde de verdad sirve
es ahí: el alumno escribe cómo se gana y cómo se pierde con los puntos delante.

## 15. En la S19 la pantalla de inicio y la de fin pasan a ser obligatorias

**Por qué:** la actividad decía «elige tres, no todas» y el checklist exigía esas tres
**más** las dos pantallas. Había que romper el empate por un lado. He elegido hacerlas
obligatorias porque son las dos que sostienen «se entiende solo», que vale 2 puntos.

**Alternativa:** quitarlas del checklist y dejar las tres libres.

## 16. La octava pieza del kit es `esconder` / `mostrar`, y no entran ni «rebotar» ni «mensajes»

El plan hablaba de ocho piezas y había siete. He añadido la que faltaba de verdad:
`esconder` / `mostrar` no aparecía en **ninguna** de las 20 sesiones y la necesitan dos de
las ideas que el catálogo de la S17 marca como fáciles.

**Las otras dos no las he metido a propósito:** `si toca un borde, rebotar` es un bloque
suelto que ya sale en S03, S04, S06 y S15 y no necesita ficha; y los mensajes ya están
dentro de la pieza 6, que es como se usan de verdad en un proyecto.

## 17. La S20 se queda con cuatro secciones

Las otras diecinueve van 1–5. La S20 no tiene nada que construir: su actividad es
presentar. Añadirle un «Tu actividad» de relleno para cuadrar la numeración habría sido
peor que la asimetría. Queda a sabiendas.

## 18. La S03 cambia «dibujar» por «recorrer» en vez de añadir la extensión Lápiz

**Por qué:** la sesión prometía dibujar tres figuras y sin la extensión **Lápiz** no queda
ni una línea en pantalla. Se podía arreglar de dos maneras y he elegido la barata: cambiar
el verbo y avisar de que el camino no se queda pintado. Meter una extensión en la sesión 3
—que es justo lo que la regla de estilo 3 desaconseja— para adornar un ejercicio de bucles
no compensa.

**Si prefieres el lápiz:** son dos bloques (`bajar lápiz` y el botón de extensiones) y una
frase, en `P03`.

## 19. El bloque «Saber» del hub se reescribe sólo en T1

El hub hablaba de *descomposición, abstracción, algoritmia, hilos paralelos y broadcast* en
la portada que ve un niño de doce años. El contenido es el mismo, dicho en su idioma. **T2
comparte la plantilla pero no el texto** —sus contenidos son de micro:bit—, así que nada se
descuadra. El vocabulario curricular sigue donde le corresponde, en `PROGRAMACION.md`.

## 20. `iniciar sonido (Pop)` se queda, pendiente de verificar

Aparece en S11, S12, S16 y S18. El `COTEJO` sólo dejó cerrado **Miau**. No lo he cambiado
porque casi todos los objetos de la biblioteca traen ese sonido, pero **conviene que lo
mires en el editor**: si el objeto que elige el alumno no lo trae, el bloque saldrá con
otro nombre — que es el sexto fallo de la tabla de la S19.

---

## Y una corrección a mi propia revisión

Dije que la S19 era «la candidata clara a recortar» por sus 861 palabras. Medí mal: **300
de esas palabras son las dos tablas de consulta**, que se escanean, no se leen. Su prosa
son 559 palabras, por debajo de la media de las veinte (609). La he aligerado igualmente
—las frases eran largas— pero la alarma estaba inflada. La sesión con más prosa es ahora la
**S11**, con 753, y es a propósito: es la que ha ganado el programa de colocación del balón.

---

# Tercera tanda · el proyecto final pasa a elegirse entre tres bases (sept-2026)

Decidiste que el proyecto final fuera un juego completo a elegir, con los juegos de
`juegos/` como opciones en vez de una sección aparte, y que fueran tres. Esto es lo que
he decidido yo al montarlo.

## 21. Las tres son Arkanoid, Space Invaders y Esquivar lo que cae

**Arkanoid** porque el curso pasado lo hizo toda la clase y porque es el único que arranca
con medio juego hecho: la pelota y la pala son las de la S15 y la S16, sin tocar.
**Space Invaders** como la opción larga. Y **Esquivar lo que cae** como la corta, para el
que vaya justo; no estaba en `juegos/`, pero sí en el catálogo viejo de la S17 marcado como
fácil, y se monta entero con el kit.

**Fuera tres en raya**, que sí estaba: su guía monta el tablero y **nunca comprueba quién
gana**. Termina en «ya está pronta la versión básica». Tal cual suspende el primer criterio
de la rúbrica, y arreglarlo pide las ocho líneas ganadoras, que es lo más duro de los cuatro.
Se queda como ampliación.

**Fuera también** naves (usa clones, que no se enseñan), cumpleaños feliz (no es un juego y
pide la extensión Música), bomb-jack (plataformas) y carrera de autos (es la S10 otra vez).

## 22. Las guías en PDF no se usan como material, y se dice por qué

Las once están hechas con **Scratch 2**: se lee `al presionar`, `fijar (puntos) a` y
`número al azar entre` en las capturas. Y los bloques son **imágenes**, así que no se
arreglan con una nota al pie como se hizo con el cuadernillo. Las tres bases se han
redibujado enteras en Scratch 3 con el motor del taller; los PDF quedan enlazados como
consulta, con el mismo aviso que el cuadernillo.

## 23. Space Invaders se monta sin clones, con una variable de puente

El clásico pide `crear clon de`, que no aparece en ninguna de las 20 sesiones. Y la guía lo
resuelve duplicando doce marcianitos a mano con una tabla de coordenadas y seis `repetir`
encadenados, que es copiar, no programar.

La versión de la página usa ocho marcianos que van y vienen con dos `repetir`, y resuelve el
disparo con **una variable como recado**: la nave escribe su `posición x` en `NaveX` y la
bala la lee al salir. Es la única idea nueva de las tres páginas, no es un bloque nuevo, y
es de las más útiles que se pueden aprender en Scratch.

**Los marcianos no bajan.** Un marciano muerto se esconde, pero si además bajara seguiría
bajando escondido y acabaría disparando el «te han invadido». Se pierde por **tiempo**, con
la cuenta atrás de la pieza 5, y eso deja el juego sin casos raros.

## 24. Lo que se entrega no es el juego: es la versión

Si los tres juegos vienen montados, copiarlos es el primer día y la S20 serían veinticinco
presentaciones iguales. Por eso la ficha de la S17 ya no pregunta «qué juego inventas» sino
**qué le cambias**, con tres cambios concretos, y cada página termina con una tabla de ideas
que dice qué hay que tocar para cada una.

Esto es lo que hace que puedas decir «todos el Arkanoid» y que las presentaciones sigan
siendo distintas.

## 25. Desaparece «historia con decisiones»

Estaba en el catálogo viejo de la S17 y chocaba con siete sitios del material que exigen que
se pueda ganar y perder —incluida la rúbrica—. Con tres bases que son juegos, el problema se
va solo. Si alguna vez quieres recuperar la historia, hay que ensanchar el primer criterio
de la rúbrica, y ese es el que más peso tiene.

## 26. Las cuatro páginas de juegos que ya son sesiones se quedan

Carreras, laberinto, piedra-papel-tijera y pong siguen en `juegos/`, pero el índice ya no
las llama «obligatorias»: dicen en qué sesión se hicieron y se quedan ahí por su guía en PDF.
Borrarlas habría dejado los PDF sin puerta de entrada.

---

# Cuarta tanda · la portada y la presentación (sept-2026)

## 27. La portada se queda en tres tarjetas, y lo que se quita no se esconde: se borra

Me dijiste que sobraba casi todo y que lo ocultara o lo quitara. **Lo he borrado**, no ocultado,
y el motivo es concreto: `proyectos/` no sólo sobraba, **contradecía** la S17 — su página de
ideas seguía ofreciendo «historia interactiva» y «mascota virtual», que es justo lo que
quitamos, y su checklist no era la rúbrica. Una página oculta pero publicada sigue saliendo en
Google y sigue funcionando si alguien tiene el enlace. Lo mismo con `teoria.html` y
`actividades.html`, que eran «🚧 En construcción».

**Deshacer:** `git revert` del commit. No se ha perdido nada, está todo en el historial.

**Lo que no he tocado:** las `teoria.html` y `actividades.html` de **T2 micro:bit**, que están
igual de en construcción. El encargo era T1.

## 28. El panel «Saber / Hacer / Evaluar» se pliega, no se borra

Es lenguaje curricular en la portada que ve un niño de doce años, pero tiene un lector legítimo
—tú, el departamento, una inspección— así que borrarlo era pasarse. Queda plegado, como ya
estaba el «Enfoque de trabajo». Un clic y está.

## 29. El hub deja de parchearse y pasa a generarse entero

No es una decisión de contenido, pero se nota. `gen_indices.py` cambiaba el hub a base de
reemplazos de texto, y cada cambio dejaba una entrada más en la lista que había que mantener
viva para que el generador no avisara de textos que ya no existían. Hoy ha pasado dos veces en
la misma sesión. Ahora se escribe entero, como el resto.

## 30. La presentación deja de ser una apertura y pasa a ser la visita guiada al programa

Primero la amplié de seis a nueve diapositivas y me dijiste, con razón, que **seguía floja**:
tú la habías pensado para explicar cómo funciona Scratch —qué hay en cada pestaña, qué hay en
cada cajón de la paleta—, y lo que yo había hecho era una apertura motivacional con dos dibujos.

Son **17 diapositivas** y el orden es el de una visita guiada:

1. Apertura (2): el título y la pregunta cero.
2. **La pantalla** (4): el mapa del editor · el escenario con sus coordenadas, 480 × 360 y el
   centro en 0,0 · que cada objeto tiene su propio código, sus disfraces y sus sonidos · las
   tres pestañas.
3. **La paleta** (5): los nueve cajones con su color y para qué es cada uno —más el aviso de
   que las extensiones no están hasta que las añades—, y cuatro diapositivas de bloques de
   verdad agrupados por familias.
4. **La forma de los bloques** (1): sombrero, apilable y final dibujados, y por qué el hexágono
   y el óvalo sólo entran en huecos de su forma. Es lo que hace que el editor deje de parecer
   arbitrario.
5. **Cómo se trabaja** (5): un programa es una pila · sin cuenta se pierde · 16 + 4 sesiones ·
   las tres bases del proyecto · ¿preparados?

**Todo lo dibujado es Scratch 3 y sale del motor del taller**: el mapa del editor es el de la
S01, los bloques son los mismos que las 20 sesiones y el escenario con coordenadas es nuevo,
dibujado aquí. Ni una captura de pantalla de otra versión, que es exactamente el problema que
tiene el cuadernillo y tienen las once guías de juegos.

He **corregido** además la diapositiva que estaba mal: la de «JUEGOS GUIADOS» listaba Carreras,
Laberinto, Piedra papel tijera, Pong y Space Invaders como si fueran cosas aparte, cuando cuatro
de esas son sesiones.

El diseño visual no se ha tocado: mismo fondo, misma rejilla, mismas etiquetas amarillas. Las 17
están comprobadas a 1280 × 720, que es un proyector: ninguna se sale de pantalla.

## 31. Las tres bases existen también como `.sb3`, en `_soluciones/`

Hasta ahora las bases del proyecto final sólo existían dibujadas: el alumno tenía que montar
Arkanoid, Space Invaders o Esquivar bloque a bloque desde la página. Ahora el taller también
las **exporta a `.sb3`** (`sb3.py` + `gen_sb3.py`), a partir de las mismas tuplas que dibuja las
páginas, así que no hay dos versiones que mantener. Lo que decidí:

- **Van a `_soluciones/sb3/`, no a `juegos/`.** Un `.sb3` publicado junto a la página es la
  solución a un clic, y el sentido de la S17–S20 es que cada pareja monte su base y la cambie.
  Si quieres darlo —a una pareja que se atasca, o a toda la clase para que empiece por los
  tres cambios—, lo subes a Moodle tú.
- **Disfraces esquemáticos** (pelota, pala, ladrillo, nave, bala, marciano, jugador, piedra),
  dibujados en SVG, porque el taller no tiene la biblioteca de Scratch. Están pensados para
  que se sustituyan: en la S17 ya se pide elegir los disfraces.
- **Los sonidos «Pop» y «Miau» son tonos sintetizados** con esos nombres, no los de la
  biblioteca de Scratch, para que los bloques `tocar sonido Pop` funcionen al abrir el
  proyecto. Sigue en pie la pregunta de si «Pop» aparece con ese nombre en el editor.
- Los ladrillos y marcianos van **ya duplicados y colocados** (10 y 8), con su primer «ir a
  x: y:» apuntando a su sitio, que es lo que la página pide hacer a mano tras duplicar.
- `test_sb3.js` comprueba que los tres `.sb3` y los 62 programas de las sesiones **cargan en
  el motor de Scratch** con todos sus bloques reconocidos. No comprueba que se jueguen bien:
  eso sólo lo hace el navegador. **Queda pendiente abrir los tres en scratch.mit.edu y
  jugarlos** antes de darlos a nadie.

## 32. Entra una sesión de depuración (S17) y el proyecto final se corre a S18–S21

Un alumno preguntó en clase si el ejercicio de la S02 traía un error puesto a propósito para
que ellos lo encontraran. No lo traía, pero la pregunta era buena, y de ahí sale esta sesión.

**Dónde.** Justo después del Pong y justo antes del proyecto. Acaban de terminar su primer
juego completo y lo siguiente es pelearse tres sesiones con uno propio: depurar ahí deja de
ser un ejercicio y pasa a ser la herramienta de la semana siguiente.

**Renumerar en vez de llamarla S16b.** Lo decidiste tú al preguntártelo. Sale barato ahora
—en Moodle sólo estaban puestas la S01 y la S02— y evita arrastrar para siempre una «b» que
se lee como sesión opcional. El proyecto final pasa a S18–S21 y el trimestre a 21 sesiones.

**Qué NO hace, para no repetirse.** La antigua S19 (ahora **S20**) ya era de depuración: el
método y una tabla de seis síntomas, aplicados al juego de cada uno. Eso se queda donde
estaba. La S17 es la otra mitad: se practica sobre **código ajeno**, con cinco programas que
casi funcionan, y sin la presión de que sea el tuyo el que está roto.

**Los cinco fallos no son inventados**: son los que cometen en las dieciséis sesiones
anteriores y los que vuelven en el proyecto — falta el `ir a x: y:` y cada partida empieza
donde acabó la anterior; falta el estilo de rotación y el gato sale del revés; un `repetir 3`
donde iban 4 y el cuadrado no cierra; un `si` suelto fuera del `por siempre`, que se comprueba
una sola vez; y una variable que no se pone a cero, así que la puntuación se hereda.

**Un solo sitio para los programas.** El `.sb3` que se descarga el alumnado
(`materiales/depuracion.sb3`) y el arreglado del profesor (`_soluciones/sb3/`) salen de las
mismas tuplas que dibujan la página, con el exportador del punto 31. Si se toca un programa,
cambian los tres a la vez. Los cinco fallos y los cinco arreglos están **probados
ejecutándolos** en scratch.mit.edu, no sólo leídos.

**Los cinco arrancan a la vez con la bandera.** No lo he evitado: la página manda trabajar de
uno en uno haciendo clic sobre el montón de bloques de cada objeto, que es exactamente la
técnica que se enseña. La limitación hace de ejercicio.

## 33. Una caja «⭐ Si te ha sobrado tiempo» al final de «Tu actividad» en S01–S17

De la revisión de septiembre de 2026, con las entregas de las dos primeras sesiones ya
corregidas: hay tres parejas que acaban antes y hacen más de lo que se pide (mensajes en la
S01, un segundo personaje que contesta), y hasta ahora lo que hacían dependía de que se les
ocurriera algo. Manuel dio el visto bueno sólo a esto de todo lo propuesto para T1; lo
demás (separar mejor ejemplo y entrega, la norma de identificarse en el bocadillo, recortes
en S07/S09/S14) queda apuntado y sin hacer, por decisión suya.

**La regla para escribirlas.** Lo que ya saben más **un bloque nuevo como mucho**, y que
quepa en los diez minutos que le sobran al que termina. Cuando la sesión ya traía un «Reto»
en los pasos, la ampliación es otra cosa distinta, no la misma con otro nombre (S08 ya pedía
la división: la caja pide la media y el resto; S16 ya pedía el récord: la caja pide el efecto
de color). Y siempre con lo que la sesión tiene de verdad: en la S15 la pelota aún rebota en
los cuatro bordes y la pala no cuenta puntos hasta la S16, así que el «Pong para dos» que
salía en la revisión no funciona ahí y se cambió por la pala con teclas y las dos pelotas.

**No se entrega ni cuenta.** La caja lo dice en su primera línea, y pide que lo que se haga
vaya en el mismo `.sb3`: así el profesor lo ve al corregir sin abrir una segunda entrega, que
es como se marca al alumnado aventajado.

**Un solo archivo, y la plantilla la coloca.** Los diecisiete textos están en
`ampliaciones.py` y `plantilla.pagina()` los cuelga al final de la sección «Tu actividad» de
la sesión que corresponda. Quitar una ampliación es borrar su entrada y regenerar; no hay que
tocar los `gen_*`. Si una sesión tuviera ampliación y no esa sección, la plantilla falla en
vez de perder la caja en silencio. `test_sesiones.js` comprueba que hay una caja en cada una
de las diecisiete, ninguna en el proyecto final, que va dentro de «Tu actividad» y que es lo
último de la sección.

**De paso, dos cosas del exportador.** Las entradas del `.sb3` llevan fecha fija: antes cada
regeneración cambiaba los bytes del zip sin cambiar el proyecto y git veía modificados
archivos que no lo estaban. Y el sombrero `al presionar tecla [1]` de la S03 no tenía
traducción a Scratch, así que `gen_sb3.py --todos` fallaba desde el cambio de la S03; ahora
sale como `event_whenkeypressed`.

**Nota del 30 de septiembre: la caja deja de ser optativa.** A los dos días de meterla, Manuel
vio que las sesiones se hacían en veinte minutos y prefirió que el paso extra fuera parte de la
actividad —«no me importa si las tareas les llevan más de una sesión; es preferible a tenerlos
danzando media hora por clase»—, con la misma nota que el resto de pasos. La caja pasa a
llamarse «⭐ Paso N · Un paso más» (N, el siguiente a la lista de pasos de la sesión; «Último
paso» donde no hay lista), su texto de entrada dice que se entrega con lo demás y «Lo has
conseguido si…» lleva la línea que lo comprueba. Los textos no cambian: se escribieron para que
los rápidos los hicieran en diez minutos, así que para el alumno medio son veinte, y ese es el
tiempo que faltaba. Los más exigentes son el resto de la división (S08), el mejor tiempo que
sobrevive a la partida (S13) y romper un programa para otra pareja (S17); Manuel los conoce y
los deja. Con esto, la propuesta de la revisión de hacer dos sesiones por clase hasta la S06
queda a su criterio.

## 34. La S04 pasa a entregarse como la S03: tres programas, una tecla cada uno

Manuel probó la sesión antes de darla y montó las tres versiones en el mismo proyecto, cada
una con su flecha (arriba: espacio; abajo: ratón; derecha: borde). Es mejor que lo que pedía
la página —«haz las tres versiones una detrás de otra y descarga sólo la última»—, porque
así al corregir se ven las tres y no una, y porque es el mismo truco que acaban de aprender
en la S03. Se deja con las flechas y no con 1, 2 y 3, por variar, a petición suya.

**El estilo de rotación entra en el programa de ejemplo.** Un gato que rebota se pone boca
abajo cada vez que va hacia la izquierda; el bloque lo aprendieron en la S02 y la idea es ir
usando lo que ya saben, así que va justo debajo del sombrero, donde iba en la S02.

**Dos cosas que la prueba real dejó claras y la página decía mal o no decía.** Que
`¿ratón presionado?` sólo se entera de los clics que caen dentro del escenario (el paso lo
dice ahora). Y que en la tercera versión **no hace falta quitar el rebote**: la página
afirmaba que con él «no chocará nunca», y ejecutado en el editor el gato rebota, da media
vuelta y en la siguiente vuelta del bucle `¿tocando borde?` ya es verdad, así que se para
igual. Ese error estaba también en la ampliación de la sesión, y se ha quitado de los dos
sitios. La lección para el taller: lo que se afirme sobre cómo se comporta Scratch se prueba
en el editor antes de escribirlo.

**Un aviso nuevo, «una tecla a la vez».** Con tres programas sobre el mismo gato, pulsar una
flecha mientras otra versión corre hace que los dos lo muevan a la vez hasta que uno termina
y su `detener todos` apaga los dos. No es un fallo, pero va a pasar en clase.

## 35. «Tu actividad» en tres apartados: 4.1, 4.2 y 4.3 (seudocódigo)

Las sesiones se hacían en veinte minutos porque se daba el código hecho: bastaba copiar el
dibujo. Manuel, 30-09: «lo que era un error es diseñar sesiones de 10 minutos y luego juntarlas
porque quedan cortas». La actividad pasa a tener tres apartados numerados, con títulos que son
órdenes y no rótulos («nada de último paso ni reto… algo más taxativo»):

- **N.1** la actividad de siempre (`ORDEN_1` en `ampliaciones.py`).
- **N.2** el paso siguiente, lo que fue la caja «Si te ha sobrado tiempo» (`ORDEN_2` y
  `AMPLIACIONES`). En la S05 es copiar el programa del gato a un perro arrastrándolo hasta su
  icono, con los pasos uno a uno y un aviso de por qué es lo que más van a usar.
- **N.3** un programa distinto escrito en **seudocódigo**, sin dibujo, que tienen que pasar a
  bloques (`pseudocodigo.py`). Sin lista de bloques, desordenada ni ordenada: «si no, se convierte
  en ensayo y error». Lleva pasos de preparación y un «Sabes que está bien si…» con lo que tienen
  que ver en pantalla, que sustituye al dibujo con el que compararse.

**Instrucciones dirigidas.** Los objetos se fijan por su nombre en la biblioteca (que está en
inglés aunque el editor esté en español): en la S05, el gato, **Dog2** y **Convertible 2**; la
actividad lo dice al empezar y la entrega lo repite. «Para que todos tengan lo mismo»; Manuel
deja cambiarlos a quien quiera. El programa del N.3 va siempre en su propio objeto y con un
disparador que no choque con los de N.1 y N.2 (en la S05, la tecla C: la bandera y el espacio ya
los usa el gato).

**La entrega exige todas las partes**, y la sesión puede ocupar más de una clase: «no importa si
no lo terminan… lo hacemos la siguiente clase».

**El seudocódigo se genera** desde las mismas tuplas que dibujan los bloques y exportan los
`.sb3`, con una tabla bloque → frase en castellano de la calle («avanzar», «mirar hacia la
derecha»), el número entre paréntesis cuando el bloque lo necesita, sangría para lo que va
dentro y subjuntivo tras «hasta que». El de la S05 («el coche teledirigido») está ejecutado en el
editor real. Antes de escribir cada N.3 se comprueba que no se adelanta al juego de una sesión
posterior.

**Estado (30-09, tarde):** las diecisiete sesiones completas con el mismo patrón que la S05,
hechas «del tirón» a petición de Manuel, que las revisa el fin de semana. En cada una:

- objetos fijados por su nombre en la biblioteca (comprobados en el editor: nombre, disfraces y
  sonidos), dichos al empezar y repetidos en la entrega; cuando la sesión sigue el proyecto de
  la anterior (S13 tras S12, S16 tras S15) se dice qué objetos vienen de ella;
- los pasos de N.1 que dejaban elegir («elige dos personajes…») ahora nombran el objeto, y los
  «Reto:» que metían un objeto más se han quitado o reconducido para no pisar N.2;
- N.2 en pasos numerados;
- N.3 en su propio objeto y con su propia tecla, con los pasos de preparación y el «Sabes que
  está bien si…». La S11 tiene dos programas (árbitro y tambor, unidos por un mensaje); la S17
  da el programa **con un fallo plantado** para que lo arreglen, coherente con la sesión.

**Probados todos los N.3.** Los de S03 (lápiz), S04 (puntero del ratón), S05 y S15 (borde) y
S12 (color de las paredes, con una pared negra y el gato de prueba) en el editor real; el resto
con `test_retos.js` en scratch-vm, que los ejecuta con teclas y respuestas simuladas y comprueba
lo que dice el «Sabes que está bien si…». Las soluciones, en `_soluciones/sb3/retos/`
(`gen_sb3.py --retos`).

**Ninguno se adelanta a una sesión posterior**, con una excepción consciente: la cuenta atrás de
la S13 es la pieza 5 del kit del proyecto (S19), igual que las vidas de la S09 son la pieza 4. La
página lo dice: «guárdalo bien».

**Error encontrado de paso, en todo T1: tres nombres de bloque no eran los del editor en
español.** Leídos de la paleta real: `cambiar x por` es **`sumar a x`**, `cambiar y por` es
**`sumar a y`** y `posición x`/`posición y` son **`posición en x`/`posición en y`**. Afectaba a
S10, S12, S16, S19 y a las tres bases del proyecto; corregido en los generadores y en
`sb3.py`. También de la paleta: el operador de resto se llama **`módulo`** y el efecto de color
**`sumar al efecto color`**, que es como los nombran ahora los textos.

## 36. Escala de valoración por apartados: 5, 8 y 10

Sustituye a la regla anterior (10 si está bien, «inténtalo» si no, marca de aventajado aparte),
que daba lo mismo al que se quedaba en el 4.1 que al que llegaba al seudocódigo. Ahora, en la
entrega de S01–S17:

| Lo que entregas hecho | Nota |
|---|---|
| N.1 | 5 |
| N.1 y N.2 | 8 |
| N.1, N.2 y N.3 | 10 |

Sin N.1 no hay nota aunque estén los demás («inténtalo»); un apartado a medias no suma.

**Por qué 8 y no 7.** Se barajó 7, para que el N.3 pesara más que el N.2. Manuel prefirió 8:
quien decide si se esfuerza es el alumno medio, y su pregunta es si hace el N.2 o se queda en el
5; de 5 a 8 le compensa. El que va a por el 10 lo busca igual. El 8 vale también para N.1 + N.3,
porque el N.3 no depende del N.2 y dos apartados son dos apartados.

La escala sale de `plantilla._partes_entrega()` y el test la comprueba (5/8/10, o 5/10 en una
sesión sin N.3).

**Ajuste del 05-10.** La tabla de la página pasa a ser una escalera (4.1 → 5; 4.1 y 4.2 → 8;
los tres → 10), que se lee más fácil. El caso N.1 + N.3 sin N.2 sigue valiendo 8, pero lo
resuelve Manuel al corregir: no está escrito.

## 37. El seudocódigo del N.3 usa las palabras del bloque

Las frases «de la calle» («mirar hacia la derecha (dirección 90)» por *apuntar en dirección
90*) eran demasiado para 1.º: Manuel, 06-10, «con que des las instrucciones igual pero sin los
bloques ni los colores». Ahora cada línea es el texto del bloque tal cual, sin dibujo: lo que se
escribe va entre ( ) y lo que se elige en un desplegable entre [ ] (*apuntar en dirección (90)*,
*¿tecla [flecha izquierda] presionada?*). El trabajo que queda es encontrar el bloque en su
categoría y encajarlo donde dice la sangría. La tabla FRASES de `pseudocodigo.py` se conserva sin
uso por si un día se quiere subir el nivel.

**S05, 06-10: el coche se conduce con J y L, no con las flechas.** Probándolo, Manuel vio que si
el programa del gato seguía en marcha (bandera sin parar), las flechas movían a la vez al gato y
al coche, y al chocar el gato seguía moviéndose hasta el «detener todos». El paso «para todo con
el círculo rojo» lo evitaba, pero en clase se lo saltarían; con teclas propias da igual lo que esté
en marcha. Regla para los N.3: ni el disparador ni los controles comparten teclas con N.1 y N.2.

## 38. Montar, nunca desmontar ni borrar; y cada objeto empieza en su sitio

*12-10-2026, a raíz de revisar la S06 con Manuel.*

- **Ningún apartado obliga a deshacer lo que hizo otro.** La S06 tenía el 4.2 sacando bloques del
  «por siempre» del oso para volver a meterlos dentro de dos «si»; una primera corrección lo
  cambió por «borra el programa del oso y móntale uno nuevo», y Manuel lo rechazó: no se hace algo
  para luego borrarlo. Queda así: 4.1 es sólo el gato; el oso entra en el 4.2 directamente con su
  programa de flechas. Cada objeto tiene su programa, se monta una vez y no se toca más.
- **Fuera de la S06**: el recuadro de «cambiar disfraz a» (ningún apartado lo usaba), el aviso de
  los nombres del cuadernillo (ya no se usa) y el paso de cambiar el fondo.
- **Cada objeto empieza en su sitio** con un «ir a x: y:» justo debajo del sombrero, para que no
  se tapen. S05: gato x -120, perro x 120 (se cambia al copiar), coche en el centro. S06: gato
  abajo (y -120), oso en el medio (0, 0), loro arriba (ya salía de -200, 120). S07, S08, S09 y
  S14: el objeto del N.3 va a x 150, y 0, a la derecha del gato. No se toca donde la posición ya
  estaba (S10, S11, S12, S15, S16) ni donde el objeto se coloca a mano y no se mueve (árbitro y
  tambor de la S11, campana de la S13, fantasma de la S12, que depende del laberinto de cada uno).

## 39. La S12 es una carretera, en dos clases (09-11-2026)

- **Por qué no el laberinto.** Dibujar un laberinto era demasiado para su primer dibujo, y la
  estrella de la biblioteca (Star) tiene el contorno en negro exacto (#000000): al cogerla, el
  «¿tocando el color negro?» devolvía al gato a la salida. Ahora salirse es tocar el **verde del
  césped**, que no tiene ningún objeto de la sesión.
- **Dos partes, dos páginas (s12 y s12b), dos tareas en Moodle.** Primero fueron una sola página;
  se separaron para que el fondo común no se pueda descargar el día del dibujo. Parte 1 · Dibuja
  la carretera (s12, apartados 3.1–3.3, con capturas del editor en `trimestres/t1-scratch/img/s12/`): 1.1 césped y
  carretera → 5; además salida y raya → 8; además un segundo fondo de cinco tramos (práctica de
  dibujo; no se usa después) → 10. Parte 2 · Programa el coche (s12b, 4.1–4.3): coche → 5; estrella y puntos → 8; camión en
  seudocódigo → 10. Se entrega `Sesion12-1_…` y `Sesion12-2_…`.
- **Fondo común en la Parte 2** (`materiales/carretera.svg`): se descarga sólo desde s12b,
  cuando el dibujo ya está entregado y corregido, para que todos programen sobre la misma
  carretera. Esquinas en ángulo recto: con sumar a x / y, en las curvas el coche se salía siempre.
- **Dibujo en mapa de bits**: el bote rellena el fondo vacío de un clic (en vectorial no rellena
  nada). Ojo que sale en la página: el último rectángulo sigue seleccionado y cambia de color si
  se cambia el color antes de hacer clic fuera.
- **Camión**: tras «girar 180» va «mover 20», no 3. Con estilo izquierda-derecha el dibujo se
  voltea, sigue tocando el césped y se quedaba temblando en el extremo.
- La S13 deja la carretera: será otro juego («Caza la mariquita»: clic del ratón, posición
  aleatoria, cuenta atrás y pantalla de fin). Aparcada hasta cerrar la S12.

## 40. La S13 es «Caza la mariquita» (17-11-2026)

- **Por qué.** El laberinto de la S13 vieja (meta, cronómetro y segundo nivel) dependía del
  laberinto de la S12, que ya no existe, y Manuel no quería más carretera. Es un archivo nuevo
  que no necesita nada de la S12.
- **Lo nuevo**: *al hacer clic en este objeto* e *ir a (posición aleatoria)*. 4.1: la
  mariquita (Ladybug1, fondo Flowers) con dos programas, el de la bandera (Puntos a 0 y a un
  sitio al azar) y el del clic (sumar 1, pop, a otro sitio) → 5.
- **4.2 · tiempo y pantalla de fin** → 8: la cuenta atrás de 30 s (la pieza 5 del kit del
  proyecto se queda aquí) y un fondo «fin» pintado con la herramienta Texto. El arranque añade
  *cambiar fondo a Flowers* y *mostrar*, para que la segunda partida no empiece en la pantalla
  de fin y sin mariquita.
- **4.3 · el escarabajo** (Beetle; la biblioteca no tiene abeja) → 10: salta solo cada segundo y
  al hacerle clic quita un punto. Sus dos programas van en el mismo objeto: `gen_sb3.reto()`
  junta en un objeto los programas con el mismo nombre en `SPRITES`.
- **Sin *detener todos* al final** (Manuel lo vio al probarla): con él, el escarabajo se quedaba
  quieto y visible en la pantalla de fin y cada clic seguía restando. Ahora el 4.2 termina con
  *cambiar fondo a fin* y *esconder*, y el escarabajo salta con *repetir hasta que (Tiempo = 0)* y
  se esconde al salir; un objeto escondido no recibe clics. El 4.3 se monta después del 4.2.
  Antes del *repetir* lleva un *esperar 1*: al pulsar la bandera, el escarabajo puede ejecutarse
  antes que la mariquita y ver todavía el Tiempo = 0 de la partida anterior.
- Desaparecen de la S13 el cronómetro, la meta y los niveles. La meta ya está en la S12 bis; el
  cronómetro no lo usa ninguna sesión posterior ni el kit.

## 41. La S14 se simplifica y el unicornio sale (23-11-2026)

- **Por qué** (Manuel, al probar el programa): era complicado y el 4.2 rompía el juego, porque el
  gato cambiaba al disfraz de su jugada *antes* de preguntar y se sabía qué sacar para ganar. Y el
  unicornio del 4.3 «no pinta nada»: no tenía relación con el juego.
- **4.1 · una ronda** → 5: el programa de la página más los tres casos en que ganas (*y*),
  encadenados en *si … si no*, y *¡Gano yo!* en el último *si no*. Se dibuja la cadena completa.
  Sin marcador ni partida a 3, que obligaban a usar el *o* antes de presentarlo.
- **4.2 · el gato enseña la mano** → 8: *cambiar disfraz a (maquina)* va **después** de
  preguntar, y *cambiar disfraz a disfraz1* debajo de la bandera.
- **4.3 · la partida a 3 puntos, a partir del texto** → 10: marcador y *repetir hasta que
  (MisPuntos = 3) o (SusPuntos = 3)* alrededor de la ronda. El *o* se presenta aquí, donde hace
  falta. El seudocódigo admite una línea en cursiva que no es un bloque («aquí dentro va toda la
  ronda del 4.1»); el .sb3 de soluciones usa `solucion`, con la ronda completa.
- **El aviso de escritura estaba mal**: el = de Scratch no distingue mayúsculas. Se queda el aviso
  del plural y del espacio de más.
- `plantilla._objetos` con un solo objeto ya no escribe «tiene que estar: y el gato».

## 42. Fuera piedra, papel o tijera; el Pong pasa a S14-S15, más dirigido (23-11-2026)

- **Por qué** (Manuel): a 1º ESO le está costando terminar las sesiones y algunos empiezan a
  desistir. A partir del Pong se da «más mascado», con instrucciones más directas. La S14 de
  piedra, papel o tijera no le gustó y se quita entera (§41 queda sin efecto).
- **Renumeración**: S15→S14, S16→S15, S17→S16 (depuración), S18-S21→S17-S20 (proyecto final).
  Los archivos de los generadores conservan su nombre (`gen_s17_depuracion.py`,
  `gen_s18_s21.py`) pero escriben los números nuevos. Fuera `s21.html` y los .sb3 de soluciones
  de los N.3 que ya no existen (unicornio, globo, saltamontes). En «ya hechos» de los juegos
  quedan Carreras (S10) y Pong (S14 y S15).
- **Método nuevo, sólo en S14 y S15**: los tres apartados con los bloques dibujados (nada de
  seudocódigo ni de N.2 en texto: `extras=False` y la escala la pone la página), pasos de uno o
  dos bloques con dónde está cada bloque, y el resultado («Queda así») dibujado debajo del paso.
- **S14 · Pong I**: 4.1 pelota (Ball) que rebota en las paredes y en la Pala (Paddle,
  renombrada), con rebote al azar entre −45 y 45 y *mover 20* para despegarse; pala con el
  ratón; fondo Stars → 5. 4.2 perder: *si posición en y < −155* → «¡Fin!» y detener todos → 8.
  4.3 marcador Puntos y «Fin. Puntos: …» → 10.
- **S15 · Pong II**, sobre el archivo de la S14: 4.1 la pelota acelera (*Velocidad* empieza en 6
  y sube 0.5 por toque) → 5. 4.2 tres vidas: al caer resta una y vuelve arriba; con 0, fin → 8.
  4.3 récord, que no se pone a 0 al empezar → 10.
- Fuera de S14-S15: la segunda pelota, las teclas A/D, el cambio de color con *módulo*, el globo y
  el saltamontes.

## 43. El proyecto final es un Arkanoid para todos; la depuración pasa al final (23-11-2026)

- **Por qué** (Manuel): un solo proyecto, el mismo para todos, aprovechando el Pong; lo más
  completo y lo más guiado posible, en cuatro sesiones incrementales. La depuración va al final
  para que el Arkanoid vaya justo detrás del Pong, y la S20 es la última del trimestre.
- **Orden nuevo**: S16-S19 Arkanoid, S20 depuración. Fuera las sesiones de idea y diseño,
  construcción con kit, mejoras y presentación, y la elección entre tres bases.
- **Nota**: cada sesión es una tarea de Moodle con la escala 5/8/10 de siempre y se califica
  sólo por lo de ese día (el que hace S16 y S17 y nada más saca 10, 10, 1, 1). Sin archivo de
  partida: quien falta lo recupera en casa. Velocidad de la pelota fija (7), sin aceleración.
- **S16 · El muro**: 4.1 pelota (Ball → Pelota) y pala (Paddle → Pala) del Pong, saliendo desde
  abajo; 4.2 una fila de nueve clones del Ladrillo (otro Paddle al 55 %); 4.3 tres filas con
  *repetir 3* y el efecto color. Los clones son el único concepto nuevo del proyecto.
- **S17 · Rompe los ladrillos**: 4.1 el clon espera a la pelota, envía *rebota* y se elimina; la
  pelota apunta a 180 − dirección; 4.2 Puntos (10 por ladrillo); 4.3 la variable Ladrillos
  cuenta los clones y al llegar a 0 se envía *ganar*.
- **S18 · Juego completo**: 4.1 tres vidas; 4.2 la pala apunta (dirección = posición en x −
  posición en x de Pala); 4.3 saque con espacio, la pelota pegada a la pala.
- **S19 · Versión pro**: 4.1 récord, que se actualiza en el clon; 4.2 segundo nivel con *repetir
  2* y *Nivel + 2* filas; 4.3 Premio (Star) que cae de uno de cada cinco ladrillos y agranda la
  pala 8 segundos.
- **S20 · Depuración**: los cinco fallos ahora están en un Arkanoid (pala con *mover*, falta
  *dar a x el valor −200*, *si* suelto en el clon, falta *detener todos*, falta *dar a Puntos el
  valor 0*). El 20.2 y el 20.3 (bailarina) son los de la antigua S16.
- **Juegos**: Space Invaders y Esquivar quedan como juegos para seguir por cuenta propia; la
  página de juegos del Arkanoid y su `.sb3` se quitan. `gen_s17_depuracion.py` y
  `gen_s18_s21.py` se sustituyen por `gen_s20_depuracion.py` y `gen_s16_s19_arkanoid.py`.
- `sb3.py` aprende los bloques de clones, los de efecto, *dar a x el valor* y *[posición en x]
  de [objeto]*.

## 44. Arkanoid más vistoso y con algo que pensar (30-11-2026)

- **Por qué** (Manuel): el Arkanoid de §43 era insulso y los buenos lo hacían en una sesión.
  Pero es lo último del trimestre: que lo disfruten y no sea un dolor de cabeza. Se pidieron
  ideas a ChatGPT y se quedaron las de mucho efecto con pocos bloques.
- **Método**: N.1 dibujado entero (5); N.2 dibujado con huecos «?» de número que eligen y
  prueban (8); N.3 con las piezas dibujadas sueltas y desordenadas, el sombrero ya puesto, sin
  piezas de sobra, los bloques C vacíos con cuántas piezas llevan dentro y una pista de orden
  (10). En cada sesión, algún «Tú decides» sin respuesta mala.
- **Biblioteca**: ladrillo = Button3 al 50 % (gris = duro, azul = normal; 46 × 28, filas en
  y = 120, 90, 60); corazones = Heart al 20 %; fondos Galaxy, Nebula y Neon Tunnel, uno por
  nivel con *siguiente fondo*; sonidos Boing, Pop, Clang, Lose, Win; música Video Game 1 al 30 %.
- **S16**: pala, pelota (ya con la pala que apunta) y música / fila (hueco: altura) / muro de
  tres filas (piezas). **S17**: romper con explosión (crece y se desvanece) / puntos y pelota
  camaleónica (hueco: color) / ladrillos duros con el disfraz gris (piezas). **S18**: tres
  vidas con sonido / corazones duplicados (hueco: el número de Vidas &lt; …) / cuenta atrás
  «3, 2, 1… ¡YA!» antes de cada saque (piezas). **S19**: pasar de nivel con la variable
  Ladrillos y el mensaje *muro* / nivel 2 más rápido y nivel 3 con la pala más pequeña
  (huecos: 9 y 70) y modo discoteca / victoria con sonido y «¡Nuevo récord!» (piezas).
  Retos libres: superpoderes y diseña tu muro. Fuera: el saque con espacio y el premio.
- **Ojo, clones y mensajes**: los clones también oyen los mensajes. El clon resta 1 a Ladrillos
  justo antes de eliminarse (después de la explosión); si restara antes, el último clon oiría
  *muro* y levantaría otro muro (salían ladrillos de más).
- **Resueltos y depuración**: los `.sb3` llevan sólo el project.json con disfraces y sonidos de
  la biblioteca; el editor en línea los descarga al abrir (comprobado). La S20 usa el mismo
  ladrillo, las mismas filas y el fondo Galaxy.

## 45. La S18 da el Arkanoid de la S17 terminado (02-12-2026)

- **Por qué** (Manuel): hay mucho alumno atrasado. La S18 lleva, en «Antes de empezar», un
  recuadro «¿Vas atrasado?» con `materiales/arkanoid-s17.sb3` (el mismo resuelto de la S17, lo
  escribe `gen_s16_s19_arkanoid.py`) y el aviso de que es para seguir, no para entregar en la
  S17. Si alguien lo entrega en la S17, se reconoce: es idéntico bloque a bloque.
