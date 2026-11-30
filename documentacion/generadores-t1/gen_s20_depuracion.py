# -*- coding: utf-8 -*-
"""Sesión 20 de T1 · Scratch: depuración, con el Arkanoid roto.

Es la última sesión del trimestre (DECISIONES_T1 §43). Antes iba entre el Pong y el proyecto
final, con cinco objetos sueltos; ahora va después del Arkanoid y los cinco fallos están
metidos en un Arkanoid como el de las sesiones 16-19, que el alumnado ya conoce bloque a
bloque. Los cinco son fallos que de verdad se cometen al montarlo.

Los mismos programas que se dibujan en la página se exportan al `.sb3` que se descarga el
alumnado (`materiales/depuracion.sb3`) y a la versión arreglada, que es privada
(`_soluciones/sb3/depuracion-resuelto.sb3`). No hay dos versiones que mantener: si se toca
un programa aquí, cambian la página, el archivo del alumno y el del profesor.

    python3 gen_s20_depuracion.py
"""
import copy
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scratchsvg import op, var, rep, hexa
from plantilla import pagina, caja, claves, pregunta, pista, ojo, logros, tabla
from comun import escribir, T1, REPO

BANDERA = ('hat', 'events', ['al hacer clic en', ('icon', 'bandera')])


def num(v):
    return ('num', str(v))


def si(cond, hijos):
    return ('c', 'control', ['si', cond, 'entonces'], hijos)


def tocando(q):
    return hexa('sensing', '¿tocando', ('drop', q), '?')


TAM = lambda n: ('stack', 'looks', ['fijar tamaño al', num(n), '%'])
NOROT = ('stack', 'motion', ['fijar estilo de rotación a', ('drop', 'no rotar')])
POP = ('stack', 'sound', ['iniciar sonido', ('drop', 'Pop')])
DETENER = ('cap', 'control', ['detener', ('drop', 'todos')])
RATONX = rep('sensing', 'posición x del ratón')
FINP = op('unir', ('txt', 'Fin. Puntos: '), var('Puntos'))
DECIR_FIN = ('stack', 'looks', ['decir', FINP, 'durante', num(2), 'segundos'])
ABAJO = hexa('operators', rep('motion', 'posición en y'), '<', num(-155))
CLONAR = ('stack', 'control', ['crear clon de', ('drop', 'mí mismo')])

# ═══════════════════════════════════════════════════════════════════════════
# El Arkanoid de la S17 (romper ladrillos y puntos), con un fallo en cada uno de cinco sitios.
# ═══════════════════════════════════════════════════════════════════════════

# 1 · La pala usa «mover» en vez de «ir a»: se va de la pantalla.
ROTO1 = [BANDERA, NOROT, ('c', 'control', ['por siempre'], [
    ('stack', 'motion', ['mover', RATONX, 'pasos'])])]
BIEN1 = [BANDERA, NOROT, ('c', 'control', ['por siempre'], [
    ('stack', 'motion', ['ir a x:', RATONX, 'y:', num(-140)])])]


# 2 · Falta volver a la izquierda al acabar cada fila: las filas 2 y 3 se salen por la derecha.
def muro(con_vuelta):
    cuerpo = [('c', 'control', ['repetir', num(9)], [CLONAR, ('stack', 'motion', ['sumar a x', num(50)])])]
    if con_vuelta:
        cuerpo.append(('stack', 'motion', ['dar a x el valor', num(-200)]))
    cuerpo += [('stack', 'motion', ['sumar a y', num(-30)]),
               ('stack', 'looks', ['sumar al efecto', ('drop', 'color'), num(40)])]
    return [BANDERA, ('stack', 'looks', ['esconder']), TAM(50),
            ('stack', 'looks', ['dar al efecto', ('drop', 'color'), 'el valor', num(0)]),
            ('stack', 'motion', ['ir a x:', num(-200), 'y:', num(120)]),
            ('c', 'control', ['repetir', num(3)], cuerpo)]


ROTO2, BIEN2 = muro(False), muro(True)

# 3 · El clon mira una sola vez si le toca la pelota: los ladrillos no se rompen nunca.
ROMPE = [('stack', 'variables', ['sumar a', ('drop', 'Puntos'), num(10)]),
         ('stack', 'events', ['enviar', ('drop', 'rebota')]),
         ('cap', 'control', ['eliminar este clon'])]
ROTO3 = [('hat', 'control', ['al comenzar como clon']), ('stack', 'looks', ['mostrar']),
         si(tocando('Pelota'), copy.deepcopy(ROMPE))]
BIEN3 = [('hat', 'control', ['al comenzar como clon']), ('stack', 'looks', ['mostrar']),
         ('stack', 'control', ['esperar hasta que', tocando('Pelota')])] + copy.deepcopy(ROMPE)


# 4 · Falta «detener todos» al perder: dice «Fin», pero la partida sigue.
# 5 · Falta «dar a Puntos el valor 0»: la puntuación sigue la de la partida anterior.
def pelota(con_fin, con_cero):
    fin = [DECIR_FIN] + ([DETENER] if con_fin else [])
    return ([BANDERA] + ([('stack', 'variables', ['dar a', ('drop', 'Puntos'), 'el valor', num(0)])]
                         if con_cero else [])
            + [TAM(50), ('stack', 'motion', ['ir a x:', num(0), 'y:', num(-100)]),
               ('stack', 'motion', ['apuntar en dirección', num(30)]),
               ('stack', 'control', ['esperar', num(1), 'segundos']),
               ('c', 'control', ['por siempre'], [
                   ('stack', 'motion', ['mover', num(7), 'pasos']),
                   ('stack', 'motion', ['si toca un borde, rebotar']),
                   si(tocando('Pala'), [POP, ('stack', 'motion', ['apuntar en dirección', op(
                       'número aleatorio entre', num(-45), 'y', num(45))]),
                       ('stack', 'motion', ['mover', num(20), 'pasos'])]),
                   si(ABAJO, fin)])])


REBOTA = [('hat', 'events', ['al recibir', ('drop', 'rebota')]), POP,
          ('stack', 'motion', ['apuntar en dirección', op(num(180), '-', rep('motion', 'dirección'))])]

# (nombre, objeto, qué debería hacer, qué hace, roto, arreglado, ancho)
SOSPECHOSOS = [
    ('La pala que se escapa', 'Pala',
     'La pala sigue al ratón por abajo, siempre a la misma altura.',
     'Al pulsar la bandera, la pala sale disparada y se pega a un borde. Mover el ratón casi no '
     'sirve de nada.',
     ROTO1, BIEN1, 330),
    ('El muro torcido', 'Ladrillo',
     'Salen tres filas de nueve ladrillos, una debajo de otra.',
     'La fila de arriba sale bien, pero las otras dos se amontonan en el borde derecho: parece '
     'que hay un ladrillo suelto en cada fila.',
     ROTO2, BIEN2, 400),
    ('Los ladrillos de piedra', 'Ladrillo (el programa de los clones)',
     'Cuando la pelota toca un ladrillo, suma 10 puntos, rebota y el ladrillo desaparece.',
     'La pelota atraviesa los ladrillos como si no estuvieran. No se rompe ninguno.',
     ROTO3, BIEN3, 360),
    ('El final que no acaba', 'Pelota (el final del por siempre)',
     'Si la pelota se escapa por abajo, dice los puntos y se para todo.',
     'Dice «Fin. Puntos: …», pero la pala se sigue moviendo, los ladrillos siguen ahí y la '
     'pelota sigue por debajo de la pantalla.',
     pelota(False, True), pelota(True, True), 460),
    ('El marcador con memoria', 'Pelota (el principio)',
     'Cada partida empieza con 0 puntos.',
     'Juega una partida y rompe algún ladrillo. Pulsa la bandera otra vez: los puntos siguen donde '
     'los dejaste y se suman a los nuevos.',
     pelota(True, False), pelota(True, True), 460),
]

# ═══════════════════════════════════════════════════════════════════════════
# La página
# ═══════════════════════════════════════════════════════════════════════════
ARCHIVO = 'depuracion.sb3'
RUTA_MATERIAL = os.path.join(T1, 'materiales', ARCHIVO)


def ficha(i, datos):
    nombre, objeto, deberia, ves, roto, _bien, ancho = datos
    return (
        '<div style="margin:20px 0 26px;padding-left:16px;'
        'border-left:3px solid var(--bd,#E2E8F0)">'
        '<h3 style="margin:0 0 6px;font-size:1.05rem">%d · %s</h3>'
        '<p><strong>Dónde:</strong> objeto %s.</p>'
        '<p><strong>Lo que debería hacer:</strong> %s</p>'
        '<p><strong>Lo que hace:</strong> %s</p>'
        '%s</div>'
        % (i, nombre, objeto, deberia, ves,
           caja(roto, 'Programa del objeto %s, con un fallo' % objeto, ancho=ancho)))


s20 = pagina(
    20, 'Depuración: encuentra el fallo',
    'Sesión 20 de Scratch, la última del trimestre: un Arkanoid con cinco fallos, uno en cada '
    'sitio, y el método para encontrarlos sin tocar bloques al azar. CyR 1º ESO.',
    'un Arkanoid arreglado y, sobre todo, <strong>un método</strong> para cuando el que falle '
    'sea un programa tuyo.',
    [
        ('Hoy no montas: arreglas',
         '<p>En las cuatro sesiones anteriores has montado un Arkanoid. Hoy te doy uno '
         '<strong>hecho</strong> que tiene cinco fallos. Ninguno da error ni se pone rojo: el '
         'juego arranca, hace cosas… y no hace lo que debería. Son fallos que se cometen de '
         'verdad al montarlo; alguno, a lo mejor, lo tuviste tú.</p>'
         '<p>La tentación, cuando algo no va, es cambiar bloques a ver si suena la flauta. '
         'Casi nunca sale, y de paso rompes lo que sí funcionaba. Se hace al revés:</p>' +
         claves([
             ('1. Mira lo que hace, no lo que querías que hiciera',
              'Descríbelo en voz alta: «la pelota atraviesa los ladrillos». Media depuración es '
              'darse cuenta de qué está pasando de verdad.'),
             ('2. Busca el programa culpable',
              'Si falla la pala, el fallo está en el programa de la pala. Compáralo con el que '
              'montaste en tu Arkanoid: la página de cada sesión lo tiene dibujado.'),
             ('3. Cambia una cosa cada vez',
              'Una, y pruebas. Si cambias tres a la vez y funciona, no sabrás cuál era — y si '
              'sigue fallando, tampoco.'),
         ])),

        ('Descarga el Arkanoid roto',
         '<p>El Arkanoid con los cinco fallos está en un proyecto de Scratch que tienes que '
         'descargar:</p>'
         '<p style="text-align:center;margin:16px 0"><a class="bc" href="../materiales/%s" download>'
         '<span class="bi">📥</span><span class="bk">depuracion.sb3</span>'
         '<span class="bn">Un Arkanoid con cinco fallos</span></a></p>'
         '<p>Para abrirlo en Scratch: <strong>Archivo → Cargar desde tu ordenador</strong>, y '
         'eliges el archivo que te acabas de descargar.</p>' % ARCHIVO +
         ojo('Lo que tengas abierto se pierde',
             '<p>Al cargar un proyecto, Scratch <strong>sustituye</strong> lo que hubiera en la '
             'pestaña. Si tenías algo tuyo sin descargar, descárgalo antes.</p>') +
         '<p>Arréglalos <strong>en orden</strong>, del 1 al 5: con la pala escapándose no hay '
         'manera de comprobar los ladrillos, y sin ladrillos que se rompan no se ve el fallo del '
         'marcador.</p>'),

        ('Los cinco fallos',
         '<p>De cada uno te digo dónde está, qué debería hacer y qué hace. Lo que falta es el '
         'porqué.</p>' +
         ''.join(ficha(i + 1, d) for i, d in enumerate(SOSPECHOSOS))),

        ('Comprueba que lo has entendido',
         pregunta('1', 'Un personaje tuyo debería avisar cuando toca al enemigo, y no avisa '
                       'nunca. El bloque <em>si …  entonces</em> está puesto y la condición es '
                       'la correcta. ¿Qué miras primero?',
                  [('otro', 'Cambio el bloque de decir por uno de sonido, por si acaso',
                    'No: eso es cambiar cosas a ver si suena la flauta. Además, si el aviso no '
                    'llega a ejecutarse, dará igual que sea un decir o un sonido.'),
                   ('dentro', 'Si ese <em>si</em> está dentro de un <em>por siempre</em> o '
                    'suelto debajo de la bandera',
                    'Correcto. Un <em>si</em> suelto se comprueba <strong>una sola vez</strong>, '
                    'en el instante en que arranca el programa; si en ese momento no se tocaban, '
                    'no vuelve a mirarse nunca más. Para vigilar algo hay que preguntarlo una y '
                    'otra vez: meterlo en un bucle o usar <em>esperar hasta que</em>.'),
                   ('borrar', 'Borro el programa y lo monto otra vez desde el principio',
                    'Es lo último, no lo primero: tardas mucho y lo más probable es que vuelvas '
                    'a cometer el mismo fallo, porque no habrás llegado a saber cuál era.')],
                  'dentro')),

        ('Tu actividad',
         '<p><strong>Arregla los cinco.</strong> Uno por uno: lo pruebas, averiguas qué le pasa, '
         'lo corriges y lo vuelves a probar hasta que haga lo que promete la ficha.</p>'
         '<p>Y apunta lo que has hecho. Por cada fallo, <strong>una línea</strong>: qué le '
         'pasaba y qué bloque tocaste. Eso es lo que se entrega junto al proyecto, y es lo que '
         'de verdad demuestra que lo has entendido.</p>' +
         tabla(['Fallo', 'Qué le pasaba', 'Qué hice'],
               [['%d · %s' % (i + 1, d[0]), '…', '…'] for i, d in enumerate(SOSPECHOSOS)]) +
         pista('¿Te has atascado? Abre las pistas',
               '<p>No son las soluciones: son el sitio donde mirar.</p>'
               '<ul>'
               '<li><strong>1</strong> — ¿qué bloque de Movimiento lleva un objeto a un sitio '
               'concreto, y cuál lo empuja desde donde está?</li>'
               '<li><strong>2</strong> — al acabar la primera fila, ¿dónde está el ladrillo '
               'original? ¿Qué x tiene cuando empieza la segunda?</li>'
               '<li><strong>3</strong> — ¿cuántas veces mira el clon si le toca la pelota?</li>'
               '<li><strong>4</strong> — compara ese <em>si</em> con el del Pong de la sesión 14. '
               'Falta un bloque.</li>'
               '<li><strong>5</strong> — no falla al sumar, falla al empezar. ¿Qué vale '
               '<em>Puntos</em> justo antes de romper el primer ladrillo?</li>'
               '</ul>')),

        ('Lo has conseguido si…',
         logros(['Los cinco fallos están arreglados y el Arkanoid se juega como el tuyo de la '
                 'sesión 17.',
                 'Tienes escrita una línea por fallo: qué le pasaba y qué tocaste.',
                 'Sabrías explicarle a un compañero la diferencia entre un <em>si</em> suelto y '
                 'un <em>esperar hasta que</em>.'])),
    ],
    entrega='<ol>'
            '<li><strong>Archivo → Guardar en tu ordenador.</strong> Se descarga un '
            '<code>.sb3</code> a tu carpeta <strong>Descargas</strong>.</li>'
            '<li>Cámbiale el nombre a <strong>Sesion20_TuNombre.sb3</strong>.</li>'
            '<li>Súbelo a la tarea de <strong>Moodle</strong> de la sesión 20, junto con las '
            '<strong>cinco líneas</strong> de la tabla: qué le pasaba a cada uno y qué '
            'tocaste.</li></ol>')

escribir(20, s20)


# ═══════════════════════════════════════════════════════════════════════════
# Los dos .sb3: el del alumnado (roto) y el del profesor (arreglado)
# ═══════════════════════════════════════════════════════════════════════════
def construir(arreglado):
    """El Arkanoid de la S17 con los cinco fallos (o arreglado). Disfraces, fondo y sonidos son
    los de la biblioteca de Scratch: el .sb3 lleva sólo el project.json y el editor en línea los
    descarga al abrirlo, como los programas resueltos de S16-S19."""
    import gen_s16_s19_arkanoid as ark
    from sb3 import Compilador
    r = [d[5 if arreglado else 4] for d in SOSPECHOSOS]
    # La pelota tiene dos fallos (4 y 5) en el mismo programa: en la versión rota van los dos.
    pel = pelota(True, True) if arreglado else pelota(False, False)
    obs = [('Pelota', [ark.LIB['ball']], [ark._son('Pop')], [pel, REBOTA], 0, -100, 50, True),
           ('Pala', [ark.LIB['paddle']], [], [r[0]], 0, -140, 100, True),
           ('Ladrillo', [ark.LIB[ark.AZUL]], [], [r[1], r[2]], -200, 120, 50, False)]
    variables, broadcasts, targets = {}, {}, []

    def target(nombre, stage, scripts, costumes, sounds, **kw):
        comp = Compilador(variables, broadcasts)
        for i, sc in enumerate(scripts):
            comp.script(copy.deepcopy(sc), x=40 + 460 * (i % 2), y=40 + 420 * (i // 2))
        t = {'isStage': stage, 'name': nombre, 'variables': {}, 'lists': {}, 'broadcasts': {},
             'blocks': comp.blocks, 'comments': {}, 'currentCostume': 0, 'costumes': costumes,
             'sounds': sounds, 'volume': 100, 'layerOrder': len(targets)}
        t.update(kw)
        return t

    stage = target('Stage', True, [], [dict(ark.LIB['Galaxy'])], [], tempo=60,
                   videoTransparency=50, videoState='on', textToSpeechLanguage=None)
    targets.append(stage)
    for nombre, cs, ss, progs, x, y, size, vis in obs:
        targets.append(target(nombre, False, progs, [dict(c) for c in cs], ss, visible=vis, x=x,
                              y=y, size=size, direction=90, draggable=False,
                              rotationStyle='all around'))
    stage['variables'] = {vid: [n, 0] for n, vid in variables.items()}
    stage['broadcasts'] = {bid: n for n, bid in broadcasts.items()}
    return {'targets': targets, 'monitors': [], 'extensions': [],
            'meta': {'semver': '3.0.0', 'vm': '1.0.0', 'agent': 'generadores-t1/gen_s20_depuracion.py'}}


if __name__ == '__main__':
    os.makedirs(os.path.dirname(RUTA_MATERIAL), exist_ok=True)
    import gen_s16_s19_arkanoid as ark
    n = ark.escribir_zip(RUTA_MATERIAL, construir(False), {})
    print('  %-26s %6d bytes · el que se descarga el alumnado' % (ARCHIVO, n))

    destino = os.path.join(REPO, '_soluciones', 'sb3')
    os.makedirs(destino, exist_ok=True)
    n = ark.escribir_zip(os.path.join(destino, 'depuracion-resuelto.sb3'), construir(True), {})
    print('  %-26s %6d bytes · privado, con los cinco arreglados'
          % ('depuracion-resuelto.sb3', n))
