# -*- coding: utf-8 -*-
"""Sesiones 12 a 16 de T1 · Scratch: laberinto, piedra-papel-tijera y Pong."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scratchsvg import op, var, rep, hexa, tecla
from plantilla import pagina, caja, dos_cajas, pasos, secuencia, claves, pregunta, pista, ojo, logros, tabla
from comun import escribir, GUIA

BANDERA = ('hat', 'events', ['al hacer clic en', ('icon', 'bandera')])
RESP = rep('sensing', 'respuesta')
NEGRO = '#1A1A1A'


def guia(archivo, nombre):
    return ('<a href="%s%s" class="bc"><span class="bi">📕</span>'
            '<span class="bk">Guía en PDF</span><span class="bn">%s</span></a>'
            % (GUIA, archivo, nombre))


def si(cond, hijos):
    return ('c', 'control', ['si', cond, 'entonces'], hijos)


# ============================================================ S12
# S12 en dos clases y dos páginas (Manuel, 09-11-2026; DECISIONES_T1 §39): s12 es la Parte 1,
# dibujar la carretera (su primer dibujo en Scratch, con capturas paso a paso), y s12b la
# Parte 2, programar el coche sobre un fondo común que sólo se descarga desde s12b. Antes era
# un laberinto negro: la estrella de la biblioteca tiene el contorno negro y devolvía al gato
# a la salida. Ahora salirse es tocar el verde del césped, que no tiene ningún objeto.
VERDE12 = '#4CAF50'
SALIDA12 = [('stack', 'motion', ['ir a x:', ('num', '-200'), 'y:', ('num', '-120')])]
MOV12 = [
    BANDERA,
    ('stack', 'looks', ['fijar tamaño al', ('num', '35'), '%']),
    ('stack', 'motion', ['fijar estilo de rotación a', ('drop', 'izquierda-derecha')]),
    ('stack', 'motion', ['apuntar en dirección', ('num', '90')]),
] + SALIDA12 + [
    ('c', 'control', ['por siempre'], [
        si(tecla('flecha derecha'), [('stack', 'motion', ['apuntar en dirección', ('num', '90')]),
                                     ('stack', 'motion', ['sumar a x', ('num', '3')])]),
        si(tecla('flecha izquierda'), [('stack', 'motion', ['apuntar en dirección', ('num', '-90')]),
                                       ('stack', 'motion', ['sumar a x', ('num', '-3')])]),
        si(tecla('flecha arriba'), [('stack', 'motion', ['sumar a y', ('num', '3')])]),
        si(tecla('flecha abajo'), [('stack', 'motion', ['sumar a y', ('num', '-3')])]),
    ]),
]
CESPED12 = [
    si(hexa('sensing', '¿tocando el color', ('color', VERDE12), '?'),
       [('stack', 'sound', ['iniciar sonido', ('drop', 'pop')])] + SALIDA12 +
       [('stack', 'motion', ['apuntar en dirección', ('num', '90')])]),
]
ROJO12 = '#E53935'
META12 = [
    si(hexa('sensing', '¿tocando el color', ('color', ROJO12), '?'),
       [('stack', 'looks', ['decir', ('txt', '¡Has llegado!'), 'durante', ('num', '2'), 'segundos']),
        ('cap', 'control', ['detener', ('drop', 'todos')])]),
]

IMG12 = '../img/s12/'
COLOCA12 = [BANDERA, ('stack', 'looks', ['fijar tamaño al', ('num', '35'), '%'])] + SALIDA12


def captura(arch, alt):
    """Captura del editor de Scratch, para la Parte 1 (su primer dibujo)."""
    return ('<figure style="margin:10px 0 4px"><img class="captura" src="%s%s" alt="%s" '
            'loading="lazy" style="display:block;max-width:100%%;height:auto;border:1px solid '
            '#CFD8DC;border-radius:8px"><figcaption style="font-size:.85rem;color:#555D6B;'
            'margin-top:4px">%s</figcaption></figure>' % (IMG12, arch, alt, alt))


def sub(n, k, tit):
    return '<h3 class="sub"><span class="subn">%d.%d</span>%s</h3>\n' % (n, k, tit)


A12 = 3     # número de la sección «Tu actividad» en la Parte 1

ACT12_1 = (
    '<p class="objetos">Al terminar, en tu proyecto tiene que haber <strong>dos fondos</strong>, '
    'la carretera (%d.1 y %d.2) y la carretera difícil (%d.3), y <strong>el coche</strong> '
    'colocado en la salida con su programa (%d.2).</p>\n' % (A12, A12, A12, A12)
    + sub(A12, 1, 'Pinta el césped y la carretera')
    + pasos([
        'Abajo a la derecha, haz clic en <strong>Escenario</strong>. A partir de ahora lo que '
        'dibujes será el fondo, no un objeto.' + captura('p1-escenario.jpg', 'El Escenario, abajo a la derecha'),
        'Arriba, abre la pestaña <strong>Fondos</strong>. Verás el fondo en blanco, «backdrop1».',
        'Abajo, pulsa <strong>Convertir a mapa de bits</strong>. Así el bote de pintura rellena '
        'todo el fondo de un solo clic.'
        + captura('p2-fondos-mapa-bits.jpg', 'La pestaña Fondos (arriba) y el botón Convertir a mapa de bits (abajo)'),
        'Elige la herramienta <strong>Rellenar</strong> (el bote de pintura). Haz clic en el '
        'cuadrado de color de <strong>Rellenar</strong>, arriba, y mueve las tres barras hasta '
        '<strong>Color 35, Saturación 80, Brillo 70</strong>. Es el verde del césped.'
        + captura('p3-verde.jpg', 'El verde del césped: Color 35, Saturación 80, Brillo 70'),
        'Haz clic una vez dentro del recuadro de dibujo. Todo el fondo se vuelve verde.'
        + captura('p4-cesped.jpg', 'Con el bote, un clic y el fondo entero queda verde'),
        'Elige la herramienta <strong>Rectángulo</strong> y comprueba que arriba está marcado '
        '<strong>Relleno</strong>, no Contorneado.',
        'Cambia el color de <strong>Rellenar</strong> a gris: <strong>Saturación 0, Brillo 50</strong>. '
        'Cuando la saturación es 0, el Color da igual.'
        + captura('p5-gris.jpg', 'El gris de la carretera: Saturación 0, Brillo 50'),
        'Dibuja el primer tramo: pincha abajo a la izquierda y, sin soltar, arrastra hasta la '
        'derecha. Debe ocupar todo el ancho del fondo y, de alto, más o menos <strong>una cuarta '
        'parte</strong> del fondo. Si es más estrecho, el coche no cabrá.'
        + captura('p6-rect1.jpg', 'El primer tramo, de izquierda a derecha y abajo'),
        'Dibuja otros dos tramos del mismo ancho: uno <strong>vertical</strong> a la derecha, de '
        'abajo arriba, y otro <strong>horizontal arriba</strong>, de derecha a izquierda. Cada '
        'tramo tiene que <strong>montarse</strong> un poco sobre el anterior: si entre dos tramos '
        'queda una rendija verde, el coche chocará ahí.'
        + captura('p7-tres.jpg', 'Los tres tramos: abajo, a la derecha y arriba'),
    ])
    + ojo('Si te equivocas',
          '<p style="margin-bottom:0">Pulsa la flecha de <strong>deshacer</strong> (arriba, junto '
          'al nombre «backdrop1») tantas veces como haga falta. Deshace los pasos de uno en '
          'uno.</p>')
    + sub(A12, 2, 'Marca la salida y coloca el coche')
    + pasos([
        'Antes de cambiar de color, <strong>haz clic fuera del recuadro de dibujo</strong>, en la '
        'zona de alrededor. Después cambia el color de <strong>Rellenar</strong> a blanco: '
        '<strong>Saturación 0, Brillo 100</strong>.',
        'Con el <strong>Rectángulo</strong>, dibuja la línea de salida: un rectángulo muy estrecho '
        'que cruce el tramo de abajo, cerca del borde izquierdo.',
        'Dibuja la raya del centro, también con el <strong>Rectángulo</strong>: un rectángulo '
        '<strong>muy fino y largo</strong> por el centro de cada tramo, de punta a punta. El '
        'rectángulo siempre sale recto, aunque se te tuerza un poco la mano: como mucho saldrá '
        'algo más gordo. Haz clic fuera del dibujo después de cada uno.'
        + ojo('El rectángulo recién dibujado sigue seleccionado',
              '<p>Hasta que haces clic fuera, el último rectángulo sigue seleccionado, con puntitos '
              'azules alrededor. Si cambias el color en ese momento, <strong>cambia el color de ese '
              'rectángulo</strong>, no el del siguiente. Aquí el tramo de arriba, recién dibujado, se '
              'ha vuelto blanco por eso. Se arregla con <em>deshacer</em>.</p>'
              + captura('p8-ojo.jpg', 'El tramo de arriba, todavía seleccionado, se ha vuelto blanco al cambiar de color'))
        + captura('p9-final.jpg', 'Así queda el fondo: césped, carretera, salida y raya del centro'),
        'Añade el coche: botón <strong>Elige un objeto</strong> (el del gato, abajo a la derecha), '
        'escribe <strong>Convertible</strong> y elige el descapotable morado. Borra el gato.',
        'Con el coche seleccionado, escribe <strong>35</strong> en la casilla <strong>Tamaño</strong>, '
        'debajo del escenario. Es el tamaño que tendrá en el juego.',
        '<strong>Comprueba que cabe:</strong> arrastra el coche con el ratón por toda la '
        'carretera, también por el tramo vertical. El coche no gira: en el tramo vertical va '
        'atravesado y ocupa todo su largo. Si en algún sitio se sale al verde, ensancha ese tramo.',
        'Deja el coche en la salida. Debajo del escenario aparecen su <strong>x</strong> y su '
        '<strong>y</strong>: son las coordenadas de la salida.'
        + captura('p10-coordenadas.jpg', 'El coche en la salida, con su x, su y y su tamaño debajo del escenario'),
        'Monta en el coche este programa. El bloque <em>ir a x: y:</em> de la paleta de '
        'Movimiento ya trae los números de donde está el coche; si no, escríbelos tú.'
        + captura('p11-ir-a.jpg', 'El bloque ir a x: y: de la paleta, con las coordenadas del coche ya puestas')
        + caja(COLOCA12, 'Programa del coche: al hacer clic en la bandera, fijar tamaño al 35 por '
                         'ciento e ir a la salida', ancho=320)
        + '<p>Pruébalo: arrastra el coche a cualquier sitio y pulsa la bandera. Vuelve a la salida. '
          'Por ahora es todo su programa: el resto lo montarás en la Parte 2.</p>',
    ])
    + sub(A12, 3, 'Dibuja un segundo fondo más difícil')
    + '<p>Un segundo fondo, con una carretera más difícil. Esta la diseñas tú.</p>'
    + pasos([
        'En la pestaña <strong>Fondos</strong>, abajo a la izquierda, pasa el ratón por el botón '
        'del fondo y elige el <strong>pincel</strong> (<strong>Pinta</strong>): aparece un fondo '
        'nuevo en blanco, «backdrop2».',
        'Conviértelo a mapa de bits y pinta el césped igual que en el %d.1.' % A12,
        'Dibuja una carretera con <strong>al menos cinco tramos</strong>, más difícil que la '
        'primera: más giros o tramos más estrechos, pero que el coche quepa.',
        'Marca la salida y la raya del centro igual que en el %d.2.' % A12,
        'Arrastra el coche por la carretera nueva para comprobar que cabe en todos los tramos.',
    ])
)


OBJETIVO12 = (
    '<div style="border:2px solid #1B4F8A;background:#F3F7FC;border-radius:12px;padding:14px 18px;'
    'margin:6px 0 22px">'
    '<h2 style="margin:0 0 6px;font-size:1.3rem;color:#1B4F8A">🎯 Hoy dibujas estos dos fondos</h2>'
    '<p style="margin:0 0 10px">Mira las dos imágenes antes de empezar y vuelve a ellas cuando no '
    'sepas por dónde vas. Al terminar, tu proyecto tiene que parecerse a esto.</p>'
    '<div style="display:flex;flex-wrap:wrap;gap:16px">'
    '<figure style="flex:1 1 280px;margin:0"><img class="captura" src="%sobjetivo-1.jpg" '
    'alt="Fondo 1: la carretera de tres tramos con la salida, la raya del centro y el coche en la salida" '
    'style="display:block;width:100%%;height:auto;border:1px solid #CFD8DC;border-radius:8px">'
    '<figcaption style="font-size:.9rem;margin-top:6px"><strong>Fondo 1 · La carretera</strong> '
    '(apartados %d.1 y %d.2): tres tramos, la salida, la raya del centro y el coche esperando en '
    'la salida.</figcaption></figure>'
    '<figure style="flex:1 1 280px;margin:0"><img class="captura" src="%sobjetivo-2.jpg" '
    'alt="Fondo 2: un ejemplo de carretera difícil de cinco tramos" '
    'style="display:block;width:100%%;height:auto;border:1px solid #CFD8DC;border-radius:8px">'
    '<figcaption style="font-size:.9rem;margin-top:6px"><strong>Fondo 2 · La carretera difícil</strong> '
    '(apartado %d.3), un ejemplo: <strong>la tuya puede ser distinta</strong>, con al menos cinco '
    'tramos y que el coche quepa.</figcaption></figure>'
    '</div></div>' % (IMG12, A12, A12, IMG12, A12)
)


def _escala12(a, filas):
    tr = ''.join('<tr><td>%s</td><td class="nota">%s</td></tr>' % f for f in filas)
    return ('<div class="partes escala"><p><strong>Cómo se valora.</strong> Todo va en el mismo '
            'archivo. Un apartado cuenta si está hecho; a medias no suma.</p>\n'
            '<table><thead><tr><th>Lo que entregas hecho</th><th>Nota</th></tr></thead>'
            '<tbody>%s</tbody></table>\n<p>Sin el %d.1 hecho no hay nota, aunque estén los demás: '
            'lo repites.</p></div>\n' % (tr, a))


s12 = pagina(
    12, 'Carretera · Parte 1',
    'Sesión 12 de Scratch, parte 1: dibujar en el editor de pintura el fondo de un juego de '
    'carreras, con el bote de pintura y el rectángulo. Primer dibujo en Scratch. CyR 1º ESO.',
    'el fondo de un <strong>juego de carreras</strong>: un césped verde y una carretera gris. '
    'Es tu primer dibujo en Scratch. En la próxima clase (Parte 2) programarás un coche que la '
    'recorre.',
    [
        (None, OBJETIVO12),
        ('El editor de pintura',
         claves([
             ('Escenario y Fondos',
              'Lo que se dibuja con el Escenario seleccionado es el <strong>fondo</strong>: no se '
              'mueve ni tiene programas de movimiento. Se dibuja en la pestaña <em>Fondos</em>.'),
             ('Mapa de bits',
              'Un modo de dibujo en el que la pantalla es una cuadrícula de puntos de color. En '
              'él el <strong>bote de pintura</strong> rellena todo el fondo vacío de un clic.'),
             ('Rellenar y Rectángulo',
              'El bote pinta una zona entera del mismo color; el rectángulo, con la opción '
              '<em>Relleno</em>, dibuja un bloque macizo. Con esas dos herramientas basta para '
              'la carretera.'),
             ('Color, Saturación y Brillo',
              'Las tres barras del color. Con la saturación a 0 sale un gris, más claro cuanto más '
              'brillo: con brillo 100, blanco.'),
         ])
         + '<p>Lo marcado en <strong>rojo</strong> en cada imagen es lo que tienes que pulsar.</p>'),

        ('Comprueba que lo has entendido',
         pregunta('1', 'Eliges el bote de pintura, pinchas en el fondo vacío y no se pinta nada. '
                       '¿Qué ha pasado?',
                  [('bits', 'No has pulsado Convertir a mapa de bits',
                    'Eso es. En el modo normal (vectorial) el bote sólo rellena figuras ya '
                    'dibujadas, y el fondo vacío no lo es. En <b>mapa de bits</b> rellena todo.'),
                   ('color', 'El color elegido es el mismo que el del fondo',
                    'El fondo vacío no tiene color: es transparente. Con cualquier color se '
                    'pintaría, si estuvieras en mapa de bits.'),
                   ('objeto', 'Tienes seleccionado el gato en vez del Escenario',
                    'Entonces estarías pintando un disfraz del gato, y el bote sí funcionaría en '
                    'mapa de bits. El fallo es el modo de dibujo.')],
                  'bits')),

        ('Tu actividad', ACT12_1),

        ('Lo has conseguido si…',
         logros(['No queda nada blanco en el fondo: todo es césped o carretera.',
                 'La carretera es continua: no hay rendijas verdes entre los tramos.',
                 'Los tramos son anchos, más o menos una cuarta parte del fondo.',
                 'La salida y la raya del centro están dibujadas, y el coche cabe en todos los tramos.',
                 'Al pulsar la bandera, el coche va a la salida con tamaño 35 (apartado %d.2).' % A12,
                 'Hay un segundo fondo con una carretera de al menos cinco tramos (apartado %d.3).' % A12])),
    ],
    nn='12', extras=False,
    partes=_escala12(A12, (('%d.1' % A12, '5'), ('%d.1 y %d.2' % (A12, A12), '8'),
                           ('%d.1, %d.2 y %d.3' % (A12, A12, A12), '10'))),
    entrega=('<p style="margin:0 0 10px;"><strong>Antes de nada:</strong> como no usamos cuenta '
             'de Scratch, tu proyecto sólo existe en esta pestaña. Si la cierras sin descargarlo, '
             '<strong>se pierde</strong>.</p>\n<ol>\n'
             '  <li><strong>Archivo → Guardar en tu ordenador.</strong> Se descarga un archivo '
             '<code>.sb3</code> que aparece en tu carpeta <strong>Descargas</strong>.</li>\n'
             '  <li>Cámbiale el nombre a <strong>Sesion12-1_TuNombre.sb3</strong>.</li>\n'
             '  <li>Súbelo a la tarea de <strong>Moodle</strong> «S12 · Parte 1».</li>\n</ol>'))

FONDO12 = (
    '<p><strong>Hoy todos usáis el mismo fondo</strong>, este. Descárgalo y cárgalo en Scratch '
    'como se explica en el 4.1.</p>\n'
    '<figure style="margin:10px 0"><img class="captura" src="../materiales/carretera.svg" '
    'alt="El fondo común de la carretera" style="display:block;width:100%;max-width:480px;'
    'height:auto;border:1px solid #CFD8DC;border-radius:8px"></figure>\n'
    '<a class="abrir-scratch" href="../materiales/carretera.svg" download="carretera.svg">'
    '📥 Descargar el fondo de la carretera</a>'
)

s12b = pagina(
    12, 'Carretera · Parte 2',
    'Sesión 12 de Scratch, parte 2: un coche que recorre una carretera sin salirse, con sumar a '
    'x e y y ¿tocando el color? Fondo común para descargar. CyR 1º ESO.',
    'un <strong>coche</strong> que recorre la carretera con las flechas, vuelve a la salida si '
    'se sale al césped y termina al llegar a la meta, y una estrella que da puntos.',
    [
        (None, FONDO12),
        ('Dos bloques nuevos y una idea',
         claves([
             ('sumar a x (3) y sumar a y (3)',
              'Mueven el objeto en horizontal y en vertical sin girarlo. Para recorrer una '
              'carretera de tramos rectos van mejor que <em>mover</em>, porque el coche no tiene '
              'que girar para subir o bajar.'),
             ('¿tocando el color ( )?',
              'Una condición de Sensores que mira si el objeto está pisando un color concreto de '
              'la pantalla. Así se entera el programa de que el coche se ha salido.'),
             ('Y la idea',
              'En Scratch los bordes de la carretera no existen. Lo que hay es un dibujo verde y '
              'un programa que dice «si estás tocando el verde, vuelve a la salida». Para el '
              'jugador el efecto es el mismo.'),
         ])
         + '<p>El <strong>estilo de rotación izquierda-derecha</strong> ya lo conoces de sesiones '
           'anteriores: con él, al apuntar a -90 el coche mira a la izquierda en vez de ponerse '
           'boca abajo.</p>'),

        ('Lee estos tres trozos',
         '<p>Primero, el movimiento. Cuatro condicionales, uno por flecha, dentro de un <em>por '
         'siempre</em> que los vigila todo el rato:</p>'
         + caja(MOV12, 'Programa del coche: fijar tamaño al 35 por ciento, estilo de rotación '
                       'izquierda-derecha, apuntar a 90, ir a la salida y, por siempre, cuatro '
                       'condicionales que mueven el coche según la flecha pulsada')
         + '<p>Y ahora el césped. Este trozo va dentro del mismo <em>por siempre</em>, debajo de '
           'los cuatro anteriores:</p>'
         + caja(CESPED12, 'Condicional: si está tocando el verde del césped, iniciar el sonido '
                          'pop, volver a la salida y apuntar a 90',
                pie='Si tocas el césped, vuelves a la salida. Es el castigo clásico de los juegos '
                    'de carreras, y se resuelve con un solo condicional.')
         + '<p>Por último, la meta: la franja roja del final de la carretera. Este trozo va '
           'también dentro del mismo <em>por siempre</em>, debajo del césped:</p>'
         + caja(META12, 'Condicional: si está tocando el rojo de la meta, decir ¡Has llegado! '
                        'durante 2 segundos y detener todos',
                pie='Detener todos para todos los programas del proyecto, también los de otros '
                    'objetos: la partida se acaba.')
         + secuencia([
             'Al pulsar la bandera, el coche se pone a su tamaño, mirando a la derecha y en la '
             'salida.',
             'El <em>por siempre</em> mira las cuatro flechas una y otra vez. La que esté pulsada '
             'mueve el coche 3 pasos en su sentido; las de izquierda y derecha, además, lo giran '
             'hacia donde va.',
             'En cada vuelta mira también si el coche pisa el verde. Si lo pisa, suena y lo '
             'devuelve a la salida mirando a la derecha.',
             'Y mira si pisa el rojo de la meta. Si lo pisa, dice ¡Has llegado! y se para todo.'])),

        ('Comprueba que lo has entendido',
         pregunta('1', 'Pones el condicional del césped y, al probarlo, el coche atraviesa el '
                       'césped como si nada. ¿Cuál es la causa más probable?',
                  [('color', 'El verde del bloque no es exactamente el mismo que el del césped',
                    'Casi seguro que es esto. El bloque compara colores <b>exactos</b>. Hay que '
                    'abrir el cuadradito de color del bloque, elegir el <b>cuentagotas</b> y pinchar '
                    'directamente sobre el césped del escenario.'),
                   ('fondo', 'El bloque sólo detecta objetos, no dibujos del fondo',
                    'No. <em>¿tocando el color?</em> mira los píxeles de la pantalla, vengan del '
                    'fondo o de otro objeto. Justamente por eso sirve para una carretera pintada.'),
                   ('siempre', 'Falta un segundo por siempre para el césped',
                    'No hace falta. El condicional del césped va dentro del mismo <em>por '
                    'siempre</em> que las flechas, y así se comprueba en cada vuelta.')],
                  'color')),

        ('Tu actividad',
         pasos([
             'Carga el fondo común: abajo a la derecha, pasa el ratón por el botón de '
             '<strong>Fondos</strong> y elige <strong>Cargar fondo</strong>. Abre el archivo '
             '<strong>carretera.svg</strong> que has descargado (está en tu carpeta '
             '<strong>Descargas</strong>).',
             'Borra el gato y añade el coche: botón <strong>Elige un objeto</strong>, escribe '
             '<strong>Convertible</strong> y elige el descapotable morado.',
             'Monta en el coche los tres trozos de arriba: el movimiento y, dentro del mismo '
             '<em>por siempre</em>, debajo de los cuatro <em>si</em>, el condicional del césped '
             'y el de la meta.',
             'Los colores de los bloques <em>¿tocando el color?</em> se cogen con el '
             '<strong>cuentagotas</strong>: haz clic en el color del bloque, después en el '
             'cuentagotas, y pincha en el escenario: en el césped para el verde y en la franja '
             'de la meta para el rojo. No los elijas a ojo.',
             'Prueba: el coche recorre la carretera de la salida a la meta. Si toca el césped, '
             'suena y vuelve a la salida. En las esquinas, llega hasta el centro del tramo y '
             'entonces gira. Al llegar a la meta dice ¡Has llegado! y se para todo.'])),

        ('Lo has conseguido si…',
         logros(['El coche se mueve con las cuatro flechas y mira hacia donde va.',
                 'Al tocar el césped suena y vuelve a la salida.',
                 'Se puede recorrer toda la carretera, de la salida a la meta, sin salirse.',
                 'Al llegar a la meta dice ¡Has llegado! y se para todo.'])),
    ],
    nn='12b',
    entrega=('<p style="margin:0 0 10px;"><strong>Antes de nada:</strong> como no usamos cuenta '
             'de Scratch, tu proyecto sólo existe en esta pestaña. Si la cierras sin descargarlo, '
             '<strong>se pierde</strong>.</p>\n<ol>\n'
             '  <li><strong>Archivo → Guardar en tu ordenador.</strong> Se descarga un archivo '
             '<code>.sb3</code> que aparece en tu carpeta <strong>Descargas</strong>.</li>\n'
             '  <li>Cámbiale el nombre a <strong>Sesion12-2_TuNombre.sb3</strong>.</li>\n'
             '  <li>Súbelo a la tarea de <strong>Moodle</strong> «S12 · Parte 2».</li>\n</ol>'))


# ============================================================ S13
# Caza la mariquita (DECISIONES_T1 §40): un juego de puntería con el ratón. Lo nuevo:
# «al hacer clic en este objeto» e «ir a posición aleatoria». La cuenta atrás (pieza 5 del kit)
# y la pantalla de fin van en el 4.2; el escarabajo que quita puntos, en el 4.3.
ALEA13 = ('stack', 'motion', ['ir a', ('drop', 'posición aleatoria')])
CLIC13 = ('hat', 'events', ['al hacer clic en este objeto'])
BAND13 = [
    BANDERA,
    ('stack', 'variables', ['dar a', ('drop', 'Puntos'), 'el valor', ('num', '0')]),
    ALEA13,
]
CAZA13 = [
    CLIC13,
    ('stack', 'variables', ['sumar a', ('drop', 'Puntos'), ('num', '1')]),
    ('stack', 'sound', ['iniciar sonido', ('drop', 'pop')]),
    ALEA13,
]

s13 = pagina(
    13, 'Caza la mariquita',
    'Sesión 13 de Scratch: un juego de puntería con el ratón. Al hacer clic en este objeto e ir '
    'a posición aleatoria. CyR 1º ESO.',
    'un juego de <strong>puntería</strong>: una mariquita que salta a otro sitio cada vez que la '
    'cazas con el ratón, y un marcador con tus puntos.',
    [
        ('Dos bloques nuevos',
         claves([
             ('al hacer clic en este objeto',
              'Un sombrero de Eventos. Arranca su programa cuando haces clic con el ratón '
              '<strong>encima de ese objeto</strong>; si haces clic en otro sitio, no pasa nada. '
              'Cada objeto tiene el suyo.'),
             ('ir a (posición aleatoria)',
              'Está en Movimiento y no es el <em>ir a x: y:</em> de siempre: es el que tiene un '
              'desplegable. Con <strong>posición aleatoria</strong> elegida, lleva el objeto a un '
              'sitio cualquiera del escenario, distinto cada vez.'),
         ])
         + '<p>Juntos dan un juego de puntería: la mariquita espera quieta, tú le haces clic y '
           'ella se escapa a otro sitio.</p>'),

        ('Lee estos dos programas',
         '<p>Los dos van en la <strong>mariquita</strong>. Uno prepara la partida; el otro dice '
         'qué pasa cada vez que la cazas.</p>'
         + dos_cajas(('Al empezar la partida', BAND13,
                      'Programa de la mariquita: al hacer clic en la bandera, dar a Puntos el valor 0 '
                      'e ir a posición aleatoria'),
                     ('Cada vez que la cazas', CAZA13,
                      'Programa de la mariquita: al hacer clic en este objeto, sumar 1 a Puntos, '
                      'iniciar el sonido pop e ir a posición aleatoria'))
         + secuencia([
             'Al pulsar la bandera, Puntos se pone a 0 y la mariquita aparece en un sitio al azar.',
             'Ese programa se acaba ahí. La mariquita se queda quieta, esperando.',
             'Cuando haces clic encima de ella arranca el segundo programa: suma un punto, suena y '
             'salta a otro sitio al azar.',
             'Cada clic vuelve a arrancar el segundo programa. El primero no se repite hasta que '
             'pulses otra vez la bandera.'])),

        ('Comprueba que lo has entendido',
         pregunta('1', 'Montas el programa del clic pero se te olvida el último bloque, <em>ir a '
                       '(posición aleatoria)</em>. ¿Qué pasa al jugar?',
                  [('quieta', 'La mariquita no se mueve, y haciendo clic sin parar en el mismo sitio '
                              'sumas todos los puntos que quieras',
                    'Correcto. El clic sigue sumando, pero la mariquita ya no huye: el juego deja de '
                    'tener gracia. El <em>ir a</em> es lo que lo convierte en un juego de puntería.'),
                   ('nosuma', 'Al hacer clic ya no suma puntos',
                    'No. El <em>sumar a Puntos 1</em> sigue ahí y se ejecuta en cada clic. Lo que '
                    'falta es que la mariquita se vaya.'),
                   ('salta', 'Salta igual, porque el programa de la bandera ya la manda a un sitio '
                             'al azar',
                    'No. El programa de la bandera sólo se ejecuta una vez, al empezar. Lo que pasa '
                    'en cada clic lo decide sólo el programa del clic.')],
                  'quieta')),

        ('Tu actividad',
         pasos([
             'Pon el fondo: abajo a la derecha, botón <strong>Elige un fondo</strong>, escribe '
             '<strong>Flowers</strong> en el buscador y elígelo.',
             'Borra el gato y añade la mariquita: botón <strong>Elige un objeto</strong>, escribe '
             '<strong>Ladybug</strong> y elige <strong>Ladybug1</strong>.',
             'Crea la variable <strong>Puntos</strong>.',
             'Monta en la mariquita los dos programas de arriba. El sonido <em>pop</em> ya viene '
             'con ella.',
             'Prueba: pulsa la bandera y caza la mariquita. Cada clic suma un punto y ella salta a '
             'otro sitio. Pulsa otra vez la bandera: Puntos vuelve a 0.'])),

        ('Lo has conseguido si…',
         logros(['Al hacer clic en la mariquita, Puntos sube 1, suena y ella salta a otro sitio.',
                 'Si haces clic fuera de la mariquita, no pasa nada.',
                 'Al pulsar la bandera, Puntos vuelve a 0.'])),
    ])

# ============================================================ S14 · Pong I
# DECISIONES_T1 §42: la S14 antigua (piedra, papel o tijera) se quitó y el Pong pasó a S14-S15,
# más dirigido: los tres apartados con los bloques dibujados y pasos de uno o dos bloques.
NOROT14 = ('stack', 'motion', ['fijar estilo de rotación a', ('drop', 'no rotar')])
REBOTE14 = si(hexa('sensing', '¿tocando', ('drop', 'Pala'), '?'),
              [('stack', 'sound', ['iniciar sonido', ('drop', 'Pop')]),
               ('stack', 'motion', ['apuntar en dirección',
                                    op('número aleatorio entre', ('num', '-45'), 'y', ('num', '45'))]),
               ('stack', 'motion', ['mover', ('num', '20'), 'pasos'])])
PELOTA14 = [
    BANDERA,
    ('stack', 'looks', ['fijar tamaño al', ('num', '50'), '%']),
    ('stack', 'motion', ['ir a x:', ('num', '0'), 'y:', ('num', '100')]),
    ('stack', 'motion', ['apuntar en dirección', ('num', '160')]),
    ('c', 'control', ['por siempre'], [
        ('stack', 'motion', ['mover', ('num', '8'), 'pasos']),
        ('stack', 'motion', ['si toca un borde, rebotar']),
        REBOTE14,
    ]),
]
PALA14 = [
    BANDERA, NOROT14,
    ('c', 'control', ['por siempre'], [
        ('stack', 'motion', ['ir a x:', rep('sensing', 'posición x del ratón'), 'y:', ('num', '-140')]),
    ]),
]
_ABAJO = hexa('operators', rep('motion', 'posición en y'), '<', ('num', '-155'))
FIN14 = [si(_ABAJO, [('stack', 'looks', ['decir', ('txt', '¡Fin!'), 'durante', ('num', '2'), 'segundos']),
                     ('cap', 'control', ['detener', ('drop', 'todos')])])]
_FINP = op('unir', ('txt', 'Fin. Puntos: '), var('Puntos'))
PUNTOS0_14 = [BANDERA, ('stack', 'variables', ['dar a', ('drop', 'Puntos'), 'el valor', ('num', '0')])]
REBOTEP14 = [si(hexa('sensing', '¿tocando', ('drop', 'Pala'), '?'),
                [('stack', 'sound', ['iniciar sonido', ('drop', 'Pop')]),
                 ('stack', 'variables', ['sumar a', ('drop', 'Puntos'), ('num', '1')]),
                 ('stack', 'motion', ['apuntar en dirección',
                                      op('número aleatorio entre', ('num', '-45'), 'y', ('num', '45'))]),
                 ('stack', 'motion', ['mover', ('num', '20'), 'pasos'])])]
FINP14 = [si(_ABAJO, [('stack', 'looks', ['decir', _FINP, 'durante', ('num', '2'), 'segundos']),
                      ('cap', 'control', ['detener', ('drop', 'todos')])])]

A14 = 4    # número de la sección «Tu actividad» en S14 y S15


def _objs(lista):
    return ('<p class="objetos">Al terminar, en tu proyecto tiene que estar: %s. Cada objeto, '
            'con su programa.</p>\n' % lista)


def _partes(a, lista):
    return (_escala12(a, (('%d.1' % a, '5'), ('%d.1 y %d.2' % (a, a), '8'),
                          ('%d.1, %d.2 y %d.3' % (a, a, a), '10')))
            + '<p class="partes">En el proyecto tienen que estar: %s.</p>\n' % lista)


s14 = pagina(
    14, 'Pong I',
    'Sesión 14 de Scratch: el Pong. Una pelota que rebota en las paredes y en una pala que sigue '
    'al ratón, un final cuando la pelota se escapa y un marcador. CyR 1º ESO.',
    'un <strong>Pong</strong> que se puede jugar: una pelota que rebota en las paredes y en tu '
    'pala, que se acaba si la dejas caer y que cuenta tus puntos.',
    [
        ('Lo que vas a montar',
         '<p>El juego tiene dos objetos, cada uno con su programa: una <strong>pelota</strong> que '
         'se mueve sola y rebota, y una <strong>pala</strong> que se mueve con el ratón. Los dos '
         'programas arrancan con la bandera y funcionan a la vez.</p>'),

        ('Lee estos dos programas',
         dos_cajas(('Objeto <strong>Pelota</strong>', PELOTA14,
                    'Programa de la pelota: fijar tamaño al 50 por ciento, ir a x 0 y 100, apuntar '
                    'en dirección 160 y, por siempre, mover 8 pasos, si toca un borde rebotar, y si '
                    'toca la Pala, iniciar el sonido Pop, apuntar en una dirección aleatoria entre '
                    'menos 45 y 45 y mover 20 pasos'),
                   ('Objeto <strong>Pala</strong>', PALA14,
                    'Programa de la pala: fijar estilo de rotación a no rotar y, por siempre, ir a '
                    'la posición x del ratón con la y en menos 140')) +
         claves([
             ('La pelota',
              'Empieza arriba, mirando hacia abajo (dirección 160). En cada vuelta del <em>por '
              'siempre</em> avanza 8 pasos y, si toca una pared, rebota.'),
             ('El rebote en la pala',
              'Si toca la pala, suena y sale hacia arriba en una dirección al azar entre −45 y 45: '
              'así no rebota siempre igual. El <em>mover 20 pasos</em> la separa de la pala para '
              'que no la siga tocando en la vuelta siguiente.'),
             ('La pala',
              '<strong>posición x del ratón</strong> (en Sensores) vale la posición horizontal del '
              'ratón. La pala va siempre a esa x, pero se queda a la misma altura, en −140.')])),

        ('Comprueba que lo has entendido',
         pregunta('1', '¿Por qué la pala usa <em>ir a x: (…) y: (−140)</em> y no <em>mover (…) pasos</em>?',
                  [('lento', 'Porque mover es más lento',
                    'No es cuestión de velocidad: los dos bloques van igual de rápido dentro del bucle.'),
                   ('coloca', 'Porque la pala tiene que estar exactamente donde está el ratón, y '
                    '<em>ir a</em> la coloca ahí; <em>mover</em> sólo la empuja un poco',
                    'Correcto. <b>ir a</b> lleva el objeto a una posición concreta; <b>mover</b> lo '
                    'desplaza desde donde está. Para seguir al ratón hace falta lo primero.'),
                   ('pelota', 'Porque mover sólo funciona en la pelota',
                    'No: <em>mover</em> funciona en cualquier objeto. Lo que pasa es que no sirve '
                    'para lo que queremos aquí.')],
                  'coloca')),

        ('Tu actividad',
         _objs('<strong>la pelota</strong> (%d.1, %d.2 y %d.3) y <strong>la pala</strong> (%d.1)'
               % (A14, A14, A14, A14))
         + sub(A14, 1, 'Monta la pelota y la pala')
         + pasos([
             'Borra el gato: clic derecho sobre su icono, abajo a la derecha, y <strong>borrar</strong>.',
             'Pon el fondo: abajo a la derecha, botón <strong>Elige un fondo</strong>, escribe '
             '<strong>Stars</strong> y elígelo.',
             'Añade la pelota: botón <strong>Elige un objeto</strong>, escribe <strong>Ball</strong> '
             'y elige <strong>Ball</strong>.',
             'Añade la pala: botón <strong>Elige un objeto</strong>, escribe <strong>Paddle</strong> '
             'y elige <strong>Paddle</strong>. En la casilla <strong>Objeto</strong>, debajo del '
             'escenario, cámbiale el nombre a <strong>Pala</strong>: el programa de la pelota la '
             'busca con ese nombre.',
             'Selecciona la <strong>pelota</strong> y monta su programa, el de arriba a la '
             'izquierda. El bloque <em>¿tocando Pala?</em> está en Sensores.',
             'Selecciona la <strong>pala</strong> y monta el suyo. <em>posición x del ratón</em> '
             'está en Sensores: arrástralo al primer hueco del <em>ir a</em>.',
             'Prueba: pulsa la bandera y mueve el ratón. La pelota rebota en las paredes y, cuando '
             'la pala la toca, suena y sale hacia arriba.'])
         + sub(A14, 2, 'Haz que se pueda perder')
         + '<p>Ahora la pelota rebota también en el borde de abajo, así que no se puede perder. '
           'Con este condicional, si se te escapa, se acaba la partida.</p>'
         + pasos([
             'Selecciona la <strong>pelota</strong>.',
             'Monta el condicional de abajo. <em>posición en y</em> está al final de Movimiento, y '
             'el bloque <em>&lt;</em>, en Operadores.',
             'Mételo dentro del <em>por siempre</em> de la pelota, debajo del <em>si ¿tocando '
             'Pala?</em>.',
             'Prueba: deja caer la pelota. Dice «¡Fin!» y se para todo.'])
         + caja(FIN14, 'Condicional: si la posición en y es menor que menos 155, decir ¡Fin! durante 2 '
                       'segundos y detener todos',
                pie='La pala está en −140. Por debajo de −155 la pelota ya la ha pasado. Este '
                    'condicional actúa antes de que llegue al borde de abajo.')
         + sub(A14, 3, 'Añade el marcador')
         + pasos([
             'Crea la variable <strong>Puntos</strong>: en Variables, <strong>Crear una '
             'variable</strong>.',
             'En la <strong>pelota</strong>, justo debajo de la bandera, pon <strong>dar a Puntos '
             'el valor 0</strong>:' + caja(PUNTOS0_14, 'Al hacer clic en la bandera, dar a Puntos el '
                                                      'valor 0', ancho=300),
             'En el <em>si ¿tocando Pala?</em>, debajo de <em>iniciar sonido Pop</em>, pon '
             '<strong>sumar a Puntos 1</strong>. Queda así:'
             + caja(REBOTEP14, 'Condicional: si toca la Pala, iniciar sonido Pop, sumar 1 a Puntos, '
                               'apuntar en dirección aleatoria entre menos 45 y 45 y mover 20 pasos'),
             'En el condicional del final, cambia el texto <em>¡Fin!</em> por el bloque '
             '<strong>unir</strong> de Operadores, con <em>Fin. Puntos: </em> y la variable '
             '<em>Puntos</em>. Queda así:'
             + caja(FINP14, 'Condicional: si la posición en y es menor que menos 155, decir Fin. '
                            'Puntos: seguido de los puntos durante 2 segundos y detener todos'),
             'Prueba: cada vez que la pala da a la pelota, Puntos sube 1. Al perder, dice cuántos '
             'puntos has hecho. Si vuelves a pulsar la bandera, empieza en 0.'])),

        ('Lo has conseguido si…',
         logros(['La pelota rebota en las paredes y en la pala.',
                 'La pala sigue al ratón y no gira.',
                 'Si la pelota se escapa por abajo, dice «¡Fin!» y se para todo (apartado %d.2).' % A14,
                 'Puntos sube 1 con cada toque de la pala y empieza en 0 (apartado %d.3).' % A14])),
    ],
    extras=False,
    partes=_partes(A14, '<strong>la pelota</strong> y <strong>la pala</strong>'),
    nav_extra=guia('ejercicio-de-pong.pdf', 'Pong, material de apoyo'))

# ============================================================ S15 · Pong II
DARVEL15 = [BANDERA,
            ('stack', 'variables', ['dar a', ('drop', 'Puntos'), 'el valor', ('num', '0')]),
            ('stack', 'variables', ['dar a', ('drop', 'Velocidad'), 'el valor', ('num', '6')])]
MOVER15 = [('stack', 'motion', ['mover', var('Velocidad'), 'pasos'])]
REBOTE15 = [si(hexa('sensing', '¿tocando', ('drop', 'Pala'), '?'),
               [('stack', 'sound', ['iniciar sonido', ('drop', 'Pop')]),
                ('stack', 'variables', ['sumar a', ('drop', 'Puntos'), ('num', '1')]),
                ('stack', 'variables', ['sumar a', ('drop', 'Velocidad'), ('num', '0.5')]),
                ('stack', 'motion', ['apuntar en dirección',
                                     op('número aleatorio entre', ('num', '-45'), 'y', ('num', '45'))]),
                ('stack', 'motion', ['mover', ('num', '20'), 'pasos'])])]
DARVIDAS15 = [('stack', 'variables', ['dar a', ('drop', 'Vidas'), 'el valor', ('num', '3')])]
CAE15 = [si(_ABAJO, [('stack', 'variables', ['sumar a', ('drop', 'Vidas'), ('num', '-1')]),
                     ('stack', 'motion', ['ir a x:', ('num', '0'), 'y:', ('num', '100')]),
                     ('stack', 'motion', ['apuntar en dirección', ('num', '160')]),
                     ('stack', 'control', ['esperar', ('num', '1'), 'segundos'])])]
_FINV = [('stack', 'looks', ['decir', _FINP, 'durante', ('num', '2'), 'segundos']),
         ('cap', 'control', ['detener', ('drop', 'todos')])]
VIDAS0_15 = [si(hexa('operators', var('Vidas'), '=', ('num', '0')), list(_FINV))]
RECORD15 = [si(hexa('operators', var('Vidas'), '=', ('num', '0')), [
    si(hexa('operators', var('Puntos'), '>', var('Récord')),
       [('stack', 'variables', ['dar a', ('drop', 'Récord'), 'el valor', var('Puntos')])])] + list(_FINV))]

s15 = pagina(
    15, 'Pong II',
    'Sesión 15 de Scratch: el Pong se pone más difícil. La pelota acelera, hay tres vidas y se '
    'guarda el récord. CyR 1º ESO.',
    'que tu Pong sea más difícil y más largo: la pelota <strong>acelera</strong>, tienes '
    '<strong>tres vidas</strong> y el juego guarda tu <strong>récord</strong>.',
    [
        ('Antes de empezar: abre tu Pong',
         '<p>Hoy sigues con el Pong de la sesión 14. Abre Scratch y carga tu archivo: '
         '<strong>Archivo → Cargar desde tu ordenador</strong> y elige '
         '<strong>Sesion14_TuNombre.sb3</strong>, que está en tu carpeta <strong>Descargas</strong>.</p>'
         '<p>Si no lo tienes, monta primero el apartado 4.1 de la <a href="s14.html">sesión 14</a> '
         'y la variable <strong>Puntos</strong> de su apartado 4.3.</p>'),

        ('Tres variables nuevas',
         claves([
             ('Velocidad', 'Los pasos que avanza la pelota en cada vuelta. Empieza en 6 y sube un '
                           'poco cada vez que la pala la toca.'),
             ('Vidas', 'Empiezan en 3. Cada vez que la pelota se escapa, se resta una y la pelota '
                       'vuelve arriba. Con 0 vidas, se acaba la partida.'),
             ('Récord', 'Los mejores puntos que has hecho. No se pone a 0 al empezar: así se '
                        'acuerda de las partidas anteriores.')])),

        ('Comprueba que lo has entendido',
         pregunta('1', '¿Por qué <em>Récord</em> no se pone a 0 al pulsar la bandera, como '
                       '<em>Puntos</em> y <em>Vidas</em>?',
                  [('olvido', 'Porque se olvidaría el récord de las partidas anteriores',
                    'Correcto. <b>Puntos</b> y <b>Vidas</b> son de cada partida y empiezan de cero. '
                    'El <b>récord</b> tiene que sobrevivir de una partida a otra.'),
                   ('error', 'Porque Scratch no deja poner a 0 una variable con tilde',
                    'No: el nombre de la variable no importa. Se podría poner a 0, pero entonces '
                    'dejaría de servir.'),
                   ('igual', 'Da igual: con 0 o sin 0 funciona igual',
                    'No. Si lo pones a 0 al empezar, el récord vuelve a 0 en cada partida y sólo '
                    'guarda la última.')],
                  'olvido')),

        ('Tu actividad',
         _objs('<strong>la pelota</strong> (%d.1, %d.2 y %d.3) y <strong>la pala</strong> (de la '
               'sesión 14)' % (A14, A14, A14))
         + sub(A14, 1, 'Haz que la pelota acelere')
         + pasos([
             'Crea la variable <strong>Velocidad</strong>.',
             'En la <strong>pelota</strong>, debajo de <em>dar a Puntos el valor 0</em>, pon '
             '<strong>dar a Velocidad el valor 6</strong>:'
             + caja(DARVEL15, 'Al hacer clic en la bandera, dar a Puntos el valor 0 y dar a '
                              'Velocidad el valor 6', ancho=330),
             'Dentro del <em>por siempre</em>, en el <em>mover 8 pasos</em>, arrastra la variable '
             '<strong>Velocidad</strong> encima del 8:'
             + caja(MOVER15, 'Bloque mover Velocidad pasos', ancho=260),
             'En el <em>si ¿tocando Pala?</em>, debajo de <em>sumar a Puntos 1</em>, pon '
             '<strong>sumar a Velocidad 0.5</strong>. Queda así:'
             + caja(REBOTE15, 'Condicional: si toca la Pala, iniciar sonido Pop, sumar 1 a Puntos, '
                              'sumar 0.5 a Velocidad, apuntar en dirección aleatoria y mover 20 pasos'),
             'Prueba: cada vez que la pala da a la pelota, la pelota va un poco más rápido.'])
         + sub(A14, 2, 'Añade tres vidas')
         + pasos([
             'Crea la variable <strong>Vidas</strong>.',
             'Debajo de <em>dar a Velocidad el valor 6</em>, pon <strong>dar a Vidas el valor '
             '3</strong>:' + caja(DARVIDAS15, 'Bloque dar a Vidas el valor 3', ancho=260),
             'Quita el condicional del final (el de <em>posición en y &lt; −155</em>) y pon este '
             'en su sitio. Ahora, al caer, la pelota pierde una vida y vuelve arriba:'
             + caja(CAE15, 'Condicional: si la posición en y es menor que menos 155, sumar menos 1 '
                           'a Vidas, ir a x 0 y 100, apuntar en dirección 160 y esperar 1 segundo'),
             'Debajo de ese, dentro del mismo <em>por siempre</em>, pon este otro. Cuando no '
             'quedan vidas, se acaba la partida:'
             + caja(VIDAS0_15, 'Condicional: si Vidas es igual a 0, decir Fin. Puntos: seguido de '
                               'los puntos durante 2 segundos y detener todos'),
             'Prueba: deja caer la pelota tres veces. Las dos primeras vuelve arriba; la tercera '
             'se acaba la partida.'])
         + sub(A14, 3, 'Guarda el récord')
         + pasos([
             'Crea la variable <strong>Récord</strong>. No la pongas a 0 debajo de la bandera.',
             'En el <em>si Vidas = 0</em>, antes del <em>decir</em>, mete este condicional. Queda '
             'así:'
             + caja(RECORD15, 'Condicional: si Vidas es igual a 0, si Puntos es mayor que Récord '
                              'dar a Récord el valor de Puntos; después decir los puntos y detener '
                              'todos'),
             'Juega dos partidas. Si en la segunda haces más puntos, Récord cambia; si haces '
             'menos, se queda como estaba.'])),

        ('Lo has conseguido si…',
         logros(['La pelota va más rápido cada vez que la pala la toca.',
                 'Al perder una vida, la pelota vuelve arriba; con 0 vidas, la partida termina '
                 '(apartado %d.2).' % A14,
                 'Récord guarda los mejores puntos y no se borra al volver a jugar '
                 '(apartado %d.3).' % A14])),
    ],
    extras=False,
    partes=_partes(A14, '<strong>la pelota</strong> y <strong>la pala</strong>'),
    nav_extra=guia('ejercicio-de-pong.pdf', 'Pong, material de apoyo'))

for n, h in [(12, s12), ('12b', s12b), (13, s13), (14, s14), (15, s15)]:
    escribir(n, h)
