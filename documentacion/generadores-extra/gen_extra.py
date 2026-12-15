# -*- coding: utf-8 -*-
"""Genera las 8 Misiones extra (voluntarias) de la Academia Cyber-IES.

    python gen_extra.py RUTA_DEL_REPO

Escribe trimestres/t3-ciberseguridad/extra/{extra.js, extra.css, m01..m08.html}
y _soluciones/extra-soluciones.md.
"""
import json, os, random, sys, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from extra_motor import EXTRA_JS, EXTRA_CSS, pagina

A = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'


def q(p, ops, ok, explica, n=None):
    d = {'p': p, 'ops': ops, 'ok': ok, 'explica': explica}
    if n:
        d['n'] = n
    return d


def cesar(s, k):
    return ''.join(A[(A.index(c) + k) % 26] if c in A else c for c in s)


def defs(lista):
    return '\n'.join('  <div class="ex-def"><b>{}.</b> {}</div>'.format(t, d) for t, d in lista)


def init(cfg, extra_js=''):
    """cfg: dict serializable; extra_js: funciones extraPuntos/extraHecho y simulador.
    Baraja las opciones de las preguntas (no las de clasificar) para que la buena no
    salga siempre en el mismo sitio; el orden es fijo para cada misión."""
    rs = random.Random(cfg['id'])
    for g, items in cfg['grupos'].items():
        if g in ('urls', 'perm', 'arch'):
            continue
        for it in items:
            buena = it['ops'][it['ok']]
            rs.shuffle(it['ops'])
            it['ok'] = it['ops'].index(buena)
    return extra_js + '\nconst CFG = ' + json.dumps(cfg, ensure_ascii=False, indent=1) + ';\n' + \
        'if (typeof EXTRA_HOOKS !== "undefined") Object.assign(CFG, EXTRA_HOOKS);\n' + \
        'if (document.readyState !== "loading") Extra.init(CFG); else document.addEventListener("DOMContentLoaded", function () { Extra.init(CFG); });'


MISIONES = []
SOL = []

# ───────────────────────────── M1 · CONTRASEÑAS ─────────────────────────────
m1_preg = [
    q('Un PIN de <b>3 cifras</b> (del 000 al 999). ¿Cuántos PIN distintos hay?',
      ['30', '300', '999', '1.000'], 3,
      'En cada posición hay 10 opciones: 10 × 10 × 10 = 1.000 (del 000 al 999).'),
    q('¿Y de <b>4 cifras</b>?', ['40', '4.000', '10.000', '9.999'], 2,
      '10 × 10 × 10 × 10 = 10.000.'),
    q('Cada vez que añades una cifra al PIN, el número de combinaciones…',
      ['se suma 10', 'se multiplica por 10', 'se duplica', 'no cambia'], 1,
      'Cada posición nueva multiplica por las 10 opciones que tiene.'),
    q('¿Cuántas contraseñas distintas de <b>2 letras minúsculas</b> hay? (26 letras, sin la ñ)',
      ['52', '26', '676', '650'], 2, '26 × 26 = 676.'),
    q('Con el simulador: 8 caracteres usando <b>los cuatro tipos</b>. ¿Cuánto tarda en probarlas todas?',
      ['Menos de un segundo', 'Unas 2 horas', 'Unos 7 días', 'Más de mil años'], 2,
      'Con 94 caracteres para elegir y 8 posiciones salen unos 6,1 mil billones de combinaciones: unos 7 días.'),
    q('Con el simulador: <b>12 letras minúsculas</b>, sin nada más. ¿Cuánto tarda?',
      ['Unos 7 días', 'Unos 110 días', 'Unas 3 horas', 'Un minuto'], 1,
      '26 elevado a 12 son unos 95 mil billones de combinaciones: unos 110 días. Más que la anterior.'),
    q('Comparando las dos anteriores, ¿qué protege más a una contraseña?',
      ['Que sea más larga', 'Que lleve símbolos', 'Que lleve mayúsculas', 'Las tres cosas por igual'], 0,
      'Cuatro caracteres más pesan más que añadir tipos de carácter. Por eso la longitud manda.'),
    q('<code>Sofia2012!</code> tiene 10 caracteres y los cuatro tipos. ¿Por qué cae enseguida?',
      ['Porque es corta', 'Porque nombre y año están en las listas del ataque de diccionario',
       'Porque no lleva espacios', 'Porque lleva una exclamación'], 1,
      'Los atacantes prueban primero nombres, fechas y palabras con números y símbolos al final.'),
]
m1_sim = '''  <div class="ex-sim" id="sim">
    <h3>🔐 Simulador de contraseñas</h3>
    <p><b>Tipos de carácter:</b><br>
      <label><input type="checkbox" value="26" checked> Minúsculas (26)</label> &nbsp;
      <label><input type="checkbox" value="26"> Mayúsculas (26)</label> &nbsp;
      <label><input type="checkbox" value="10"> Números (10)</label> &nbsp;
      <label><input type="checkbox" value="32"> Símbolos (32)</label></p>
    <p><label for="len"><b>Longitud:</b> <span id="lv">8</span> caracteres</label><br>
      <input type="range" id="len" min="1" max="20" value="8"></p>
    <div class="ex-res">
      Caracteres para elegir en cada posición: <b id="alf">26</b><br>
      Combinaciones: <b id="comb">—</b><br>
      Tiempo en probarlas todas, a diez mil millones por segundo: <b id="tiempo" class="big">—</b>
    </div>
  </div>'''
m1_js = r'''(function () {
  var sim = document.getElementById('sim');
  var cajas = sim.querySelectorAll('input[type=checkbox]');
  var len = document.getElementById('len');
  var VEL = 1e10;
  var ESCALA = [[1e24, 'cuatrillones'], [1e18, 'trillones'], [1e15, 'mil billones'], [1e12, 'billones'], [1e9, 'mil millones'], [1e6, 'millones']];
  function fmt(v) { return v < 10 ? v.toLocaleString('es-ES', {maximumFractionDigits: 1}) : Math.round(v).toLocaleString('es-ES'); }
  function enPalabras(n) {
    if (n < 1e6) return Math.round(n).toLocaleString('es-ES');
    if (n >= 1e30) return 'más de un millón de cuatrillones';
    for (var i = 0; i < ESCALA.length; i++) if (n >= ESCALA[i][0]) return fmt(n / ESCALA[i][0]) + ' ' + ESCALA[i][1];
  }
  function tiempo(s) {
    if (s < 1) return 'menos de un segundo';
    var u = [[31536000, 'años'], [86400, 'días'], [3600, 'horas'], [60, 'minutos'], [1, 'segundos']];
    for (var i = 0; i < u.length; i++) if (s >= u[i][0]) {
      var v = s / u[i][0];
      if (u[i][1] === 'años' && v >= 1e6) return enPalabras(v) + ' de años';
      return fmt(v) + ' ' + u[i][1];
    }
  }
  function calcular() {
    var a = 0; cajas.forEach(function (c) { if (c.checked) a += Number(c.value); });
    var l = Number(len.value);
    document.getElementById('lv').textContent = l;
    document.getElementById('alf').textContent = a;
    if (!a) { document.getElementById('comb').textContent = 'marca al menos un tipo'; document.getElementById('tiempo').textContent = '—'; return; }
    var n = Math.pow(a, l);
    document.getElementById('comb').textContent = enPalabras(n);
    document.getElementById('tiempo').textContent = tiempo(n / VEL);
  }
  cajas.forEach(function (c) { c.addEventListener('change', calcular); });
  len.addEventListener('input', calcular);
  calcular();
})();
'''
MISIONES.append(dict(
    num=1, archivo='contrasenas', corto='Contraseñas', icono='🔢', tras='S02',
    titulo='¿Cuánto se tarda en romper una contraseña?',
    sub='En la S02 viste que la longitud manda. Aquí lo compruebas con números: cuántas combinaciones tiene una contraseña y cuánto tardaría un ordenador en probarlas todas.',
    descripcion='Misión extra 1 de la Academia Cyber-IES: combinaciones, fuerza bruta y ataque de diccionario con un simulador de contraseñas.',
    saber=defs([
        ('Contraseña', 'Serie secreta de caracteres que sirve para demostrar que eres tú quien entra en una cuenta.'),
        ('Longitud', 'Número de caracteres que tiene la contraseña.'),
        ('Tipos de carácter', 'Familias de símbolos que se pueden usar: minúsculas (26), mayúsculas (26), números (10) y símbolos como ! ? # $ % (unos 32). Cuantos más tipos se admiten, más caracteres hay para elegir en cada posición.'),
        ('Combinaciones', 'Todas las contraseñas distintas que se pueden formar con unos tipos de carácter y una longitud. Se calculan multiplicando: con 10 opciones en cada posición y 3 posiciones hay 10 × 10 × 10. Cada carácter de más vuelve a multiplicar.'),
        ('Ataque de fuerza bruta', 'Intento de adivinar una contraseña probando todas las combinaciones, una detrás de otra. Un ordenador muy potente prueba unos diez mil millones por segundo.'),
        ('Ataque de diccionario', 'Intento de adivinar una contraseña probando primero las que usa mucha gente: palabras, nombres, fechas, 123456… Una contraseña así cae enseguida aunque sea larga.'),
    ]),
    simulador='  <p>Marca los tipos de carácter y mueve la longitud. El simulador calcula las combinaciones y el tiempo que tardaría un ordenador muy potente en probarlas todas.</p>\n' + m1_sim,
    reto_intro='Calcula a mano las cuatro primeras y usa el simulador para las demás.',
    reto_html='  <div data-grupo="preg"></div>',
    informe=[('q1', 'Escribe tres normas para crear contraseñas seguras, cada una con su motivo.', 'Una de ellas tiene que hablar del ataque de diccionario.'),
             ('q2', '¿Por qué una frase larga de palabras sueltas puede ser más segura que una contraseña corta con símbolos?', 'Usa los datos del simulador.')],
    insignia='Calculista de Contraseñas', frase='Cada carácter de más multiplica',
    script=init({'id': 'm01', 'num': 1, 'titulo': '¿Cuánto se tarda en romper una contraseña?', 'archivo': 'contrasenas',
                 'icono': '🔢', 'insignia': 'Calculista de Contraseñas', 'frase': 'Cada carácter de más multiplica',
                 'grupos': {'preg': m1_preg}}, m1_js)))
SOL.append(('M1', m1_preg))

# ───────────────────────────── M2 · CÉSAR ─────────────────────────────
c_frase = cesar('NOS VEMOS EN EL PATIO', 3)
c_frase2 = cesar('EL RECREO EMPIEZA A LAS ONCE', 7)
m2_preg = [
    q('Cifra <code>HOLA</code> con clave 3.', ['KROD', 'JNKC', 'HOLA', 'LSPE'], 0, 'H→K, O→R, L→O, A→D.'),
    q('Descifra <code>FDVD</code>, que se cifró con clave 3.', ['CASA', 'IGYG', 'COSA', 'CAMA'], 0,
      'Para descifrar se retrocede 3 posiciones: F→C, D→A, V→S, D→A.'),
    q('Con clave 1, ¿en qué letra se convierte la <b>Z</b>?', ['En la Y', 'En la A', 'En ninguna', 'En la Z'], 1,
      'El alfabeto es circular: después de la Z se vuelve a empezar por la A.'),
    q('Con un alfabeto de 26 letras, ¿cuántas claves útiles tiene el César?', ['26', '25', '10', 'Infinitas'], 1,
      'Las claves van de 1 a 25. La clave 26 deja cada letra en su sitio: no cifra nada.'),
    q('Rompe este mensaje sin saber la clave: <code>' + c_frase + '</code>',
      ['NOS VEMOS EN EL PATIO', 'NOS VAMOS AL PARQUE', 'NO HAY CLASE EL LUNES', 'VEN A MI CASA'], 0,
      'Probando las claves, la 3 da un mensaje con sentido: NOS VEMOS EN EL PATIO.'),
    q('Y este, que lleva otra clave: <code>' + c_frase2 + '</code>',
      ['EL RECREO EMPIEZA A LAS ONCE', 'EL EXAMEN ES A LAS ONCE', 'EL BUS SALE A LAS ONCE', 'LA CLASE EMPIEZA A LAS NUEVE'], 0,
      'Es la clave 7. Con «probar todas las claves» aparece en la línea 7.'),
    q('Si cifras con clave 3 y el resultado lo vuelves a cifrar con clave 4, es lo mismo que cifrar con clave…',
      ['1', '7', '12', '34'], 1, 'Los desplazamientos se suman: 3 + 4 = 7.'),
    q('¿Por qué el César no sirve hoy para proteger nada?',
      ['Porque usa letras', 'Porque solo tiene 25 claves y se prueban todas en un instante',
       'Porque lo inventó un romano', 'Porque no se puede descifrar'], 1,
      'Es un cifrado débil frente a la fuerza bruta: hay tan pocas claves que se prueban todas a mano.'),
]
m2_sim = '''  <div class="ex-sim" id="sim">
    <h3>🔄 Máquina del César</h3>
    <p><label for="cs-txt"><b>Mensaje</b> (solo letras sin tilde y espacios):</label>
      <input type="text" id="cs-txt" value="HOLA AGENTE" autocomplete="off"></p>
    <p><label for="cs-k"><b>Clave:</b> <span id="cs-kv">3</span></label><br>
      <input type="range" id="cs-k" min="1" max="25" value="3"></p>
    <p><label><input type="radio" name="cs-modo" value="1" checked> Cifrar</label> &nbsp;
       <label><input type="radio" name="cs-modo" value="-1"> Descifrar</label></p>
    <div class="ex-res"><b>Resultado:</b> <span id="cs-out" class="ex-mono"></span></div>
    <p style="margin-top:12px"><button type="button" class="btn-acad secundario" id="cs-todas">🔨 Fuerza bruta: probar las 25 claves</button></p>
    <div id="cs-lista" class="ex-res ex-mono" hidden></div>
  </div>'''
m2_js = r'''(function () {
  var A = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ';
  function limpia(s) { return s.toUpperCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/Ñ/g, 'N').replace(/[^A-Z ]/g, ''); }
  function cesar(s, k) { return s.split('').map(function (c) { var i = A.indexOf(c); return i < 0 ? c : A[(i + k + 26) % 26]; }).join(''); }
  var txt = document.getElementById('cs-txt'), k = document.getElementById('cs-k');
  function pinta() {
    var modo = Number(document.querySelector('input[name=cs-modo]:checked').value);
    document.getElementById('cs-kv').textContent = k.value;
    document.getElementById('cs-out').textContent = cesar(limpia(txt.value), modo * Number(k.value));
  }
  [txt, k].forEach(function (e) { e.addEventListener('input', pinta); });
  document.querySelectorAll('input[name=cs-modo]').forEach(function (e) { e.addEventListener('change', pinta); });
  document.getElementById('cs-todas').addEventListener('click', function () {
    var l = document.getElementById('cs-lista'), t = limpia(txt.value), h = '';
    for (var c = 1; c <= 25; c++) h += 'Clave ' + (c < 10 ? '&nbsp;' : '') + c + ': ' + cesar(t, -c) + '<br>';
    l.innerHTML = '<b>Descifrando «' + t + '» con cada clave:</b><br>' + h; l.hidden = false;
  });
  pinta();
})();
'''
MISIONES.append(dict(
    num=2, archivo='cesar', corto='Cifrado César', icono='🔄', tras='S02',
    titulo='El cifrado César',
    sub='Hace más de dos mil años, Julio César mandaba sus órdenes cifradas. Aprende a cifrar y descifrar como él, y a romper su cifrado con la fuerza bruta de la Misión 1.',
    descripcion='Misión extra 2 de la Academia Cyber-IES: criptografía, cifrado César y cómo romperlo por fuerza bruta.',
    saber=defs([
        ('Criptografía', 'Técnica de transformar un mensaje para que solo pueda leerlo quien conoce el secreto que lo devuelve a su forma original.'),
        ('Cifrar', 'Transformar el mensaje original, llamado texto en claro, en un texto cifrado que no se entiende.'),
        ('Descifrar', 'Hacer el camino inverso: recuperar el texto en claro a partir del texto cifrado.'),
        ('Clave', 'Dato secreto que indica cómo se cifra y se descifra. Sin la clave, el texto cifrado no se puede leer de forma directa.'),
        ('Cifrado César', 'Cifrado que sustituye cada letra por la que está un número fijo de posiciones más adelante en el alfabeto. Ese número es la clave. El alfabeto es circular: después de la Z vuelve la A. Para descifrar se retrocede el mismo número de posiciones. En esta misión usamos las 26 letras del alfabeto internacional, sin la Ñ.'),
        ('Romper un cifrado', 'Leer un mensaje cifrado sin conocer la clave. Con el César basta la fuerza bruta: probar las 25 claves posibles hasta que una dé un mensaje con sentido.'),
    ]),
    simulador='  <p>Escribe un mensaje, elige la clave y mira cómo se cifra. Con el botón de fuerza bruta se descifra con las 25 claves a la vez.</p>\n' + m2_sim,
    sim_titulo='La máquina del César',
    reto_intro='Usa la máquina para cifrar, descifrar y romper mensajes.',
    reto_html='  <div data-grupo="preg"></div>',
    informe=[('q1', 'Explica con tus palabras cómo has roto los mensajes sin conocer la clave.', 'Di qué has probado y cómo has sabido cuál era la buena.'),
             ('q2', 'Inventa un mensaje para un compañero, cífralo y escribe aquí el mensaje cifrado y la clave.', 'Así podrá descifrarlo con la máquina.')],
    insignia='Criptógrafo Romano', frase='Sin la clave no se lee; con 25 claves, se prueba',
    script=init({'id': 'm02', 'num': 2, 'titulo': 'El cifrado César', 'archivo': 'cesar', 'icono': '🔄',
                 'insignia': 'Criptógrafo Romano', 'frase': 'Sin la clave no se lee; con 25 claves, se prueba',
                 'grupos': {'preg': m2_preg}}, m2_js)))
SOL.append(('M2', m2_preg))

# ───────────────────────────── M3 · FRECUENCIAS ─────────────────────────────
claro = ('ENHORABUENA AGENTE HAS ROTO UN CIFRADO DE SUSTITUCION CONTANDO LETRAS COMO HACIA EL SABIO '
         'ARABE AL KINDI HACE MAS DE MIL ANOS LA CLAVE ERA QUE LA E Y LA A SON LAS LETRAS QUE MAS SE '
         'REPITEN EN NUESTRO IDIOMA')
rnd = random.Random(7)
B = list(A)
rnd.shuffle(B)
CLAVE3 = dict(zip(A, B))
cifrado3 = ''.join(CLAVE3.get(c, c) for c in claro)
frec = collections.Counter(c for c in cifrado3 if c != ' ').most_common()
top1, top2 = frec[0][0], frec[1][0]
inv = {v: k for k, v in CLAVE3.items()}
otras = [c for c, _ in frec[2:5]]
m3_preg = [
    q('Mira el gráfico de frecuencias. ¿Qué letra cifrada aparece más veces?',
      [top1, otras[0], otras[1], otras[2]], 0,
      'Es la ' + top1 + ', con ' + str(frec[0][1]) + ' apariciones.'),
    q('Las dos letras cifradas que más se repiten son la ' + top1 + ' y la ' + top2 + '. ¿Qué letras del español son las mejores candidatas?',
      ['La E y la A', 'La Z y la X', 'La B y la C', 'La K y la W'], 0,
      'En español las letras más frecuentes son la E y la A. En un texto corto el orden entre ellas puede cambiar.'),
    q('Una vez descifrado, ¿qué dice el mensaje?',
      ['Felicita al agente por romper el cifrado contando letras', 'Pide la contraseña del correo',
       'Avisa de que mañana hay examen', 'Explica cómo funciona el cifrado César'], 0,
      'Dice: ' + claro.replace('ANOS', 'AÑOS') + '.'),
    q('¿Por qué este cifrado no se puede romper probando todas las claves, como el César?',
      ['Porque no tiene clave', 'Porque las claves posibles son más de 400 cuatrillones: ni un ordenador las prueba todas',
       'Porque las letras no se repiten', 'Porque está prohibido'], 1,
      'Cada orden posible del alfabeto es una clave: 26 × 25 × 24 × … × 1, más de 400 cuatrillones.'),
    q('El análisis de frecuencias funciona mejor con…',
      ['Mensajes muy cortos', 'Mensajes largos', 'Mensajes en números', 'Mensajes sin vocales'], 1,
      'Cuanto más largo es el mensaje, más se parecen sus frecuencias a las del idioma.'),
]
m3_sim = '''  <div class="ex-sim" id="sim">
    <h3>📊 Mesa de descifrado</h3>
    <p><b>Mensaje interceptado:</b></p>
    <div class="ex-res ex-mono" id="fr-cif"></div>
    <p style="margin-top:12px"><b>Frecuencia de cada letra cifrada</b> (de más a menos):</p>
    <div id="fr-graf" class="ex-res"></div>
    <p style="margin-top:12px"><b>Tus sustituciones.</b> Elige qué letra real crees que hay detrás de cada letra cifrada. El mensaje de abajo se va descifrando solo.</p>
    <div id="fr-tabla" style="display:flex;flex-wrap:wrap;gap:6px"></div>
    <p style="margin-top:12px"><b>Lo que llevas descifrado</b> (las rayas son letras que aún no has puesto):</p>
    <div class="ex-res ex-mono" id="fr-claro"></div>
    <p style="margin-top:12px"><button type="button" class="btn-acad" id="fr-comprobar">✔ Comprobar mi descifrado (una sola vez)</button></p>
    <div class="feedback" id="fb-fr"></div>
  </div>'''
m3_js = r'''const CIF3 = %s;
const SOL3 = %s;
let fr3 = { hecho: false, puntos: 0 };
const EXTRA_HOOKS = {
  extraTotal: 3,
  extraPuntos: function () { return fr3.puntos; },
  extraHecho: function () { return fr3.hecho; }
};
(function () {
  var A = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', mapa = {};
  document.getElementById('fr-cif').textContent = CIF3;
  var cuenta = {}; CIF3.replace(/[A-Z]/g, function (c) { cuenta[c] = (cuenta[c] || 0) + 1; });
  var orden = Object.keys(cuenta).sort(function (a, b) { return cuenta[b] - cuenta[a]; });
  var max = cuenta[orden[0]];
  document.getElementById('fr-graf').innerHTML = orden.map(function (c) {
    return '<div style="display:flex;align-items:center;gap:8px;font-family:var(--mono)"><b style="width:1.2em">' + c + '</b>' +
      '<span style="display:inline-block;height:12px;background:var(--acad-violeta);border-radius:3px;width:' + Math.round(cuenta[c] / max * 260) + 'px"></span>' + cuenta[c] + '</div>';
  }).join('');
  document.getElementById('fr-tabla').innerHTML = orden.map(function (c) {
    return '<label style="display:inline-flex;align-items:center;gap:4px;border:1px solid var(--bd);border-radius:6px;padding:4px 6px;background:#fff">' +
      '<b class="ex-mono">' + c + '</b>→<select data-c="' + c + '" aria-label="Letra real para la ' + c + ' cifrada"><option value="">?</option>' +
      A.split('').map(function (x) { return '<option>' + x + '</option>'; }).join('') + '</select></label>';
  }).join('');
  function pinta() {
    document.getElementById('fr-claro').textContent = CIF3.split('').map(function (c) { return c === ' ' ? ' ' : (mapa[c] || '_'); }).join('');
  }
  document.querySelectorAll('#fr-tabla select').forEach(function (s) {
    s.addEventListener('change', function () { if (s.value) mapa[s.dataset.c] = s.value; else delete mapa[s.dataset.c]; pinta(); });
  });
  document.getElementById('fr-comprobar').addEventListener('click', function () {
    if (fr3.hecho) return;
    var letras = Object.keys(cuenta), bien = letras.filter(function (c) { return mapa[c] === SOL3[c]; }).length;
    var pct = bien / letras.length;
    fr3.puntos = pct === 1 ? 3 : pct >= 0.8 ? 2 : pct >= 0.5 ? 1 : 0;
    fr3.hecho = true;
    this.disabled = true;
    document.querySelectorAll('#fr-tabla select').forEach(function (s) { s.disabled = true; });
    Academia.mostrarFeedback(document.getElementById('fb-fr'), fr3.puntos === 3 ? 'bien' : 'mal',
      '<span class="et">' + bien + ' de ' + letras.length + ' letras bien · ' + fr3.puntos + ' / 3 puntos</span>El mensaje era: ' + %s);
    Extra.actualizar();
  });
  pinta();
})();
''' % (json.dumps(cifrado3), json.dumps(inv, ensure_ascii=False), json.dumps(claro.replace('ANOS', 'AÑOS')))
MISIONES.append(dict(
    num=3, archivo='frecuencias', corto='Contar letras', icono='📊', tras='S03',
    titulo='Romper un código contando letras',
    sub='Este cifrado no se rompe por fuerza bruta: tiene demasiadas claves. Pero tiene un punto débil: las letras no aparecen todas el mismo número de veces.',
    descripcion='Misión extra 3 de la Academia Cyber-IES: cifrado de sustitución y análisis de frecuencias para romperlo.',
    saber=defs([
        ('Cifrado de sustitución', 'Cifrado que cambia cada letra del alfabeto por otra, siempre la misma, pero sin un orden fijo como en el César. La clave es la tabla completa de cambios.'),
        ('Número de claves', 'Hay tantas claves como formas de ordenar las 26 letras: 26 × 25 × 24 × … × 1, más de 400 cuatrillones. Ningún ordenador puede probarlas todas.'),
        ('Frecuencia de una letra', 'Número de veces que aparece una letra en un texto, comparado con el total de letras. En español las más frecuentes son la E (casi un 14 %) y la A (más de un 12 %), seguidas de la O, la S, la R y la N.'),
        ('Análisis de frecuencias', 'Técnica para romper un cifrado de sustitución: se cuenta cuántas veces aparece cada letra cifrada y se compara con las frecuencias del idioma. Las letras cifradas que más se repiten esconden, casi seguro, a la E y a la A. La describió el sabio árabe Al-Kindi en el siglo IX.'),
        ('Punto débil', 'El cifrado de sustitución cambia las letras, pero conserva cuántas veces aparece cada una. Por eso cuenta más la longitud del mensaje: cuanto más largo, mejor funciona el análisis.'),
    ]),
    simulador='  <p>Este es el mensaje que ha interceptado la Academia. Cuenta las letras con el gráfico, prueba sustituciones y ve descifrándolo. Empieza por las dos más frecuentes y sigue por palabras cortas: una palabra de una letra suele ser la Y o la A.</p>\n' + m3_sim,
    sim_titulo='La mesa de descifrado',
    reto_intro='Primero descifra el mensaje en la mesa y comprueba tu descifrado: vale hasta 3 puntos. Después contesta las preguntas.',
    reto_html='  <div data-grupo="preg"></div>',
    informe=[('q1', 'Explica paso a paso cómo has descifrado el mensaje.', 'Por qué letras empezaste y qué pistas usaste después.'),
             ('q2', '¿Por qué contar letras funciona con este cifrado y no hacía falta con el César?', 'Piensa en cuántas claves tiene cada uno.')],
    insignia='Descifrador de Al-Kindi', frase='Las letras se esconden, pero no dejan de contar',
    script=init({'id': 'm03', 'num': 3, 'titulo': 'Romper un código contando letras', 'archivo': 'frecuencias',
                 'icono': '📊', 'insignia': 'Descifrador de Al-Kindi', 'frase': 'Las letras se esconden, pero no dejan de contar',
                 'grupos': {'preg': m3_preg}}, m3_js)))
SOL.append(('M3', m3_preg))

# ───────────────────────────── M4 · URLs ─────────────────────────────
OPS_URL = ['✅ Legítima', '🚩 Trampa', '❓ No se puede saber']
urls = [
    ('https://www.caixabank.es/particular/home', 0, 'El dominio es caixabank.es, el oficial del banco.'),
    ('https://caixabank.es.acceso-clientes.com/login', 1, 'El dominio es acceso-clientes.com. «caixabank.es» es solo un subdominio puesto delante para engañar.'),
    ('https://rnicrosoft.com/cuenta', 1, 'Pone «rn» y no «m»: rnicrosoft.com imita a microsoft.com.'),
    ('https://amaz0n-ofertas.es/premio', 1, 'Lleva un cero en lugar de la «o», y el dominio no es amazon.es.'),
    ('https://accounts.google.com/signin', 0, 'El dominio es google.com; «accounts» es un subdominio de Google.'),
    ('https://bit.ly/3xR9tQe', 2, 'Es un acortador: no se ve a dónde lleva. Hay que desconfiar y no pulsar si no sabes quién te lo manda.'),
    ('https://www.juntadeandalucia.es/educacion', 0, 'El dominio es juntadeandalucia.es, el oficial.'),
    ('https://juntadeandalucia.es-ayudas.info/solicitud', 1, 'El dominio es es-ayudas.info. Lo de delante es un subdominio inventado.'),
    ('https://www.roblox.com.free-robux.gift/', 1, 'El dominio es free-robux.gift. «roblox.com» va delante para despistar.'),
    ('https://www.roblox.com/home', 0, 'El dominio es roblox.com, el oficial.'),
]
m4_urls = [q('<code>' + u + '</code>', OPS_URL, ok, e) for u, ok, e in urls]
m4_preg = [
    q('¿Cuál es el dominio de <code>https://ayuda.netflix.com/es/node/123</code>?',
      ['ayuda.netflix.com', 'netflix.com', 'es', 'node'], 1, 'Se lee el final de lo que hay antes de la primera barra: netflix.com.'),
    q('¿Qué parte de una URL nunca puede inventarse un estafador?',
      ['El subdominio', 'La ruta', 'El dominio de la marca auténtica', 'Las palabras «login» o «seguro»'], 2,
      'Subdominios y rutas los pone quien quiere. El dominio de la marca solo lo controla la marca.'),
    q('Te llega un enlace acortado de alguien que no conoces. ¿Qué haces?',
      ['Lo abro para ver qué es', 'No lo abro', 'Lo reenvío a mis amigos', 'Lo abro en modo incógnito'], 1,
      'Un acortador esconde el destino. Si no sabes quién lo manda ni a dónde va, no se pulsa.'),
]
m4_sim = '''  <div class="ex-sim" id="sim">
    <h3>🔬 Desmontador de URLs</h3>
    <p><label for="u-in"><b>Pega o escribe una URL:</b></label>
      <input type="text" id="u-in" value="https://caixabank.es.acceso-clientes.com/login" autocomplete="off" spellcheck="false"></p>
    <div class="ex-res" id="u-out"></div>
  </div>'''
m4_js = r'''(function () {
  var DOS = ['com.es', 'org.es', 'gob.es', 'edu.es', 'nom.es', 'co.uk', 'org.uk', 'com.mx', 'com.ar'];
  var CORTOS = ['bit.ly', 'tinyurl.com', 't.co', 'cutt.ly', 'is.gd', 'ow.ly', 'goo.gl', 'shorturl.at'];
  var MARCAS = ['caixabank', 'santander', 'bbva', 'google', 'microsoft', 'amazon', 'paypal', 'netflix', 'roblox', 'instagram', 'tiktok', 'whatsapp', 'apple', 'juntadeandalucia', 'correos', 'steam', 'epicgames', 'fortnite'];
  function esc(s) { return s.replace(/[&<>"]/g, function (c) { return {'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;'}[c]; }); }
  function analiza(u) {
    u = u.trim();
    var m = u.match(/^([a-z]+):\/\/([^\/:?#]+)(.*)$/i);
    if (!m) return '<b>No parece una URL completa.</b> Tiene que empezar por <code>https://</code> o <code>http://</code>.';
    var prot = m[1].toLowerCase(), host = m[2].toLowerCase(), ruta = m[3] || '/';
    var p = host.split('.'), n = DOS.indexOf(p.slice(-2).join('.')) >= 0 ? 3 : 2;
    var dom = p.slice(-n).join('.'), sub = p.slice(0, -n).join('.');
    var nombre = p[p.length - n];
    var avisos = [];
    if (prot !== 'https') avisos.push('No usa <b>https</b>: la comunicación no va cifrada.');
    if (CORTOS.indexOf(host) >= 0) avisos.push('Es un <b>acortador</b>: no se ve a qué web lleva de verdad.');
    MARCAS.forEach(function (mk) { if (sub.indexOf(mk) >= 0 && nombre.indexOf(mk) < 0) avisos.push('La marca <b>' + mk + '</b> está en el subdominio, no en el dominio: es un disfraz.'); });
    if (/[0-9]/.test(nombre) && /[a-z]/.test(nombre)) avisos.push('El nombre del dominio mezcla letras y números: puede imitar letras (0 por o, 1 por l).');
    if (nombre.indexOf('rn') >= 0) avisos.push('Contiene «rn», que a simple vista parece una «m».');
    if (nombre.indexOf('-') >= 0) avisos.push('El dominio lleva guiones: las marcas grandes casi nunca los usan en su dominio principal.');
    return 'Protocolo: <b>' + esc(prot) + '</b><br>Nombre del servidor completo: <b>' + esc(host) + '</b><br>' +
      'Subdominio: <b>' + (sub ? esc(sub) : '(ninguno)') + '</b><br>' +
      '<span style="font-size:1.1rem">Dominio: <b style="background:#FFF3C4;padding:1px 6px;border-radius:4px">' + esc(dom) + '</b></span><br>' +
      'Ruta: <b>' + esc(ruta) + '</b>' +
      (avisos.length ? '<div style="margin-top:8px;color:#B71C1C">🚩 ' + avisos.join('<br>🚩 ') + '</div>' : '<div style="margin-top:8px;color:#2E7D32">Sin trucos visibles. Aun así, comprueba que el dominio es el oficial de quien dice ser.</div>');
  }
  var inp = document.getElementById('u-in');
  function pinta() { document.getElementById('u-out').innerHTML = analiza(inp.value); }
  inp.addEventListener('input', pinta); pinta();
})();
'''
MISIONES.append(dict(
    num=4, archivo='urls', corto='Leer URLs', icono='🔬', tras='S03',
    titulo='Leer una URL como un experto',
    sub='En la S03 aprendiste a mirar el dominio. Aquí vas más allá: subdominios disfrazados, letras que imitan a otras y enlaces acortados que esconden su destino.',
    descripcion='Misión extra 4 de la Academia Cyber-IES: partes de una URL, subdominios, acortadores y dominios que imitan a otros.',
    saber=defs([
        ('URL', 'Dirección completa de una página web, por ejemplo <code>https://www.roblox.com/home</code>.'),
        ('Protocolo', 'Parte inicial, antes de <code>://</code>. Con <code>https</code> la comunicación va cifrada; eso protege lo que envías, pero no dice nada de quién es la web.'),
        ('Nombre del servidor', 'Todo lo que hay entre <code>://</code> y la primera barra: <code>www.roblox.com</code>.'),
        ('Dominio', 'Parte final del nombre del servidor: el nombre registrado más su terminación, como <code>roblox.com</code> o <code>juntadeandalucia.es</code>. Solo puede usarlo quien lo ha registrado. Se encuentra leyendo el nombre del servidor de derecha a izquierda.'),
        ('Subdominio', 'Lo que va delante del dominio, separado por puntos: <code>www</code>, <code>accounts</code>… Lo elige libremente el dueño del dominio, así que un estafador puede poner delante el nombre de cualquier marca.'),
        ('Ruta', 'Lo que va después de la primera barra. Indica la página concreta dentro de la web y también la elige el dueño.'),
        ('Acortador de enlaces', 'Servicio que cambia una URL larga por otra corta, como <code>bit.ly/…</code>. Al acortarla, oculta el destino real.'),
        ('Dominio imitador', 'Dominio registrado para parecerse a otro: cambia una letra por un número (<code>amaz0n</code>), usa letras que juntas parecen otra (<code>rn</code> por <code>m</code>) o añade palabras (<code>roblox-premios</code>).'),
    ]),
    simulador='  <p>Escribe cualquier URL y el desmontador te la separa en partes y te avisa de los trucos más habituales. Prueba con las del reto.</p>\n' + m4_sim,
    sim_titulo='El desmontador de URLs',
    reto_intro='Primero clasifica las 10 URLs: legítima, trampa o «no se puede saber». Después contesta las 3 preguntas.',
    reto_html='  <h3 style="font-family:var(--cond);margin-top:8px">Las 10 URLs</h3>\n  <div data-grupo="urls"></div>\n  <h3 style="font-family:var(--cond);margin-top:14px">Preguntas</h3>\n  <div data-grupo="preg"></div>',
    informe=[('q1', 'Explica en tres pasos cómo compruebas si una URL es de fiar.', 'Escríbelo como instrucciones para un compañero.'),
             ('q2', '¿Qué truco de los que has visto te parece más difícil de detectar? ¿Por qué?', 'Pon un ejemplo inventado.')],
    insignia='Lector de URLs', frase='El dominio se lee por el final',
    script=init({'id': 'm04', 'num': 4, 'titulo': 'Leer una URL como un experto', 'archivo': 'urls', 'icono': '🔬',
                 'insignia': 'Lector de URLs', 'frase': 'El dominio se lee por el final',
                 'grupos': {'urls': m4_urls, 'preg': m4_preg}}, m4_js)))
SOL.append(('M4', m4_urls + m4_preg))

# ───────────────────────────── M5 · PERMISOS ─────────────────────────────
OPS_P = ['✅ Permitir', '⛔ Denegar']
apps = [
    ('🔦', 'Linterna Pro', 'Enciende el flash como linterna.', [('Contactos', 1, 'Una linterna no necesita saber a quién conoces.'),
                                                                     ('Ubicación', 1, 'Para dar luz no hace falta saber dónde estás.'),
                                                                     ('Micrófono', 1, 'Una linterna no tiene nada que escuchar.')]),
    ('🗺️', 'MapaFácil', 'Te indica cómo llegar a los sitios.', [('Ubicación', 0, 'Sin saber dónde estás no puede guiarte.'),
                                                                  ('Contactos', 1, 'Para darte la ruta no necesita tus contactos.')]),
    ('📸', 'FotoFiltros', 'Hace fotos con filtros y las guarda.', [('Cámara', 0, 'Para hacer fotos necesita la cámara.'),
                                                                     ('Fotos y archivos', 0, 'Necesita guardar las fotos en tu galería.'),
                                                                     ('Contactos', 1, 'Los filtros no necesitan tus contactos.')]),
    ('🧱', 'Bloques Mágicos', 'Juego de construir sin conexión.', [('Micrófono', 1, 'El juego no tiene chat de voz: no lo necesita.'),
                                                                     ('Ubicación', 1, 'Un juego sin conexión no necesita saber dónde estás.'),
                                                                     ('Contactos', 1, 'Muchos juegos lo piden para publicidad o para invitar a tus amigos: no es necesario.')]),
    ('💬', 'Chateo', 'Mensajes, audios y videollamadas.', [('Contactos', 0, 'Para encontrar a tus amigos necesita tus contactos.'),
                                                            ('Micrófono', 0, 'Para mandar audios y llamar necesita el micrófono.'),
                                                            ('Cámara', 0, 'Para las videollamadas necesita la cámara.')]),
    ('🧮', 'CalcuPlus', 'Calculadora.', [('Ubicación', 1, 'Una calculadora no necesita saber dónde estás.'),
                                         ('Contactos', 1, 'Una calculadora no necesita tus contactos.')]),
]
m5_perm = []
for ico, nom, que, perms in apps:
    for per, ok, e in perms:
        m5_perm.append(q(ico + ' <b>' + nom + '</b> (' + que.lower().rstrip('.') + ') pide <b>' + per + '</b>.', OPS_P, ok, e))
m5_preg = [
    q('¿Qué dice el principio de mínimo privilegio?',
      ['Que hay que dar todos los permisos para que la app vaya bien', 'Que cada app tenga solo los permisos que necesita para funcionar',
       'Que las apps gratis no piden permisos', 'Que los permisos no se pueden quitar'], 1,
      'Cada permiso de más es una puerta abierta a tus datos sin ninguna utilidad para ti.'),
    q('Una app gratis pide tus contactos sin necesitarlos. ¿Para qué los quiere, lo más probable?',
      ['Para funcionar mejor', 'Para recoger datos y usarlos en publicidad o venderlos', 'Para protegerte', 'Para nada'], 1,
      'Tus datos y los de tus contactos tienen valor: muchas apps gratis se pagan así.'),
    q('Ya diste un permiso y te arrepientes. ¿Qué haces?',
      ['Nada: ya no se puede cambiar', 'Lo quito en Ajustes del móvil, en el apartado de la app o de permisos',
       'Desinstalo el móvil', 'Escribo a la tienda de apps'], 1,
      'Los permisos se pueden revocar en cualquier momento desde los Ajustes.'),
]
m5_sim = '  <div class="ex-sim"><h3>📱 El móvil de Sofía</h3><p>Sofía ha instalado estas seis apps y cada una le pide permisos. Fíjate en para qué sirve cada una antes de decidir.</p>\n  <table class="ex-tabla"><thead><tr><th>App</th><th>Para qué sirve</th><th>Qué permisos pide</th></tr></thead><tbody>\n' + \
    '\n'.join('    <tr><td>{} <b>{}</b></td><td>{}</td><td>{}</td></tr>'.format(i, n, w, ', '.join(p[0] for p in ps)) for i, n, w, ps in apps) + \
    '\n  </tbody></table>\n  <p class="ex-nota">En los móviles de hoy algunos permisos se pueden dar <b>solo mientras se usa la app</b> o <b>solo esta vez</b>. Es la opción más prudente cuando la app necesita el permiso de vez en cuando.</p></div>'
MISIONES.append(dict(
    num=5, archivo='permisos', corto='Permisos', icono='📱', tras='S07',
    titulo='Las apps que piden demasiado',
    sub='Cada app que instalas te pide permisos: cámara, micrófono, ubicación, contactos… Decide como un experto cuáles tienen sentido y cuáles son una puerta abierta a tus datos.',
    descripcion='Misión extra 5 de la Academia Cyber-IES: permisos de las apps y principio de mínimo privilegio.',
    saber=defs([
        ('Permiso', 'Autorización que das a una app para usar una parte del móvil (cámara, micrófono) o tus datos (ubicación, contactos, fotos).'),
        ('Permiso necesario', 'El que la app necesita para hacer aquello para lo que la instalas. Un mapa necesita tu ubicación; una cámara de fotos, la cámara.'),
        ('Permiso innecesario', 'El que no tiene relación con lo que hace la app. Si lo concedes, la app recoge datos tuyos sin darte nada a cambio.'),
        ('Principio de mínimo privilegio', 'Regla de seguridad que consiste en dar a cada app solo los permisos que necesita para funcionar, y ninguno más.'),
        ('Revocar un permiso', 'Quitar un permiso que ya habías dado. Se hace desde los Ajustes del móvil, en el apartado de la app o en el de permisos.'),
    ]),
    simulador=m5_sim, sim_titulo='El móvil de Sofía',
    reto_intro='Decide para cada permiso si lo permitirías o lo denegarías. Después contesta las 3 preguntas.',
    reto_html='  <h3 style="font-family:var(--cond);margin-top:8px">Los permisos</h3>\n  <div data-grupo="perm"></div>\n  <h3 style="font-family:var(--cond);margin-top:14px">Preguntas</h3>\n  <div data-grupo="preg"></div>',
    informe=[('q1', '¿Qué app te ha sorprendido más por los permisos que pedía? ¿Por qué?', 'Explica qué haría con ese permiso.'),
             ('q2', 'Sin escribir ningún dato tuyo: ¿qué vas a revisar en los permisos de tu móvil o del de tu familia?', 'Algo concreto, por ejemplo qué permiso de qué tipo de app.')],
    insignia='Guardián de Permisos', frase='Cada app, solo lo que necesita',
    script=init({'id': 'm05', 'num': 5, 'titulo': 'Las apps que piden demasiado', 'archivo': 'permisos', 'icono': '📱',
                 'insignia': 'Guardián de Permisos', 'frase': 'Cada app, solo lo que necesita',
                 'grupos': {'perm': m5_perm, 'preg': m5_preg}})))
SOL.append(('M5', m5_perm + m5_preg))

# ───────────────────────────── M6 · CUENTA ROBADA ─────────────────────────────
m6_hist = [
    q('Lucas intenta entrar en su red social y le dice «contraseña incorrecta». No la ha cambiado él. ¿Qué hace primero?',
      ['Se crea una cuenta nueva y se olvida', 'Usa la opción de recuperar la cuenta de la propia red social',
       'Busca a alguien en internet que «recupera cuentas» y le paga'], 1,
      'El único camino seguro es el del propio servicio. Los que «recuperan cuentas» suelen ser estafadores.', 'Momento 1.'),
    q('Le llega un correo: «Recupera tu cuenta aquí» con un enlace raro. ¿Qué hace?',
      ['Pulsa el enlace para ir más rápido', 'Entra solo desde la app o escribiendo él mismo la dirección oficial',
       'Responde al correo con su contraseña antigua'], 1,
      'Tras un robo llegan muchos correos falsos de «ayuda». Se entra siempre por el camino oficial.', 'Momento 2.'),
    q('Recupera el acceso y tiene que poner una contraseña nueva. ¿Cuál?',
      ['La de antes con un 1 al final', 'Una frase larga nueva que no use en ninguna otra cuenta', 'Su fecha de nacimiento'], 1,
      'El intruso conoce la anterior: la nueva tiene que ser distinta y larga.', 'Momento 3.'),
    q('En los ajustes ve tres dispositivos conectados que no conoce. ¿Qué hace?',
      ['Los deja: no molestan', 'Cierra la sesión en todos los dispositivos', 'Cierra solo uno'], 1,
      'Si no cierra esas sesiones, el intruso sigue dentro aunque haya cambiado la contraseña.', 'Momento 4.'),
    q('El intruso había cambiado el correo de recuperación por el suyo. ¿Qué hace Lucas?',
      ['Nada, ya ha recuperado la cuenta', 'Pone otra vez su correo y su teléfono, y activa la verificación en dos pasos', 'Borra su correo'], 1,
      'Con el correo del intruso, este podría volver a quitarle la cuenta cuando quisiera.', 'Momento 5.'),
    q('Usaba la misma contraseña en el correo y en un juego. ¿Qué hace?',
      ['Nada: solo le han robado la red social', 'La cambia también en esas cuentas', 'Borra el juego'], 1,
      'El intruso probará esa contraseña en todas partes. Hay que cambiarla allí donde se repetía.', 'Momento 6.'),
    q('El intruso escribió a sus amigos pidiendo dinero. ¿Qué hace Lucas?',
      ['No dice nada por vergüenza', 'Avisa a sus contactos de que no hagan caso y se lo cuenta a su familia', 'Contesta al intruso para que pare'], 1,
      'Avisar evita que otros caigan. Que te roben una cuenta no es culpa tuya, y pedir ayuda es lo correcto.', 'Momento 7.'),
]
m6_sim = '''  <div class="ex-sim" id="sim">
    <h3>⚙️ Ajustes de seguridad de la cuenta de Lucas</h3>
    <p>Lucas acaba de recuperar su cuenta. Haz tú los tres arreglos que faltan y pulsa «Guardar cambios».</p>
    <p><b>Sesiones abiertas</b> (marca las que hay que cerrar):</p>
    <label style="display:block"><input type="checkbox" data-ses="0"> 📱 Móvil de Lucas · Granada · ahora mismo</label>
    <label style="display:block"><input type="checkbox" data-ses="1"> 💻 Windows · Moscú · hace 2 horas</label>
    <label style="display:block"><input type="checkbox" data-ses="1"> 📱 Android · Lagos · ayer</label>
    <p style="margin-top:10px"><label for="rec"><b>Correo de recuperación:</b></label>
      <select id="rec"><option value="1">sop0rte.cuentas@mail-rapido.ru (puesto por el intruso)</option><option value="0">El correo de Lucas de siempre</option></select></p>
    <p><label><input type="checkbox" id="dosp"> <b>Verificación en dos pasos</b> (pedir un código al móvil de Lucas al entrar desde un dispositivo nuevo)</label></p>
    <p><button type="button" class="btn-acad" id="guardar">💾 Guardar cambios (una sola vez)</button></p>
    <div class="feedback" id="fb-ajustes"></div>
  </div>'''
m6_js = r'''let aj6 = { hecho: false, puntos: 0 };
const EXTRA_HOOKS = {
  extraTotal: 3,
  extraPuntos: function () { return aj6.puntos; },
  extraHecho: function () { return aj6.hecho; }
};
document.getElementById('guardar').addEventListener('click', function () {
  if (aj6.hecho) return;
  var ses = Array.from(document.querySelectorAll('[data-ses]'));
  var p1 = ses.every(function (c) { return c.checked === (c.dataset.ses === '1'); });
  var p2 = document.getElementById('rec').value === '0';
  var p3 = document.getElementById('dosp').checked;
  aj6.puntos = [p1, p2, p3].filter(Boolean).length; aj6.hecho = true; this.disabled = true;
  document.querySelectorAll('#sim input, #sim select').forEach(function (e) { e.disabled = true; });
  Academia.mostrarFeedback(document.getElementById('fb-ajustes'), aj6.puntos === 3 ? 'bien' : 'mal',
    '<span class="et">' + aj6.puntos + ' / 3 puntos</span>' +
    (p1 ? '✅' : '❌') + ' Sesiones: se cierran las dos desconocidas y se deja la de su móvil.<br>' +
    (p2 ? '✅' : '❌') + ' Correo de recuperación: el suyo de siempre, nunca el del intruso.<br>' +
    (p3 ? '✅' : '❌') + ' Verificación en dos pasos: activada, para que la contraseña sola no baste.');
  Extra.actualizar();
});
'''
MISIONES.append(dict(
    num=6, archivo='cuenta-robada', corto='Cuenta robada', icono='🚑', tras='S10',
    titulo='Me han robado la cuenta',
    sub='Las sesiones de clase te enseñan a evitar los ataques. Esta te enseña qué hacer cuando ya ha pasado: el plan de rescate de una cuenta robada, paso a paso.',
    descripcion='Misión extra 6 de la Academia Cyber-IES: cómo recuperar y proteger una cuenta que ha sido robada.',
    saber=defs([
        ('Cuenta comprometida', 'Cuenta en la que ha entrado otra persona sin permiso, normalmente porque ha conseguido la contraseña.'),
        ('Recuperación de cuenta', 'Proceso que ofrece el propio servicio para demostrar que la cuenta es tuya, mediante tu correo o tu teléfono de recuperación, a los que envía un código.'),
        ('Correo y teléfono de recuperación', 'Datos de contacto que la cuenta usa para devolverte el acceso. Si el intruso los cambia por los suyos, puede volver a quitarte la cuenta.'),
        ('Sesión abierta', 'Dispositivo desde el que alguien ha entrado en la cuenta y sigue conectado. Cerrar la sesión en todos los dispositivos expulsa a cualquiera que esté dentro.'),
        ('Verificación en dos pasos', 'Sistema que, además de la contraseña, pide un código que llega a tu móvil. Con la contraseña sola ya no se puede entrar.'),
        ('Plan de rescate', 'Orden de actuación ante una cuenta robada: recuperar el acceso por la vía oficial, cambiar la contraseña, cerrar todas las sesiones, revisar los datos de recuperación, activar la verificación en dos pasos, cambiar la contraseña donde se repetía y avisar a contactos y familia.'),
    ]),
    simulador=m6_sim, sim_titulo='Los ajustes de la cuenta',
    reto_intro='Primero arregla los ajustes de la cuenta de Lucas y guarda los cambios: valen hasta 3 puntos. Después acompáñale en los 7 momentos de su historia.',
    reto_html='  <div data-grupo="hist"></div>',
    informe=[('q1', 'Escribe tu plan de rescate: qué harías, en orden, si te robaran una cuenta.', 'Al menos cinco pasos.'),
             ('q2', '¿Por qué no basta con cambiar la contraseña después de recuperar la cuenta?', 'Piensa en las sesiones y en el correo de recuperación.')],
    insignia='Rescatador de Cuentas', frase='Recuperar, cerrar, proteger y avisar',
    script=init({'id': 'm06', 'num': 6, 'titulo': 'Me han robado la cuenta', 'archivo': 'cuenta-robada', 'icono': '🚑',
                 'insignia': 'Rescatador de Cuentas', 'frase': 'Recuperar, cerrar, proteger y avisar',
                 'grupos': {'hist': m6_hist}}, m6_js)))
SOL.append(('M6', m6_hist))

# ───────────────────────────── M7 · RESCATE DIGITAL ─────────────────────────────
OPS_A = ['💚 Se recupera entero', '🟡 Se recupera una versión antigua', '💔 Se pierde']
m7_arch = [
    q('📷 <b>Fotos del viaje</b> (enero), en la carpeta «Fotos» que se sincroniza con la nube.', OPS_A, 0,
      'La nube guarda el historial de versiones de 30 días: se recupera la versión de antes del ataque.'),
    q('📄 <b>Trabajo de Historia</b>, en «Documentos», con cambios hasta el 10 de marzo.', OPS_A, 1,
      'El disco externo tiene la copia del 1 de marzo: se recupera, pero sin lo hecho entre el 1 y el 10.'),
    q('🎬 <b>Vídeo del cumpleaños</b> (5 de marzo), guardado en el Escritorio.', OPS_A, 2,
      'El Escritorio no estaba en ninguna copia: se pierde.'),
    q('🎵 <b>Música</b> descargada en 2025, en «Documentos».', OPS_A, 0,
      'No ha cambiado desde 2025, así que la copia del disco externo está completa.'),
    q('📚 <b>Apuntes de clase</b>, guardados en el pendrive.', OPS_A, 2,
      'El pendrive estaba conectado durante el ataque: también se cifró, y no había otra copia.'),
    q('📜 <b>Receta de la abuela</b>, escaneada en 2024, en «Documentos».', OPS_A, 0,
      'Está en la copia del disco externo, y no ha cambiado desde entonces.'),
]
m7_preg = [
    q('Los delincuentes piden 500 euros para devolver los archivos. ¿Qué hace la familia?',
      ['Pagar enseguida', 'No pagar, recuperar lo que se pueda de las copias y denunciarlo', 'Negociar un precio más bajo'], 1,
      'Pagar no garantiza recuperar nada y financia a los delincuentes. Es la recomendación del INCIBE.'),
    q('¿Por qué el disco externo se salvó y el pendrive no?',
      ['Porque el disco es más caro', 'Porque el disco estaba desconectado durante el ataque', 'Porque el pendrive era viejo'], 1,
      'El ransomware cifra todo lo que encuentra conectado. Una copia desconectada queda fuera de su alcance.'),
    q('¿Qué dice la regla 3-2-1 de las copias de seguridad?',
      ['3 contraseñas, 2 cuentas y 1 móvil', 'Tener 3 copias, en 2 soportes distintos, y 1 de ellas fuera de casa',
       'Hacer copia 3 veces al día, 2 al mes y 1 al año'], 1,
      'Así, ni un ataque ni un accidente pueden destruir todas las copias a la vez.'),
]
m7_sim = '''  <div class="ex-sim"><h3>🖥️ El ordenador de la familia García · 15 de marzo</h3>
    <p>Esta mañana el ordenador ha amanecido con todos sus archivos cifrados y un mensaje: «Pagad 500 euros si queréis recuperarlos». Era un <b>ransomware</b>. Estas son las copias de seguridad que tenía la familia:</p>
    <table class="ex-tabla"><thead><tr><th>Copia</th><th>Qué guardaba</th><th>Estado tras el ataque</th></tr></thead><tbody>
      <tr><td>💽 Disco externo</td><td>Copia completa de «Documentos», hecha el <b>1 de marzo</b>. El Escritorio no se copiaba.</td><td>✅ Estaba guardado en un cajón, desconectado: está intacto.</td></tr>
      <tr><td>☁️ Nube</td><td>Solo la carpeta «Fotos», sincronizada al momento. Guarda las versiones antiguas de los últimos 30 días.</td><td>⚠️ Ha subido las fotos cifradas, pero conserva las versiones de antes del ataque.</td></tr>
      <tr><td>🔌 Pendrive</td><td>Los apuntes de clase. No tenían otra copia.</td><td>❌ Estaba conectado al ordenador: también se ha cifrado.</td></tr>
    </tbody></table></div>'''
MISIONES.append(dict(
    num=7, archivo='rescate', corto='Rescate digital', icono='💾', tras='S17',
    titulo='Rescate digital',
    sub='Un ransomware ha cifrado el ordenador de una familia. Lo que se salva no depende de pagar, sino de las copias de seguridad que tenían. Decide qué archivos se recuperan.',
    descripcion='Misión extra 7 de la Academia Cyber-IES: ransomware, copias de seguridad y regla 3-2-1.',
    saber=defs([
        ('Copia de seguridad', 'Duplicado de tus archivos guardado en otro soporte, para recuperarlos si los originales se pierden o se dañan.'),
        ('Soporte', 'Lugar físico o en internet donde se guardan los datos: el disco del ordenador, un disco externo, un pendrive, la nube.'),
        ('Ransomware', 'Programa malicioso que cifra los archivos de un dispositivo para que no se puedan abrir y pide un rescate para devolverlos.'),
        ('Copia desconectada', 'Copia guardada en un soporte que no está conectado al ordenador. Un ransomware solo cifra lo que tiene a su alcance, así que no puede tocarla.'),
        ('Historial de versiones', 'Función de muchos servicios en la nube que guarda las versiones anteriores de cada archivo durante un tiempo y permite volver a una de ellas.'),
        ('Regla 3-2-1', 'Pauta para organizar las copias: tener 3 copias de los datos importantes, en 2 soportes distintos, con 1 de ellas fuera de casa o en la nube.'),
    ]),
    simulador=m7_sim, sim_titulo='La escena del ataque',
    reto_intro='Decide qué pasa con cada uno de los 6 archivos y contesta las 3 preguntas.',
    reto_html='  <h3 style="font-family:var(--cond);margin-top:8px">Los archivos</h3>\n  <div data-grupo="arch"></div>\n  <h3 style="font-family:var(--cond);margin-top:14px">Preguntas</h3>\n  <div data-grupo="preg"></div>',
    informe=[('q1', 'Diseña un plan de copias de seguridad para los archivos importantes de una familia.', 'Qué se copia, dónde, cada cuánto y cuál queda desconectada. Sin datos reales.'),
             ('q2', '¿Por qué no es buena idea pagar el rescate?', 'Da al menos dos motivos.')],
    insignia='Rescatador Digital', frase='La mejor defensa es una copia desconectada',
    script=init({'id': 'm07', 'num': 7, 'titulo': 'Rescate digital', 'archivo': 'rescate', 'icono': '💾',
                 'insignia': 'Rescatador Digital', 'frase': 'La mejor defensa es una copia desconectada',
                 'grupos': {'arch': m7_arch, 'preg': m7_preg}})))
SOL.append(('M7', m7_arch + m7_preg))

# ───────────────────────────── M8 · DISEÑA UNA MISIÓN ─────────────────────────────
m8_preg = [
    q('¿Qué hace que un caso de práctica sea bueno?',
      ['Que sea imposible de resolver', 'Que la situación sea creíble y las pistas se puedan encontrar', 'Que tenga muchísimo texto'], 1,
      'Un buen caso se parece a la realidad y se puede resolver con lo aprendido.'),
    q('En tu caso, ¿qué datos personales puedes usar?',
      ['Los de un compañero de clase', 'Solo datos inventados', 'Los míos'], 1,
      'Un caso de práctica nunca lleva datos reales de nadie.'),
    q('¿Para qué sirve la explicación final de la solución?',
      ['Para que el compañero aprenda por qué era una trampa', 'Para nada', 'Para que el caso sea más largo'], 0,
      'Sin la explicación el compañero sabe si acertó, pero no aprende a reconocer la próxima trampa.'),
]
m8_sim = '''  <div class="ex-sim" id="sim">
    <h3>🛠️ Taller de misiones</h3>
    <p>Rellena las cinco partes. Debajo verás cómo la verán tus compañeros. Todo debe ser <b>inventado</b>: ni nombres ni datos de personas reales.</p>
    <p><label for="d-tit"><b>1. Título del caso</b></label><input type="text" id="d-tit" placeholder="Ej.: El premio que nadie ganó"></p>
    <p><label for="d-sit"><b>2. La situación</b> (qué le pasa a quién, inventado)</label><textarea id="d-sit" rows="3"></textarea></p>
    <p><label for="d-msg"><b>3. El mensaje, la web o la publicación sospechosa</b> (tal como lo vería la víctima)</label><textarea id="d-msg" rows="3"></textarea></p>
    <p><label for="d-pis"><b>4. Las pistas</b>: al menos tres señales de que es una trampa, una por línea</label><textarea id="d-pis" rows="3"></textarea></p>
    <p><label for="d-sol"><b>5. La solución</b>: qué debería hacer la víctima y por qué</label><textarea id="d-sol" rows="3"></textarea></p>
    <p><button type="button" class="btn-acad" id="d-comp">✔ Revisar mi misión</button>
       <button type="button" class="btn-acad secundario" id="d-txt">📄 Descargar mi misión (texto)</button></p>
    <div class="feedback" id="fb-dis"></div>
    <div class="ex-res" id="d-prev"></div>
  </div>'''
m8_js = r'''let ds8 = { puntos: 0, hecho: false };
const EXTRA_HOOKS = {
  extraTotal: 5,
  extraPuntos: function () { return ds8.puntos; },
  extraHecho: function () { return ds8.hecho; }
};
(function () {
  var ids = ['d-tit', 'd-sit', 'd-msg', 'd-pis', 'd-sol'];
  var nombres = ['el título', 'la situación', 'el mensaje sospechoso', 'las pistas', 'la solución'];
  var datos = Academia.getSesion('m08');
  function esc(s) { return s.replace(/[&<>"]/g, function (c) { return {'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;'}[c]; }); }
  function val(i) { return document.getElementById(i).value.trim(); }
  function pinta() {
    var pistas = val('d-pis').split('\n').filter(function (l) { return l.trim(); });
    document.getElementById('d-prev').innerHTML = '<b>Vista previa · así lo verán tus compañeros</b><br><br>' +
      '<b style="font-size:1.1rem">🕵️ ' + esc(val('d-tit') || 'Título del caso') + '</b><br>' + esc(val('d-sit') || 'La situación…') +
      '<div style="border:1px dashed var(--acad-violeta);border-radius:8px;padding:8px 10px;margin:8px 0;background:#fff">' + esc(val('d-msg') || 'El mensaje sospechoso…').replace(/\n/g, '<br>') + '</div>' +
      '<b>¿Es una trampa? ¿Qué harías?</b><details style="margin-top:6px"><summary>Ver la solución</summary>' +
      (pistas.length ? '<ul>' + pistas.map(function (p) { return '<li>' + esc(p) + '</li>'; }).join('') + '</ul>' : '') + esc(val('d-sol')) + '</details>';
  }
  ids.forEach(function (i) {
    var e = document.getElementById(i);
    if (datos[i]) e.value = datos[i];
    e.addEventListener('input', function () { Academia.setSesion('m08', { [i]: e.value }); pinta(); });
  });
  document.getElementById('d-comp').addEventListener('click', function () {
    var falta = [], pts = 0;
    ids.forEach(function (i, k) {
      var v = val(i), ok;
      if (i === 'd-tit') ok = v.length >= 6;
      else if (i === 'd-pis') ok = v.split('\n').filter(function (l) { return l.trim().length >= 6; }).length >= 3;
      else ok = Academia.respuestaInformeValida(v, 10).ok;
      if (ok) pts++; else falta.push(nombres[k]);
    });
    ds8.puntos = pts; ds8.hecho = pts === 5;
    Academia.mostrarFeedback(document.getElementById('fb-dis'), ds8.hecho ? 'bien' : 'mal',
      '<span class="et">' + pts + ' / 5 partes completas</span>' + (ds8.hecho ? 'Tu misión está lista. Descárgala en texto y súbela a Moodle junto con la insignia.'
        : 'Te falta completar: ' + falta.join(', ') + '. Las pistas, tres como mínimo, una por línea.'));
    Extra.actualizar();
  });
  document.getElementById('d-txt').addEventListener('click', function () {
    var t = 'MISIÓN DISEÑADA POR: ' + (Academia.getNombre1() || '') + (Academia.getNombre2() ? ' y ' + Academia.getNombre2() : '') + '\n\n' +
      'TÍTULO: ' + val('d-tit') + '\n\nSITUACIÓN:\n' + val('d-sit') + '\n\nMENSAJE SOSPECHOSO:\n' + val('d-msg') +
      '\n\nPISTAS:\n' + val('d-pis') + '\n\nSOLUCIÓN:\n' + val('d-sol') + '\n';
    var a = document.createElement('a');
    a.href = URL.createObjectURL(new Blob([t], { type: 'text/plain;charset=utf-8' }));
    a.download = 'M08-mi-mision-' + (Academia.getNombre1() || 'agente').replace(/\s+/g, '_') + '.txt';
    document.body.appendChild(a); a.click(); a.remove();
  });
  pinta();
})();
'''
MISIONES.append(dict(
    num=8, archivo='disena', corto='Diseña una misión', icono='🛠️', tras='S18',
    titulo='Diseña una misión para tu clase',
    sub='Has resuelto muchos casos. Ahora te toca crear uno: una trampa inventada, con sus pistas y su solución, que el profesor podrá usar con tus compañeros.',
    descripcion='Misión extra 8 de la Academia Cyber-IES: diseñar un caso de ciberseguridad ficticio con pistas y solución.',
    saber=defs([
        ('Caso de práctica', 'Situación inventada que se parece a una real y sirve para entrenar a otros a reconocer un ataque sin correr ningún riesgo.'),
        ('Verosimilitud', 'Cualidad de lo que parece real. Un caso verosímil usa el tipo de mensajes, webs o publicaciones que de verdad llegan a los alumnos.'),
        ('Señal de alarma', 'Detalle que delata la trampa: urgencia, premio demasiado bueno, dominio falso, petición de datos o dinero, remitente desconocido, faltas de ortografía… Son las que has visto en las sesiones.'),
        ('Solución', 'Lo que debería hacer la víctima y el motivo, explicado con las señales de alarma del caso.'),
        ('Datos ficticios', 'Nombres, cuentas, teléfonos y webs inventados. Un caso de práctica nunca usa datos de personas o empresas reales.'),
    ]),
    simulador=m8_sim, sim_titulo='El taller de misiones',
    reto_intro='Primero completa tu misión en el taller y pulsa «Revisar mi misión»: cada parte completa vale 1 punto, hasta 5. Después contesta las 3 preguntas.',
    reto_html='  <div data-grupo="preg"></div>',
    informe=[('q1', '¿Qué sesión de la Academia te ha inspirado tu caso y qué querías que aprendieran tus compañeros?', 'Nombra la sesión y la idea principal.'),
             ('q2', '¿Qué ha sido lo más difícil de diseñar la misión: la situación, el mensaje o las pistas? ¿Por qué?', 'Cuenta cómo lo resolviste.')],
    insignia='Diseñador de Misiones', frase='Quien sabe crear la trampa, sabe evitarla',
    script=init({'id': 'm08', 'num': 8, 'titulo': 'Diseña una misión para tu clase', 'archivo': 'disena', 'icono': '🛠️',
                 'insignia': 'Diseñador de Misiones', 'frase': 'Quien sabe crear la trampa, sabe evitarla',
                 'grupos': {'preg': m8_preg}}, m8_js)))
SOL.append(('M8', m8_preg))


def main(repo):
    dest = os.path.join(repo, 'trimestres', 't3-ciberseguridad', 'extra')
    os.makedirs(dest, exist_ok=True)
    with open(os.path.join(dest, 'extra.js'), 'w', encoding='utf-8', newline='\n') as f:
        f.write(EXTRA_JS)
    with open(os.path.join(dest, 'extra.css'), 'w', encoding='utf-8', newline='\n') as f:
        f.write(EXTRA_CSS)
    for m in MISIONES:
        with open(os.path.join(dest, 'm0%d.html' % m['num']), 'w', encoding='utf-8', newline='\n') as f:
            f.write(pagina(m))
    sol = ['# Misiones extra · soluciones (privado)\n',
           'Generado por `documentacion/generadores-extra/gen_extra.py`.\n',
           'M3: mensaje en claro: ' + claro.replace('ANOS', 'AÑOS') + '\n']
    for nom, items in SOL:
        sol.append('\n## ' + nom + '\n')
        for i, it in enumerate(items, 1):
            p = it['p'].replace('<b>', '**').replace('</b>', '**').replace('<code>', '`').replace('</code>', '`')
            sol.append('%d. %s → **%s**\n' % (i, p, it['ops'][it['ok']]))
    sol.append('\nM6 ajustes: cerrar las sesiones de Moscú y Lagos (no la del móvil de Lucas), poner su correo de recuperación y activar la verificación en dos pasos.\n')
    sol.append('M8: puntos automáticos por las 5 partes completas; el contenido lo valora el profesor (archivo .txt que suben).\n')
    sd = os.path.join(repo, '_soluciones')
    os.makedirs(sd, exist_ok=True)
    with open(os.path.join(sd, 'extra-soluciones.md'), 'w', encoding='utf-8', newline='\n') as f:
        f.write(''.join(sol))
    print('Misiones extra generadas en', dest)


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else '.')
