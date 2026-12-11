/* wf-b2b.v1.js: adds the "B2B" tab (B2B demand generation, MQL to SQL) to /cases, after the Marketplaces tab.
   Loaded from index.html right after wf-affiliate.v14.js (it reuses that script's tab styles). Remove the script tag to remove the tab.
   Case page: /b2b/ */
;(function () {
  /* ES/PT strings for the tab, merged into the site dictionary (wf-i18n) the same way wf-affiliate does. */
  var MINE = {"aecxcm": ["B2B · Generación de demanda · MQL a SQL · Enrutamiento en CRM", "B2B · Geração de demanda · MQL a SQL · Roteamento no CRM"], "1vnsbi2": ["Generación de demanda B2B", "Geração de demanda B2B"], "10qp28e": ["Modelo ilustrativo", "Modelo ilustrativo"], "ght69j": ["Del interés inbound al pipeline de ventas calificado: un modelo de cuentas con puntaje, un SLA de traspaso de un día, enrutamiento por segmento y el tablero que el equipo ejecutivo lee cada lunes. Cada cifra es Modelada para mostrar el método.", "Do interesse inbound ao pipeline de vendas qualificado: um modelo de contas com pontuação, um SLA de passagem de um dia, roteamento por segmento e o painel que a diretoria lê toda segunda. Cada número é Modelado para mostrar o método."], "4zftyz": ["Tablero", "Painel"], "z3u3se": ["Puntaje", "Pontuação"], "10zfdtq": ["Playbook", "Playbook"], "tpzy3": ["Tablero · Embudo de MQL a SQL", "Painel · Funil de MQL a SQL"], "1aw2ne7": ["Tablero de pipeline", "Painel de pipeline"], "tfvyeg": ["Aceptación de MQL a SQL · Modelado", "Aceitação de MQL a SQL · Modelado"], "1h71coh": ["SQL por mes", "SQLs por mês"], "1hp7jlz": ["Costo por SQL", "Custo por SQL"], "lbfu2z": ["Ver caso →", "Ver case →"], "13myce0": ["Puntaje · Fit + engagement", "Pontuação · Fit + engajamento"], "1avbllb": ["Modelo de lead scoring", "Modelo de lead scoring"], "gufwf0": ["Umbral de MQL sobre 100", "Limite de MQL em 100"], "1a4oly7": ["Puntos de fit y engagement", "Pontos de fit e engajamento"], "xy0wl5": ["30 días", "30 dias"], "67pi88": ["Caducidad del engagement", "Decaimento do engajamento"], "mckoal": ["Playbook · Primeros 90 días", "Playbook · Primeiros 90 dias"], "vxp0fu": ["Despliegue de 90 días", "Implantação em 90 dias"], "tsvpi9": ["SLA de velocidad de respuesta", "SLA de velocidade de resposta"], "14t4d7e": ["Pasos del traspaso", "Etapas da passagem"], "mpbnrq": ["Semana 10", "Semana 10"], "h8adkd": ["Tablero ejecutivo en vivo", "Painel executivo no ar"], "1vo2tdt": ["Aceptación de MQL a SQL", "Aceitação de MQL a SQL"], "162rg69": ["128 de 320 MQL aceptados por ventas cada mes · Modelado", "128 de 320 MQLs aceitos por vendas a cada mês · Modelado"], "10xfsj9": ["Velocidad de respuesta", "Velocidade de resposta"], "1s32quk": ["Mediana, frente a un SLA de 24 horas", "Mediana, contra um SLA de 24 horas"], "1sdrdtq": ["Combinado en seis canales", "Combinado em seis canais"], "ssjcpo": ["Clientes nuevos", "Novos clientes"], "154fpub": ["Por mes a partir de 1.000 leads activos", "Por mês a partir de 1.000 leads engajados"], "cscafh": ["Etapa", "Etapa"], "qlccky": ["Por mes", "Por mês"], "qse9b9": ["Conversión", "Conversão"], "171lv90": ["Responsable", "Responsável"], "lsg1le": ["Nivel de servicio", "Nível de serviço"], "17zfl6g": ["Lead activo", "Lead engajado"], "nizw27": ["Marketing", "Marketing"], "xsw9tj": ["El nurture empieza el mismo día", "O nurture começa no mesmo dia"], "gt05k": ["Enrutado en 1 hora", "Roteado em 1 hora"], "czo7yv": ["Ventas", "Vendas"], "558njx": ["Primer contacto en 24 horas", "Primeiro contato em 24 horas"], "1iqgy4a": ["Oportunidad", "Oportunidade"], "1wruubc": ["Propuesta en 5 días", "Proposta em 5 dias"], "2m0pig": ["Cerrado ganado", "Fechado ganho"], "u0kwyv": ["US$ 1.339 de costo por cliente nuevo", "US$ 1.339 de custo por novo cliente"], "1skbuf3": ["Alcance.", "Escopo."], "1chynmz": ["Un modelo ilustrativo, no el resultado de un cliente concreto. Volúmenes, tasas y costos son Modelados a partir de benchmarks B2B publicados y de mis propios rangos operativos; la lógica de puntaje, las reglas de traspaso y la secuencia de 90 días son las que aplico.", "Um modelo ilustrativo, não o resultado de um cliente específico. Volumes, taxas e custos são Modelados a partir de benchmarks B2B publicados e das minhas faixas operacionais; a lógica de pontuação, as regras de passagem e a sequência de 90 dias são as que eu aplico."], "1ay3oee": ["Secciones de generación de demanda B2B", "Seções de geração de demanda B2B"], "1oniwqr": ["Logo de Wendel Freitas", "Logo de Wendel Freitas"]};
  try {
    if (window.WF_I18N) { for (var k in MINE) if (!(k in window.WF_I18N)) window.WF_I18N[k] = MINE[k]; }
    else {
      var store;
      Object.defineProperty(window, 'WF_I18N', { configurable: true, enumerable: true, get: function () { return store; }, set: function (v) { if (v) for (var k in MINE) if (!(k in v)) v[k] = MINE[k]; store = v; } });
    }
  } catch (e) {}
})();
(function () {
  if (!/^\/cases\/?$/.test(location.pathname)) return;
  var H0 = location.hash;
  var BASE = '/b2b/';
  var UTM = '?utm_source=wendelfreitas&utm_medium=cases&utm_campaign=b2b_case&utm_content=';
  var MARK = '/b2b/wf-mark.svg';
  var extra = [
    '#wf-b2b .lv3 a img{max-width:84px}',
    '#wf-b2b .cv .lgw img{height:22px}',
    '#wf-b2b .pf .mk{background:#c8f135;color:#0a0a0a}',
    '#wf-b2b .pf .sl{background:#25F4EE;color:#0a0a0a}',
    '#wf-b2b .pf i{font:800 9px/1 "JetBrains Mono",monospace;letter-spacing:1px;width:auto;padding:0 7px;height:24px;border-radius:7px}',
    '#wf-b2b td .own{font:600 9px/1 "JetBrains Mono",monospace;letter-spacing:1.2px;text-transform:uppercase;border-radius:99px;padding:4px 8px;border:1px solid #333;white-space:nowrap}',
    '#wf-b2b td .own.mk{color:#c8f135;border-color:rgba(200,241,53,.5)}#wf-b2b td .own.sl{color:#25F4EE;border-color:rgba(37,244,238,.5)}',
    '#wf-b2b .mtag{font:700 9px/1 "JetBrains Mono",monospace;letter-spacing:1.5px;text-transform:uppercase;color:#F2B84B;border:1px solid rgba(242,184,75,.45);border-radius:99px;padding:4px 8px;margin-left:8px;vertical-align:middle}',
    '#wf-b2b .grid{grid-template-columns:repeat(3,minmax(0,1fr))!important;max-width:760px}',
    '@media(max-width:900px){#wf-b2b .grid{max-width:none}}',
    '#wf-b2b .cv .cvi{background-size:cover;background-position:center top}',
    '#wf-b2b .cv .cvb{display:none}'
  ].join('\n');
  var CARDS = [
    { id: 'overview', img: '/b2b/thumb.webp', tag: 'Dashboard · MQL to SQL funnel', title: 'Pipeline dashboard', k: [['40%', 'MQL to SQL acceptance · Modeled'], ['128', 'SQLs per month'], ['$188', 'Cost per SQL']] },
    { id: 'scoring', img: '/b2b/thumb-scoring.webp', tag: 'Scoring · Fit + engagement', title: 'Lead scoring model', k: [['55', 'MQL threshold out of 100'], ['60 / 40', 'Fit and engagement points'], ['30 days', 'Engagement decay']] },
    { id: 'playbook', img: '/b2b/thumb-playbook.webp', tag: 'Playbook · First 90 days', title: '90-day rollout', k: [['24h', 'Speed-to-lead SLA'], ['5', 'Handoff steps'], ['Week 10', 'Executive dashboard live']] }
  ];
  function panel() {
    var h = '<div class="eb">B2B · Demand generation · MQL to SQL · CRM routing</div>';
    h += '<h2>B2B demand generation <span class="mtag">Illustrative model</span></h2>';
    h += '<p class="sub">From inbound interest to qualified sales pipeline: a scored account model, a one-day handoff SLA, routing by segment, and the dashboard the executive team reads every Monday. Every figure is Modeled to show the method.</p>';
    var SUB = [['overview', 'Dashboard'], ['scoring', 'Scoring'], ['playbook', 'Playbook']];
    h += '<nav class="lv3" aria-label="B2B demand generation sections"><span class="tr"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M6 3v10a3 3 0 0 0 3 3h11M16 12l4 4-4 4"/></svg>B2B</span>' + SUB.map(function (s) { return '<a ' + (s[0] === 'overview' ? 'class="ov" ' : '') + 'href="' + BASE + UTM + 'subnav_' + s[0] + '#' + s[0] + '">' + s[1] + '</a>'; }).join('') + '</nav>';
    h += '<div class="big"><div class="hot"><span>MQL to SQL acceptance</span><b>40%</b><small>128 of 320 MQLs accepted by sales each month · Modeled</small></div>';
    h += '<div><span>Speed to lead</span><b>3.5h</b><small>Median, against a 24-hour SLA</small></div><div><span>Cost per SQL</span><b>$188</b><small>Blended across six channels</small></div><div><span>New customers</span><b>18</b><small>Per month from 1,000 engaged leads</small></div></div>';
    h += '<div class="tw"><table><thead><tr><th>Stage</th><th>Per month</th><th>Conversion</th><th>Owner</th><th>Service level</th></tr></thead><tbody>';
    h += '<tr><td>Engaged lead</td><td>1,000</td><td>—</td><td><span class="own mk">Marketing</span></td><td>Nurture starts same day</td></tr>';
    h += '<tr><td>MQL</td><td>320</td><td>32%</td><td><span class="own mk">Marketing</span></td><td>Routed within 1 hour</td></tr>';
    h += '<tr><td>SQL</td><td>128</td><td>40%</td><td><span class="own sl">Sales</span></td><td>First contact in 24 hours</td></tr>';
    h += '<tr><td>Opportunity</td><td>51</td><td>40%</td><td><span class="own sl">Sales</span></td><td>Proposal in 5 days</td></tr>';
    h += '<tr class="t"><td>Closed-won</td><td>18</td><td>35%</td><td></td><td>$1,339 cost per new customer</td></tr></tbody></table></div>';
    h += '<div class="scope"><span><b>Scope.</b> An illustrative model, not a named client result. Volumes, rates and costs are Modeled from published B2B benchmarks and my own operating ranges; the scoring logic, handoff rules and 90-day sequence are the ones I run.</span></div>';
    h += '<div class="grid">';
    CARDS.forEach(function (c) {
      h += '<a class="c" href="' + BASE + UTM + c.id + '#' + c.id + '">';
      h += '<div class="cv"><span class="cvw"><span class="cvb"></span><span class="cvi" style="background-image:url(\'' + c.img + '\')"></span></span><span class="lgw"><img src="' + MARK + '" alt="Wendel Freitas logo"></span></div><div class="cb">';
      h += '<div class="tg">' + c.tag + '</div><h3>' + c.title + '</h3><div class="pf"><i class="mk">MQL</i><i class="sl">SQL</i></div>';
      h += '<div class="k">' + c.k.map(function (x) { return '<div><b>' + x[0] + '</b><span>' + x[1] + '</span></div>'; }).join('') + '</div>';
      h += '<div class="go">View Case Study →</div></div></a>';
    });
    h += '</div>';
    var gi = h.indexOf('<div class="grid">'), g = h.slice(gi); h = h.slice(0, gi); var ni = h.indexOf('</nav>') + 6; return h.slice(0, ni) + g + h.slice(ni);
  }
  function setup() {
    if (document.getElementById('wf-b2b-tab')) return true;
    var atab = document.getElementById('wf-aff-tab'), acss = document.getElementById('wf-aff-css');
    var mtab = document.getElementById('wf-mkt-tab');
    if (!atab || !acss || !mtab) return false;
    var bar = atab.parentElement, host = bar.parentElement;
    var tab = atab.cloneNode(true);
    tab.id = 'wf-b2b-tab'; tab.textContent = 'B2B'; var ina = [].slice.call(bar.children).filter(function (b) { return b !== atab && b !== mtab && b !== tab && !/border-\[#c8f135\]/.test(b.className); })[0]; if (ina) tab.className = ina.className;
    bar.appendChild(tab);
    if (!document.getElementById('wf-b2b-css')) { var st = document.createElement('style'); st.id = 'wf-b2b-css'; st.textContent = acss.textContent.split('#wf-aff').join('#wf-b2b').split('#wf-b2b-tab').join('#wf-aff-tab') + '\n@media(max-width:640px){[data-wf-tabs] #wf-b2b-tab{grid-column:auto}}\n' + extra; document.head.appendChild(st); }
    var box = document.createElement('div'); box.id = 'wf-b2b'; box.style.display = 'none'; box.innerHTML = panel();
    host.appendChild(box);
    var ACT = null, INA = null;
    function grab() { [].slice.call(bar.children).forEach(function (b) { if (b === tab || b.id === 'wf-aff-tab' || b.id === 'wf-mkt-tab') return; if (/border-\[#c8f135\]/.test(b.className)) { if (!ACT) ACT = b.className; } else if (!INA) INA = b.className; }); }
    function paint(on) { grab(); if (!ACT || !INA) return; [].slice.call(bar.children).forEach(function (b) { b.className = (b === on) ? ACT : INA; }); }
    function open() {
      paint(tab);
      [].slice.call(host.children).filter(function (e) { return e !== bar && e !== box && e.style.display !== 'none'; }).forEach(function (e) { e.setAttribute('data-wf-b', e.style.display || ''); e.style.display = 'none'; });
      box.style.display = ''; bar.classList.add('wf-b2b-on');
      try { var s = host.closest('section'); if (s) s.classList.add('wf-aff-sec'); document.documentElement.classList.add('wf-aff-mode'); } catch (e) {}
      try { history.replaceState(null, '', location.pathname + '#b2b'); } catch (e) {}
    }
    function close(b) {
      box.style.display = 'none'; bar.classList.remove('wf-b2b-on'); document.documentElement.classList.remove('wf-aff-mode');
      if (b) paint(b);
      [].slice.call(host.querySelectorAll('[data-wf-b]')).forEach(function (e) { e.style.display = e.getAttribute('data-wf-b'); e.removeAttribute('data-wf-b'); });
    }
    tab.addEventListener('click', function (e) { e.preventDefault(); e.stopPropagation(); open(); });
    bar.addEventListener('click', function (e) {
      var b = e.target.closest ? e.target.closest('button') : null;
      if (e.isTrusted && b && b !== tab && bar.classList.contains('wf-b2b-on')) close(b);
    }, true);
    if (H0 === '#b2b') { open(); [600, 1200, 2500, 4000].forEach(function (t) { setTimeout(function () { if (box.style.display === 'none') open(); else paint(tab); }, t); }); setTimeout(function () { try { bar.scrollIntoView({ block: 'start' }); window.scrollBy(0, -90); } catch (e) {} }, 300); }
    return true;
  }
  var tries = 0;
  function start() { var iv = setInterval(function () { tries++; if (setup() || tries > 80) clearInterval(iv); }, 300); new MutationObserver(function () { if (!document.getElementById('wf-b2b-tab')) setup(); }).observe(document.body, { childList: true, subtree: true }); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start();
})();
