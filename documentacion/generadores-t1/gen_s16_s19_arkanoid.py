# -*- coding: utf-8 -*-
"""Sesiones 16 a 19 de T1 · Scratch: el Arkanoid, el mismo proyecto para todos.

DECISIONES_T1 §43 y §44. El proyecto final es un Arkanoid común en cuatro sesiones
incrementales sobre el mismo archivo. Cada sesión tiene tres apartados con la escala 5/8/10:
  - N.1 (5): el programa dibujado entero.
  - N.2 (8): dibujado, con uno o dos huecos de número que deciden y prueban ellos.
  - N.3 (10): las piezas dibujadas pero sueltas y desordenadas; ellos las colocan.
Y en cada sesión algún «Tú decides» (fondo, música, colores, números) que no tiene respuesta
mala. Todo con objetos, fondos y sonidos de la biblioteca: Ball, Paddle, Button3 (ladrillo:
el disfraz gris es el ladrillo duro), Heart; fondos Galaxy, Nebula y Neon Tunnel (uno por
nivel); sonidos Boing, Pop, Clang, Lose, Win y la música Video Game 1.

Los programas resueltos se escriben en `_soluciones/sb3/S16..S19-programa-completo.sb3` con
sólo el project.json: los disfraces y sonidos son los de la biblioteca de Scratch y el editor
en línea los descarga al abrir el archivo. `--prueba DIR` escribe además una versión con
disfraces esquemáticos del mismo tamaño, para probarla sin conexión (scratch-vm + scratch-render).

    python3 gen_s16_s19_arkanoid.py [--prueba DIR]
"""
import copy
import io
import json
import os
import sys
import zipfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scratchsvg import op, var, rep, hexa
from plantilla import pagina, caja, dos_cajas, pasos, claves, pregunta, logros
from comun import escribir, GUIA, REPO

BANDERA = ('hat', 'events', ['al hacer clic en', ('icon', 'bandera')])
A = 4      # número de la sección «Tu actividad» en las cuatro páginas


# ================================================================ utilidades de página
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
            'con sus programas.</p>\n' % lista)


def _antes(n, partida=None):
    if partida:
        # DECISIONES_T1 §45: en la S18 sí hay archivo de partida (mucho alumno atrasado).
        return ('<p>Hoy sigues con el Arkanoid de la sesión %d. Abre Scratch y carga tu archivo: '
                '<strong>Archivo → Cargar desde tu ordenador</strong> y elige '
                '<strong>Sesion%d_TuNombre.sb3</strong>, que está en tu carpeta '
                '<strong>Descargas</strong>.</p>'
                '<div style="border:2px solid #E8A317;background:#FFF6E0;border-radius:10px;'
                'padding:12px 16px;margin:14px 0"><p style="margin:0 0 8px"><strong>¿Vas '
                'atrasado?</strong> Si no terminaste la sesión %d, descarga este archivo: es el '
                'Arkanoid con todo lo de las sesiones 16 y 17 ya hecho. Cárgalo con <strong>Archivo '
                '→ Cargar desde tu ordenador</strong> y empieza la sesión de hoy desde ahí.</p>'
                '<p style="text-align:center;margin:8px 0"><a class="bc" href="../materiales/%s" '
                'download><span class="bi">📥</span><span class="bk">%s</span><span class="bn">'
                'El Arkanoid de la sesión %d, terminado</span></a></p>'
                '<p style="margin:0">Este archivo es para seguir con la sesión de hoy. No se '
                'entrega en la tarea de la sesión %d.</p></div>'
                % (n, n, n, partida, partida, n, n))
    return ('<p>Hoy sigues con el Arkanoid de la sesión %d. Abre Scratch y carga tu archivo: '
            '<strong>Archivo → Cargar desde tu ordenador</strong> y elige '
            '<strong>Sesion%d_TuNombre.sb3</strong>, que está en tu carpeta '
            '<strong>Descargas</strong>.</p>'
            '<p>Si no lo tienes, primero monta lo de la <a href="s%d.html">sesión %d</a>: está '
            'todo dibujado en su página. No hay archivo de partida.</p>' % (n, n, n, n))


TU_DECIDES = '<strong>Tú decides:</strong> '


def hueco():
    return ('<p class="nota-hueco" style="background:#FFF6E0;border-left:4px solid #E8A317;'
            'padding:8px 12px;border-radius:0 8px 8px 0;margin:10px 0">En el dibujo, '
            '<strong>?</strong> es un número que eliges tú. Pon uno, prueba y cámbialo hasta '
            'que te guste.</p>')


def piezas(lista, pista_txt):
    """El apartado N.3: las piezas dibujadas sueltas, en el orden en que se dan (desordenado)."""
    cajas = ''.join('<div style="flex:0 1 auto">%s</div>' % caja(b, alt) for b, alt in lista)
    return ('<div class="piezas" style="border:2px dashed #9CA3AF;border-radius:12px;'
            'padding:10px 12px;margin:14px 0">'
            '<p style="margin:0 0 6px"><strong>🧩 Piezas</strong> (desordenadas: el orden lo '
            'pones tú)</p>'
            '<div style="display:flex;flex-wrap:wrap;gap:10px;align-items:flex-start">%s</div>'
            '</div><p><strong>Pista:</strong> %s</p>' % (cajas, pista_txt))


# ================================================================ bloques sueltos
def num(v):
    return ('num', str(v))


def ir(x, y):
    return ('stack', 'motion', ['ir a x:', x if isinstance(x, tuple) else num(x), 'y:', num(y)])


def tocando(quien):
    return hexa('sensing', '¿tocando', ('drop', quien), '?')


def dar(v, valor):
    return ('stack', 'variables', ['dar a', ('drop', v), 'el valor',
                                   valor if isinstance(valor, tuple) else num(valor)])


def sumar(v, n):
    return ('stack', 'variables', ['sumar a', ('drop', v), num(n)])


def decir(texto, seg=2):
    return ('stack', 'looks', ['decir', texto if isinstance(texto, tuple) else ('txt', texto),
                               'durante', num(seg), 'segundos'])


def apuntar(d):
    return ('stack', 'motion', ['apuntar en dirección', d if isinstance(d, tuple) else num(d)])


def esperar(s):
    return ('stack', 'control', ['esperar', num(s), 'segundos'])


def hasta(cond):
    return ('stack', 'control', ['esperar hasta que', cond])


def enviar(m):
    return ('stack', 'events', ['enviar', ('drop', m)])


def recibir(m):
    return ('hat', 'events', ['al recibir', ('drop', m)])


def sonido(s):
    return ('stack', 'sound', ['iniciar sonido', ('drop', s)])


def disfraz(d):
    return ('stack', 'looks', ['cambiar disfraz a', ('drop', d)])


def tam(n):
    return ('stack', 'looks', ['fijar tamaño al', n if isinstance(n, tuple) else num(n), '%'])


def igual(a, b):
    return hexa('operators', a, '=', b if isinstance(b, tuple) else num(b))


def rep_(veces, hijos):
    return ('c', 'control', ['repetir', veces if isinstance(veces, tuple) else num(veces)], hijos)


def siempre(hijos):
    return ('c', 'control', ['por siempre'], hijos)


REBOTAR = ('stack', 'motion', ['si toca un borde, rebotar'])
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
RATONX = rep('sensing', 'posición x del ratón')
ABAJO = hexa('operators', POSY, '<', num(-155))
FINP = op('unir', ('txt', 'Fin. Puntos: '), var('Puntos'))
GANAP = op('unir', ('txt', '¡Has ganado! Puntos: '), var('Puntos'))
NIVELT = op('unir', ('txt', 'Nivel '), var('Nivel'))
GRIS, AZUL = 'button3-a', 'button3-b'


def mover(n):
    return ('stack', 'motion', ['mover', n if isinstance(n, tuple) else num(n), 'pasos'])


def efecto(n, cual='color'):
    return ('stack', 'looks', ['sumar al efecto', ('drop', cual), n if isinstance(n, tuple) else num(n)])


def efecto0(cual='color'):
    return ('stack', 'looks', ['dar al efecto', ('drop', cual), 'el valor', num(0)])


FILA = rep_(9, [CLONAR, ('stack', 'motion', ['sumar a x', num(50)])])
VUELTA = [('stack', 'motion', ['dar a x el valor', num(-200)]),
          ('stack', 'motion', ['sumar a y', num(-30)]),
          efecto(40)]

# ================================================================ los programas, sesión a sesión
# --- Pelota: rebote en la pala (la pala apunta desde la S16) ---------------------------------
def rebote_pala(camaleon=False):
    return si(tocando('Pala'), [sonido('Boing')] + ([efecto(25)] if camaleon else []) +
              [apuntar(op(POSX, '-', PALA_X)), mover(20)])


FIN16 = si(ABAJO, [decir('¡Fin!'), DETENER])
FIN17 = si(ABAJO, [decir(FINP), DETENER])
SALIDA = [ir(0, -100), apuntar(30), esperar(1)]
SAQUE = [ir(0, -100), apuntar(30), decir('3', 0.7), decir('2', 0.7), decir('1', 0.7), decir('¡YA!', 0.5)]
RECORD = si(hexa('operators', var('Puntos'), '>', var('Récord')),
            [dar('Récord', var('Puntos')), decir('¡Nuevo récord!', 2)])


def vidas0(con_record=False):
    return si(igual(var('Vidas'), 0), ([RECORD] if con_record else []) + [decir(FINP), DETENER])


def cae(saque=False, record=False):
    resto = copy.deepcopy(SAQUE) if saque else copy.deepcopy(SALIDA)
    return si(ABAJO, [sumar('Vidas', -1), sonido('Lose'), vidas0(record)] + resto)


GANAR = si(igual(var('Nivel'), 4), [sonido('Win'), RECORD, decir(GANAP), DETENER])


def nivel(con_ganar):
    return si(igual(var('Ladrillos'), 0),
              [sumar('Nivel', 1)] + ([GANAR] if con_ganar else []) +
              [enviar('muro'), ('stack', 'looks', ['siguiente fondo']), decir(NIVELT)] + copy.deepcopy(SAQUE))


def pelota(ses, paso):
    """Programa de la bandera de la pelota al acabar el apartado `paso` (1-3) de la sesión `ses`."""
    t = (ses, paso)
    ini = [BANDERA]
    if t >= (17, 2):
        ini.append(dar('Puntos', 0))
    if t >= (18, 1):
        ini.append(dar('Vidas', 3))
    if t >= (19, 1):
        ini.append(dar('Nivel', 1))
    ini.append(tam(50))
    ini += copy.deepcopy(SAQUE) if t >= (18, 3) else copy.deepcopy(SALIDA)
    cuerpo = [mover(var('Velocidad') if t >= (19, 2) else 7), REBOTAR, rebote_pala(t >= (17, 2))]
    if t >= (18, 1):
        cuerpo.append(cae(t >= (18, 3), t >= (19, 3)))
    else:
        cuerpo.append(FIN17 if t >= (17, 2) else FIN16)
    if t >= (19, 1):
        cuerpo.append(nivel(t >= (19, 3)))
    return ini + [siempre(cuerpo)]


REBOTA = [recibir('rebota'), sonido('Pop'), apuntar(op(num(180), '-', rep('motion', 'dirección')))]
VELOC = [BANDERA, dar('Velocidad', 7), esperar(1), hasta(igual(var('Nivel'), 2)), dar('Velocidad', 9)]

# --- Pala ------------------------------------------------------------------------------------
PALA = [BANDERA, NOROT, siempre([('stack', 'motion', ['ir a x:', RATONX, 'y:', num(-140)])])]
PALA3 = [BANDERA, tam(100), esperar(1), hasta(igual(var('Nivel'), 3)), tam(70)]

# --- Ladrillo --------------------------------------------------------------------------------
EXPLOTA = rep_(5, [('stack', 'looks', ['cambiar tamaño por', num(6)]), efecto(20, 'desvanecer')])
DURO = si(igual(rep('looks', ('drop', 'número'), 'de disfraz'), 1),
          [hasta(tocando('Pelota')), enviar('rebota'), sonido('Clang'), disfraz(AZUL),
           hasta(hexa('operators', 'no', tocando('Pelota')))])


def muro(ses, paso):
    """El programa que levanta el muro (desde la bandera, o desde «al recibir muro» en la S19)."""
    t = (ses, paso)
    if t < (16, 3):
        return [ESCONDER, tam(50), disfraz(AZUL), ir(-200, 120), copy.deepcopy(FILA)]
    duro = t >= (17, 3)
    vuelta = copy.deepcopy(VUELTA) + ([disfraz(AZUL)] if duro else [])
    return [ESCONDER, tam(50), disfraz(GRIS if duro else AZUL), efecto0(), ir(-200, 120),
            rep_(3, [copy.deepcopy(FILA)] + vuelta)]


def ladrillo(ses, paso):
    t = (ses, paso)
    if t >= (19, 1):
        cuerpo = muro(ses, paso)
        bandera = [BANDERA, dar('Ladrillos', 0), ESCONDER, tam(50), enviar('muro')]
        al_muro = [recibir('muro')] + [b for b in cuerpo if b[2][:1] not in (['esconder'], ['fijar tamaño al'])]
        progs = [bandera, al_muro]
    else:
        progs = [[BANDERA] + muro(ses, paso)]
    clon = [COMO_CLON, MOSTRAR]
    if t >= (19, 1):
        clon.append(sumar('Ladrillos', 1))
    if t >= (17, 3):
        clon.append(copy.deepcopy(DURO))
    if t >= (17, 1):
        clon.append(hasta(tocando('Pelota')))
        if t >= (17, 2):
            clon.append(sumar('Puntos', 10))
        clon += [enviar('rebota'), copy.deepcopy(EXPLOTA)]
        # Se resta justo antes de eliminarse: si se restara antes de la explosión, la pelota
        # vería Ladrillos = 0 con el último clon todavía vivo, ese clon oiría «muro» y
        # levantaría él también un muro (los clones también reciben los mensajes).
        if t >= (19, 1):
            clon.append(sumar('Ladrillos', -1))
        clon.append(ELIMINAR)
    return progs + [clon]


# --- Escenario y corazones -------------------------------------------------------------------
MUSICA = [BANDERA, ('stack', 'sound', ['fijar volumen al', num(30), '%']),
          ('stack', 'looks', ['cambiar fondo a', ('drop', 'Galaxy')]),
          siempre([('stack', 'sound', ['tocar sonido', ('drop', 'Video Game 1'), 'hasta que termine'])])]
DISCO = [recibir('muro'), rep_(10, [efecto(25), esperar(0.1)]), efecto0()]


def corazon(i):
    x = {1: 215, 2: 185, 3: 155}[i]
    return [BANDERA, MOSTRAR, tam(20), ir(x, 160), esperar(1),
            hasta(hexa('operators', var('Vidas'), '<', num(4 - i))), ESCONDER]


# ================================================================ páginas
OBJ3 = '<strong>la pelota</strong>, <strong>la pala</strong> y <strong>el ladrillo</strong>'

# ---------------------------------------------------------------- S16 · el muro
s16 = pagina(
    16, 'Arkanoid I · El muro',
    'Sesión 16 de Scratch, primera del Arkanoid: la pala y la pelota, la música de fondo y un '
    'muro de tres filas de ladrillos hecho con clones. CyR 1º ESO.',
    'la primera parte de un <strong>Arkanoid</strong>: la pala, la pelota, la música y un '
    '<strong>muro de tres filas de colores</strong>.',
    [
        ('Lo que vas a montar',
         '<p>El Arkanoid es el Pong con un muro arriba: la pelota rebota en la pala y va '
         'rompiendo ladrillos. Lo vas a hacer en <strong>cuatro sesiones</strong>, siempre en el '
         'mismo archivo, que crece cada día:</p>'
         '<ul><li><strong>S16</strong>: la pala, la pelota, la música y el muro.</li>'
         '<li><strong>S17</strong>: los ladrillos explotan, dan puntos y los grises aguantan '
         'dos golpes.</li>'
         '<li><strong>S18</strong>: tres vidas con corazones y la cuenta atrás «3, 2, 1… '
         '¡YA!».</li>'
         '<li><strong>S19</strong>: tres niveles, cada uno con su fondo y más difícil, y el '
         'récord.</li></ul>'
         '<p>Cada sesión se entrega en Moodle y tiene su nota. Si faltas un día, esa sesión la '
         'haces en casa con su página antes de la siguiente: sin lo de un día no puedes hacer '
         'lo del siguiente.</p>'),

        ('Lee estos programas',
         '<p>La pelota y la pala son casi las del Pong. Hay un cambio: al tocar la pala, la '
         'pelota sale <strong>hacia donde le da</strong>. Si da en el centro sale recta hacia '
         'arriba; cuanto más cerca del borde, más inclinada. Así se puede apuntar.</p>'
         + caja([rebote_pala()], 'Condicional: si toca la Pala, iniciar sonido Boing, apuntar en '
                                 'dirección posición en x menos posición en x de Pala, y mover 20 pasos',
                pie='<em>posición en x de Pala</em> es un bloque de Sensores que lee dónde está '
                    '<strong>otro</strong> objeto. Si la pelota da 30 pasos a la derecha del '
                    'centro de la pala, la resta da 30 y sale en dirección 30.')
         + '<p>Lo nuevo es el muro. En vez de poner 27 ladrillos a mano, hay <strong>un solo '
           'objeto Ladrillo</strong> que se copia a sí mismo con <strong>clones</strong>:</p>'
         + dos_cajas(('Objeto <strong>Ladrillo</strong>', [BANDERA] + muro(16, 2),
                      'Programa del ladrillo: al pulsar la bandera, esconder, fijar tamaño al 50 '
                      'por ciento, cambiar disfraz a button3-b, ir a x menos 200 y 120 y repetir 9 '
                      'veces crear clon de mí mismo y sumar 50 a x'),
                     ('Y también en el <strong>Ladrillo</strong>', [COMO_CLON, MOSTRAR],
                      'Al comenzar como clon, mostrar'))
         + claves([
             ('crear clon de mí mismo',
              'Hace una copia del objeto <strong>en el sitio donde está</strong> en ese momento, '
              'con su tamaño, su disfraz y su color. Está en Control.'),
             ('El bucle',
              'Crea un clon, se mueve 50 pasos a la derecha, crea otro… Nueve veces: una fila de '
              'nueve ladrillos, de x&nbsp;=&nbsp;−200 a x&nbsp;=&nbsp;200.'),
             ('esconder y mostrar',
              'El ladrillo original se esconde: sólo sirve para fabricar clones. Los clones nacen '
              'escondidos, como él, y por eso cada clon empieza con <em>mostrar</em>.')])),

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
         _objs(OBJ3 + ', además de la música en el escenario')
         + sub(1, 'Monta la pelota, la pala y la música')
         + pasos([
             'Borra el gato. Abajo a la derecha, en <strong>Elige un fondo</strong>, busca '
             '<strong>Galaxy</strong> y elígelo.',
             'Añade <strong>Ball</strong> y cámbiale el nombre a <strong>Pelota</strong>. Añade '
             '<strong>Paddle</strong> y cámbiale el nombre a <strong>Pala</strong>. Los nombres '
             'importan: los programas se buscan unos a otros por ellos.',
             'Selecciona la <strong>pelota</strong> y monta su programa. <em>posición en x de '
             'Pala</em> es el último bloque de Sensores que tiene dos desplegables y pone '
             '<em>… de Escenario</em>: en el de la derecha elige <strong>Pala</strong> y en el de '
             'la izquierda, <strong>posición en x</strong>.'
             + caja(pelota(16, 1), 'Programa de la pelota: al pulsar la bandera, fijar tamaño al 50 '
                                   'por ciento, ir a x 0 y menos 100, apuntar en dirección 30, '
                                   'esperar 1 segundo y por siempre: mover 7 pasos, rebotar en el '
                                   'borde, el rebote en la pala, y si la posición en y es menor que '
                                   'menos 155 decir ¡Fin! y detener todos'),
             'Selecciona la <strong>pala</strong> y monta el suyo, el mismo del Pong:'
             + caja(PALA, 'Programa de la pala: al pulsar la bandera, fijar estilo de rotación a no '
                          'rotar y por siempre ir a la posición x del ratón con y en menos 140'),
             'Selecciona el <strong>Escenario</strong> (abajo a la derecha). En la pestaña '
             '<strong>Sonidos</strong>, <strong>Elige un sonido</strong> y busca <strong>Video '
             'Game 1</strong>. Después, en <strong>Código</strong>, monta este programa:'
             + caja(MUSICA, 'Programa del escenario: al pulsar la bandera, fijar volumen al 30 por '
                            'ciento, cambiar fondo a Galaxy y por siempre tocar sonido Video Game 1 '
                            'hasta que termine',
                    pie='El volumen al 30 % es para que la música no tape los demás sonidos.'),
             TU_DECIDES + 'si prefieres otra música, en <strong>Elige un sonido → Bucles</strong> '
             'hay muchas. Pon la que quieras en el <em>tocar sonido</em>.',
             'Prueba: suena la música, la pelota sube, rebota en las paredes y en la pala, y si se '
             'te escapa se acaba.'])
         + sub(2, 'Haz la primera fila de ladrillos')
         + hueco()
         + pasos([
             'Añade el objeto <strong>Button3</strong> y cámbiale el nombre a '
             '<strong>Ladrillo</strong>. Tiene dos disfraces: uno gris y otro azul.',
             'Selecciona el <strong>ladrillo</strong> y monta los dos programas de la sección 2: '
             'el de la bandera y el de <em>al comenzar como clon</em>. Los bloques de clones '
             'están al final de Control; <em>esconder</em> y <em>mostrar</em>, en Apariencia.',
             'Prueba: al pulsar la bandera aparece una fila de nueve ladrillos azules. La pelota '
             'todavía los atraviesa: romperlos es de la sesión 17.',
             'Ahora decide tú la altura del muro. Cambia el 120 del <em>ir a</em> por otro número:'
             + caja([ir(-200, '?')], 'Bloque ir a x menos 200 y una altura que eliges tú', ancho=260)
             + 'Con 150 queda pegado arriba; con 60, muy cerca de la pala. Prueba dos o tres y '
               'quédate con el que te guste (en las soluciones está en 120).'])
         + sub(3, 'Haz el muro de tres filas')
         + '<p>Para tres filas, el bucle de la fila se mete dentro de otro <em>repetir 3</em>. Al '
           'acabar cada fila, el ladrillo vuelve a la izquierda, baja 30 y cambia de color. Las '
           'piezas son éstas; el programa de la bandera lo cambias tú:</p>'
         + piezas([
             ([efecto(40)], 'Pieza: sumar al efecto color 40'),
             ([rep_(3, [])], 'Pieza: repetir 3 veces, vacío'),
             ([efecto0()], 'Pieza: dar al efecto color el valor 0'),
             ([('stack', 'motion', ['sumar a y', num(-30)])], 'Pieza: sumar menos 30 a y'),
             ([copy.deepcopy(FILA)], 'Pieza: el repetir 9 que ya tienes, con sus dos bloques'),
             ([('stack', 'motion', ['dar a x el valor', num(-200)])], 'Pieza: dar a x el valor menos 200')],
             'el <em>dar al efecto color el valor 0</em> va <strong>antes</strong> del <em>ir a</em>. '
             'El <em>repetir 3</em> va al final y dentro lleva <strong>4 piezas</strong>: primero '
             'el <em>repetir 9</em>, que hace la fila, y después las tres que preparan la fila '
             'siguiente (volver a la izquierda, bajar y cambiar de color).')
         + '<p class="rp-ok"><b>Sabes que está bien si…</b> salen tres filas de nueve ladrillos, '
           'una debajo de otra, cada una de un color, y al pulsar la bandera otra vez salen '
           'iguales.</p>'
         + pasos([TU_DECIDES + 'cambia el 40 del <em>sumar al efecto color</em> por otro número y '
                  'mira qué colores salen.'])),

        ('Lo has conseguido si…',
         logros(['La pelota rebota en las paredes y en la pala, sale hacia donde le da la pala y '
                 'si se escapa dice «¡Fin!». Suena la música.',
                 'Al pulsar la bandera sale una fila de nueve ladrillos (apartado %d.2).' % A,
                 'El muro tiene tres filas, cada una de un color (apartado %d.3).' % A])),
    ],
    extras=False,
    partes=_partes(OBJ3 + ', y la música en el escenario'),
    nav_extra=guia('ejercicio-de-arkanoid.pdf', 'Arkanoid, material de apoyo'))

# ---------------------------------------------------------------- S17 · romper
s17 = pagina(
    17, 'Arkanoid II · Rompe los ladrillos',
    'Sesión 17 de Scratch, segunda del Arkanoid: los ladrillos explotan al tocarlos la pelota, '
    'dan puntos, la pelota cambia de color y los ladrillos grises aguantan dos golpes. CyR 1º ESO.',
    'que los ladrillos <strong>exploten</strong> al tocarlos, que den <strong>puntos</strong> y '
    'que la fila de arriba sea de <strong>ladrillos duros</strong>, que aguantan dos golpes.',
    [
        ('Antes de empezar: abre tu Arkanoid', _antes(16)),

        ('Cómo se rompe un ladrillo',
         '<p>Cada clon vigila él solo si le toca la pelota. Cuando le toca, avisa a la pelota '
         'con un mensaje para que rebote, hace una pequeña explosión y desaparece.</p>'
         + dos_cajas(('Clon del <strong>Ladrillo</strong>', ladrillo(17, 1)[-1],
                      'Al comenzar como clon, mostrar, esperar hasta que toque la Pelota, enviar '
                      'rebota, repetir 5 veces cambiar tamaño por 6 y sumar 20 al efecto '
                      'desvanecer, y eliminar este clon'),
                     ('Objeto <strong>Pelota</strong>', REBOTA,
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
             ('La explosión',
              'Cinco veces, el ladrillo crece un poco y se vuelve más transparente '
              '(<em>desvanecer</em>). Después, <em>eliminar este clon</em> lo quita del todo.'),
             ('180 − dirección',
              'Si la pelota sube hacia la derecha (30), sale bajando hacia la derecha (150). Es '
              'como rebotar en un techo.')])),

        ('Comprueba que lo has entendido',
         pregunta('1', '¿Por qué el ladrillo usa <em>esperar hasta que ¿tocando Pelota?</em> y no '
                       'un <em>si ¿tocando Pelota? entonces</em>?',
                  [('igual', 'Da igual: los dos hacen lo mismo',
                    'No. Un <em>si</em> suelto mira <b>una sola vez</b>, al nacer el clon. En ese '
                    'momento la pelota no le toca y ya no vuelve a mirar.'),
                   ('espera', 'Porque <em>esperar hasta que</em> sigue mirando hasta que la '
                    'pelota le toca; un <em>si</em> suelto sólo mira una vez',
                    'Correcto. El clon se queda <b>esperando</b> en ese bloque y, cuando la pelota '
                    'llega, sigue con el resto: avisa, explota y desaparece.'),
                   ('rapido', 'Porque es más rápido',
                    'No es cuestión de velocidad, sino de cuántas veces se comprueba.')],
                  'espera')),

        ('Tu actividad',
         _objs(OBJ3)
         + sub(1, 'Rompe los ladrillos')
         + pasos([
             'Selecciona el <strong>ladrillo</strong>. Al <em>al comenzar como clon</em> que ya '
             'tienes, debajo de <em>mostrar</em>, añádele los bloques del clon de la sección 2. '
             '<em>cambiar tamaño por</em> y el efecto están en Apariencia; en el desplegable del '
             'efecto elige <strong>desvanecer</strong>.',
             'Selecciona la <strong>pelota</strong> y monta su programa nuevo, el de <em>al '
             'recibir rebota</em>. <em>dirección</em> está al final de Movimiento y el '
             '<em>−</em>, en Operadores.',
             'Prueba: cada ladrillo que toca la pelota suena, explota y la pelota rebota.'])
         + sub(2, 'Cuenta los puntos y cambia el color de la pelota')
         + hueco()
         + pasos([
             'Crea la variable <strong>Puntos</strong>.',
             'En la <strong>pelota</strong>, justo debajo de la bandera, pon <strong>dar a '
             'Puntos el valor 0</strong>:'
             + caja(pelota(17, 2)[:3], 'Al pulsar la bandera, dar a Puntos el valor 0 y fijar '
                                       'tamaño al 50 por ciento', ancho=320),
             'En el clon del <strong>ladrillo</strong>, justo debajo del <em>esperar hasta '
             'que</em>, pon <strong>sumar a Puntos 10</strong>:'
             + caja([sumar('Puntos', 10)], 'Bloque sumar 10 a Puntos', ancho=220),
             'En la <strong>pelota</strong>, en el <em>si</em> del final, cambia <em>¡Fin!</em> '
             'por el bloque <strong>unir</strong> con <em>Fin. Puntos: </em> y la variable '
             '<em>Puntos</em>:'
             + caja([FIN17], 'Condicional: si la posición en y es menor que menos 155, decir Fin. '
                             'Puntos: seguido de los puntos durante 2 segundos y detener todos'),
             'Ahora la <strong>pelota camaleónica</strong>: que cambie de color cada vez que da '
             'en la pala. En el <em>si ¿tocando Pala?</em>, debajo del sonido, pon este bloque '
             'con el número que tú quieras:'
             + caja([efecto('?')], 'Bloque sumar al efecto color un número que eliges tú', ancho=260)
             + 'Con 5 apenas se nota; con 50 cambia mucho. En las soluciones está en 25.',
             'Prueba: cada ladrillo suma 10 puntos, la pelota cambia de color al tocar la pala y '
             'al perder dice los puntos.'])
         + sub(3, 'Haz ladrillos duros')
         + '<p>La fila de arriba va a ser de <strong>ladrillos grises</strong> que aguantan dos '
           'golpes: con el primero se vuelven azules y con el segundo explotan como los demás. '
           'Primero, en la pestaña <strong>Sonidos</strong> del ladrillo, añade el sonido '
           '<strong>Clang</strong>. Luego coloca estas piezas:</p>'
         + piezas([
             ([hasta(hexa('operators', 'no', tocando('Pelota')))], 'Pieza: esperar hasta que no toque la Pelota'),
             ([disfraz(GRIS)], 'Pieza: cambiar disfraz a button3-a, el gris'),
             ([enviar('rebota')], 'Pieza: enviar rebota'),
             ([si(igual(rep('looks', ('drop', 'número'), 'de disfraz'), 1), [])],
              'Pieza: si el número de disfraz es 1, vacío'),
             ([disfraz(AZUL)], 'Pieza: cambiar disfraz a button3-b, el azul'),
             ([sonido('Clang')], 'Pieza: iniciar sonido Clang'),
             ([hasta(tocando('Pelota'))], 'Pieza: esperar hasta que toque la Pelota'),
             ([disfraz(AZUL)], 'Pieza: otro cambiar disfraz a button3-b')],
             '<strong>en el programa de la bandera</strong>: el <em>cambiar disfraz a '
             'button3-b</em> que ya tienes se cambia por el <strong>gris</strong> (así la primera '
             'fila sale gris), y el otro <em>cambiar disfraz a button3-b</em> va al final, dentro '
             'del <em>repetir 3</em> (así las demás filas salen azules). <strong>En el clon</strong>: '
             'el <em>si</em> va justo debajo de <em>mostrar</em>. Dentro lleva 5 piezas: espera a '
             'la pelota, la avisa, suena, se vuelve azul y espera a que la pelota se vaya.')
         + '<p class="rp-ok"><b>Sabes que está bien si…</b> la fila de arriba sale gris; al primer '
           'golpe un ladrillo gris hace «clang» y se vuelve azul, y al segundo explota.</p>'),

        ('Lo has conseguido si…',
         logros(['Cada ladrillo que toca la pelota explota y la pelota rebota.',
                 'Cada ladrillo suma 10 puntos, la pelota cambia de color en la pala y al perder '
                 'se dicen los puntos (apartado %d.2).' % A,
                 'La fila de arriba es gris y aguanta dos golpes (apartado %d.3).' % A])),
    ],
    extras=False,
    partes=_partes(OBJ3),
    nav_extra=guia('ejercicio-de-arkanoid.pdf', 'Arkanoid, material de apoyo'))

# ---------------------------------------------------------------- S18 · vidas y saque
s18 = pagina(
    18, 'Arkanoid III · Vidas y cuenta atrás',
    'Sesión 18 de Scratch, tercera del Arkanoid: tres vidas con sonido, corazones que se apagan '
    'y una cuenta atrás «3, 2, 1… ¡YA!» antes de cada saque. CyR 1º ESO.',
    'un Arkanoid que se juega como los de verdad: <strong>tres vidas</strong> que se ven como '
    '<strong>corazones</strong> y una <strong>cuenta atrás</strong> antes de cada saque.',
    [
        ('Antes de empezar: abre tu Arkanoid', _antes(17, 'arkanoid-s17.sb3')),

        ('Lo nuevo de hoy',
         claves([
             ('Vidas', 'Como en el Pong II: empiezan en 3 y se pierde una cada vez que se escapa la '
                       'pelota. Con 0, se acaba la partida.'),
             ('Los corazones', 'Tres objetos Heart arriba a la derecha. Cada uno espera a que '
                               'las vidas bajen de un número y entonces se esconde.'),
             ('La cuenta atrás', 'Antes de cada saque, la pelota dice «3», «2», «1» y «¡YA!», y '
                                 'sale. Así da tiempo a colocar la pala.')])),

        ('Comprueba que lo has entendido',
         pregunta('1', 'El corazón de la izquierda espera hasta que <em>Vidas &lt; 1</em>. ¿Cuándo se esconde?',
                  [('cero', 'Cuando Vidas vale 0, es decir, al perder la última vida',
                    'Correcto. <b>Vidas &lt; 1</b> sólo se cumple con 0: es el último corazón '
                    'que se apaga.'),
                   ('uno', 'Cuando Vidas vale 1',
                    'No: 1 no es menor que 1. Con 1 vida todavía se ve.'),
                   ('nunca', 'Nunca, porque Vidas no baja de 1',
                    'Sí baja: cada vez que se escapa la pelota se resta 1, hasta llegar a 0.')],
                  'cero')),

        ('Tu actividad',
         _objs(OBJ3 + ', y los tres corazones (%d.2)' % A)
         + sub(1, 'Pon tres vidas')
         + pasos([
             'Crea la variable <strong>Vidas</strong>. En la pestaña <strong>Sonidos</strong> de '
             'la <strong>pelota</strong>, añade el sonido <strong>Lose</strong>.',
             'En la <strong>pelota</strong>, debajo de <em>dar a Puntos el valor 0</em>, pon '
             '<strong>dar a Vidas el valor 3</strong>:'
             + caja(pelota(18, 1)[:4], 'Al pulsar la bandera, dar a Puntos el valor 0, dar a Vidas '
                                       'el valor 3 y fijar tamaño al 50 por ciento', ancho=320),
             'Quita el <em>si</em> del final (el de <em>posición en y &lt; −155</em>) y pon éste '
             'en su sitio, dentro del <em>por siempre</em>:'
             + caja([cae()], 'Condicional: si la posición en y es menor que menos 155, sumar menos '
                               '1 a Vidas, iniciar sonido Lose, si Vidas es 0 decir los puntos y '
                               'detener todos, y después ir a x 0 y menos 100, apuntar en dirección '
                               '30 y esperar 1 segundo'),
             'Prueba: deja caer la pelota. Suena, pierdes una vida y la pelota vuelve abajo. A la '
             'tercera se acaba.'])
         + sub(2, 'Pon los corazones')
         + hueco()
         + pasos([
             'Añade el objeto <strong>Heart</strong> y cámbiale el nombre a '
             '<strong>Corazón1</strong>. Monta este programa:'
             + caja(corazon(1), 'Programa del corazón: al pulsar la bandera, mostrar, fijar tamaño '
                                'al 20 por ciento, ir a x 215 y 160, esperar 1 segundo, esperar '
                                'hasta que Vidas sea menor que 3 y esconder',
                    pie='El <em>esperar 1 segundos</em> da tiempo a la pelota a poner Vidas a 3 '
                        'antes de que el corazón empiece a mirar.'),
             'Haz clic derecho sobre el corazón (abajo, en la lista de objetos) y '
             '<strong>duplicar</strong>, dos veces. Salen <strong>Corazón2</strong> y '
             '<strong>Corazón3</strong>, con el mismo programa.',
             'En <strong>Corazón2</strong> cambia la x a 185 y en <strong>Corazón3</strong>, a '
             '155. Y el número de <em>Vidas &lt; …</em> decídelo tú: el primero se apaga al '
             'perder la primera vida, el segundo con la segunda y el tercero con la última.'
             + caja([hasta(hexa('operators', var('Vidas'), '<', num('?')))],
                    'Bloque esperar hasta que Vidas sea menor que un número que eliges tú', ancho=300),
             'Prueba: cada vez que se escapa la pelota se apaga un corazón, de derecha a '
             'izquierda.'])
         + sub(3, 'Haz la cuenta atrás')
         + '<p>Antes de cada saque, la pelota se coloca y cuenta «3, 2, 1… ¡YA!». Va en dos '
           'sitios: al principio del programa de la bandera y al perder una vida. Las piezas:</p>'
         + piezas([
             ([decir('2', 0.7)], 'Pieza: decir 2 durante 0,7 segundos'),
             ([apuntar(30)], 'Pieza: apuntar en dirección 30'),
             ([decir('¡YA!', 0.5)], 'Pieza: decir ¡YA! durante 0,5 segundos'),
             ([ir(0, -100)], 'Pieza: ir a x 0 y menos 100'),
             ([decir('3', 0.7)], 'Pieza: decir 3 durante 0,7 segundos'),
             ([decir('1', 0.7)], 'Pieza: decir 1 durante 0,7 segundos')],
             'quita los tres bloques <em>ir a</em>, <em>apuntar</em> y <em>esperar 1</em>, en los '
             'dos sitios, y pon las seis piezas en su lugar. Primero se coloca la pelota y luego '
             'se cuenta. Monta las seis una vez y, para el segundo sitio, haz clic derecho → '
             '<strong>duplicar</strong>.')
         + '<p class="rp-ok"><b>Sabes que está bien si…</b> al pulsar la bandera y cada vez que '
           'pierdes una vida, la pelota espera abajo, cuenta «3», «2», «1», «¡YA!» y sale.</p>'),

        ('Lo has conseguido si…',
         logros(['Hay tres vidas: al perder una suena y la pelota vuelve; con 0 se acaba la partida.',
                 'Los tres corazones se apagan uno a uno al perder vidas (apartado %d.2).' % A,
                 'Antes de cada saque hay una cuenta atrás «3, 2, 1… ¡YA!» (apartado %d.3).' % A])),
    ],
    extras=False,
    partes=_partes(OBJ3 + ' y los tres corazones'),
    nav_extra=guia('ejercicio-de-arkanoid.pdf', 'Arkanoid, material de apoyo'))

# ---------------------------------------------------------------- S19 · niveles
s19 = pagina(
    19, 'Arkanoid IV · Tres niveles',
    'Sesión 19 de Scratch, última del Arkanoid: tres niveles con su fondo, la pelota más rápida '
    'en el nivel 2 y la pala más pequeña en el 3, y al final la victoria y el récord. CyR 1º ESO.',
    'la versión final de tu Arkanoid: <strong>tres niveles</strong>, cada uno con su fondo y más '
    'difícil que el anterior, y una pantalla de <strong>victoria</strong> con el '
    '<strong>récord</strong>.',
    [
        ('Antes de empezar: abre tu Arkanoid', _antes(18)),

        ('Lo nuevo de hoy',
         claves([
             ('Ladrillos', 'Una variable que cuenta los ladrillos que quedan: cada clon suma 1 al '
                           'nacer y resta 1 al romperse. Con 0, el muro está vacío.'),
             ('Nivel', 'Empieza en 1. Al vaciar el muro sube 1, sale un muro nuevo, cambia el '
                       'fondo y la pelota vuelve a contar «3, 2, 1… ¡YA!».'),
             ('Más difícil', 'En el nivel 2 la pelota va más rápida; en el 3, la pala es más '
                             'pequeña. Al vaciar el muro del nivel 3, has ganado.'),
             ('Récord', 'Como en el Pong II: no se pone a 0 al empezar. Si al acabar has hecho más '
                        'puntos que nunca, sale «¡Nuevo récord!».')])),

        ('Comprueba que lo has entendido',
         pregunta('1', 'Cada clon suma 1 a <em>Ladrillos</em> al nacer y resta 1 al romperse. ¿Qué '
                       'vale <em>Ladrillos</em> cuando quedan 5 ladrillos en el muro?',
                  [('cinco', '5',
                    'Correcto. Los que han nacido menos los que se han roto son <b>los que '
                    'quedan</b>.'),
                   ('veinti', '27, los que había al principio',
                    'No: cada ladrillo roto resta 1. Ya no son 27.'),
                   ('cero', '0, porque los ladrillos se eliminan',
                    'Eliminar el clon no pone la variable a 0: sólo resta lo que dice el '
                    '<em>sumar a Ladrillos −1</em>.')],
                  'cinco')),

        ('Tu actividad',
         _objs(OBJ3 + ', los corazones y el escenario')
         + sub(1, 'Pasa de nivel')
         + pasos([
             'Selecciona el <strong>Escenario</strong>, pestaña <strong>Fondos</strong>, y añade '
             '<strong>Nebula</strong> y <strong>Neon Tunnel</strong>, en ese orden, detrás de '
             'Galaxy. ' + TU_DECIDES + 'puedes elegir otros dos fondos; lo que importa es el '
             'orden: el primero es el del nivel 1.',
             'Crea las variables <strong>Ladrillos</strong> y <strong>Nivel</strong>.',
             'El programa de la bandera del <strong>ladrillo</strong> se parte en dos: uno que '
             'prepara y avisa, y otro que levanta el muro cada vez que se le pide. Quedan así:'
             + dos_cajas(('Al pulsar la bandera', ladrillo(19, 1)[0],
                          'Al pulsar la bandera, dar a Ladrillos el valor 0, esconder, fijar tamaño '
                          'al 50 por ciento y enviar muro'),
                         ('Al recibir muro', ladrillo(19, 1)[1],
                          'Al recibir muro, cambiar disfraz al gris, dar al efecto color el valor 0, '
                          'ir a x menos 200 y 120 y las tres filas')),
             'En el clon del <strong>ladrillo</strong>, pon <strong>sumar a Ladrillos 1</strong> '
             'debajo de <em>mostrar</em> y <strong>sumar a Ladrillos −1</strong> justo encima de '
             '<em>eliminar este clon</em>, después de la explosión.',
             'En la <strong>pelota</strong>, pon <strong>dar a Nivel el valor 1</strong> debajo de '
             '<em>dar a Vidas el valor 3</em>, y mete este <em>si</em> al final del <em>por '
             'siempre</em>:'
             + caja([nivel(False)], 'Condicional: si Ladrillos es 0, sumar 1 a Nivel, enviar muro, '
                                    'siguiente fondo, decir Nivel y el número durante 2 segundos y '
                                    'la cuenta atrás'),
             'Prueba: al romper el último ladrillo cambia el fondo, la pelota dice «Nivel 2», '
             'cuenta y sale un muro nuevo.'])
         + sub(2, 'Haz los niveles 2 y 3 más difíciles')
         + hueco()
         + pasos([
             'Crea la variable <strong>Velocidad</strong>. En la <strong>pelota</strong>, en el '
             '<em>mover 7 pasos</em>, arrastra <strong>Velocidad</strong> encima del 7.',
             'En la <strong>pelota</strong>, monta este programa nuevo. En el nivel 2, la pelota '
             'va a la velocidad que tú pongas:'
             + caja(VELOC[:-1] + [dar('Velocidad', '?')],
                    'Al pulsar la bandera, dar a Velocidad el valor 7, esperar 1 segundo, esperar '
                    'hasta que Nivel sea 2 y dar a Velocidad un valor que eliges tú', ancho=320)
             + 'Pon un número mayor que 7. Con más de 12 la pelota puede atravesar los ladrillos '
               'sin romperlos (en las soluciones está en 9).',
             'En la <strong>pala</strong>, monta este otro. En el nivel 3, la pala se hace más '
             'pequeña:'
             + caja(PALA3[:-1] + [tam('?')],
                    'Al pulsar la bandera, fijar tamaño al 100 por ciento, esperar 1 segundo, '
                    'esperar hasta que Nivel sea 3 y fijar tamaño a un valor que eliges tú', ancho=320)
             + 'Pon un número menor que 100. Con 50 es muy difícil (en las soluciones está en 70).',
             'Y el <strong>modo discoteca</strong>: en el <strong>Escenario</strong>, monta '
             'éste. Cada vez que sale un muro, el fondo cambia de color un momento:'
             + caja(DISCO, 'Programa del escenario: al recibir muro, repetir 10 veces sumar 25 al '
                           'efecto color y esperar 0,1 segundos, y al final dar al efecto color el '
                           'valor 0', ancho=320),
             'Prueba: en el nivel 2 la pelota va más rápida y en el 3 la pala es más pequeña.'])
         + sub(3, 'Gana al acabar el nivel 3')
         + '<p>Al vaciar el muro del nivel 3, Nivel pasa a 4: eso es que has ganado. En la '
           'pestaña <strong>Sonidos</strong> de la pelota, añade el sonido <strong>Win</strong>. '
           'Las piezas:</p>'
         + piezas([
             ([decir(GANAP)], 'Pieza: decir ¡Has ganado! Puntos: y los puntos'),
             ([dar('Récord', var('Puntos'))], 'Pieza: dar a Récord el valor de Puntos'),
             ([si(igual(var('Nivel'), 4), [])], 'Pieza: si Nivel es 4, vacío'),
             ([DETENER], 'Pieza: detener todos'),
             ([decir('¡Nuevo récord!', 2)], 'Pieza: decir ¡Nuevo récord! durante 2 segundos'),
             ([sonido('Win')], 'Pieza: iniciar sonido Win'),
             ([si(hexa('operators', var('Puntos'), '>', var('Récord')), [])],
              'Pieza: si Puntos es mayor que Récord, vacío')],
             'crea la variable <strong>Récord</strong> y no la pongas a 0 al empezar. El <em>si '
             'Nivel = 4</em> va dentro del <em>si Ladrillos = 0</em>, justo debajo de <em>sumar a '
             'Nivel 1</em>. Dentro lleva: el sonido, el <em>si</em> del récord (con sus dos '
             'piezas dentro), el <em>decir</em> de la victoria y <em>detener todos</em>. Después, '
             'duplica el <em>si</em> del récord y ponlo también dentro del <em>si Vidas = 0</em>, '
             'antes de su <em>decir</em>: así también hay récord cuando pierdes.')
         + '<p class="rp-ok"><b>Sabes que está bien si…</b> al vaciar el tercer muro suena la '
           'música de victoria, dice «¡Has ganado!» con los puntos y se para todo. Y si en una '
           'partida haces más puntos que nunca, antes dice «¡Nuevo récord!».</p>'),

        ('Lo has conseguido si…',
         logros(['Al vaciar el muro cambia el fondo, dice el nivel y sale un muro nuevo.',
                 'En el nivel 2 la pelota va más rápida, en el 3 la pala es más pequeña y el '
                 'fondo hace discoteca al salir cada muro (apartado %d.2).' % A,
                 'Al acabar el nivel 3 ganas, y el récord se guarda y se celebra (apartado %d.3).' % A])),

        ('Retos libres, si te sobra tiempo',
         '<p>No tienen nota: son para seguir jugando con tu Arkanoid.</p>'
         '<ul><li><strong>Superpoderes.</strong> Un objeto nuevo (Star, por ejemplo) que a veces '
         'cae desde el ladrillo que se rompe. Si lo coges con la pala, la pala crece unos segundos. '
         'Pista: <em>ir a Pelota</em>, un <em>repetir hasta que</em> con <em>sumar a y −4</em> y '
         'un mensaje para la pala.</li>'
         '<li><strong>Diseña tu muro.</strong> Que el muro tenga otra forma: una pirámide, un '
         'corazón, una cara… Pista: con un <em>si</em> dentro del <em>repetir 9</em> puedes '
         'decidir en qué sitios se crea clon y en cuáles no.</li></ul>'),
    ],
    extras=False,
    partes=_partes(OBJ3 + ', los corazones y el escenario'),
    nav_extra=guia('ejercicio-de-arkanoid.pdf', 'Arkanoid, material de apoyo'))

for n, h in [(16, s16), (17, s17), (18, s18), (19, s19)]:
    escribir(n, h)


# ================================================================ programas resueltos
LIB = {
    'ball': {'assetId': '3c6241985b581284ec191f9d1deffde8', 'name': 'ball-a', 'bitmapResolution': 1,
             'md5ext': '3c6241985b581284ec191f9d1deffde8.svg', 'dataFormat': 'svg',
             'rotationCenterX': 22, 'rotationCenterY': 22},
    'paddle': {'assetId': '15864fac7d38bb94c1ec3a199de96c26', 'name': 'paddle', 'bitmapResolution': 1,
               'md5ext': '15864fac7d38bb94c1ec3a199de96c26.svg', 'dataFormat': 'svg',
               'rotationCenterX': 44, 'rotationCenterY': 7},
    GRIS: {'assetId': '5021f6b7d166873ef0711c4d4a351912', 'name': GRIS, 'bitmapResolution': 1,
           'md5ext': '5021f6b7d166873ef0711c4d4a351912.svg', 'dataFormat': 'svg',
           'rotationCenterX': 72, 'rotationCenterY': 72},
    AZUL: {'assetId': 'a3b357ea21773bcb3545a227ee877e9a', 'name': AZUL, 'bitmapResolution': 1,
           'md5ext': 'a3b357ea21773bcb3545a227ee877e9a.svg', 'dataFormat': 'svg',
           'rotationCenterX': 72, 'rotationCenterY': 72},
    'heart': {'assetId': 'c77e640f6e023e7ce1e376da0f26e1eb', 'name': 'heart red', 'bitmapResolution': 1,
              'md5ext': 'c77e640f6e023e7ce1e376da0f26e1eb.svg', 'dataFormat': 'svg',
              'rotationCenterX': 65, 'rotationCenterY': 56},
    'Galaxy': {'assetId': '5fab1922f254ae9fd150162c3e392bef', 'name': 'Galaxy', 'bitmapResolution': 2,
               'md5ext': '5fab1922f254ae9fd150162c3e392bef.png', 'dataFormat': 'png',
               'rotationCenterX': 480, 'rotationCenterY': 360},
    'Nebula': {'assetId': '9b5cdbd596da1b6149f56b794b6394f4', 'name': 'Nebula', 'bitmapResolution': 2,
               'md5ext': '9b5cdbd596da1b6149f56b794b6394f4.png', 'dataFormat': 'png',
               'rotationCenterX': 480, 'rotationCenterY': 360},
    'Neon Tunnel': {'assetId': '57d2b13b2f73d3d878c72810c137b0d6', 'name': 'Neon Tunnel',
                    'bitmapResolution': 2, 'md5ext': '57d2b13b2f73d3d878c72810c137b0d6.png',
                    'dataFormat': 'png', 'rotationCenterX': 480, 'rotationCenterY': 360},
}
SON = {
    'Boing': ('53a3c2e27d1fb5fdb14aaf0cb41e7889', 'adpcm', 22050, 7113),
    'Pop': ('83a9787d4cb6f3b7632b4ddfebf74367', '', 44100, 1032),
    'Clang': ('4102d78dc98ae81448b140f35fd73e80', 'adpcm', 22050, 27433),
    'Lose': ('d73eacaf5a905bf864041c7a70937ac4', 'adpcm', 22050, 82297),
    'Win': ('db480f6d5ae6d494dbb76ffb9bd995d5', 'adpcm', 22050, 45721),
    'Video Game 1': ('fc6e9cc9ba13c7e4ebb1af6cd7c90c49', 'adpcm', 22050, 171705),
}


def _son(nombre):
    a, fmt, rate, n = SON[nombre]
    return {'assetId': a, 'name': nombre, 'dataFormat': 'wav', 'format': fmt, 'rate': rate,
            'sampleCount': n, 'md5ext': a + '.wav'}


def _esquema():
    """Disfraces esquemáticos del mismo tamaño que los de la biblioteca (para probar sin red)."""
    from sb3 import svg_costume, _svg, wav_pop
    d = {
        'ball': svg_costume(_svg(44, 44, '<circle cx="22" cy="22" r="21" fill="#FFB000"/>'), 'ball-a', 22, 22),
        'paddle': svg_costume(_svg(89, 15, '<rect width="89" height="15" rx="7" fill="#2EB82E"/>'), 'paddle', 44, 7),
        GRIS: svg_costume(_svg(92, 56, '<rect width="92" height="56" rx="6" fill="#BBB"/>'), GRIS, 46, 28),
        AZUL: svg_costume(_svg(92, 56, '<rect width="92" height="56" rx="6" fill="#29A3E0"/>'), AZUL, 46, 28),
        'heart': svg_costume(_svg(129, 127, '<circle cx="64" cy="63" r="60" fill="#E00"/>'), 'heart red', 64, 63),
    }
    for f, c in (('Galaxy', '#102'), ('Nebula', '#123'), ('Neon Tunnel', '#013')):
        d[f] = svg_costume(_svg(480, 360, '<rect width="480" height="360" fill="%s"/>' % c), f, 240, 180)
    sonidos = {n: wav_pop(n) for n in SON}
    return d, sonidos


def objetos(ses):
    """(nombre, disfraces, sonidos, programas, x, y, tamaño, visible) de cada objeto al acabar `ses`."""
    p3 = (ses, 3)
    pel = [pelota(ses, 3), REBOTA] if ses >= 17 else [pelota(16, 3)]
    if ses >= 19:
        pel.append(VELOC)
    son_pel = ['Boing', 'Pop'] + (['Lose'] if ses >= 18 else []) + (['Win'] if ses >= 19 else [])
    obs = [('Pelota', ['ball'], son_pel, pel, 0, -100, 50, True),
           ('Pala', ['paddle'], [], [PALA] + ([PALA3] if ses >= 19 else []), 0, -140, 100, True),
           ('Ladrillo', [GRIS, AZUL], ['Clang'] if ses >= 17 else [], ladrillo(*p3), -200, 120, 50, False)]
    if ses >= 18:
        for i in (1, 2, 3):
            obs.append(('Corazón%d' % i, ['heart'], [], [corazon(i)], {1: 215, 2: 185, 3: 155}[i], 160, 20, True))
    fondo = [MUSICA] + ([DISCO] if ses >= 19 else [])
    fondos = ['Galaxy'] + (['Nebula', 'Neon Tunnel'] if ses >= 19 else [])
    return obs, fondo, fondos


def construir(ses, esquema=False):
    from sb3 import Compilador
    obs, scr_fondo, fondos = objetos(ses)
    dis, sons = _esquema() if esquema else (None, None)
    variables, broadcasts, assets, targets = {}, {}, {}, []

    def cost(clave):
        if not esquema:
            return dict(LIB[clave])
        c = dis[clave]
        assets[c['md5ext']] = c['_data']
        return {k: v for k, v in c.items() if k != '_data'}

    def sound(n):
        if not esquema:
            return _son(n)
        s = sons[n]
        assets[s['md5ext']] = s['_data']
        return {k: v for k, v in s.items() if k != '_data'}

    def target(nombre, stage, scripts, costumes, sounds, **kw):
        comp = Compilador(variables, broadcasts)
        for i, sc in enumerate(scripts):
            comp.script(copy.deepcopy(sc), x=40 + 460 * (i % 2), y=40 + 420 * (i // 2))
        t = {'isStage': stage, 'name': nombre, 'variables': {}, 'lists': {}, 'broadcasts': {},
             'blocks': comp.blocks, 'comments': {}, 'currentCostume': 0, 'costumes': costumes,
             'sounds': sounds, 'volume': 100, 'layerOrder': len(targets)}
        t.update(kw)
        return t

    stage = target('Stage', True, scr_fondo, [cost(f) for f in fondos], [sound('Video Game 1')],
                   tempo=60, videoTransparency=50, videoState='on', textToSpeechLanguage=None)
    targets.append(stage)
    for nombre, cs, ss, progs, x, y, size, vis in obs:
        targets.append(target(nombre, False, progs, [cost(c) for c in cs], [sound(s) for s in ss],
                              visible=vis, x=x, y=y, size=size, direction=90, draggable=False,
                              rotationStyle='all around' if nombre != 'Pala' else "don't rotate"))
    ini = {'Velocidad': 7, 'Vidas': 3, 'Nivel': 1}
    stage['variables'] = {vid: [n, ini.get(n, 0)] for n, vid in variables.items()}
    stage['broadcasts'] = {bid: n for n, bid in broadcasts.items()}
    pj = {'targets': targets, 'monitors': [], 'extensions': [],
          'meta': {'semver': '3.0.0', 'vm': '1.0.0', 'agent': 'generadores-t1/gen_s16_s19_arkanoid.py'}}
    return pj, assets


def escribir_zip(ruta, pj, assets):
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, 'w', zipfile.ZIP_DEFLATED) as z:
        for nombre, datos in [('project.json', json.dumps(pj, ensure_ascii=False).encode())] + sorted(assets.items()):
            zi = zipfile.ZipInfo(nombre, date_time=(2026, 9, 1, 0, 0, 0))
            zi.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(zi, datos)
    open(ruta, 'wb').write(buf.getvalue())
    return len(buf.getvalue())


if __name__ == '__main__':
    destino = os.path.join(REPO, '_soluciones', 'sb3')
    os.makedirs(destino, exist_ok=True)
    for ses in (16, 17, 18, 19):
        pj, assets = construir(ses)
        nombre = 'S%d-programa-completo.sb3' % ses
        n = escribir_zip(os.path.join(destino, nombre), pj, assets)
        if ses == 17:
            # El archivo de partida de la S18 (materiales/, público) es el mismo resuelto de la S17.
            escribir_zip(os.path.join(REPO, 'trimestres', 't1-scratch', 'materiales', 'arkanoid-s17.sb3'), pj, assets)
        print('  %-28s %6d bytes (disfraces y sonidos de la biblioteca)' % (nombre, n))
    if '--prueba' in sys.argv:
        d = sys.argv[sys.argv.index('--prueba') + 1]
        os.makedirs(d, exist_ok=True)
        for ses in (16, 17, 18, 19):
            pj, assets = construir(ses, esquema=True)
            escribir_zip(os.path.join(d, 'S%d-prueba.sb3' % ses), pj, assets)
        print('  versiones de prueba en', d)
