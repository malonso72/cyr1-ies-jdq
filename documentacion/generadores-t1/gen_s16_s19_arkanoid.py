# -*- coding: utf-8 -*-
"""Sesiones 16 a 19 de T1 · Scratch: el Arkanoid, el mismo proyecto para todos.

DECISIONES_T1 §43 (Manuel, 23-11-2026): el proyecto final deja de ser «elige una de tres
bases» y pasa a ser un Arkanoid común, en cuatro sesiones incrementales y con el mismo
método que el Pong de S14-S15: todo dibujado, pasos de uno o dos bloques, tres apartados
por sesión con la escala 5/8/10. Cada sesión es una tarea de Moodle y se califica sólo por
lo de ese día; el archivo es el mismo y va creciendo. No hay archivo de partida: el que
falta un día lo recupera en casa con la página de esa sesión. Velocidad de la pelota fija.

El único concepto nuevo son los clones (el muro). Los programas resueltos de cada sesión
se exportan a `_soluciones/sb3/S16..S19-programa-completo.sb3` (privada), con disfraces
esquemáticos del mismo tamaño que los de la biblioteca (Ball, Paddle, Star).

    python3 gen_s16_s19_arkanoid.py
"""
import copy
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scratchsvg import op, var, rep, hexa, tecla
from plantilla import pagina, caja, dos_cajas, pasos, claves, pregunta, ojo, logros
from comun import escribir, GUIA, REPO

BANDERA = ('hat', 'events', ['al hacer clic en', ('icon', 'bandera')])
A = 4      # número de la sección «Tu actividad» en las cuatro páginas


def si(cond, hijos):
    return ('c', 'control', ['si', cond, 'entonces'], hijos)


def sub(k, tit):
    return '<h3 class="sub"><span class="subn">%d.%d</span>%s</h3>\n' % (A, k, tit)


def guia(archivo, nombre):
    return ('<a href="%s%s" class="bc"><span class="bi">📕</span>'
            '<span class="bk">Guía en PDF</span><span class="bn">%s</span></a>'
            % (GUIA, archivo, nombre))


def _partes(lista):
    filas = (('%d.1' % A, '5'), ('%d.1 y %d.2' % (A, A), '8'), ('%d.1, %d.2 y %d.3' % (A, A, A), '10'))
    tr = ''.join('<tr><td>%s</td><td class="nota">%s</td></tr>' % f for f in filas)
    return ('<div class="partes escala"><p><strong>Cómo se valora.</strong> Todo va en el mismo '
            'archivo. Un apartado cuenta si está hecho; a medias no suma.</p>\n'
            '<table><thead><tr><th>Lo que entregas hecho</th><th>Nota</th></tr></thead>'
            '<tbody>%s</tbody></table>\n<p>Sin el %d.1 hecho no hay nota, aunque estén los demás: '
            'lo repites.</p>\n<p>Esta nota es <strong>sólo de esta sesión</strong>: cada una de '
            'las cuatro sesiones del Arkanoid es una tarea de Moodle con su nota.</p></div>\n'
            '<p class="partes">En el proyecto tienen que estar: %s.</p>\n' % (tr, A, lista))


def _objs(lista):
    return ('<p class="objetos">Al terminar, en tu proyecto tiene que estar: %s. Cada objeto, '
            'con su programa.</p>\n' % lista)


def _antes(n):
    return ('<p>Hoy sigues con el Arkanoid de la sesión %d. Abre Scratch y carga tu archivo: '
            '<strong>Archivo → Cargar desde tu ordenador</strong> y elige '
            '<strong>Sesion%d_TuNombre.sb3</strong>, que está en tu carpeta '
            '<strong>Descargas</strong>.</p>'
            '<p>Si no lo tienes, primero monta lo de la <a href="s%d.html">sesión %d</a>: está '
            'todo dibujado en su página. No hay archivo de partida.</p>' % (n, n, n, n))


# ---------------------------------------------------------------- bloques sueltos
def num(v):
    return ('num', str(v))


def ir(x, y):
    return ('stack', 'motion', ['ir a x:', x if isinstance(x, tuple) else num(x), 'y:', num(y)])


def tocando(quien):
    return hexa('sensing', '¿tocando', ('drop', quien), '?')


def dar(v, valor):
    return ('stack', 'variables', ['dar a', ('drop', v), 'el valor', valor if isinstance(valor, tuple) else num(valor)])


def sumar(v, n):
    return ('stack', 'variables', ['sumar a', ('drop', v), num(n)])


def decir(texto, seg=2):
    return ('stack', 'looks', ['decir', texto if isinstance(texto, tuple) else ('txt', texto),
                               'durante', num(seg), 'segundos'])


def apuntar(d):
    return ('stack', 'motion', ['apuntar en dirección', d if isinstance(d, tuple) else num(d)])


def esperar(s):
    return ('stack', 'control', ['esperar', num(s), 'segundos'])


def enviar(m):
    return ('stack', 'events', ['enviar', ('drop', m)])


def recibir(m):
    return ('hat', 'events', ['al recibir', ('drop', m)])


TAM = lambda n: ('stack', 'looks', ['fijar tamaño al', num(n), '%'])
MOVER = ('stack', 'motion', ['mover', num(7), 'pasos'])
REBOTAR = ('stack', 'motion', ['si toca un borde, rebotar'])
POP = ('stack', 'sound', ['iniciar sonido', ('drop', 'Pop')])
DETENER = ('cap', 'control', ['detener', ('drop', 'todos')])
ESCONDER = ('stack', 'looks', ['esconder'])
MOSTRAR = ('stack', 'looks', ['mostrar'])
NOROT = ('stack', 'motion', ['fijar estilo de rotación a', ('drop', 'no rotar')])
CLONAR = ('stack', 'control', ['crear clon de', ('drop', 'mí mismo')])
COMO_CLON = ('hat', 'control', ['al comenzar como clon'])
ELIMINAR = ('cap', 'control', ['eliminar este clon'])
POSY = rep('motion', 'posición en y')
POSX = rep('motion', 'posición en x')
PALA_X = rep('sensing', ('drop', 'posición en x'), 'de', ('drop', 'Pala'))
ABAJO = hexa('operators', POSY, '<', num(-155))
AZAR = op('número aleatorio entre', num(-45), 'y', num(45))
FINP = op('unir', ('txt', 'Fin. Puntos: '), var('Puntos'))
GANAP = op('unir', ('txt', '¡Has ganado! Puntos: '), var('Puntos'))
ESPACIO = tecla('espacio')


def fila(n_lad=9):
    return ('c', 'control', ['repetir', num(n_lad)], [CLONAR, ('stack', 'motion', ['sumar a x', num(50)])])


def filas(veces):
    return ('c', 'control', ['repetir', veces], [
        fila(),
        ('stack', 'motion', ['dar a x el valor', num(-200)]),
        ('stack', 'motion', ['sumar a y', num(-20)]),
        ('stack', 'looks', ['sumar al efecto', ('drop', 'color'), num(40)])])


COLOR0 = ('stack', 'looks', ['dar al efecto', ('drop', 'color'), 'el valor', num(0)])

# ================================================================ S16 · el muro
REBOTE_PALA = si(tocando('Pala'), [POP, apuntar(AZAR), ('stack', 'motion', ['mover', num(20), 'pasos'])])
FIN16 = si(ABAJO, [decir('¡Fin!'), DETENER])
PELOTA16 = [BANDERA, TAM(50), ir(0, -100), apuntar(30), esperar(1),
            ('c', 'control', ['por siempre'], [MOVER, REBOTAR, REBOTE_PALA, FIN16])]
PALA16 = [BANDERA, NOROT,
          ('c', 'control', ['por siempre'], [
              ('stack', 'motion', ['ir a x:', rep('sensing', 'posición x del ratón'), 'y:', num(-140)])])]
FILA16 = [BANDERA, ESCONDER, TAM(55), ir(-200, 150), fila()]
CLON16 = [COMO_CLON, MOSTRAR]
MURO16 = [BANDERA, ESCONDER, TAM(55), COLOR0, ir(-200, 150), filas(num(3))]

LADRILLO_TXT = ('Elige un objeto, escribe <strong>Paddle</strong> y elígelo otra vez. En la casilla '
                '<strong>Objeto</strong> cámbiale el nombre a <strong>Ladrillo</strong>. Es la '
                'misma barra que la pala; al 55&nbsp;% queda del tamaño de un ladrillo.')

s16 = pagina(
    16, 'Arkanoid I · El muro',
    'Sesión 16 de Scratch, primera del Arkanoid: la pala y la pelota del Pong y un muro de '
    'ladrillos de tres filas hecho con clones. CyR 1º ESO.',
    'la primera parte de un <strong>Arkanoid</strong>: la pala, la pelota y un <strong>muro de '
    'tres filas de ladrillos</strong>, cada fila de un color.',
    [
        ('Lo que vas a montar',
         '<p>El Arkanoid es el Pong con un muro arriba: la pelota rebota en la pala y va '
         'rompiendo ladrillos. Lo vas a hacer en <strong>cuatro sesiones</strong>, siempre en el '
         'mismo archivo, que crece cada día:</p>'
         '<ul><li><strong>S16</strong>: la pala, la pelota y el muro.</li>'
         '<li><strong>S17</strong>: romper ladrillos, puntos y ganar.</li>'
         '<li><strong>S18</strong>: tres vidas, el rebote en la pala y el saque.</li>'
         '<li><strong>S19</strong>: récord, segundo nivel y un premio que agranda la pala.</li></ul>'
         '<p>Cada sesión se entrega en Moodle y tiene su nota. Si faltas un día, esa sesión la '
         'haces en casa con su página antes de la siguiente: sin lo de un día no puedes hacer '
         'lo del siguiente.</p>'),

        ('Lee estos programas',
         '<p>La pelota y la pala son casi las del Pong: ya las conoces. Lo nuevo es el muro. En '
         'vez de poner 27 ladrillos a mano, hay <strong>un solo objeto Ladrillo</strong> que se '
         'copia a sí mismo con <strong>clones</strong>.</p>'
         + dos_cajas(('Objeto <strong>Ladrillo</strong>', FILA16,
                      'Programa del ladrillo: al pulsar la bandera, esconder, fijar tamaño al 55 '
                      'por ciento, ir a x menos 200 y 150 y repetir 9 veces crear clon de mí mismo '
                      'y sumar 50 a x'),
                     ('Y también en el <strong>Ladrillo</strong>', CLON16,
                      'Al comenzar como clon, mostrar'))
         + claves([
             ('crear clon de mí mismo',
              'Hace una copia del objeto <strong>en el sitio donde está</strong> en ese momento, '
              'con su tamaño y su color. Está en Control.'),
             ('El bucle',
              'Crea un clon, se mueve 50 pasos a la derecha, crea otro… Nueve veces: una fila de '
              'nueve ladrillos, de x&nbsp;=&nbsp;−200 a x&nbsp;=&nbsp;200.'),
             ('esconder y mostrar',
              'El ladrillo original se esconde: sólo sirve para fabricar clones. Los clones nacen '
              'escondidos, como él, y por eso cada clon empieza con <em>mostrar</em>.'),
             ('al comenzar como clon',
              'Es un programa que sólo ejecutan los clones, cada uno el suyo, nada más nacer.')])),

        ('Comprueba que lo has entendido',
         pregunta('1', 'Si quitas el bloque <em>sumar a x 50</em> del bucle, ¿qué ves al pulsar la bandera?',
                  [('nada', 'Ningún ladrillo, porque el bucle no funciona',
                    'El bucle funciona igual: se crean los nueve clones. Lo que cambia es dónde.'),
                   ('uno', 'Un solo ladrillo: los nueve clones están uno encima de otro',
                    'Correcto. Cada clon nace <b>donde está el original</b>. Si el original no se '
                    'mueve, los nueve nacen en el mismo sitio y parece uno solo.'),
                   ('nueve', 'Los nueve ladrillos, igual que antes',
                    'No. Sin moverse entre un clon y otro, todos nacen en la misma posición.')],
                  'uno')),

        ('Tu actividad',
         _objs('<strong>la pelota</strong> y <strong>la pala</strong> (%d.1) y <strong>el '
               'ladrillo</strong> (%d.2 y %d.3)' % (A, A, A))
         + sub(1, 'Monta la pelota y la pala')
         + pasos([
             'Borra el gato y pon el fondo <strong>Stars</strong>, como en el Pong.',
             'Añade <strong>Ball</strong> y cámbiale el nombre a <strong>Pelota</strong>. Añade '
             '<strong>Paddle</strong> y cámbiale el nombre a <strong>Pala</strong>. Los nombres '
             'importan: los programas se buscan unos a otros por ellos.',
             'Selecciona la <strong>pelota</strong> y monta su programa:'
             + caja(PELOTA16, 'Programa de la pelota: al pulsar la bandera, fijar tamaño al 50 por '
                              'ciento, ir a x 0 y menos 100, apuntar en dirección 30, esperar 1 '
                              'segundo y por siempre: mover 7 pasos, si toca un borde rebotar, si '
                              'toca la Pala iniciar sonido Pop, apuntar a una dirección aleatoria '
                              'entre menos 45 y 45 y mover 20 pasos, y si la posición en y es menor '
                              'que menos 155 decir ¡Fin! y detener todos',
                    pie='Es la pelota del Pong con dos cambios: empieza abajo, subiendo, y '
                        'espera 1 segundo antes de salir.'),
             'Selecciona la <strong>pala</strong> y monta el suyo, el mismo del Pong:'
             + caja(PALA16, 'Programa de la pala: al pulsar la bandera, fijar estilo de rotación a '
                            'no rotar y por siempre ir a la posición x del ratón con y en menos 140'),
             'Prueba: la pelota sube, rebota en las paredes y en la pala, y si se te escapa se acaba.'])
         + sub(2, 'Haz la primera fila de ladrillos')
         + pasos([
             LADRILLO_TXT,
             'Selecciona el <strong>ladrillo</strong> y monta los dos programas del apartado 2: '
             'el de la bandera y el de <em>al comenzar como clon</em>. Los bloques de clones '
             'están al final de Control; <em>esconder</em> y <em>mostrar</em>, en Apariencia.',
             'Prueba: al pulsar la bandera aparece una fila de nueve ladrillos arriba. La pelota '
             'todavía los atraviesa: romperlos es de la sesión 17.'])
         + sub(3, 'Haz el muro de tres filas')
         + '<p>Para tres filas, el bucle de la fila se mete dentro de otro <em>repetir 3</em>. '
           'Al acabar cada fila, el ladrillo vuelve a la izquierda, baja 20 y cambia de color.</p>'
         + pasos([
             'En el programa de la bandera del <strong>ladrillo</strong>, cambia el final: quita '
             'el <em>repetir 9</em> y pon en su sitio lo de abajo. <em>dar a x el valor</em> y '
             '<em>sumar a y</em> están en Movimiento; los dos de efecto, en Apariencia.'
             + caja(MURO16, 'Programa del ladrillo: al pulsar la bandera, esconder, fijar tamaño al '
                            '55 por ciento, dar al efecto color el valor 0, ir a x menos 200 y 150 '
                            'y repetir 3 veces: repetir 9 veces crear clon de mí mismo y sumar 50 a '
                            'x; después dar a x el valor menos 200, sumar menos 20 a y y sumar 40 '
                            'al efecto color',
                    pie='El <em>dar al efecto color el valor 0</em> del principio hace que cada '
                        'partida empiece con los mismos colores.'),
             'Prueba: salen tres filas de nueve ladrillos, cada una de un color.'])),

        ('Lo has conseguido si…',
         logros(['La pelota sube, rebota en las paredes y en la pala, y si se escapa dice «¡Fin!».',
                 'Al pulsar la bandera sale una fila de nueve ladrillos (apartado %d.2).' % A,
                 'El muro tiene tres filas, cada una de un color (apartado %d.3).' % A])),
    ],
    extras=False,
    partes=_partes('<strong>la pelota</strong>, <strong>la pala</strong> y <strong>el ladrillo</strong>'),
    nav_extra=guia('ejercicio-de-arkanoid.pdf', 'Arkanoid, material de apoyo'))

# ================================================================ S17 · romper
CLON17_1 = [COMO_CLON, MOSTRAR, ('stack', 'control', ['esperar hasta que', tocando('Pelota')]),
            enviar('rebota'), ELIMINAR]
REBOTA17 = [recibir('rebota'), POP,
            apuntar(op(num(180), '-', rep('motion', 'dirección')))]
CLON17_2 = [COMO_CLON, MOSTRAR, ('stack', 'control', ['esperar hasta que', tocando('Pelota')]),
            sumar('Puntos', 10), enviar('rebota'), ELIMINAR]
PUNTOS17 = [BANDERA, dar('Puntos', 0), TAM(50)]
FIN17 = si(ABAJO, [decir(FINP), DETENER])
CLON17_3 = [COMO_CLON, MOSTRAR, sumar('Ladrillos', 1),
            ('stack', 'control', ['esperar hasta que', tocando('Pelota')]),
            sumar('Puntos', 10), sumar('Ladrillos', -1), enviar('rebota'), ELIMINAR]
MURO17 = [BANDERA, dar('Ladrillos', 0), ESCONDER, TAM(55), COLOR0, ir(-200, 150), filas(num(3)),
          ('stack', 'control', ['esperar hasta que', hexa('operators', var('Ladrillos'), '=', num(0))]),
          enviar('ganar')]
GANAR17 = [recibir('ganar'), decir(GANAP), DETENER]

s17 = pagina(
    17, 'Arkanoid II · Rompe los ladrillos',
    'Sesión 17 de Scratch, segunda del Arkanoid: los ladrillos se rompen al tocarlos la '
    'pelota, cuentan puntos y al romperlos todos se gana. CyR 1º ESO.',
    'que la pelota <strong>rompa los ladrillos</strong>, que cada uno dé <strong>10 '
    'puntos</strong> y que al romperlos todos <strong>ganes</strong>.',
    [
        ('Antes de empezar: abre tu Arkanoid', _antes(16)),

        ('Cómo se rompe un ladrillo',
         '<p>Cada clon vigila él solo si le toca la pelota. Cuando le toca, avisa a la pelota '
         'con un mensaje para que rebote y desaparece.</p>'
         + dos_cajas(('Clon del <strong>Ladrillo</strong>', CLON17_1,
                      'Al comenzar como clon, mostrar, esperar hasta que toque la Pelota, enviar '
                      'rebota y eliminar este clon'),
                     ('Objeto <strong>Pelota</strong>', REBOTA17,
                      'Al recibir rebota, iniciar sonido Pop y apuntar en dirección 180 menos la '
                      'dirección'))
         + claves([
             ('esperar hasta que',
              'El clon se queda parado en ese bloque hasta que la condición se cumple. Cada uno '
              'de los 27 clones espera a su pelota.'),
             ('enviar rebota',
              'Un mensaje: lo oye cualquier objeto que tenga <em>al recibir rebota</em>. Aquí, la '
              'pelota. Se crea en el desplegable de <em>enviar</em>, con <strong>Nuevo '
              'mensaje</strong>.'),
             ('180 − dirección',
              'Si la pelota sube hacia la derecha (30), sale bajando hacia la derecha (150). Es '
              'como rebotar en un techo.'),
             ('eliminar este clon',
              'El clon desaparece del todo. Sólo funciona en clones: el original no se elimina.')])),

        ('Comprueba que lo has entendido',
         pregunta('1', '¿Por qué el ladrillo usa <em>esperar hasta que ¿tocando Pelota?</em> y no '
                       'un <em>si ¿tocando Pelota? entonces</em>?',
                  [('igual', 'Da igual: los dos hacen lo mismo',
                    'No. Un <em>si</em> suelto mira <b>una sola vez</b>, al nacer el clon. En ese '
                    'momento la pelota no le toca y ya no vuelve a mirar.'),
                   ('espera', 'Porque <em>esperar hasta que</em> sigue mirando hasta que la '
                    'pelota le toca; un <em>si</em> suelto sólo mira una vez',
                    'Correcto. El clon se queda <b>esperando</b> en ese bloque y, cuando la pelota '
                    'llega, sigue con el resto: avisa y desaparece.'),
                   ('rapido', 'Porque es más rápido',
                    'No es cuestión de velocidad, sino de cuántas veces se comprueba.')],
                  'espera')),

        ('Tu actividad',
         _objs('<strong>la pelota</strong>, <strong>la pala</strong> y <strong>el ladrillo</strong>')
         + sub(1, 'Rompe los ladrillos')
         + pasos([
             'Selecciona el <strong>ladrillo</strong>. Al <em>al comenzar como clon</em> que ya '
             'tienes, debajo de <em>mostrar</em>, añádele los tres bloques del clon de arriba: '
             '<em>esperar hasta que</em>, <em>enviar rebota</em> y <em>eliminar este clon</em>.',
             'Selecciona la <strong>pelota</strong> y monta su programa nuevo, el de <em>al '
             'recibir rebota</em>. <em>dirección</em> está al final de Movimiento y el '
             '<em>−</em>, en Operadores.',
             'Prueba: cada ladrillo que toca la pelota suena, desaparece y la pelota rebota.'])
         + sub(2, 'Cuenta los puntos')
         + pasos([
             'Crea la variable <strong>Puntos</strong>.',
             'En la <strong>pelota</strong>, justo debajo de la bandera, pon <strong>dar a '
             'Puntos el valor 0</strong>:'
             + caja(PUNTOS17, 'Al pulsar la bandera, dar a Puntos el valor 0 y fijar tamaño al 50 '
                              'por ciento', ancho=320),
             'En el clon del <strong>ladrillo</strong>, antes de <em>enviar rebota</em>, pon '
             '<strong>sumar a Puntos 10</strong>. Queda así:'
             + caja(CLON17_2, 'Al comenzar como clon, mostrar, esperar hasta que toque la Pelota, '
                              'sumar 10 a Puntos, enviar rebota y eliminar este clon'),
             'En la <strong>pelota</strong>, en el <em>si</em> del final, cambia <em>¡Fin!</em> '
             'por el bloque <strong>unir</strong> con <em>Fin. Puntos: </em> y la variable '
             '<em>Puntos</em>:'
             + caja([FIN17], 'Condicional: si la posición en y es menor que menos 155, decir Fin. '
                             'Puntos: seguido de los puntos durante 2 segundos y detener todos'),
             'Prueba: cada ladrillo suma 10. Al perder, la pelota dice los puntos.'])
         + sub(3, 'Gana al romperlos todos')
         + '<p>Para saber cuándo has ganado hay que contar los ladrillos que quedan. Cada clon '
           'suma 1 al nacer y resta 1 al romperse: cuando la cuenta llega a 0, no queda ninguno.</p>'
         + pasos([
             'Crea la variable <strong>Ladrillos</strong>.',
             'En el clon del <strong>ladrillo</strong>, añade <strong>sumar a Ladrillos '
             '1</strong> debajo de <em>mostrar</em> y <strong>sumar a Ladrillos −1</strong> '
             'debajo de <em>sumar a Puntos 10</em>. Queda así:'
             + caja(CLON17_3, 'Al comenzar como clon, mostrar, sumar 1 a Ladrillos, esperar hasta '
                              'que toque la Pelota, sumar 10 a Puntos, sumar menos 1 a Ladrillos, '
                              'enviar rebota y eliminar este clon'),
             'En el programa de la bandera del <strong>ladrillo</strong>, pon <strong>dar a '
             'Ladrillos el valor 0</strong> justo debajo de la bandera y, al final, <strong>esperar '
             'hasta que Ladrillos = 0</strong> y <strong>enviar ganar</strong> (mensaje nuevo):'
             + caja(MURO17, 'Programa del ladrillo: al pulsar la bandera, dar a Ladrillos el valor '
                            '0, esconder, fijar tamaño, dar al efecto color el valor 0, ir a x menos '
                            '200 y 150, las tres filas, esperar hasta que Ladrillos sea 0 y enviar '
                            'ganar'),
             'En la <strong>pelota</strong>, monta este programa:'
             + caja(GANAR17, 'Al recibir ganar, decir ¡Has ganado! Puntos: seguido de los puntos '
                             'durante 2 segundos y detener todos', ancho=420),
             'Prueba: rompe todos los ladrillos. La pelota dice «¡Has ganado!» y se para todo.'])),

        ('Lo has conseguido si…',
         logros(['Cada ladrillo que toca la pelota desaparece y la pelota rebota.',
                 'Cada ladrillo suma 10 puntos y al perder se dicen los puntos (apartado %d.2).' % A,
                 'Al romper todos los ladrillos, «¡Has ganado!» y se para todo (apartado %d.3).' % A])),
    ],
    extras=False,
    partes=_partes('<strong>la pelota</strong>, <strong>la pala</strong> y <strong>el ladrillo</strong>'),
    nav_extra=guia('ejercicio-de-arkanoid.pdf', 'Arkanoid, material de apoyo'))

# ================================================================ S18 · juego completo
INICIO18_1 = [BANDERA, dar('Puntos', 0), dar('Vidas', 3), TAM(50), ir(0, -100), apuntar(30), esperar(1)]
CAE18 = si(ABAJO, [sumar('Vidas', -1), ir(0, -100), apuntar(30), esperar(1)])
VIDAS0_18 = si(hexa('operators', var('Vidas'), '=', num(0)), [decir(FINP), DETENER])
REBOTE18 = si(tocando('Pala'), [POP, apuntar(op(POSX, '-', PALA_X)),
                                 ('stack', 'motion', ['mover', num(20), 'pasos'])])
SAQUE = [('c', 'control', ['repetir hasta que', ESPACIO], [ir(PALA_X, -120)]), apuntar(30)]
INICIO18_3 = [BANDERA, dar('Puntos', 0), dar('Vidas', 3), TAM(50)] + SAQUE
CAE18_3 = si(ABAJO, [sumar('Vidas', -1)] + copy.deepcopy(SAQUE))

s18 = pagina(
    18, 'Arkanoid III · Juego completo',
    'Sesión 18 de Scratch, tercera del Arkanoid: tres vidas, un rebote en la pala que depende de '
    'dónde da la pelota y el saque desde la pala con la tecla espacio. CyR 1º ESO.',
    'un Arkanoid que se juega como los de verdad: <strong>tres vidas</strong>, la pelota sale '
    'hacia donde <strong>tú apuntas con la pala</strong> y el <strong>saque</strong> lo haces tú.',
    [
        ('Antes de empezar: abre tu Arkanoid', _antes(17)),

        ('Lo nuevo de hoy',
         claves([
             ('Vidas', 'Como en el Pong II: empiezan en 3, se pierde una cada vez que se escapa la '
                       'pelota y con 0 se acaba.'),
             ('El rebote en la pala',
              'Hasta ahora la pelota salía de la pala en una dirección al azar. Ahora sale según '
              'dónde le da: en el centro sale recta hacia arriba; cuanto más cerca del borde de '
              'la pala, más inclinada. Así se puede apuntar.'),
             ('posición en x de Pala',
              'Un bloque de Sensores que lee la posición de <strong>otro</strong> objeto. Se elige '
              'en sus dos desplegables: <em>posición en x</em> y <em>Pala</em>.'),
             ('El saque', 'La pelota espera encima de la pala, moviéndose con ella, hasta que '
                          'pulsas la tecla espacio.')])
         + caja([REBOTE18], 'Condicional: si toca la Pala, iniciar sonido Pop, apuntar en dirección '
                            'posición en x menos posición en x de Pala, y mover 20 pasos',
                pie='Si la pelota da 30 pasos a la derecha del centro de la pala, sale en '
                    'dirección 30: arriba y a la derecha.')),

        ('Comprueba que lo has entendido',
         pregunta('1', 'La pelota da justo en el centro de la pala. ¿Hacia dónde sale?',
                  [('arriba', 'Recta hacia arriba: dirección 0',
                    'Correcto. En el centro, <b>posición en x</b> de la pelota y de la pala son '
                    'iguales y la resta da 0, que es hacia arriba.'),
                   ('azar', 'Hacia un lado cualquiera, al azar',
                    'Ya no: el número aleatorio se ha quitado. La dirección sale de una resta.'),
                   ('abajo', 'Hacia abajo, y se pierde',
                    'No. Dirección 0 es hacia arriba; hacia abajo sería 180.')],
                  'arriba')),

        ('Tu actividad',
         _objs('<strong>la pelota</strong>, <strong>la pala</strong> y <strong>el ladrillo</strong>')
         + sub(1, 'Pon tres vidas')
         + pasos([
             'Crea la variable <strong>Vidas</strong>.',
             'En la <strong>pelota</strong>, debajo de <em>dar a Puntos el valor 0</em>, pon '
             '<strong>dar a Vidas el valor 3</strong>. El principio queda así:'
             + caja(INICIO18_1, 'Al pulsar la bandera, dar a Puntos el valor 0, dar a Vidas el '
                                'valor 3, fijar tamaño al 50 por ciento, ir a x 0 y menos 100, '
                                'apuntar en dirección 30 y esperar 1 segundo', ancho=330),
             'Quita el <em>si</em> del final (el de <em>posición en y &lt; −155</em>) y pon estos '
             'dos en su sitio, dentro del <em>por siempre</em>:'
             + caja([CAE18, VIDAS0_18], 'Condicional: si la posición en y es menor que menos 155, '
                                        'sumar menos 1 a Vidas, ir a x 0 y menos 100, apuntar en '
                                        'dirección 30 y esperar 1 segundo. Debajo, si Vidas es 0, '
                                        'decir los puntos y detener todos'),
             'Prueba: deja caer la pelota. Las dos primeras veces vuelve abajo y sale otra vez; '
             'la tercera se acaba.'])
         + sub(2, 'Haz que la pala apunte')
         + pasos([
             'En la <strong>pelota</strong>, busca el <em>si ¿tocando Pala?</em>.',
             'En <em>apuntar en dirección</em>, quita el <em>número aleatorio</em> y pon en su '
             'sitio un <strong>−</strong> de Operadores: a la izquierda, <em>posición en x</em> '
             '(Movimiento); a la derecha, <em>posición en x de Pala</em> (Sensores). Queda como el '
             'de la sección 2.',
             'Prueba: si la pelota da en el borde derecho de la pala, sale hacia la derecha; en '
             'el izquierdo, hacia la izquierda.'])
         + sub(3, 'Saca tú con la tecla espacio')
         + '<p>Ahora la pelota sale sola un segundo después de empezar o de perder una vida. Con '
           'esto, espera encima de la pala hasta que pulses espacio.</p>'
         + pasos([
             'En el principio de la <strong>pelota</strong>, quita <em>ir a x: 0 y: −100</em>, '
             '<em>apuntar en dirección 30</em> y <em>esperar 1</em>, y pon esto en su sitio:'
             + caja(INICIO18_3, 'Al pulsar la bandera, dar a Puntos 0, dar a Vidas 3, fijar tamaño al '
                                '50 por ciento, repetir hasta que se pulse la tecla espacio: ir a x '
                                'posición en x de Pala, y menos 120; después apuntar en dirección 30',
                    pie='El <em>ir a x:</em> lleva la <em>posición en x de Pala</em>: así la '
                        'pelota se mueve con la pala mientras esperas.'),
             'Haz lo mismo dentro del <em>si posición en y &lt; −155</em>: cambia <em>ir a</em>, '
             '<em>apuntar</em> y <em>esperar</em> por el mismo <em>repetir hasta que</em> y el '
             '<em>apuntar</em>. Queda así:'
             + caja([CAE18_3], 'Condicional: si la posición en y es menor que menos 155, sumar menos '
                               '1 a Vidas, repetir hasta que se pulse espacio ir a x posición en x '
                               'de Pala y menos 120, y apuntar en dirección 30'),
             'Prueba: la pelota espera encima de la pala y se mueve con ella. Sale al pulsar '
             'espacio, al empezar y cada vez que pierdes una vida.'])),

        ('Lo has conseguido si…',
         logros(['Hay tres vidas: al perder una, la pelota vuelve; con 0 se acaba la partida.',
                 'La pelota sale hacia el lado de la pala en el que da (apartado %d.2).' % A,
                 'La pelota espera en la pala hasta que pulsas espacio (apartado %d.3).' % A])),
    ],
    extras=False,
    partes=_partes('<strong>la pelota</strong>, <strong>la pala</strong> y <strong>el ladrillo</strong>'),
    nav_extra=guia('ejercicio-de-arkanoid.pdf', 'Arkanoid, material de apoyo'))

# ================================================================ S19 · versión pro
RECORD19 = si(hexa('operators', var('Puntos'), '>', var('Récord')), [dar('Récord', var('Puntos'))])
CLON19_1 = [COMO_CLON, MOSTRAR, sumar('Ladrillos', 1),
            ('stack', 'control', ['esperar hasta que', tocando('Pelota')]),
            sumar('Puntos', 10), RECORD19, sumar('Ladrillos', -1), enviar('rebota'), ELIMINAR]
MURO19 = [BANDERA, dar('Ladrillos', 0), dar('Nivel', 1), ESCONDER, TAM(55),
          ('c', 'control', ['repetir', num(2)], [
              COLOR0, ir(-200, 150),
              filas(op(var('Nivel'), '+', num(2))),
              ('stack', 'control', ['esperar hasta que', hexa('operators', var('Ladrillos'), '=', num(0))]),
              sumar('Nivel', 1)]),
          enviar('ganar')]
PREMIO_SI = si(hexa('operators', op('número aleatorio entre', num(1), 'y', num(5)), '=', num(1)),
               [enviar('premio')])
CLON19_3 = [COMO_CLON, MOSTRAR, sumar('Ladrillos', 1),
            ('stack', 'control', ['esperar hasta que', tocando('Pelota')]),
            sumar('Puntos', 10), RECORD19, PREMIO_SI, sumar('Ladrillos', -1), enviar('rebota'), ELIMINAR]
PREMIO_INI = [BANDERA, ESCONDER, TAM(60)]
PREMIO_CAE = [recibir('premio'), ('stack', 'motion', ['ir a', ('drop', 'Pelota')]), MOSTRAR,
              ('c', 'control', ['repetir hasta que',
                                hexa('operators', tocando('Pala'), 'o', hexa('operators', POSY, '<', num(-170)))],
               [('stack', 'motion', ['sumar a y', num(-4)])]),
              si(tocando('Pala'), [enviar('grande')]), ESCONDER]
PALA_INI = [BANDERA, TAM(100), NOROT,
            ('c', 'control', ['por siempre'], [
                ('stack', 'motion', ['ir a x:', rep('sensing', 'posición x del ratón'), 'y:', num(-140)])])]
PALA_GRANDE = [recibir('grande'), TAM(150), esperar(8), TAM(100)]

s19 = pagina(
    19, 'Arkanoid IV · Versión pro',
    'Sesión 19 de Scratch, última del Arkanoid: récord, un segundo nivel con un muro más grande '
    'y un premio que cae de los ladrillos y agranda la pala. CyR 1º ESO.',
    'la versión completa de tu Arkanoid: guarda tu <strong>récord</strong>, tiene un '
    '<strong>segundo nivel</strong> y de algunos ladrillos cae un <strong>premio</strong> que '
    'agranda la pala.',
    [
        ('Antes de empezar: abre tu Arkanoid', _antes(18)),

        ('Lo nuevo de hoy',
         claves([
             ('Récord', 'Como en el Pong II: no se pone a 0 al empezar, para que recuerde las '
                        'partidas anteriores. Se actualiza cada vez que rompes un ladrillo.'),
             ('Nivel', 'Empieza en 1. Al vaciar el muro sube a 2 y sale un muro nuevo con una '
                       'fila más. Al vaciar el segundo, has ganado.'),
             ('Premio', 'Un objeto nuevo. Cuando se rompe un ladrillo, a veces (1 de cada 5) cae '
                        'una estrella desde allí. Si la recoges con la pala, la pala crece 8 '
                        'segundos.'),
             ('número aleatorio entre 1 y 5 = 1',
              'El número sale 1, 2, 3, 4 o 5. Sólo si sale 1 cae el premio: una vez de cada '
              'cinco, más o menos.')])),

        ('Comprueba que lo has entendido',
         pregunta('1', 'En el nivel 1, ¿cuántas filas tiene el muro con <em>repetir (Nivel + 2)</em>?',
                  [('tres', 'Tres, porque Nivel vale 1 y 1 + 2 = 3',
                    'Correcto. En el nivel 1 salen <b>3</b> filas; cuando Nivel sube a 2, salen '
                    '<b>4</b>.'),
                   ('dos', 'Dos, porque pone 2',
                    'No: el bucle no repite 2 veces, repite lo que vale <em>Nivel + 2</em>.'),
                   ('una', 'Una, porque Nivel vale 1',
                    'No: al 1 de Nivel se le suman 2. Son tres filas.')],
                  'tres')),

        ('Tu actividad',
         _objs('<strong>la pelota</strong>, <strong>la pala</strong> y <strong>el ladrillo</strong> '
               '(%d.1 y %d.2) y <strong>el premio</strong> (%d.3)' % (A, A, A))
         + sub(1, 'Guarda el récord')
         + pasos([
             'Crea la variable <strong>Récord</strong>. No la pongas a 0 debajo de la bandera.',
             'En el clon del <strong>ladrillo</strong>, debajo de <em>sumar a Puntos 10</em>, mete '
             'este condicional:'
             + caja([RECORD19], 'Condicional: si Puntos es mayor que Récord, dar a Récord el valor '
                                'de Puntos', ancho=380),
             'El clon queda así:'
             + caja(CLON19_1, 'Al comenzar como clon, mostrar, sumar 1 a Ladrillos, esperar hasta '
                              'que toque la Pelota, sumar 10 a Puntos, si Puntos es mayor que Récord '
                              'dar a Récord el valor de Puntos, sumar menos 1 a Ladrillos, enviar '
                              'rebota y eliminar este clon'),
             'Juega dos partidas. Si en la segunda haces más puntos, Récord sube; si haces menos, '
             'se queda como estaba.'])
         + sub(2, 'Añade un segundo nivel')
         + pasos([
             'Crea la variable <strong>Nivel</strong>.',
             'Cambia el programa de la bandera del <strong>ladrillo</strong> por éste. Es el '
             'mismo, metido en un <em>repetir 2</em>, con <em>dar a Nivel el valor 1</em> al '
             'principio, <em>Nivel + 2</em> en el bucle de las filas y <em>sumar a Nivel 1</em> '
             'al vaciar el muro:'
             + caja(MURO19, 'Programa del ladrillo: al pulsar la bandera, dar a Ladrillos el valor '
                            '0, dar a Nivel el valor 1, esconder, fijar tamaño al 55 por ciento y '
                            'repetir 2 veces: dar al efecto color el valor 0, ir a x menos 200 y '
                            '150, repetir Nivel más 2 veces las filas de nueve clones, esperar '
                            'hasta que Ladrillos sea 0 y sumar 1 a Nivel. Al final, enviar ganar',
                    pie='El <em>enviar ganar</em> queda fuera del <em>repetir 2</em>: sólo se '
                        'gana al vaciar el segundo muro.'),
             'Prueba: al romper el primer muro sale otro de cuatro filas. Al romper el segundo, '
             '«¡Has ganado!».'])
         + sub(3, 'Haz que caiga un premio')
         + pasos([
             'Añade el objeto <strong>Star</strong> y cámbiale el nombre a <strong>Premio</strong>.',
             'Selecciona el <strong>premio</strong> y monta sus dos programas:'
             + dos_cajas(('Al empezar', PREMIO_INI,
                          'Al pulsar la bandera, esconder y fijar tamaño al 60 por ciento'),
                         ('Cuando cae', PREMIO_CAE,
                          'Al recibir premio, ir a la Pelota, mostrar, repetir hasta que toque la '
                          'Pala o su posición en y sea menor que menos 170: sumar menos 4 a y; '
                          'después, si toca la Pala, enviar grande, y esconder')),
             'En el clon del <strong>ladrillo</strong>, debajo del <em>si</em> del récord, mete '
             'este otro. Con él, uno de cada cinco ladrillos suelta el premio:'
             + caja([PREMIO_SI], 'Condicional: si un número aleatorio entre 1 y 5 es igual a 1, '
                                 'enviar premio', ancho=420),
             'Selecciona la <strong>pala</strong>. Pon <strong>fijar tamaño al 100 %</strong> '
             'debajo de su bandera y monta este programa nuevo:'
             + caja(PALA_GRANDE, 'Al recibir grande, fijar tamaño al 150 por ciento, esperar 8 '
                                 'segundos y fijar tamaño al 100 por ciento', ancho=330),
             'Prueba: de vez en cuando cae una estrella. Si la coges con la pala, la pala crece '
             'y a los 8 segundos vuelve a su tamaño.'])),

        ('Lo has conseguido si…',
         logros(['Récord guarda los mejores puntos y no se borra al volver a jugar.',
                 'Al vaciar el primer muro sale otro con una fila más y al vaciar el segundo se '
                 'gana (apartado %d.2).' % A,
                 'A veces cae una estrella y, si la coges, la pala crece un rato (apartado %d.3).' % A])),
    ],
    extras=False,
    partes=_partes('<strong>la pelota</strong>, <strong>la pala</strong>, <strong>el ladrillo</strong> '
                   'y <strong>el premio</strong>'),
    nav_extra=guia('ejercicio-de-arkanoid.pdf', 'Arkanoid, material de apoyo'))

for n, h in [(16, s16), (17, s17), (18, s18), (19, s19)]:
    escribir(n, h)


# ================================================================ programas resueltos
def _pelota(ses):
    """Los programas de la pelota tal y como quedan al terminar la sesión `ses`."""
    if ses == 16:
        return [PELOTA16]
    if ses == 17:
        p = [BANDERA, dar('Puntos', 0), TAM(50), ir(0, -100), apuntar(30), esperar(1),
             ('c', 'control', ['por siempre'], [MOVER, REBOTAR, REBOTE_PALA, FIN17])]
        return [p, REBOTA17, GANAR17]
    p = [BANDERA, dar('Puntos', 0), dar('Vidas', 3), TAM(50)] + copy.deepcopy(SAQUE) + [
        ('c', 'control', ['por siempre'], [MOVER, REBOTAR, REBOTE18, CAE18_3, VIDAS0_18])]
    return [p, REBOTA17, GANAR17]


def resuelto(ses):
    from sb3 import Objeto, proyecto, svg_costume, _svg, wav_pop
    barra = lambda nombre, color, borde: svg_costume(
        _svg(88, 14, '<rect x="1" y="1" width="86" height="12" rx="6" fill="%s" stroke="%s" '
                     'stroke-width="2"/>' % (color, borde)), nombre, 44, 7)
    bola = svg_costume(_svg(44, 44, '<circle cx="22" cy="22" r="21" fill="#FFB000" stroke="#7A5200" '
                                    'stroke-width="2"/>'), 'ball', 22, 22)
    estrella = svg_costume(_svg(44, 44, '<polygon points="22,2 28,16 43,17 31,27 35,42 22,33 9,42 '
                                        '13,27 1,17 16,16" fill="#FFD700" stroke="#9A7500" '
                                        'stroke-width="2"/>'), 'star', 22, 22)
    fondo = svg_costume(_svg(480, 360, '<rect width="480" height="360" fill="#0B1030"/>'), 'Stars', 240, 180)
    clon = {16: CLON16, 17: CLON17_3, 18: CLON17_3, 19: CLON19_3}[ses]
    muro = {16: MURO16, 17: MURO17, 18: MURO17, 19: MURO19}[ses]
    pala = [PALA_INI, PALA_GRANDE] if ses == 19 else [PALA16]
    objetos = [Objeto('Pelota', [bola], copy.deepcopy(_pelota(ses)), x=0, y=-100, tamano=50,
                      sonidos=[wav_pop('Pop')]),
               Objeto('Pala', [barra('paddle', '#4C97FF', '#2C5FA8')], copy.deepcopy(pala), x=0, y=-140),
               Objeto('Ladrillo', [barra('brick', '#E25B4A', '#8C2E22')],
                      [copy.deepcopy(muro), copy.deepcopy(clon)], x=-200, y=150, tamano=55, visible=False)]
    if ses == 19:
        objetos.append(Objeto('Premio', [estrella], [copy.deepcopy(PREMIO_INI), copy.deepcopy(PREMIO_CAE)],
                              tamano=60, visible=False))
    return proyecto(objetos, fondos=[fondo])


if __name__ == '__main__':
    from sb3 import escribir_sb3
    destino = os.path.join(REPO, '_soluciones', 'sb3')
    os.makedirs(destino, exist_ok=True)
    for ses in (16, 17, 18, 19):
        pj, assets = resuelto(ses)
        nombre = 'S%d-programa-completo.sb3' % ses
        n = escribir_sb3(os.path.join(destino, nombre), pj, assets)
        print('  %-28s %6d bytes' % (nombre, n))
