# CLAUDE.md — CyR 1º ESO · IES Jiménez de Quesada
## Lee esto al inicio de cada sesión antes de tocar ningún archivo.

---

## PROYECTO

Sitio web estático de **Computación y Robótica · 1º ESO**. Profesor: Manuel Alonso Herrera. Centro: IES Jiménez de Quesada, Santa Fe (Granada). Curso activo: **2026-27**.

Despliegue: Cloudflare Workers Static Assets vía GitHub (`git push` → producción automática en cyr1-ies-jdq.malonso72.workers.dev).

Para el mapa de carpetas y comandos de despliegue, ver `README.md` en la raíz de este repo — ya está bien documentado y no se duplica aquí.

---

## ESTADO DE ESTE FICHERO

Este CLAUDE.md se creó en agosto de 2026 al portar la infraestructura técnica de verificación desde el sitio hermano **teci2-ies-jdq** (Bachillerato), que lleva dos meses de trabajo iterativo y tiene una filosofía editorial mucho más desarrollada. Este fichero es un punto de partida deliberadamente ligero: documenta la herramienta nueva y deja que la filosofía editorial (qué se amplía, qué no, criterios de auditoría) se vaya fijando en próximas sesiones con Manuel, igual que ocurrió en teci2. No asumas que las convenciones de teci2 aplican aquí sin preguntar — este sitio puede seguir en fase de crecimiento de contenido, a diferencia de teci2.

---

## HERRAMIENTAS DE VERIFICACIÓN (nuevo, ago-2026)

Antes de este cambio, este repo solo tenía scripts de higiene de assets (imágenes huérfanas, archivos pesados) y `comprobar_enlaces.py` (href/src rotos). Se han añadido dos verificadores más, calcados de los usados en teci2:

- `scripts/verificar_html.py` — comprueba que todos los `.html` del sitio parsean sin errores (etiquetas mal formadas, comillas sin cerrar, etc.). Ejecutar: `python3 scripts/verificar_html.py`.
- `scripts/verificar_enlaces.py` — comprueba enlaces internos rotos y anchors `#id` que no existen en el fichero destino y que no haya enlaces entrantes a `_soluciones/` desde páginas públicas. Ejecutar: `python3 scripts/verificar_enlaces.py`.

**Hook de pre-push instalado.** `scripts/hooks/pre-push` ejecuta automáticamente `verificar_html.py`, `verificar_enlaces.py` y `comprobar_enlaces.py` antes de cada `git push`, y bloquea el push si algo falla. Ya está instalado en `.git/hooks/` de este repo (lo hizo esta sesión ejecutando `python3 scripts/instalar_hooks.py`). Si algún día hace falta reinstalarlo (p. ej. tras clonar el repo en otro equipo), basta con volver a ejecutar ese comando. Para saltárselo puntualmente: `git push --no-verify`.

**Resultado de la primera pasada (ago-2026):** ver el informe que te dio Claude en el chat — puede haber incidencias preexistentes (anchors rotos, etc.) que no se han corregido en esta sesión porque el objetivo era solo instalar la herramienta, no auditar contenido. Cuando le toque el turno de trabajo profundo a este sitio, esa lista es un buen punto de partida.

---

## REGLAS PERMANENTES DE TRABAJO CON MANUEL

Valen para este repo y para el hermano `teci2-ies-jdq`. No son negociables salvo que él lo diga.

- **Nunca hagas `git push`.** Manuel publica él desde GitHub Desktop, cuando ha revisado.
  Tú dejas los commits hechos en local y se lo dices.
- **Commit con su autoría:**
  `git -c user.name="Manuel Alonso Herrera" -c user.email="malonso72@gmail.com" commit`
- **Pasa los tres verificadores antes de cada commit** (`verificar_html.py`,
  `comprobar_enlaces.py`, `verificar_enlaces.py`). El hook de pre-push los repite, pero para
  entonces ya es tarde para arreglarlo con calma.
- **Un commit limpio por pieza de trabajo**, con mensaje que explique el porqué, no sólo el qué.
- `_soluciones/`, `documentacion/` y `_academia-v3/` son privadas y no se despliegan.
- Si una decisión es dudosa y él ha dicho que tires adelante, **toma la opción conservadora,
  anótala y sigue**; no pares a preguntar. Las decisiones tomadas así van a un documento aparte
  para que las revise de una vez.

---

## T1 · SCRATCH — ESTADO (sept-2026)

**Reescrito entero y revisado.** Las 21 sesiones dejaron de ser un índice que abría el cuadernillo
completo por la página 1 y son ahora páginas de trabajo autónomas, pensadas para tener Scratch
abierto al lado en media pantalla.

Después de la reescritura se hizo una **revisión pedagógica de las 20** contra el plan y el
cotejo (`REVISION_T1_SESIONES.md`). Salieron cuatro programas que no funcionaban al ejecutarlos
—no al leerlos— y varias promesas que el material no cumplía. Está todo arreglado. Lo que
decidí por mi cuenta al arreglarlo está en `DECISIONES_T1.md`, puntos 12 a 20.

**Dotación real: 2 sesiones semanales.** Las 21 sesiones son unas 10 semanas y media y el
trimestre da para unas 13. Esas clases de más se van en el **proyecto final**, que no es un juego inventado:
es **uno completo elegido entre tres bases** —Arkanoid, Space Invaders y Esquivar lo que cae—, en
`t1-scratch/juegos/`. Lo que se evalúa no es el juego, es **la versión de cada uno**: la ficha de
la S18 pide tres cambios concretos sobre la base. Así se puede mandar el mismo juego a toda la
clase sin que las presentaciones de la S21 salgan iguales.

### Contexto real de clase — importa para todo lo que escribas

- Scratch **3 en el navegador** (scratch.mit.edu). No se instala nada.
- Ordenadores **Linux**. El Scratch de escritorio no es una opción.
- El alumnado trabaja **sin cuenta**: el proyecto sólo existe en la pestaña. Se entrega
  descargando el `.sb3` y subiéndolo a Moodle. **Nunca escribas «guarda tu proyecto en Scratch».**
- Flujo del alumno: Moodle → página de la sesión → hace el ejercicio → vuelve a Moodle a entregar.
- El **cuadernillo PDF es antiguo** (Scratch 2) y muchos bloques ya no se llaman igual. Es
  consulta opcional, se enlaza con `#page=` y nunca como destino de trabajo.

### Dónde está cada cosa

- La portada del trimestre está en **tres tarjetas** —presentación, abrir Scratch y sesiones—
  porque el alumnado no entra por ahí: entra desde Moodle directo a la sesión. Si se añade algo,
  que sea porque hace falta desde la portada, no porque exista.
- Las páginas: `trimestres/t1-scratch/sesiones/s01..s20.html` (más `s12b.html`). Desde el
  23-11-2026 no hay piedra, papel o tijera: el Pong es S14-S15 y lo demás se corrió un número
  (DECISIONES_T1 §42). La **S16 es de depuración**:
  cinco programas con un fallo plantado cada uno, en `materiales/depuracion.sb3`, y la
  versión arreglada en `_soluciones/sb3/`. Los escribe `gen_s17_depuracion.py`, que dibuja la
  página y genera los dos `.sb3` desde los mismos programas. El proyecto final es S17–S20.
- Las tres bases del proyecto: `trimestres/t1-scratch/juegos/` (`arkanoid`, `space-invaders`,
  `esquivar`, más su índice). El resto de páginas de esa carpeta son las viejas, con su PDF.
  Las mismas tres bases existen como **`.sb3` en `_soluciones/sb3/`** (privada): las escribe
  `gen_sb3.py` a partir de los mismos programas dibujados, y `test_sb3.js` comprueba que cargan
  en scratch-vm. Si se toca un programa de `gen_proyectos.py`, regenerar también los `.sb3`.
- **Se generan, no se editan a mano:** `documentacion/generadores-t1/` (tiene su propio README
  con cómo regenerar, cómo probar y cómo se escribe un programa de bloques).
- **Las guías en PDF de `materiales/guias-juegos/` están hechas con Scratch 2** y sus bloques son
  capturas, así que no se arreglan con una nota como se hizo con el cuadernillo. Son consulta con
  aviso, nunca material de trabajo. Si hace falta un juego nuevo, se redibuja en Scratch 3 con
  `gen_proyectos.py`.
- Documentos de trabajo, en `documentacion/` (privada, no se despliega):
  - `AUDITORIA_CyR_1ESO.md` — auditoría del sitio entero, con notas por área y hallazgos H1–H13.
  - `COTEJO_Cuadernillo_Scratch3.md` — **tabla verificada** de nombres de bloques Scratch 2 → 3,
    transcrita de capturas del editor real. Consúltala antes de escribir cualquier bloque.
  - `COTEJO_MakeCode.md` — lo mismo para **micro:bit**: tipo, forma, color, texto en español y
    desplegables de cada bloque, leídos del Blockly del editor real; más la geometría de los
    bloques. Consúltalo antes de escribir cualquier bloque de T2.
  - `PLAN_T1_SCRATCH.md` — el guion de las sesiones y las reglas de estilo del material.
    Ojo: se escribió con 20 sesiones, antes de que entrara la S17 de depuración.
  - `DECISIONES_T1.md` — lo que Claude decidió por su cuenta, con el porqué. Puntos 1-11 de la
    reescritura; 12-20 de la ronda de arreglos posterior; 31, el exportador a `.sb3`; 32, la S17 y
    la renumeración; 33, el paso extra de la actividad «⭐ Paso N · Un paso más» (`ampliaciones.py`); 34, la S04 con una tecla por versión; 35, «Tu actividad» en N.1/N.2/N.3 con seudocódigo (probado con `test_retos.js`); 36, la escala 5/8/10 por apartados.
  - `REVISION_T1_SESIONES.md` — la revisión pedagógica de las 20 sesiones de entonces: qué fallaba, qué se
    arregló y qué queda.
  - `pruebas-t3/` — el test de T3 (`node test_academia.js`, 2120 comprobaciones sobre las 32
    páginas y sobre `academia.js`). T3 se edita a mano: pásalo siempre antes de comprometer
    cualquier cambio en `trimestres/t3-ciberseguridad/`.

### Lo que queda pendiente en CyR

1. **Dos cosas que sólo puede contestar Manuel:** si el título de la S04 se puede cambiar en
   Moodle («Condicionales I» avisa en la propia página de que hoy no hay ningún `si… entonces`),
   y si el sonido `Pop` que usan S11, S12, S16 y S18 aparece con ese nombre en el editor — el
   `COTEJO` sólo dejó cerrado `Miau`.
2. De las **cuatro decisiones de la auditoría** quedan dos: si T3 converge con el resto del
   sitio, y si se saca `node_modules` del repo. Las otras dos están contestadas — ver el final
   de `AUDITORIA_CyR_1ESO.md`. Ojo: los «🚧 En construcción» de **T2 micro:bit** siguen ahí.
3. ~~`node_modules` comprometido~~ **Hecho (sept-2026):** fuera del repo y del despliegue,
   en `.gitignore`. La carpeta sigue en el disco de Manuel por si quiere borrarla; no la usa nada.
4. ~~`s02.js` se carga dos veces~~ **Hecho (sept-2026)**, junto con los arreglos técnicos de
   los 10 retos de T3 y el **aviso de pareja** de `academia.js`: en ordenadores compartidos, si
   ya hay nombres guardados la sesión pregunta «¿sois vosotros?»; si no, el progreso de la otra
   pareja se archiva en `academia:archivo:<nombres>` y se recupera si vuelven a escribirlos.
5. **Segunda auditoría (14-sept-2026), al final de `AUDITORIA_CyR_1ESO.md`:** diagnóstico
   completo y el orden acordado con Manuel. **T2 está rehecho** (sept-2026) según
   `CLASIFICACION_RETOS_T2.md`: 15 troncales `r01…r15` en orden nuevo, 12 ampliaciones
   `a01…a12`, 3 sin material `m01…m03`; hub e índice nuevos; se generan desde
   `documentacion/generadores-t2/` (su README dice cómo) con los nombres de bloque del
   `COTEJO_MakeCode.md`. Lo decidido por el camino, en `DECISIONES_T2.md`. La presentación
   también está rehecha (15 diapositivas, `gen_presentacion_t2.py`). Aula: 7–8 micro:bit V2 por parejas,
   pinzas, nada más; sin proyecto final; entrega del `.hex`.
6. Las **cuatro páginas de juegos que ya son sesiones** (carreras, laberinto,
   piedra-papel-tijera, pong) siguen siendo las plantillas viejas de 3,7 KB. Se conservan por su
   PDF y el índice ya avisa de que son sesiones, pero si alguna vez estorban, ahí están.

---

## CONVENCIONES CONOCIDAS

- HTML + CSS + JS vanilla, sin frameworks (ver README.md → sección Convenciones si existe).
- `_soluciones/` es privada y no debe enlazarse desde páginas visibles al alumnado (lo comprueba `verificar_enlaces.py`).
- `documentacion/` es privada (PROGRAMACION, DECISIONES, PENDIENTES) — no se despliega públicamente salvo que el `.assetsignore` diga lo contrario; revisa `.assetsignore` antes de asumirlo.

## ENTORNO DE TRABAJO (desde oct-2026)

- **Equipo principal: el portátil de Manuel** (Windows 10). Los repos están en `C:\Users\Manuel\Documents\Webs\<repo>`; desde la terminal de Claude, en `~/mnt/Webs/<repo>`. El PC de casa de sus padres queda de reserva: si se trabaja allí, primero Pull.
- **Git:** Claude hace el commit (nombre y correo ya configurados en el repo). **El push no**: la terminal no tiene las credenciales de GitHub. Al terminar, avisar a Manuel para que pulse «Push origin» en GitHub Desktop.
- **Archivos `.lock`:** sin permiso de borrado, Git deja `.lock` y `tmp_obj_*` dentro de `.git/` y luego GitHub Desktop falla. La primera vez, pedir permiso de borrado sobre la carpeta `Webs` y limpiar solo los que haya dejado la propia sesión, nunca uno que pueda estar usando GitHub Desktop.
- **Hook de pre-push:** se instala con `python3 scripts/instalar_hooks.py` (copia `scripts/hooks/pre-push` a `.git/hooks/`).
  Después de instalarlo, comprobar que `.git/hooks/pre-push` queda con saltos de línea LF (`sed -i 's/\r$//' .git/hooks/pre-push`): con CRLF falla sin avisar. Python de Windows está instalado (3.14, en el PATH), así que el hook comprueba de verdad al hacer push desde GitHub Desktop.
