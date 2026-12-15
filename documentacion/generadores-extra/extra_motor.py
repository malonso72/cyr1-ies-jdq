# -*- coding: utf-8 -*-
"""Motor común de las Misiones extra (extra.js y extra.css) y plantilla de página."""

EXTRA_JS = r"""/* ═══════════════════════════════════════════════════════════════
   Academia Cyber-IES · Misiones extra (voluntarias)
   Motor común: preguntas del reto, informe e insignia.
   Lo genera documentacion/generadores-extra/gen_extra.py: no editar a mano.
   ═══════════════════════════════════════════════════════════════ */
const Extra = {
  cfg: null,
  resp: {},

  init(cfg) {
    Extra.cfg = cfg;
    Object.keys(cfg.grupos).forEach(Extra.pintar);
    document.querySelectorAll('.informe-pregunta textarea').forEach(function (ta) {
      const datos = Academia.getSesion(cfg.id);
      if (datos[ta.dataset.q]) ta.value = datos[ta.dataset.q];
      const cnt = document.getElementById('cnt-' + ta.dataset.q);
      const pinta = function () { cnt.textContent = (ta.value.trim().match(/\S+/g) || []).length + ' palabras'; };
      pinta();
      ta.addEventListener('input', function () { pinta(); Academia.setSesion(cfg.id, { [ta.dataset.q]: ta.value }); });
    });
    Extra.actualizar();
  },

  pintar(g) {
    const cont = document.querySelector('[data-grupo="' + g + '"]');
    const items = Extra.cfg.grupos[g];
    cont.innerHTML = items.map(function (it, i) {
      return '<div class="ex-item" id="ex-' + g + '-' + i + '">' +
        '<div class="ex-p">' + (it.n || (i + 1) + '.') + ' ' + it.p + '</div>' +
        '<div class="ex-ops">' + it.ops.map(function (o, k) {
          return '<button type="button" class="ex-op" onclick="Extra.responder(\'' + g + '\',' + i + ',' + k + ')">' + o + '</button>';
        }).join('') + '</div><div class="ex-exp" hidden></div></div>';
    }).join('');
  },

  responder(g, i, k) {
    const clave = g + ':' + i;
    if (clave in Extra.resp) return;
    const it = Extra.cfg.grupos[g][i];
    const bien = (k === it.ok);
    Extra.resp[clave] = bien;
    const caja = document.getElementById('ex-' + g + '-' + i);
    caja.querySelectorAll('.ex-op').forEach(function (b, j) {
      b.disabled = true;
      if (j === it.ok) b.classList.add('correcta');
      else if (j === k) b.classList.add('incorrecta');
    });
    const exp = caja.querySelector('.ex-exp');
    exp.hidden = false;
    exp.className = 'ex-exp ' + (bien ? 'bien' : 'mal');
    exp.innerHTML = (bien ? '✅ ' : '❌ ') + it.explica;
    Extra.actualizar();
  },

  totalItems() {
    return Object.keys(Extra.cfg.grupos).reduce(function (s, g) { return s + Extra.cfg.grupos[g].length; }, 0);
  },
  total() { return Extra.totalItems() + (Extra.cfg.extraTotal || 0); },
  puntos() {
    const a = Object.keys(Extra.resp).filter(function (k) { return Extra.resp[k]; }).length;
    return a + (Extra.cfg.extraPuntos ? Extra.cfg.extraPuntos() : 0);
  },
  pendientes() {
    let p = Extra.totalItems() - Object.keys(Extra.resp).length;
    if (Extra.cfg.extraHecho && !Extra.cfg.extraHecho()) p += 1;
    return p;
  },
  actualizar() {
    const el = document.getElementById('ex-puntos');
    if (el) el.textContent = Extra.puntos() + ' / ' + Extra.total();
  },

  terminar() {
    const fb = document.getElementById('fb-informe');
    const n1 = Academia.getNombre1();
    if (!n1) {
      Academia.mostrarFeedback(fb, 'mal', '<span class="et">❌ Falta tu nombre</span>Escríbelo arriba, en «Tu nombre», para que salga en la insignia.');
      return;
    }
    const pend = Extra.pendientes();
    if (pend > 0) {
      Academia.mostrarFeedback(fb, 'mal', '<span class="et">❌ Reto sin terminar</span>Te quedan ' + pend + ' ' + (pend === 1 ? 'parte' : 'partes') + ' del reto por hacer.');
      return;
    }
    const tas = Array.from(document.querySelectorAll('.informe-pregunta textarea'));
    let detalle = '';
    tas.forEach(function (ta, i) {
      const v = Academia.respuestaInformeValida(ta.value, Extra.cfg.minPalabras || 12);
      if (!v.ok) detalle += '<br>· Pregunta ' + (i + 1) + ': ' + v.motivo + '.';
    });
    if (detalle) {
      Academia.mostrarFeedback(fb, 'mal', '<span class="et">❌ Informe incompleto</span>Responde de verdad, con frases completas.' + detalle);
      return;
    }
    Academia.ocultarFeedback(fb);
    const score = Extra.puntos(), total = Extra.total();
    Academia.marcarCompletada(Extra.cfg.id, score, total);
    const cod = Academia.codigoFinalizacion(Extra.cfg.id, score);
    const resp = {};
    tas.forEach(function (ta) { resp[ta.dataset.q] = ta.value.trim(); });
    Academia.setSesion(Extra.cfg.id, Object.assign(resp, { codigo: cod, score: score, total: total, informeCompletado: true }));
    Academia.rellenarIdentidad();
    const n2 = Academia.getNombre2();
    document.querySelectorAll('.nombres-dp [data-acad="nombre2"]').forEach(function (e) { e.textContent = n2 ? 'y ' + n2 : ''; });
    document.getElementById('res-puntos').textContent = score + ' / ' + total;
    document.getElementById('cod-final').textContent = 'CÓDIGO: ' + cod;
    const ins = document.getElementById('ex-insignia');
    ins.hidden = false;
    ins.scrollIntoView({ behavior: 'smooth', block: 'start' });
  },

  descargar() {
    const d = Academia.getSesion(Extra.cfg.id);
    const n1 = Academia.getNombre1() || 'Agente';
    Academia.descargarDiploma({
      titulo: Extra.cfg.insignia,
      subtitulo: 'Misión extra ' + Extra.cfg.num + ' · ' + Extra.cfg.titulo,
      icono: Extra.cfg.icono,
      insignia: Extra.cfg.insignia,
      nombres: [n1, Academia.getNombre2() || ' '],
      sesionNum: 'Misión extra ' + Extra.cfg.num,
      score: d.score, total: d.total,
      codigo: d.codigo,
      frase: Extra.cfg.frase
    }, 'M0' + Extra.cfg.num + '-' + Extra.cfg.archivo + '-' + n1.replace(/\s+/g, '_') + '.png');
  }
};
"""

EXTRA_CSS = r"""/* Academia Cyber-IES · Misiones extra · lo genera gen_extra.py */
.ex-bloque{background:#fff;border:1px solid var(--bd);border-radius:12px;padding:18px 22px;margin:18px 0}
.ex-bloque>h2{font-family:var(--cond);color:var(--acad-azul-mar);margin-bottom:10px;font-size:1.35rem}
.ex-bloque>h2 .n{display:inline-block;background:var(--acad-violeta);color:#fff;border-radius:6px;padding:0 9px;margin-right:8px}
.ex-def{border-left:4px solid var(--acad-violeta);background:var(--acad-violeta-cl);padding:10px 14px;margin:10px 0;border-radius:0 8px 8px 0;line-height:1.6}
.ex-def b{color:var(--acad-violeta)}
.ex-nota{background:#FFF8E1;border-left:4px solid var(--acad-oro);padding:10px 14px;border-radius:0 8px 8px 0;margin:10px 0}
.ex-item{border:1px solid var(--bd);border-radius:10px;padding:12px 14px;margin:12px 0;background:#FAFBFD}
.ex-p{font-weight:600;margin-bottom:8px;line-height:1.5}
.ex-p code,.ex-def code,.ex-sim code{font-family:var(--mono);background:#EEF1F6;padding:1px 5px;border-radius:4px;word-break:break-all}
.ex-ops{display:flex;flex-wrap:wrap;gap:8px}
.ex-op{flex:1 1 200px;text-align:left;padding:9px 12px;border:1px solid var(--bd);border-radius:8px;background:#fff;cursor:pointer;font:inherit;font-size:.95rem;line-height:1.4}
.ex-op:hover:not(:disabled){border-color:var(--acad-violeta);background:var(--acad-violeta-cl)}
.ex-op:disabled{cursor:default;opacity:.75}
.ex-op.correcta{background:#E8F5E9;border-color:#2E7D32;opacity:1}
.ex-op.incorrecta{background:#FFEBEE;border-color:#C62828;opacity:1}
.ex-exp{margin-top:8px;padding:8px 12px;border-radius:6px;font-size:.92rem;line-height:1.5}
.ex-exp.bien{background:#E8F5E9}
.ex-exp.mal{background:#FFEBEE}
.ex-marcador{font-family:var(--cond);font-size:1.15rem;text-align:center;margin:14px 0;color:var(--acad-azul-mar)}
.ex-sim{border:2px solid var(--acad-violeta);border-radius:12px;padding:14px 18px;margin:14px 0;background:#FAF8FF}
.ex-sim h3{font-family:var(--cond);color:var(--acad-violeta);margin-bottom:10px}
.ex-sim label{cursor:pointer}
.ex-sim input[type=text],.ex-sim textarea,.ex-sim select{font:inherit;padding:7px 10px;border:1px solid var(--bd);border-radius:6px;background:#fff}
.ex-sim input[type=text],.ex-sim textarea{width:100%}
.ex-sim input[type=range]{width:100%;max-width:420px;vertical-align:middle}
.ex-res{margin-top:10px;padding:10px 14px;background:#fff;border:1px solid var(--bd);border-radius:8px;line-height:1.7}
.ex-res b{color:var(--acad-violeta)}
.ex-mono{font-family:var(--mono);font-size:1.05rem;letter-spacing:1px;word-break:break-word}
.ex-tabla{border-collapse:collapse;width:100%;font-size:.93rem;margin:8px 0}
.ex-tabla th,.ex-tabla td{border:1px solid #CBD5E1;padding:5px 8px;text-align:left;vertical-align:top}
.ex-tabla th{background:#EEE9F8}
.ex-insignia-zona{margin-top:18px}
@media (max-width:600px){.acad-identidad .pareja{grid-template-columns:1fr}.ex-bloque{padding:14px}}
"""

URL = 'https://cyr1-ies-jdq.malonso72.workers.dev/trimestres/t3-ciberseguridad/extra/'


def pagina(m):
    """m: dict con num, archivo, titulo, icono, tras, sub, descripcion, saber, simulador,
    reto_intro, informe [(id, pregunta, ayuda)], insignia, frase, script (JS propio con
    la llamada a Extra.init)."""
    informe = '\n'.join(
        '  <div class="informe-pregunta"><label for="inf-{q}">{i}. {p}</label><p class="ayuda">{a}</p>'
        '<textarea id="inf-{q}" data-q="{q}" placeholder="Escribe tu respuesta..."></textarea>'
        '<div class="contador-palabras" id="cnt-{q}">0 palabras</div></div>'.format(q=q, i=i + 1, p=p, a=a)
        for i, (q, p, a) in enumerate(m['informe']))
    return f'''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="theme-color" content="#5B3D9B">
<link rel="icon" type="image/svg+xml" href="../../../favicon.svg">
<title>Misión extra {m['num']} · {m['titulo']} · Academia Cyber-IES</title>
<link rel="canonical" href="{URL}m0{m['num']}.html">
<meta name="description" content="{m['descripcion']}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Barlow:wght@300;400;500;600;700&family=Barlow+Condensed:wght@600;700&family=JetBrains+Mono:wght@400;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../../../assets/css/common.css">
<link rel="stylesheet" href="../assets/css/academia.css">
<link rel="stylesheet" href="extra.css">
</head>
<body>
<a href="#main-content" class="skip-link">Saltar al contenido principal</a>

<header class="curso-hd">
  <span class="curso-sb">Academia Cyber-IES · Misión extra {m['num']}</span>
</header>

<nav class="curso-navcross" role="navigation">
  <a href="../../../index.html"><span>🏠</span><span class="nc-lbl">Índice</span></a>
  <span class="nc-sep">·</span>
  <a href="../index.html#extra"><span>🎓</span><span class="nc-lbl">Academia</span></a>
  <span class="nc-sep">·</span>
  <span class="nc-current"><span>{m['icono']}</span><span class="nc-lbl">Extra {m['num']} · {m['corto']}</span></span>
</nav>

<main id="main-content">
<section class="acad-hero">
  <div class="acad-num">⭐ MISIÓN EXTRA {m['num']} DE 8 · VOLUNTARIA · DESPUÉS DE LA {m['tras']}</div>
  <h1>{m['titulo']}</h1>
  <p class="acad-sub">{m['sub']}</p>
</section>

<div class="acad-main">

<div class="ex-nota"><strong>⭐ Misión voluntaria.</strong> Puedes hacerla en clase si terminas antes la sesión, o en casa. Se hace en este orden: lees, pruebas el simulador, resuelves el reto, escribes el informe y descargas tu insignia. La insignia se sube a la tarea «Misiones extra» de Moodle.</div>

<div class="acad-identidad">
  <div class="pareja">
    <div><label for="nombre1">Tu nombre</label><input type="text" id="nombre1" data-acad="nombre1" placeholder="Nombre y apellido"></div>
    <div><label for="nombre2">Compañero/a (si la hacéis en pareja)</label><input type="text" id="nombre2" data-acad="nombre2" placeholder="Opcional"></div>
  </div>
</div>

<section class="ex-bloque" aria-labelledby="h-saber">
  <h2 id="h-saber"><span class="n">1</span>Lo que necesitas saber</h2>
{m['saber']}
</section>

<section class="ex-bloque" aria-labelledby="h-sim">
  <h2 id="h-sim"><span class="n">2</span>{m.get('sim_titulo', 'El simulador')}</h2>
{m['simulador']}
</section>

<section class="ex-bloque" aria-labelledby="h-reto">
  <h2 id="h-reto"><span class="n">3</span>El reto</h2>
  <p>{m['reto_intro']} Cada pregunta se contesta una sola vez.</p>
{m.get('reto_html', '')}
  <div class="ex-marcador">Puntos del reto: <b id="ex-puntos">0</b></div>
</section>

<section class="ex-bloque" aria-labelledby="h-informe">
  <h2 id="h-informe"><span class="n">4</span>Tu informe</h2>
  <p class="intro-informe">Mínimo 12 palabras por respuesta. Se guarda en este navegador.</p>
{informe}
  <div class="feedback" id="fb-informe"></div>
  <div class="barra-acciones"><span></span><button type="button" class="btn-acad verde" onclick="Extra.terminar()">Recoger insignia ▸</button></div>
</section>

<section class="ex-bloque ex-insignia-zona" id="ex-insignia" hidden aria-labelledby="h-insignia">
  <h2 id="h-insignia"><span class="n">5</span>Tu insignia</h2>
  <div class="diploma-preview">
    <div class="titulo-dp">Academia Cyber-IES</div>
    <div class="sub-dp">Misión extra {m['num']} · {m['titulo']}</div>
    <div class="icono-dp">{m['icono']}</div>
    <p class="body-dp" style="font-style:italic">Se acredita a</p>
    <div class="nombres-dp"><span data-acad="nombre1">Agente</span> <span data-acad="nombre2"></span></div>
    <div class="insignia">{m['insignia']}</div>
    <div class="resumen-dp"><div><span>Puntos del reto:</span> <span id="res-puntos">—</span></div></div>
    <div class="codigo-final" id="cod-final">CÓDIGO: ————</div>
  </div>
  <div class="barra-acciones centro">
    <button type="button" class="btn-acad oro" onclick="Extra.descargar()">📥 Descargar insignia (PNG)</button>
    <a class="btn-acad secundario" href="../index.html#extra">⭐ Volver a las misiones extra</a>
  </div>
</section>

</div>
</main>

<footer style="text-align:center;padding:30px 14px 50px;color:var(--t2);font-size:.85rem">
  IES Jiménez de Quesada · Santa Fe (Granada)<br>
  Academia Cyber-IES · Misiones extra · Curso 2026-27 · Manuel Alonso Herrera
</footer>
<script src="../../../assets/js/common.js"></script>
<script src="../assets/js/academia.js"></script>
<script src="extra.js"></script>
<script>
{m['script']}
</script>
<script data-goatcounter="https://malonso72.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script>
</body>
</html>
'''
