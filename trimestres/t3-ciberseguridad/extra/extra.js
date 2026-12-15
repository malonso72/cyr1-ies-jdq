/* ═══════════════════════════════════════════════════════════════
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
