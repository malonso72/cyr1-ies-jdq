# -*- coding: utf-8 -*-
"""Los juegos de ampliación de T1 · Scratch (carpeta juegos/).

Space Invaders y Esquivar lo que cae fueron dos de las tres bases del proyecto final
hasta DECISIONES_T1 §43; desde entonces el proyecto final es el Arkanoid de S16-S19 para
todos y estos dos quedan como juegos guiados para seguir por cuenta propia. Se montan
con bloques que ya se han enseñado en S01-S15. Ninguno de extensión.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scratchsvg import op, var, rep, hexa, tecla
from plantilla import (pagina_juego, caja, dos_cajas, pasos, pregunta, pista,
                       ojo, logros, tabla)
from comun import escribir_juego

BANDERA = ('hat', 'events', ['al hacer clic en', ('icon', 'bandera')])
POSX = rep('motion', 'posición en x')
POSY = rep('motion', 'posición en y')
RATONX = rep('sensing', 'posición x del ratón')


def si(cond, hijos):
    return ('c', 'control', ['si', cond, 'entonces'], hijos)


def tocando(quien):
    return hexa('sensing', '¿tocando', ('drop', quien), '?')


def azar(a, b):
    return op('número aleatorio entre', ('num', a), 'y', ('num', b))


AVISO_GUIA = ('Consulta. Está hecha con Scratch 2: varios bloques no se llaman así')

REUTILIZA = ('<p>Nada de esto es nuevo. Cada pieza sale de una sesión que ya has hecho, '
             'y por eso lo puedes montar por tu cuenta:</p>')

OJO_DUPLICAR = (
    '<p>Cuando duplicas un objeto, <strong>se copia también su código</strong>. Eso es lo '
    'bueno: no tienes que escribirlo otra vez. Y es lo malo: todas las copias nacen con las '
    '<strong>mismas coordenadas</strong> y se colocan una encima de otra.</p>'
    '<p style="margin-bottom:0">Después de duplicar hay que entrar en cada copia y cambiarle '
    'su <em>ir a x: y:</em>. Es el trabajo más aburrido del juego y el que más se olvida.</p>')


# El Arkanoid ya no está aquí: desde DECISIONES_T1 §43 es el proyecto final de todos (S16-S19).



# ============================================================ B · SPACE INVADERS
B_NAVE = [
    BANDERA,
    ('stack', 'looks', ['fijar tamaño al', ('num', '50'), '%']),
    ('stack', 'variables', ['dar a', ('drop', 'Puntos'), 'el valor', ('num', '0')]),
    ('stack', 'motion', ['ir a x:', ('num', '0'), 'y:', ('num', '-150')]),
    ('c', 'control', ['por siempre'], [
        si(tecla('flecha derecha'), [('stack', 'motion', ['sumar a x', ('num', '5')])]),
        si(tecla('flecha izquierda'), [('stack', 'motion', ['sumar a x', ('num', '-5')])]),
        ('stack', 'variables', ['dar a', ('drop', 'NaveX'), 'el valor', POSX]),
        si(tecla('espacio'), [
            ('stack', 'events', ['enviar', ('drop', 'disparo')]),
            ('stack', 'control', ['esperar', ('num', '0.4'), 'segundos'])]),
    ]),
]
B_RELOJ = [
    BANDERA,
    ('stack', 'variables', ['dar a', ('drop', 'Tiempo'), 'el valor', ('num', '60')]),
    ('c', 'control', ['repetir hasta que',
                      hexa('operators', var('Tiempo'), '=', ('num', '0'))], [
        ('stack', 'control', ['esperar', ('num', '1'), 'segundos']),
        ('stack', 'variables', ['sumar a', ('drop', 'Tiempo'), ('num', '-1')]),
    ]),
    ('stack', 'looks', ['decir', ('txt', 'Se acabó el tiempo'), 'durante', ('num', '3'),
                        'segundos']),
    ('cap', 'control', ['detener', ('drop', 'todos')]),
]
B_GANAR = [
    BANDERA,
    ('stack', 'control', ['esperar hasta que',
                          hexa('operators', var('Puntos'), '=', ('num', '8'))]),
    ('stack', 'looks', ['decir', ('txt', '¡Los has echado a todos!'), 'durante', ('num', '3'),
                        'segundos']),
    ('cap', 'control', ['detener', ('drop', 'todos')]),
]
B_BALA_INI = [
    BANDERA,
    ('stack', 'looks', ['esconder']),
]
B_BALA = [
    ('hat', 'events', ['al recibir', ('drop', 'disparo')]),
    ('stack', 'motion', ['ir a x:', var('NaveX'), 'y:', ('num', '-130')]),
    ('stack', 'looks', ['mostrar']),
    ('c', 'control', ['repetir hasta que',
                      hexa('operators', POSY, '>', ('num', '160'))], [
        ('stack', 'motion', ['sumar a y', ('num', '12')]),
    ]),
    ('stack', 'looks', ['esconder']),
]
B_MARCIANO = [
    BANDERA,
    ('stack', 'looks', ['fijar tamaño al', ('num', '60'), '%']),
    ('stack', 'motion', ['ir a x:', ('num', '-150'), 'y:', ('num', '120')]),
    ('stack', 'looks', ['mostrar']),
    ('c', 'control', ['por siempre'], [
        si(tocando('Bala'), [
            ('stack', 'sound', ['iniciar sonido', ('drop', 'Pop')]),
            ('stack', 'variables', ['sumar a', ('drop', 'Puntos'), ('num', '1')]),
            ('stack', 'looks', ['esconder'])]),
    ]),
]
B_VAIVEN = [
    BANDERA,
    ('c', 'control', ['por siempre'], [
        ('c', 'control', ['repetir', ('num', '40')],
         [('stack', 'motion', ['sumar a x', ('num', '3')])]),
        ('c', 'control', ['repetir', ('num', '40')],
         [('stack', 'motion', ['sumar a x', ('num', '-3')])]),
    ]),
]

space = pagina_juego(
    'space-invaders', 'Space Invaders', 'B',
    'Space Invaders en Scratch 3, juego guiado para seguir por tu cuenta. Nave, bala y una '
    'fila de marcianos, sin clones. CyR 1º ESO.',
    'una nave que dispara y una fila de marcianos que se te escapa de un lado a otro. Tienes un '
    'minuto para echarlos a todos.',
    [
        ('La idea, y la pieza nueva',
         '<p>Es un juego largo, pero no por los bloques: son los mismos de siempre. '
         'Lo que tiene de más son <strong>objetos</strong>: nave, bala y marciano.</p>'
         '<p>Y trae una idea que no has usado todavía, aunque sepas hacerla: <strong>una variable '
         'como recado entre dos objetos</strong>. La bala tiene que salir de donde esté la nave, '
         'pero un objeto no puede mirar dónde está otro. Así que la nave va apuntando su posición '
         'en una variable, <code>NaveX</code>, y la bala la lee cuando sale.</p>' + REUTILIZA +
         tabla(['Pieza', 'De dónde sale'], [
             ['Moverse con las flechas', 'S05'],
             ['Avisar con un mensaje de que has disparado', 'S11'],
             ['Guardar un dato en una variable para usarlo luego', 'S08'],
             ['Subir la bala hasta arriba', 'S12 · <em>sumar a y</em>'],
             ['El marciano que se esconde al tocarlo', 'S13 · <em>esconder</em>'],
             ['La cuenta atrás', 'S13'],
             ['El vaivén de la fila', 'S03 · <em>repetir</em>'],
         ])),

        ('Los tres objetos',
         '<h3 style="margin:18px 0 2px;font-size:1.02rem;color:#1B4F8A">Nave · moverse y disparar</h3>'
         + caja(B_NAVE, 'Programa de la nave: colocarse abajo con el marcador a 0 y, por siempre, '
                        'moverse con las flechas, guardar su posición en x en la variable NaveX y, si '
                        'se pulsa espacio, enviar el mensaje disparo y esperar 0.4 segundos',
                pie='La <strong>espera de 0.4 segundos</strong> es lo que impide disparar cien '
                    'veces por segundo. Súbela o bájala hasta que el juego te guste.') +
         '<h3 style="margin:18px 0 2px;font-size:1.02rem;color:#1B4F8A">Nave · el reloj y la victoria</h3>'
         + dos_cajas(('Se acaba el tiempo', B_RELOJ,
                      'Al hacer clic en la bandera, poner Tiempo a 60 y repetir hasta que sea 0 '
                      'esperando un segundo y restando uno; después decir Se acabó el tiempo y '
                      'detener todos'),
                     ('Los has echado a todos', B_GANAR,
                      'Al hacer clic en la bandera, esperar hasta que Puntos sea 8, decir ¡Los has '
                      'echado a todos! durante 3 segundos y detener todos')) +
         '<h3 style="margin:18px 0 2px;font-size:1.02rem;color:#1B4F8A">Bala</h3>'
         + dos_cajas(('Al arrancar', B_BALA_INI,
                      'Al hacer clic en la bandera, esconder la bala'),
                     ('Al disparar', B_BALA,
                      'Al recibir el mensaje disparo, ir a la x que dice NaveX con y menos 130, '
                      'mostrarse, subir de 12 en 12 hasta pasar de 160 y esconderse')) +
         '<p>Fíjate en el <em>ir a x: (NaveX)</em>. Ahí es donde el recado que escribe la nave se '
         'convierte en el sitio del que sale el disparo. Si te olvidas de ese bloque, la bala '
         'saldrá siempre del mismo punto.</p>'
         '<h3 style="margin:18px 0 2px;font-size:1.02rem;color:#1B4F8A">Marciano</h3>'
         + dos_cajas(('Que le den', B_MARCIANO,
                      'Al hacer clic en la bandera, colocarse, mostrarse y, por siempre, si está '
                      'tocando la Bala iniciar sonido Pop, sumar 1 a Puntos y esconderse'),
                     ('El vaivén', B_VAIVEN,
                      'Al hacer clic en la bandera, por siempre repetir 40 veces sumar a x 3 '
                      'y repetir 40 veces sumar a x menos 3')) +
         '<p>Un marciano escondido <strong>no toca nada</strong>: por eso, una vez le das, deja de '
         'sumar puntos solo, sin tener que pararle el programa.</p>'
         '<p>Cuando el primero funcione, <strong>duplícalo hasta tener ocho</strong> y cámbiale a '
         'cada uno la <code>x</code> del <em>ir a</em>: −150, −100, −50, 0, 50, 100, 150 y 200. '
         'Si quieres dos filas, cambia también la <code>y</code>.</p>'),

        ('Comprueba que lo has entendido',
         pregunta('1', 'La bala sube bien, pero <strong>sale siempre del centro</strong> de la '
                       'pantalla en vez de salir de la nave. ¿Qué falta?',
                  [('flechas', 'Ponerle a la bala los mismos bloques de las flechas que tiene la nave',
                    'Así la bala seguiría a la nave <em>todo el rato</em>, incluso mientras sube. '
                    'Funcionaría a medias y sería más lío que la variable.'),
                   ('variable', 'Que la nave vaya guardando su posición en NaveX y que la bala la '
                    'use en su ir a x:',
                    'Correcto. Un objeto <b>no puede mirar dónde está otro</b>. La variable es el '
                    'recado: la nave la escribe en cada vuelta de su bucle, la bala la lee al '
                    'salir.'),
                   ('mensaje', 'Meter la posición dentro del mensaje disparo',
                    'Los mensajes de Scratch <b>no llevan datos</b>: sólo avisan de que ha pasado '
                    'algo. Justo por eso hace falta la variable.')],
                  'variable')),

        ('Para mejorarlo',
         '<p>Cuando lo tengas funcionando, hazlo tuyo. Elige de esta lista o inventa:</p>' +
         tabla(['Idea', 'Qué tienes que tocar'], [
             ['Dos filas de marcianos',
              'Duplicar y cambiar la <code>y</code>. <strong>Y el 8</strong> del <em>esperar hasta que</em>'],
             ['Que los marcianos bajen un poco en cada vaivén',
              'Un <em>sumar a y (−10)</em> entre los dos <em>repetir</em>'],
             ['Marcianos de distinto color que valen distinto',
              'Un disfraz por color y otro número en el <em>sumar a (Puntos)</em>'],
             ['Que ellos también disparen',
              'Otro objeto bala, con <em>al recibir</em> y un mensaje que envíe el marciano'],
             ['Un escudo que aguante tres impactos',
              'Variable <code>Escudo</code> y <em>sumar a (Escudo) (−1)</em>'],
             ['Pantalla de inicio con el título',
              'Un fondo más y <em>cambiar fondo a</em>'],
         ])),

        ('Lo has conseguido si…',
         logros(['La nave se mueve con las flechas y no se sale de la pantalla.',
                 'La bala sale <strong>de la nave</strong>, no del centro.',
                 'No puedes disparar cien veces por segundo.',
                 'Cada marciano tocado desaparece y suma exactamente un punto.',
                 'La partida termina de las dos maneras: por tiempo y por ganar.',
                 'Tres partidas seguidas empiezan exactamente igual.',
                 'Tiene algo tuyo que no está en esta página.'])),
    ],
    guia='ejercicio-space-invaders.pdf', guia_nota=AVISO_GUIA)
escribir_juego('space-invaders', space)


# ============================================================ C · ESQUIVAR LO QUE CAE
C_JUGADOR = [
    BANDERA,
    ('stack', 'looks', ['fijar tamaño al', ('num', '40'), '%']),
    ('stack', 'variables', ['dar a', ('drop', 'Vidas'), 'el valor', ('num', '3')]),
    ('stack', 'variables', ['dar a', ('drop', 'Puntos'), 'el valor', ('num', '0')]),
    ('stack', 'motion', ['ir a x:', ('num', '0'), 'y:', ('num', '-140')]),
    ('c', 'control', ['por siempre'], [
        si(tecla('flecha derecha'), [('stack', 'motion', ['sumar a x', ('num', '6')])]),
        si(tecla('flecha izquierda'), [('stack', 'motion', ['sumar a x', ('num', '-6')])]),
    ]),
]
C_RELOJ = [
    BANDERA,
    ('c', 'control', ['por siempre'], [
        ('stack', 'control', ['esperar', ('num', '1'), 'segundos']),
        ('stack', 'variables', ['sumar a', ('drop', 'Puntos'), ('num', '1')]),
    ]),
]
C_FIN = [
    BANDERA,
    ('stack', 'control', ['esperar hasta que',
                          hexa('operators', var('Vidas'), '=', ('num', '0'))]),
    ('stack', 'looks', ['decir', op('unir', ('txt', 'Fin. Puntos: '), var('Puntos')),
                        'durante', ('num', '3'), 'segundos']),
    ('cap', 'control', ['detener', ('drop', 'todos')]),
]
C_PIEDRA = [
    BANDERA,
    ('stack', 'looks', ['fijar tamaño al', ('num', '40'), '%']),
    ('c', 'control', ['por siempre'], [
        ('stack', 'looks', ['mostrar']),
        ('stack', 'motion', ['ir a x:', azar('-200', '200'), 'y:', ('num', '160')]),
        ('c', 'control', ['repetir hasta que',
                          hexa('operators', POSY, '<', ('num', '-150'))], [
            ('stack', 'motion', ['sumar a y', ('num', '-8')]),
            si(tocando('Jugador'), [
                ('stack', 'sound', ['iniciar sonido', ('drop', 'Pop')]),
                ('stack', 'variables', ['sumar a', ('drop', 'Vidas'), ('num', '-1')]),
                ('stack', 'looks', ['esconder']),
                ('stack', 'motion', ['ir a x:', ('num', '0'), 'y:', ('num', '-160')])]),
        ]),
    ]),
]
C_MAL = [
    ('stack', 'variables', ['dar a', ('drop', 'Vidas'), 'el valor', ('num', '-1')]),
]

esquivar = pagina_juego(
    'esquivar', 'Esquivar lo que cae', 'C',
    'Esquivar lo que cae, en Scratch 3, juego guiado para seguir por tu cuenta. Tres vidas, '
    'un marcador que sube solo y cosas que caen. CyR 1º ESO.',
    'aguantar lo máximo posible debajo de una lluvia de cosas que caen. Tres vidas, y un punto '
    'por cada segundo que sobrevives.',
    [
        ('Un juego corto',
         '<p>Dos objetos y cuatro programas, y <strong>se monta entero con cosas que ya has '
         'hecho</strong>.</p>' + REUTILIZA +
         tabla(['Pieza', 'De dónde sale'], [
             ['Moverse con las flechas', 'S05'],
             ['Aparecer arriba en un sitio al azar', 'S13 · <em>ir a posición aleatoria</em>'],
             ['Caer hasta abajo', 'S12 · <em>sumar a y</em>'],
             ['Chocar y perder una vida', 'S15 · <em>Vidas</em>'],
             ['Esconderse y volver a salir', 'S13 · <em>esconder</em> y <em>mostrar</em>'],
             ['Marcador y fin de partida', 'S14 y S15'],
         ])),

        ('Los dos objetos',
         '<p>Necesitas un <strong>Jugador</strong> —el que esquiva— y una <strong>Piedra</strong>, '
         'que luego duplicarás.</p>'
         '<h3 style="margin:18px 0 2px;font-size:1.02rem;color:#1B4F8A">Jugador · moverse</h3>'
         + caja(C_JUGADOR, 'Programa del jugador: colocarse abajo con tres vidas y el marcador a '
                           'cero y, por siempre, moverse a derecha e izquierda con las flechas') +
         '<h3 style="margin:18px 0 2px;font-size:1.02rem;color:#1B4F8A">Jugador · dos programas más</h3>'
         + dos_cajas(('Un punto por segundo', C_RELOJ,
                      'Al hacer clic en la bandera, por siempre esperar un segundo y sumar un '
                      'punto'),
                     ('Cuando te quedas sin vidas', C_FIN,
                      'Al hacer clic en la bandera, esperar hasta que Vidas sea 0, decir Fin con '
                      'los puntos durante 3 segundos y detener todos')) +
         '<p>El marcador de este juego <strong>no lo sube acertar: lo sube aguantar</strong>. '
         'Cuanto más tardas en perder las tres vidas, más puntos.</p>'
         '<h3 style="margin:18px 0 2px;font-size:1.02rem;color:#1B4F8A">Piedra</h3>'
         + caja(C_PIEDRA, 'Programa de la piedra: por siempre mostrarse, ir a una x al azar arriba '
                          'del todo y bajar de 8 en 8 hasta pasar de menos 150; si por el camino '
                          'toca al Jugador, sonar, restar una vida, esconderse y bajar del todo',
                pie='Cuando la piedra sale por abajo —o te da—, el <em>por siempre</em> la devuelve '
                    'arriba, a otro sitio al azar. Así una sola piedra cae una y otra vez.') +
         '<p>Cuando funcione, <strong>duplícala dos o tres veces</strong>. No hace falta cambiarles '
         'nada: cada copia sortea su propia <code>x</code>. Con más de cuatro o cinco, el juego se '
         'vuelve imposible.</p>'),

        ('Comprueba que lo has entendido',
         pregunta('1', 'Quieres que chocar quite <strong>una</strong> vida. ¿Cuál de estos bloques '
                       'lo hace?' +
                  '<div style="margin:10px 0">' +
                  caja(C_MAL, 'Bloque dar a Vidas el valor menos 1', ancho=330,
                       fondo='#FFFDF4') +
                  '</div>¿Ese, u otro?',
                  [('dar', 'Ese mismo: dar a (Vidas) el valor (−1)',
                    'No. Ese <b>machaca</b> el marcador: te pone las vidas en −1 a la primera, '
                    'sin pasar por 2 y por 1. Es el fallo de la sesión 9 otra vez.'),
                   ('sumar', 'Otro: sumar a (Vidas) (−1)',
                    'Correcto. <b>sumar a</b> también resta, si le pones un número negativo. No '
                    'existe ningún bloque «restar a»: es el mismo con el signo cambiado.'),
                   ('restar', 'Otro: restar a (Vidas) (1)',
                    'Ese bloque no existe en la paleta. Búscalo en Variables y verás que sólo '
                    'están <em>dar a … el valor</em> y <em>sumar a …</em>')],
                  'sumar')),

        ('Para mejorarlo',
         '<p>El juego base se monta en una sesión. Después, hazlo tuyo: elige de la lista o '
         'inventa:</p>' +
         tabla(['Idea', 'Qué tienes que tocar'], [
             ['Monedas que en vez de quitar, suman',
              'Duplicar la piedra, cambiarle el disfraz y poner <em>sumar a (Puntos) (5)</em>'],
             ['Que caigan más rápido cuanto más aguantas',
              '<em>sumar a y (−8 − Puntos / 10)</em>, como la velocidad del Pong en la S15'],
             ['Un escudo que aguante un golpe',
              'Variable <code>Escudo</code>: si vale 1, en vez de quitar vida se gasta el escudo'],
             ['Que el jugador también salte',
              'Dos condicionales más con <em>sumar a y</em> y las flechas arriba y abajo'],
             ['Aviso visual al perder una vida',
              'Un <em>cambiar disfraz a</em> del jugador, o un <em>decir (¡Ay!)</em>'],
             ['Meteoritos, gotas de lluvia, exámenes, calcetines…',
              'Sólo los disfraces y el fondo. El código es el mismo'],
         ])),

        ('Lo has conseguido si…',
         logros(['El jugador se mueve con las flechas y las piedras caen desde arriba.',
                 'Chocar quita <strong>una</strong> vida, no todas.',
                 'La misma piedra vuelve a salir arriba después de caer.',
                 'El marcador sube solo mientras aguantas.',
                 'Al llegar a 0 vidas, la partida termina y dice la puntuación.',
                 'Tres partidas seguidas empiezan exactamente igual.',
                 'Tiene algo tuyo que no está en esta página.'])),
    ])
escribir_juego('esquivar', esquivar)


# ============================================================ índice de juegos
# Se regenera entero: cambia de ser una lista de juegos sueltos a ser la página
# donde se elige el proyecto final.
SEGUIR = [
    ('space-invaders', '\U0001F47E', 'Space Invaders',
     'Una nave que dispara y una fila de marcianos. Largo, y con muchos objetos.'),
    ('esquivar', '☄️', 'Esquivar lo que cae',
     'Aguanta debajo de una lluvia de cosas, con tres vidas. Corto: lo montas en una sesión.'),
]

YA_HECHOS = [
    ('carreras', '\U0001F3CE️', 'Juego de carreras', 'S10'),
    ('pong', '\U0001F3D3', 'Pong', 'S14 y S15'),
]
# El Arkanoid se hace en S16-S19: su tarjeta lleva a la S16, no a una página de juegos.
ARKANOID = ('../sesiones/s16.html', '\U0001F9F1', 'Arkanoid',
            'Es el proyecto final, de la <strong>S16</strong> a la <strong>S19</strong>')

AMPLIACION = [
    ('tres-en-raya', '❌', 'Tres en raya', 'Turnos y lógica. La guía monta el tablero pero '
     'no llega a comprobar quién gana: esa parte te toca a ti'),
    ('naves', '\U0001F680', 'Juegos de naves', 'Acción y disparos. Usa clones, que no se ven en '
     'ninguna sesión'),
    ('bomb-jack', '\U0001F4A3', 'Bomb Jack', 'Plataformas y coleccionables. El más largo de todos'),
    ('carrera-autos', '\U0001F697', 'Carrera de autos', 'Otra versión de la carrera de la S10'),
    ('cumpleanos-feliz', '\U0001F3B5', 'Cumpleaños feliz', 'Música y secuencias. Hay que añadir '
     'la extensión Música, que no está en la paleta'),
]


def _tarjeta(href, icono, clave, nota):
    return ('<a href="%s" class="bc">\n<span class="bi">%s</span><span class="bk">%s</span>\n'
            '<span class="bn">%s</span></a>' % (href, icono, clave, nota))


INDICE = '''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="theme-color" content="#FF8C1A">
<link rel="icon" type="image/svg+xml" href="../../../favicon.svg">
<title>Juegos · Scratch · CyR 1º ESO</title>
<meta name="description" content="Los juegos de Scratch de CyR 1º ESO: los que ya se han hecho en clase, con su guía, y los de ampliación para seguir por tu cuenta.">
<link rel="canonical" href="https://cyr1-ies-jdq.malonso72.workers.dev/trimestres/t1-scratch/juegos/index.html">
<meta property="og:title" content="Juegos · Scratch · CyR 1º ESO">
<meta property="og:description" content="Los juegos de Scratch hechos en clase y los de ampliación para seguir por tu cuenta.">
<meta property="og:type" content="website">
<meta property="og:locale" content="es_ES">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Barlow:wght@300;400;500;600;700&family=Barlow+Condensed:wght@600;700&family=JetBrains+Mono:wght@400;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../../../assets/css/common.css">
<link rel="stylesheet" href="../../../assets/css/hub.css">
<style>
  .nota-juegos{max-width:900px;margin:0 auto 4px;padding:0 16px;font-size:1.02rem;line-height:1.6;}
  .nota-juegos p{margin:0 0 12px;}
  .nota-pdf{border-left:5px solid #D4700A;background:#FFF6EC;border-radius:0 8px 8px 0;
    padding:12px 16px;margin:16px 0;}
  .nota-pdf p{margin:0;}
</style>
</head>
<body>
<a href="#main-content" class="skip-link">Saltar al contenido principal</a>

<header class="curso-hd">
<a class="curso-lg" href="../../../index.html">CyR 1º ESO</a>
<span class="curso-sb">T1 · Scratch</span>
</header>

<nav class="curso-navcross" role="navigation" aria-label="Navegación del trimestre">
  <a href="../../../index.html"><span>\U0001F3E0</span><span class="nc-lbl">Índice</span></a>
  <span class="nc-sep">·</span>
  <a href="../index.html"><span>\U0001F4CB</span><span class="nc-lbl">Hub T1</span></a>
  <span class="nc-sep">·</span>
  <a href="../sesiones/index.html"><span>\U0001F5D3️</span><span class="nc-lbl">Sesiones</span></a>
  <span class="nc-sep">·</span>
  <span class="nc-current"><span>\U0001F3AE</span><span class="nc-lbl">Juegos</span></span>
</nav>

<div id="main-content">
<section class="unidad-titulo-hero">
  <div class="num">T1 · Scratch</div>
  <h1>\U0001F3AE Juegos de Scratch</h1>
  <div class="duracion">Los de clase y los de ampliación</div>
</section>

<div class="nota-juegos">
<p>Aquí están los juegos que ya has hecho en clase, por si quieres repetirlos en casa, y
otros para seguir por tu cuenta. Ninguno es una tarea: no se entrega en Moodle.</p>
</div>

<div class="hub-main">
  <div class="section-title">Estos ya los has hecho en clase</div>
  <div class="bg bg-large">{YA}</div>

  <div class="section-title">Para seguir por tu cuenta</div>
  <div class="nota-juegos"><p>Vienen con todos los programas dibujados, como las sesiones, y
  sólo usan bloques que ya conoces.</p></div>
  <div class="bg bg-large">{SEGUIR}</div>

  <div class="section-title">Más difíciles, con guía en PDF</div>
  <div class="nota-juegos"><p>O piden bloques que no hemos visto, o la guía se queda a medias.
  Están aquí para el que quiera ir más allá.</p>
  <div class="nota-pdf"><p>⚠️ <strong>Todas las guías en PDF están hechas con
  Scratch 2</strong>, igual que el cuadernillo. Verás <em>al presionar</em> donde hoy pone
  <em>al hacer clic en</em>, o <em>fijar … a</em> donde pone <em>dar a … el valor</em>. La tabla
  de equivalencias la tienes en clase.</p></div></div>
  <div class="bg bg-large">{AMP}</div>
</div>
</div>

<p class="foot">
  IES Jiménez de Quesada · Santa Fe (Granada)<br>
  CyR 1º ESO · Curso 2026-27 · Manuel Alonso Herrera
  <br><a href="https://tecnologia-ies-jdq.malonso72.workers.dev/">\U0001F3DB️ Otras asignaturas del departamento</a>
  <br><span class="version">v1.0.0</span>
</p>
<script src="../../../assets/js/common.js"></script>
<script src="../../../assets/js/header.js"></script>
<script data-goatcounter="https://malonso72.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script>
</body>
</html>
'''

indice = (INDICE
          .replace('{SEGUIR}', ''.join(_tarjeta(sl + '.html', ic, nb, no)
                                       for sl, ic, nb, no in SEGUIR))
          .replace('{YA}', ''.join(_tarjeta(sl + '.html', ic, nb,
                                            'Ya lo hiciste en la <strong>%s</strong>. Aquí tienes '
                                            'la guía en PDF' % ses)
                                   for sl, ic, nb, ses in YA_HECHOS) + _tarjeta(*ARKANOID))
          .replace('{AMP}', ''.join(_tarjeta(sl + '.html', ic, nb, no)
                                    for sl, ic, nb, no in AMPLIACION)))
escribir_juego('index', indice)
