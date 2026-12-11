import re, json, html as H

tpl = open('marketplace.html').read()
hb = tpl.find('<body')
head = tpl[:hb]
body = tpl[hb:]

# ---------- reusable pieces from the template ----------
sprite_end = body.find('</svg>') + 6
sprite = body[body.find('<svg width="0"'):sprite_end]
logo_tpl = body[body.find('<template id="wflogo">'):body.find('</template>') + 11]
header = body[body.find('<header class="sitehdr">'):body.find('</header>') + 9]
footer = body[body.find('<footer class="sitefoot">'):body.find('</footer>') + 9]
tail = body[body.find("</body><script>'undefined'"):]

# ---------- head ----------
head = head.replace('<title>Amazon and Walmart Marketplaces | Wendel Freitas</title>',
                    '<title>B2B Demand Generation: MQL to SQL Pipeline Model | Wendel Freitas</title>')
head = re.sub(r'<meta name="description" content="[^"]*">',
              '<meta name="description" content="How Wendel de Freitas builds B2B demand generation: a scored account model, an MQL to SQL handoff with SLAs, segment routing across direct, distributor and online channels, and the executive dashboard behind it. Illustrative model.">', head)
extra_css = '''
/* b2b additions */
.vb .b.sql{background:var(--green)}
.ch.ps{background:#fff;color:#4285F4}.ch.so{background:#0866FF;color:#fff}.ch.se{background:#1f6f3a;color:#fff}.ch.em{background:var(--amber);color:#0a0a0a}.ch.di{background:#6f5bd6;color:#fff}.ch.ev{background:var(--tt);color:#0a0a0a}
.funnel{display:flex;flex-direction:column;gap:6px}
.funnel .fs{display:grid;grid-template-columns:110px 1fr 70px;gap:10px;align-items:center;font-size:.84rem}
.funnel .fs b{font-family:var(--mono);font-size:.68rem;letter-spacing:.08em;text-transform:uppercase;color:var(--muted);font-weight:500}
.funnel .fs .fb{height:34px;border-radius:6px;background:var(--panel2);position:relative;overflow:hidden}
.funnel .fs .fb i{min-width:48px;position:absolute;left:50%;top:0;bottom:0;transform:translateX(-50%);width:var(--w);background:var(--lime);border-radius:6px;display:grid;place-items:center;font:800 .82rem var(--sans);color:var(--lime-ink);letter-spacing:-.01em}
.funnel .fs:nth-child(n+3) .fb i{background:var(--green);color:#fff}
.funnel .fs:nth-child(n+5) .fb i{background:var(--deep);color:#fff}
.funnel .fs output{font:700 .78rem var(--mono);color:var(--lime);text-align:right}
.fkey{display:flex;gap:14px;flex-wrap:wrap;margin-top:12px;font-size:.74rem;color:var(--muted)}
.fkey span{display:inline-flex;align-items:center;gap:6px}.fkey i{width:10px;height:10px;border-radius:2px;display:inline-block}
.score{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}
@media(max-width:760px){.score{grid-template-columns:1fr}}
.score .panel h3{display:flex;justify-content:space-between;align-items:baseline;gap:10px}
.score .panel h3 em{font:700 .72rem var(--mono);font-style:normal;color:var(--lime)}
.score .row{grid-template-columns:1fr 100px 44px}
.score .row .t{font-size:.86rem;line-height:1.3}
.score .row .t span{display:block;font:500 .6rem var(--mono);letter-spacing:.08em;text-transform:uppercase;color:var(--muted);margin-top:2px}
.calc{display:grid;grid-template-columns:1fr 1fr;gap:18px;align-items:start}
@media(max-width:820px){.calc{grid-template-columns:1fr}}
.sl{display:flex;flex-direction:column;gap:6px;margin-bottom:14px}
.sl label{display:flex;justify-content:space-between;font-size:.84rem;font-weight:600}
.sl label output{font-family:var(--mono);color:var(--lime);font-weight:700}
.sl input[type=range]{width:100%;accent-color:var(--lime)}
.sl small{font-size:.72rem;color:var(--muted)}
.cal{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;margin-top:18px}
@media(max-width:600px){.cal{grid-template-columns:repeat(2,minmax(0,1fr))}}
.cal>div{background:var(--panel2);border:1px solid var(--line);border-radius:10px;padding:14px;min-width:0}
.cal b{display:block;font-size:1.45rem;font-weight:800;letter-spacing:-.02em;font-variant-numeric:tabular-nums}
.cal span{display:block;font-size:.72rem;color:var(--muted);margin-top:5px}
.cal .hot{background:var(--lime);border-color:var(--lime);color:var(--lime-ink)}.cal .hot span{color:#2b3a08}
.stage-tbl td:first-child{white-space:nowrap}
.own{font:600 .62rem var(--mono);letter-spacing:.08em;text-transform:uppercase;border-radius:99px;padding:3px 8px;border:1px solid var(--line);white-space:nowrap}
.own.mk{color:var(--lime);border-color:rgba(200,241,53,.5)}.own.sl{color:var(--tt);border-color:rgba(37,244,238,.5)}
.wk{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:8px}
@media(max-width:980px){.wk{grid-template-columns:repeat(3,minmax(0,1fr))}}
@media(max-width:560px){.wk{grid-template-columns:repeat(2,minmax(0,1fr))}}
.wk .card{padding:14px}.wk .card .n{font:600 .62rem var(--mono);letter-spacing:.1em;color:var(--lime);text-transform:uppercase}
.wk .card h3{font-size:.95rem;margin-top:6px}.wk .card p{font-size:.8rem}
.wk .card .out{margin-top:10px;font:500 .68rem var(--mono);color:var(--muted);border-top:1px solid var(--line);padding-top:8px}
.illu{display:inline-flex;align-items:center;gap:6px;font:600 .64rem var(--mono);letter-spacing:.08em;text-transform:uppercase;color:var(--amber);border:1px solid rgba(242,184,75,.5);border-radius:99px;padding:4px 9px}
.flow.f5{grid-template-columns:repeat(5,1fr)}
.flow.f4{grid-template-columns:repeat(4,1fr)}
@media(max-width:980px){.flow.f4{grid-template-columns:repeat(2,1fr)}}
@media(max-width:560px){.flow.f4{grid-template-columns:1fr}}
@media(max-width:980px){.flow.f5{grid-template-columns:repeat(2,1fr)}}
@media(max-width:560px){.flow.f5{grid-template-columns:1fr}}
.hero .fun{background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:18px}
.hero .fun .eyebrow{margin-bottom:12px;display:block}

.gauges{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px;margin-top:14px}
@media(max-width:860px){.gauges{grid-template-columns:repeat(2,minmax(0,1fr))}}
.gauge{background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:14px 14px 12px;text-align:center;min-width:0}
.gauge svg{width:100%;max-width:210px;height:auto;display:block;margin:0 auto}
.gauge .track{fill:none;stroke:var(--panel2);stroke-width:14;stroke-linecap:round}
.gauge .band{fill:none;stroke:rgba(255,255,255,.26);stroke-width:14}
.gauge .val{fill:none;stroke:var(--lime);stroke-width:14;stroke-linecap:round}
.gauge .dot{fill:var(--bg);stroke:var(--lime);stroke-width:3}
.gauge .gv{fill:var(--ink);font:800 30px var(--sans);text-anchor:middle;letter-spacing:-.02em}
.gauge b{display:block;font-size:.92rem;margin-top:2px}.gauge span{display:block;font-size:.72rem;color:var(--muted);margin-top:3px}
.gauge.hot{border-color:rgba(200,241,53,.5)}
.gauge.amber .val{stroke:var(--amber)}.gauge.amber .dot{stroke:var(--amber)}
.gkey{display:flex;gap:16px;flex-wrap:wrap;margin-top:12px;font-size:.74rem;color:var(--muted)}
.gkey span{display:inline-flex;align-items:center;gap:6px}.gkey i{width:18px;height:6px;border-radius:3px;display:inline-block}
.season{display:grid;grid-template-columns:1.4fr 1fr;gap:14px;align-items:stretch}
@media(max-width:860px){.season{grid-template-columns:1fr}}
.donutwrap{display:grid;grid-template-columns:150px 1fr;gap:14px;align-items:center}
@media(max-width:480px){.donutwrap{grid-template-columns:1fr}}
.donut{width:100%;max-width:170px;height:auto}
.donut .dv{fill:var(--ink);font:800 30px var(--sans);text-anchor:middle;letter-spacing:-.02em}
.donut .dl{fill:var(--muted);font:500 10px var(--mono);text-anchor:middle;letter-spacing:.1em}
.qlist{display:flex;flex-direction:column;gap:8px}
.qlist div{display:grid;grid-template-columns:14px 1fr auto;gap:10px;align-items:center;font-size:.84rem;padding:8px 10px;background:var(--panel2);border:1px solid var(--line);border-radius:8px}
.qlist i{width:14px;height:14px;border-radius:4px;display:inline-block}
.qlist b{font-family:var(--mono);font-size:.8rem}.qlist small{display:block;color:var(--muted);font-size:.7rem}
.mapwrap{display:grid;grid-template-columns:1.25fr .75fr;gap:14px;align-items:start}
@media(max-width:900px){.mapwrap{grid-template-columns:1fr}}
.usmap{width:100%;height:auto;display:block}
.usmap text{fill:#0a0a0a;font:700 11px var(--sans);text-anchor:middle;pointer-events:none}
.usmap .st[data-r] rect{transition:transform .15s}
.usmap .st:hover rect{stroke:#fff;stroke-width:1.5}
.usmap .st.dim rect{fill-opacity:.08!important}.usmap .st.dim text{fill:var(--muted)}
.mapkey{display:flex;gap:8px;flex-wrap:wrap;margin-top:12px}
.mapkey button{font:600 .74rem var(--sans);color:var(--ink);background:var(--panel2);border:1px solid var(--line);border-radius:99px;padding:6px 10px;cursor:pointer;display:inline-flex;align-items:center;gap:6px}
.mapkey button i{width:10px;height:10px;border-radius:3px;display:inline-block}
.mapkey button[aria-pressed="true"]{border-color:var(--lime);box-shadow:0 0 0 2px rgba(200,241,53,.25)}
.mapscale{display:flex;align-items:center;gap:8px;margin-top:10px;font:500 .64rem var(--mono);color:var(--muted);letter-spacing:.08em;text-transform:uppercase}
.mapscale i{flex:1;height:8px;border-radius:4px;background:linear-gradient(90deg,rgba(255,255,255,.12),rgba(255,255,255,.9))}
.regions{display:flex;flex-direction:column;gap:8px}
.regions .rg2{display:grid;grid-template-columns:14px 1fr auto auto;gap:10px;align-items:center;padding:10px 12px;background:var(--panel2);border:1px solid var(--line);border-radius:10px;font-size:.84rem;cursor:pointer}
.regions .rg2 i{width:14px;height:14px;border-radius:4px}
.regions .rg2 small{display:block;color:var(--muted);font-size:.68rem}
.regions .rg2 b{font-family:var(--mono);font-size:.82rem}
.regions .rg2 em{font-style:normal;font:600 .64rem var(--mono);color:var(--lime)}
.regions .rg2[aria-pressed="true"]{border-color:var(--lime)}

/* mobile-first tables: rows become cards under 720px */
@media(max-width:720px){
  .scroll{overflow:visible}
  .scroll table.mtbl{min-width:0!important}
  .mtbl,.mtbl tbody,.mtbl tr,.mtbl td{display:block}
  .mtbl thead{display:none}
  .mtbl tr{background:var(--panel2);border:1px solid var(--line);border-radius:12px;padding:12px 14px;margin:0 0 10px}
  .mtbl tr.tot{border-color:rgba(200,241,53,.45)}
  .mtbl td{padding:7px 0;border:0;display:flex;justify-content:space-between;gap:14px;align-items:baseline;text-align:right;font-size:.9rem}
  .mtbl td::before{content:attr(data-label);font:500 .62rem var(--mono);letter-spacing:.08em;text-transform:uppercase;color:var(--muted);text-align:left;flex:none}
  .mtbl td:first-child{display:block;text-align:left;font-weight:800;font-size:1.02rem;padding:0 0 8px;border-bottom:1px solid var(--line);margin-bottom:4px}
  .mtbl td:first-child::before{display:none}
  .mtbl td.src{flex-direction:column;align-items:flex-start;text-align:left;gap:3px}
  .mtbl td:empty{display:none}
  /* channel table: name on top, three metric cells side by side */
  .mtbl.chm tr{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px 10px}
  .mtbl.chm td:first-child{grid-column:1/-1}
  .mtbl.chm td{display:flex;flex-direction:column;align-items:flex-start;text-align:left;gap:4px;padding:4px 0}
  .mtbl.chm td .cell{display:flex;flex-direction:column;gap:1px}
  .mtbl.chm td .cell b{font-size:1.15rem}
  .mtbl.chm td .cell span{font-size:.64rem}
  .mtbl.chm .cnw{align-items:center}
}
</style>'''
head = head.replace('</style>', extra_css, 1) if head.count('</style>') == 1 else head[:head.rfind('</style>')] + extra_css + head[head.rfind('</style>') + 8:]

# ---------- helpers ----------
def vb(months, a, b, cls='sql', la='MQLs', lb='SQLs'):
    mx = max(a)
    cols = ''
    for m, x, y in zip(months, a, b):
        cols += ('<div class="col"><div class="pair"><i class="a" style="height:%.1f%%" title="%s: %d %s"><u>%d</u></i>'
                 '<i class="b %s" style="height:%.1f%%" title="%s: %d %s"></i></div><span>%s</span></div>') % (
            x / mx * 100, m, x, la, x, cls, y / mx * 100, m, y, lb, m)
    return cols

months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
mql = [360, 300, 320, 310, 300, 280, 250, 310, 380, 400, 370, 260]
sql = [140, 118, 128, 124, 122, 110, 96, 126, 156, 166, 150, 102]

# funnel rows (monthly, modeled)
funnel = [('Engaged leads', 1000, '100%', 'Marketing'), ('MQL', 320, '32%', 'Marketing'), ('SQL', 128, '40%', 'Sales'),
          ('Opportunity', 51, '40%', 'Sales'), ('Closed-won', 18, '35%', 'Sales')]
frows = ''
for name, n, r, who in funnel:
    frows += '<div class="fs"><b>%s</b><div class="fb"><i style="--w:%.0f%%">%s</i></div><output>%s</output></div>' % (
        name, max(n / 1000 * 100, 14), format(n, ','), r)


import math
def arc(cx, cy, r, a0, a1):
    x0, y0 = cx + r*math.cos(a0), cy + r*math.sin(a0)
    x1, y1 = cx + r*math.cos(a1), cy + r*math.sin(a1)
    large = 1 if (a1 - a0) > math.pi else 0
    return 'M%.1f %.1fA%d %d 0 %d 1 %.1f %.1f' % (x0, y0, r, r, large, x1, y1)

def gauge(value_txt, pct, label, sub, band=None, hot=False):
    """semicircle gauge; pct 0..1; band=(lo,hi) as fractions for the target range"""
    a0, a1 = math.pi, 2*math.pi
    v = a0 + (a1-a0)*max(0,min(1,pct))
    svg = '<svg viewBox="0 0 200 118" class="gg" role="img" aria-label="%s %s">' % (label, value_txt)
    svg += '<path d="%s" class="track"/>' % arc(100,104,84,a0,a1)
    if band:
        svg += '<path d="%s" class="band"/>' % arc(100,104,84,a0+(a1-a0)*band[0],a0+(a1-a0)*band[1])
    svg += '<path d="%s" class="val"/>' % arc(100,104,84,a0,v)
    nx, ny = 100+84*math.cos(v), 104+84*math.sin(v)
    svg += '<circle cx="%.1f" cy="%.1f" r="7" class="dot"/>' % (nx,ny)
    svg += '<text x="100" y="92" class="gv">%s</text></svg>' % value_txt
    return '<div class="gauge%s">%s<b>%s</b><span>%s</span></div>' % (' hot' if hot else '', svg, label, sub)

def donut(parts, total_label, total_val):
    """parts: list of (label, value, color)"""
    tot = sum(p[1] for p in parts); a = -math.pi/2; out=''
    for lab, val, col in parts:
        a1 = a + 2*math.pi*val/tot
        out += '<path d="%s" fill="none" stroke="%s" stroke-width="26" stroke-linecap="butt"><title>%s: %d%%</title></path>' % (arc(100,100,72,a+0.012,a1-0.012), col, lab, round(val/tot*100))
        a = a1
    return ('<svg viewBox="0 0 200 200" class="donut" role="img" aria-label="Share of MQLs by quarter">%s'
            '<text x="100" y="94" class="dv">%s</text><text x="100" y="116" class="dl">%s</text></svg>') % (out, total_val, total_label)

TILES = {'AK':(0,0),'ME':(11,0),'VT':(10,1),'NH':(11,1),'WA':(1,2),'ID':(2,2),'MT':(3,2),'ND':(4,2),'MN':(5,2),'IL':(6,2),'WI':(7,2),'MI':(8,2),'NY':(9,2),'RI':(10,2),'MA':(11,2),
 'OR':(1,3),'NV':(2,3),'WY':(3,3),'SD':(4,3),'IA':(5,3),'IN':(6,3),'OH':(7,3),'PA':(8,3),'NJ':(9,3),'CT':(10,3),
 'CA':(1,4),'UT':(2,4),'CO':(3,4),'NE':(4,4),'MO':(5,4),'KY':(6,4),'WV':(7,4),'VA':(8,4),'MD':(9,4),'DE':(10,4),
 'AZ':(2,5),'NM':(3,5),'KS':(4,5),'AR':(5,5),'TN':(6,5),'NC':(7,5),'SC':(8,5),'DC':(9,5),
 'OK':(4,6),'LA':(5,6),'MS':(6,6),'AL':(7,6),'GA':(8,6),'HI':(0,7),'TX':(4,7),'FL':(9,7)}
REGION = {'Northeast':'ME VT NH MA RI CT NY NJ PA'.split(), 'Southeast':'DE MD DC VA WV NC SC GA FL KY TN AL MS AR LA'.split(),
          'Midwest':'OH MI IN IL WI MN IA MO ND SD NE KS'.split(), 'Southwest':'TX OK NM AZ'.split(), 'West':'CO WY MT ID UT NV CA OR WA AK HI'.split()}
RCOL = {'Northeast':'#C8F135','Southeast':'#3cb54e','Midwest':'#25F4EE','Southwest':'#F2B84B','West':'#6f5bd6'}
# illustrative demand index 0-100 per state
IDX = {'TX':92,'FL':90,'CA':88,'GA':84,'NC':80,'IL':78,'OH':76,'NY':82,'PA':74,'NJ':70,'TN':72,'AZ':70,'VA':68,'MI':66,'WA':64,'MA':66,'CO':62,'IN':60,'MO':58,'MN':58,'WI':56,'SC':60,'AL':54,'LA':50,'KY':50,'MD':56,'OK':48,'OR':46,'UT':48,'NV':46,'CT':50,'IA':42,'KS':40,'AR':40,'MS':36,'NE':36,'NM':34,'ID':32,'NH':34,'ME':30,'WV':28,'HI':26,'RI':30,'DE':30,'MT':24,'SD':22,'ND':20,'WY':18,'VT':22,'AK':16,'DC':40}
def tilemap():
    T=32; G=4; out=''
    for st,(c,r) in TILES.items():
        reg=[k for k,v in REGION.items() if st in v][0]; col=RCOL[reg]; idx=IDX.get(st,30)
        op=0.18+0.82*idx/100
        out += '<g class="st" data-r="%s"><rect x="%d" y="%d" width="%d" height="%d" rx="5" fill="%s" fill-opacity="%.2f"><title>%s · %s · demand index %d</title></rect><text x="%d" y="%d"%s>%s</text></g>' % (
            reg, c*(T+G), r*(T+G), T, T, col, op, st, reg, idx, c*(T+G)+T/2, r*(T+G)+T/2+4, ' fill="#F5F5F0"' if idx<50 else '', st)
    return '<svg viewBox="-2 -2 %d %d" class="usmap" role="img" aria-label="US demand heat map by state, Modeled">%s</svg>' % (12*(T+G)+2, 8*(T+G)+2, out)


def label_tables(html):
    import re
    def fix(m):
        t = m.group(0)
        ths = [re.sub(r'<[^>]+>', '', x).strip() for x in re.findall(r'<th[^>]*>(.*?)</th>', t, re.S)]
        if not ths: return t
        def rowfix(rm):
            row = rm.group(0); i = [0]
            def tdfix(tm):
                lab = ths[i[0]] if i[0] < len(ths) else ''; i[0] += 1
                return tm.group(1) + ' data-label="' + lab.replace('"', '') + '"' + tm.group(2)
            return re.sub(r'(<td)([^>]*>)', tdfix, row)
        t = re.sub(r'<tr[^>]*>.*?</tr>', rowfix, t, flags=re.S)
        return t.replace('<table', '<table class="mtbl"', 1) if 'class="' not in t[:40] else t.replace('<table class="', '<table class="mtbl ', 1)
    return re.sub(r'<table[^>]*>.*?</table>', fix, html, flags=re.S)

# ---------- views ----------
nav = '''<div class="bar"><div class="wrap ctx">
  <a class="up" href="/cases#b2b" data-ga="back_to_cases" aria-label="Back to all cases"><svg viewBox="0 0 24 24"><use href="#chev"/></svg><span>Cases</span></a>
  <span class="here"><span class="sep">/</span><a class="crumb-up" href="#overview">B2B demand generation</a><span class="sep cur-sep">/</span><b id="crumb-cur">Overview</b></span>
  <nav id="nav" class="pills" aria-label="B2B demand generation sections"><a href="#overview" data-label="Overview" class="pall"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="3" width="7" height="7" rx="1.5"/><rect x="3" y="14" width="7" height="7" rx="1.5"/><rect x="14" y="14" width="7" height="7" rx="1.5"/></svg>Dashboard</a><a href="#scoring" data-label="Scoring" class="pall"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 19V5M4 19h16M8 15v-4M12 15V8M16 15v-6"/></svg>Scoring</a><a href="#playbook" data-label="Playbook" class="pall"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 4h11l3 3v13H5zM9 12h6M9 16h6"/></svg>Playbook</a></nav>
  <button class="switch" type="button" aria-expanded="false" aria-controls="csheet"><span id="sw-logo" class="swl"></span><span id="sw-name">Overview</span><svg viewBox="0 0 24 24" class="caret"><path d="M6 9l6 6 6-6" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/></svg></button>
</div>
<div id="csheet" class="csheet" hidden><div class="wrap"><p class="csh">B2B demand generation</p><div class="cgrid"><a class="ct" href="#overview" data-label="Overview"><span class="ctl all">Dashboard</span></a><a class="ct" href="#scoring" data-label="Scoring"><span class="ctl all">Scoring model</span></a><a class="ct" href="#playbook" data-label="Playbook"><span class="ctl all">90-day playbook</span></a></div></div></div>
</div>
'''

overview = '''
<div class="wrap">
<main class="view" id="v-overview">
  <section class="first">
    <div class="hero">
      <div>
        <p class="tag">Case study · B2B demand generation</p>
        <h1 style="margin-top:18px">From inbound interest to <span class="lime">qualified sales pipeline</span></h1>
        <p class="lede">A B2B manufacturer sells direct, through distributors and online. Marketing creates demand, but sales time is finite. This is the system I build to decide which accounts earn that time: a scored account model, an MQL to SQL handoff with a one-day SLA, routing by segment, and one dashboard the executive team reviews weekly. Every number on this page is Modeled to show the method, not a client result.</p>
        <div class="btnrow">
          <a class="btn" href="#b2b-results" data-jump="results">See the dashboard</a>
          <a class="btn ghost" href="#scoring">Scoring model</a>
          <a class="btn ghost" href="#playbook">90-day playbook</a>
        </div>
      </div>
      <div class="fun" aria-label="Monthly funnel, Modeled">
        <span class="eyebrow">Monthly funnel · Modeled</span>
        <div class="funnel">''' + frows + '''</div>
        <div class="fkey"><span><i style="background:var(--lime)"></i>Marketing owns</span><span><i style="background:var(--green)"></i>Sales owns</span><span>Percent = conversion from the stage above</span></div>
      </div>
    </div>
    <div class="stats">
      <div class="stat hot"><b>40%</b><span>MQL to SQL acceptance, the number the handoff is judged on</span></div>
      <div class="stat"><b>3.5h</b><span>Median speed to lead against a 24-hour SLA</span></div>
      <div class="stat"><b>$188</b><span>Cost per SQL, blended across paid, content and partners</span></div>
      <div class="stat"><b>$245K</b><span>Weighted pipeline created per month</span></div>
    </div>
  </section>

  <section id="b2b-results">
    <div class="head"><p class="eyebrow">Executive dashboard · Modeled</p><h2>One page the executive team reads every Monday</h2><p class="lede">Volume first, then quality, then cost. If the first three numbers move the wrong way, the fourth explains why.</p></div>
    <div class="bigrow">
      <div class="big"><span>MQLs per month</span><b>320</b><small>From 1,000 engaged leads · 32% qualify</small></div>
      <div class="bigk"><span>SQLs per month</span><b>128</b><small>40% accepted by sales</small></div>
      <div class="bigk"><span>New deals per month</span><b>18</b><small>51 opportunities · 35% win rate</small></div>
      <div class="bigk"><span>Cost per deal</span><b>$1,339</b><small>$24K monthly program spend</small></div>
    </div>
    <div class="gauges">''' + gauge('40%', 0.40, 'MQL to SQL acceptance', 'Target band 35% to 45%', (0.35,0.45), True) + gauge('3.5h', 3.5/24, 'Speed to lead', 'Median, SLA 24h; under 4h is the goal', (0,4/24)) + gauge('$188', 188/400, 'Cost per SQL', 'Target band $150 to $250 blended', (150/400,250/400)) + gauge('3.2x', 3.2/5, 'Pipeline coverage', 'Weighted pipeline over quota; 3x is healthy', (0.6,0.8)) + '''</div>
    <div class="gkey"><span><i style="background:var(--lime)"></i>Current, Modeled</span><span><i style="background:rgba(255,255,255,.2)"></i>Target band</span><span>Gauges read left to right; each one has its own scale</span></div>
    <div class="chart" style="margin-top:14px">
      <h3>Funnel by stage</h3><p class="sub">Who owns each stage, the exit rule, and the service level attached to it.</p>
      <div class="scroll" style="margin-top:0"><table class="stage-tbl" style="min-width:720px">
        <thead><tr><th>Stage</th><th>Per month</th><th>Conversion</th><th>Exit rule</th><th>Owner</th><th>SLA</th></tr></thead>
        <tbody>
          <tr><td>Engaged lead</td><td>1,000</td><td>&mdash;</td><td class="src">Email known or gated content opened</td><td><span class="own mk">Marketing</span></td><td>Nurture starts same day</td></tr>
          <tr><td>MQL</td><td>320</td><td>32%</td><td class="src">Fit &ge; 30 and engagement &ge; 15, total &ge; 55</td><td><span class="own mk">Marketing</span></td><td>Routed within 1 hour</td></tr>
          <tr><td>SQL</td><td>128</td><td>40%</td><td class="src">Need, decision role, timeline and quantity confirmed</td><td><span class="own sl">Sales</span></td><td>First contact in 24 hours</td></tr>
          <tr><td>Opportunity</td><td>51</td><td>40%</td><td class="src">Scoped project, budget range, decision process</td><td><span class="own sl">Sales</span></td><td>Proposal in 5 days</td></tr>
          <tr class="tot"><td>Closed-won</td><td>18</td><td>35%</td><td class="src">First order placed, direct or through a distributor</td><td><span class="own sl">Sales</span></td><td>Handed to account management</td></tr>
        </tbody></table></div>
      <div class="defs"><span><b>MQL</b> marketing-qualified lead, fit and engagement meet the threshold</span><span><b>SQL</b> sales-qualified lead, a rep confirmed need, role, timeline and quantity</span><span><b>Speed to lead</b> hours from MQL to first human contact</span><span><b>Weighted pipeline</b> opportunity value times stage probability</span></div>
      <div class="scope"><svg class="i"><use href="#pin"/></svg><span><b>Scope.</b> Volumes, rates and costs are Modeled from published B2B manufacturing benchmarks and my own operating ranges, so the method is visible end to end. In a live engagement each cell is replaced by CRM data in the first two weeks.</span></div>
    </div>
  </section>

  <section>
    <div class="head"><p class="eyebrow">Where qualified pipeline comes from · Modeled</p><h2>Six channels, one cost-per-SQL line</h2><p class="lede">Paid search brings volume, owned and partner channels bring the cheapest SQLs. Budget moves toward the right-hand column every month.</p></div>
    <div class="chart">
      <div class="scroll" style="margin-top:0"><table class="chm" style="min-width:680px"><thead><tr><th>Channel</th><th>MQLs / month</th><th>MQL to SQL</th><th>Cost per SQL</th></tr></thead><tbody>
        <tr><td class="cn"><div class="cnw"><span class="chs"><span class="ch ps" title="Paid search"><svg class="i"><use href="#gads"/></svg></span></span><div><b>Paid search</b><small>Google, Microsoft</small></div></div></td><td><div class="cell"><b>96</b><i>30%</i><span>of MQLs</span></div></td><td><div class="cell"><b>38%</b><i>accepted</i><span>36 SQLs</span></div></td><td><div class="cell"><b>$210</b><i>per SQL</i><span>$7.6K spend</span></div></td></tr>
        <tr><td class="cn"><div class="cnw"><span class="chs"><span class="ch so" title="Paid social"><svg class="i"><use href="#meta"/></svg></span></span><div><b>Paid social</b><small>LinkedIn, Meta</small></div></div></td><td><div class="cell"><b>48</b><i>15%</i><span>of MQLs</span></div></td><td><div class="cell"><b>33%</b><i>accepted</i><span>16 SQLs</span></div></td><td><div class="cell"><b>$260</b><i>per SQL</i><span>$4.2K spend</span></div></td></tr>
        <tr><td class="cn"><div class="cnw"><span class="chs"><span class="ch se" title="SEO and content"><svg class="i"><use href="#doc"/></svg></span></span><div><b>SEO and content</b><small>Guides, templates, product pages</small></div></div></td><td><div class="cell"><b>80</b><i>25%</i><span>of MQLs</span></div></td><td><div class="cell"><b>42%</b><i>accepted</i><span>34 SQLs</span></div></td><td><div class="cell"><b>$95</b><i>per SQL</i><span>$3.2K content cost</span></div></td></tr>
        <tr><td class="cn"><div class="cnw"><span class="chs"><span class="ch em" title="Email nurture"><svg class="i"><use href="#spark"/></svg></span></span><div><b>Email nurture</b><small>Lifecycle and reactivation</small></div></div></td><td><div class="cell"><b>42</b><i>13%</i><span>of MQLs</span></div></td><td><div class="cell"><b>45%</b><i>accepted</i><span>19 SQLs</span></div></td><td><div class="cell"><b>$40</b><i>per SQL</i><span>Owned channel</span></div></td></tr>
        <tr><td class="cn"><div class="cnw"><span class="chs"><span class="ch di" title="Distributor referrals"><svg class="i"><use href="#route"/></svg></span></span><div><b>Distributor referrals</b><small>Shared leads from partners</small></div></div></td><td><div class="cell"><b>35</b><i>11%</i><span>of MQLs</span></div></td><td><div class="cell"><b>51%</b><i>accepted</i><span>18 SQLs</span></div></td><td><div class="cell"><b>$70</b><i>per SQL</i><span>Co-op and sell sheets</span></div></td></tr>
        <tr><td class="cn"><div class="cnw"><span class="chs"><span class="ch ev" title="Events and trade shows"><svg class="i"><use href="#cal"/></svg></span></span><div><b>Events and trade shows</b><small>Booths, webinars</small></div></div></td><td><div class="cell"><b>19</b><i>6%</i><span>of MQLs</span></div></td><td><div class="cell"><b>26%</b><i>accepted</i><span>5 SQLs</span></div></td><td><div class="cell"><b>$320</b><i>per SQL</i><span>Seasonal</span></div></td></tr>
      </tbody></table></div>
      <div class="scope"><svg class="i"><use href="#pin"/></svg><span><b>Reading it.</b> Paid search and social produce 52 of 128 SQLs but cost two to three times the owned channels. The playbook shifts 10% of paid budget per quarter into content and distributor programs while volume holds.</span></div>
    </div>
  </section>

  <section>
    <div class="head"><p class="eyebrow">Seasonality · Modeled</p><h2>Budget resets and trade-show season set the rhythm</h2><p class="lede">January brings new budgets, September to November brings uniform refreshes, events and holiday merchandise orders. July and December are the troughs.</p></div>
    <div class="season">
      <div class="chart"><h3>By month</h3><p class="sub">MQLs in lime, SQLs in green.</p><div class="vb" role="img" aria-label="MQLs and SQLs by month">''' + vb(months, mql, sql) + '''</div><div class="key2"><span><i style="background:var(--lime)"></i>MQLs per month</span><span><i style="background:var(--green)"></i>SQLs per month</span></div></div>
      <div class="chart"><h3>By quarter</h3><p class="sub">Share of the year's MQLs.</p><div class="donutwrap">''' + donut([('Q1', sum(mql[0:3]), '#C8F135'), ('Q2', sum(mql[3:6]), '#25F4EE'), ('Q3', sum(mql[6:9]), '#3cb54e'), ('Q4', sum(mql[9:12]), '#F2B84B')], 'MQLs / YEAR', format(sum(mql), ',')) + '''<div class="qlist">
        <div><i style="background:#C8F135"></i><span>Q1<small>Budget resets, winter programs</small></span><b>''' + '%d%%' % round(sum(mql[0:3])/sum(mql)*100) + '''</b></div>
        <div><i style="background:#25F4EE"></i><span>Q2<small>Steady, event prep</small></span><b>''' + '%d%%' % round(sum(mql[3:6])/sum(mql)*100) + '''</b></div>
        <div><i style="background:#3cb54e"></i><span>Q3<small>July trough, September surge</small></span><b>''' + '%d%%' % round(sum(mql[6:9])/sum(mql)*100) + '''</b></div>
        <div><i style="background:#F2B84B"></i><span>Q4<small>Trade shows, holiday orders</small></span><b>''' + '%d%%' % round(sum(mql[9:12])/sum(mql)*100) + '''</b></div>
      </div></div></div>
    </div>
    <p class="note">Spend follows the curve. Paid budgets lift 25% in September and October, nurture does the work in July and December when buyers are away.</p>
  </section>

  <section>
    <div class="head"><p class="eyebrow">Geography · Modeled</p><h2>Where the demand sits on the map</h2><p class="lede">A demand index per state, built from the same fit and trigger signals as the lead score: company density in target industries, distributor coverage, events on the calendar. Tap a region to isolate it.</p></div>
    <div class="chart"><div class="mapwrap">
      <div>''' + tilemap() + '''<div class="mapscale"><span>Lower demand</span><i></i><span>Higher demand · colour = region, brightness = index</span></div>
      <div class="mapkey" id="mapkey"><button type="button" data-r="all" aria-pressed="true">All regions</button><button type="button" data-r="Northeast"><i style="background:#C8F135"></i>Northeast</button><button type="button" data-r="Southeast"><i style="background:#3cb54e"></i>Southeast</button><button type="button" data-r="Midwest"><i style="background:#25F4EE"></i>Midwest</button><button type="button" data-r="Southwest"><i style="background:#F2B84B"></i>Southwest</button><button type="button" data-r="West"><i style="background:#6f5bd6"></i>West</button></div></div>
      <div class="regions" id="regions">
        <div class="rg2" data-r="Southeast"><i style="background:#3cb54e"></i><span>Southeast<small>FL, GA, NC, TN lead · hospitality and sports</small></span><b>28%</b><em>44% SQL</em></div>
        <div class="rg2" data-r="Northeast"><i style="background:#C8F135"></i><span>Northeast<small>NY, NJ, PA, MA · corporate and healthcare</small></span><b>22%</b><em>41% SQL</em></div>
        <div class="rg2" data-r="Midwest"><i style="background:#25F4EE"></i><span>Midwest<small>IL, OH, MI, IN · manufacturing and uniforms</small></span><b>20%</b><em>39% SQL</em></div>
        <div class="rg2" data-r="Southwest"><i style="background:#F2B84B"></i><span>Southwest<small>TX, AZ · fast-growing corporate campuses</small></span><b>17%</b><em>38% SQL</em></div>
        <div class="rg2" data-r="West"><i style="background:#6f5bd6"></i><span>West<small>CA, WA, CO · tech, events, outdoor</small></span><b>13%</b><em>36% SQL</em></div>
        <p class="note" style="margin-top:4px">Share of MQLs and SQL acceptance by region. Southeast over-indexes on distributor coverage, which is why its acceptance runs highest.</p>
      </div>
    </div></div>
  </section>

  <section>
    <div class="head"><p class="eyebrow">Routing · Modeled</p><h2>Four segments, four motions</h2><p class="lede">Every SQL is routed by segment, so an enterprise facilities manager and a small-business owner never get the same pitch.</p></div>
    <div class="fcard">
      <div class="route" style="--c:#C8F135"><div class="rt"><span class="ch se" title="Enterprise"><svg class="i"><use href="#team"/></svg></span><div><b>Enterprise corporate</b><small>Facilities, HR, brand</small></div></div><dl><div><dt>Share of SQLs</dt><dd class="hi">38%</dd></div><div><dt>Routed to</dt><dd style="font-size:.9rem">Direct AE</dd></div><div><dt>Motion</dt><dd style="font-size:.9rem">Account plan, samples, pilot</dd></div><div><dt>Avg first order</dt><dd>$9.5K</dd></div></dl></div>
      <div class="route" style="--c:#25F4EE"><div class="rt"><span class="ch ev" title="Teams and events"><svg class="i"><use href="#cal"/></svg></span><div><b>Sports, teams and events</b><small>Event and team managers</small></div></div><dl><div><dt>Share of SQLs</dt><dd>22%</dd></div><div><dt>Routed to</dt><dd style="font-size:.9rem">Inside sales</dd></div><div><dt>Motion</dt><dd style="font-size:.9rem">Event calendar, rush capacity</dd></div><div><dt>Avg first order</dt><dd>$3.2K</dd></div></dl></div>
      <div class="route" style="--c:#6f5bd6"><div class="rt"><span class="ch di" title="Distributors"><svg class="i"><use href="#route"/></svg></span><div><b>Distributors and dealers</b><small>Partner sales reps</small></div></div><dl><div><dt>Share of SQLs</dt><dd>25%</dd></div><div><dt>Routed to</dt><dd style="font-size:.9rem">Partner team</dd></div><div><dt>Motion</dt><dd style="font-size:.9rem">Shared leads, co-branded sheets</dd></div><div><dt>Avg first order</dt><dd class="hi">$6.8K</dd></div></dl></div>
      <div class="route" style="--c:#F2B84B"><div class="rt"><span class="ch em" title="Small business"><svg class="i"><use href="#cart"/></svg></span><div><b>Small business and online</b><small>Owners, office managers</small></div></div><dl><div><dt>Share of SQLs</dt><dd>15%</dd></div><div><dt>Routed to</dt><dd style="font-size:.9rem">Self-serve + nurture</dd></div><div><dt>Motion</dt><dd style="font-size:.9rem">Configurator, reorder flows</dd></div><div><dt>Avg first order</dt><dd>$1.1K</dd></div></dl></div>
    </div>
    <div class="callout2"><svg viewBox="0 0 24 24"><use href="#route"/></svg><p><b>Distributor territory rule.</b> A lead inside a distributor's territory goes to that distributor first, and their response is logged on the same CRM record. Attribution stays clean and the partner stays motivated.</p></div>
  </section>

  <section>
    <div class="head"><p class="eyebrow">Model it yourself · Modeled</p><h2>Move the rates, watch the pipeline</h2><p class="lede">The same arithmetic the dashboard runs. Drag the sliders to see how acceptance rate and speed change what sales receives.</p></div>
    <div class="model"><div class="calc">
      <div>
        <div class="sl"><label>Engaged leads per month <output id="o-leads">1,000</output></label><input type="range" id="i-leads" min="200" max="5000" step="50" value="1000"><small>Everyone who gave an email or opened gated content</small></div>
        <div class="sl"><label>MQL rate <output id="o-mql">32%</output></label><input type="range" id="i-mql" min="10" max="60" step="1" value="32"><small>Share of engaged leads that clear the score threshold</small></div>
        <div class="sl"><label>SQL acceptance <output id="o-sql">40%</output></label><input type="range" id="i-sql" min="15" max="75" step="1" value="40"><small>Share of MQLs sales confirms after the qualification call</small></div>
        <div class="sl"><label>Win rate from opportunity <output id="o-win">35%</output></label><input type="range" id="i-win" min="10" max="60" step="1" value="35"><small>40% of SQLs become opportunities in this model</small></div>
        <div class="sl"><label>Monthly program spend <output id="o-spend">$24K</output></label><input type="range" id="i-spend" min="5" max="100" step="1" value="24"><small>Paid media, content and partner programs</small></div>
      </div>
      <div>
        <div class="cal">
          <div><b id="c-mql">320</b><span>MQLs per month</span></div>
          <div><b id="c-sql">128</b><span>SQLs per month</span></div>
          <div><b id="c-opp">51</b><span>Opportunities</span></div>
          <div class="hot"><b id="c-deal">18</b><span>New customers per month</span></div>
          <div><b id="c-cps">$188</b><span>Cost per SQL</span></div>
          <div><b id="c-cpd">$1,339</b><span>Cost per new customer</span></div>
        </div>
        <p class="note" id="c-note">At a $4,800 average first order, that is about $86K in new revenue per month and $245K of weighted pipeline.</p>
      </div>
    </div></div>
  </section>

  <section>
    <div class="head"><p class="eyebrow">What the model is built on</p><h2>Four rules that keep marketing and sales on one page</h2></div>
    <div class="flow f4">
      <div class="step"><span class="n">01</span><svg class="i"><use href="#chart"/></svg><h3>Score in the open</h3><p>Every weight is visible. A rep can challenge an account's rank and see exactly why it sits there.</p></div>
      <div class="step"><span class="n">02</span><svg class="i"><use href="#doc"/></svg><h3>One definition, signed</h3><p>Marketing and sales sign the MQL and SQL criteria together. Changes are versioned in the CRM.</p></div>
      <div class="step"><span class="n">03</span><svg class="i"><use href="#route"/></svg><h3>Route by segment</h3><p>Buyer, channel and order size decide who follows up and with what.</p></div>
      <div class="step"><span class="n">04</span><svg class="i"><use href="#eye"/></svg><h3>Treat scores as directional</h3><p>Contacts are verified before outreach. The model prioritises, people qualify.</p></div>
    </div>
  </section>

  <nav class="casenav" aria-label="More cases"><span></span><a class="all" href="/cases#b2b" data-ga="back_to_cases">All case studies</a><a class="nx" href="#scoring"><span><small>Next</small><b>Scoring model</b></span><svg style="transform:rotate(180deg)"><use href="#chev"/></svg></a></nav>
</main>
'''

def srow(label, sub, pts, mx, cls=''):
    return ('<div class="row"><div class="t"><div>%s<span>%s</span></div></div><div class="meter%s"><i style="--w:%.0f%%"></i></div><output>%d</output></div>'
            % (label, sub, cls, pts / mx * 100, pts))

fit = [('Target industry', 'Corporate, healthcare, hospitality, sports, education', 15),
       ('Company size in band', '100 to 5,000 staff', 10),
       ('Buying role present', 'Purchasing, facilities, HR, events, brand', 15),
       ('Distributor territory match', 'Partner already covers the account', 10),
       ('Trigger event', 'New contract, rebrand, new location, event', 10)]
eng = [('Quote or sample requested', 'Strongest buying signal', 15),
       ('Pricing or MOQ pages, 2+ visits', 'Within 30 days', 10),
       ('Technical guide or template downloaded', 'Artwork specs, sizing, materials', 8),
       ('Three or more nurture emails opened', 'Across the sequence', 5),
       ('Webinar or trade-show session', 'Attended, not just registered', 2)]

scoring = '''
<main class="view" id="v-scoring" hidden>
  <section class="first">
    <div class="hero">
      <div>
        <p class="tag">Scoring model · Modeled</p>
        <h1 style="margin-top:14px;font-size:clamp(1.9rem,5vw,3rem)">Fit says <span class="lime">who</span>. Engagement says <span class="lime">when</span>.</h1>
        <p class="lede">A lead becomes an MQL when both halves clear their bar: fit of at least 30 out of 60, engagement of at least 15 out of 40, and a total of 55 or more. One half alone is never enough. A perfect-fit account that has never visited pricing stays in nurture; an eager contact at the wrong company gets a polite self-serve path.</p>
      </div>
      <div class="stats" style="margin-top:0;grid-template-columns:1fr 1fr">
        <div class="stat hot"><b>55</b><span>MQL threshold out of 100</span></div>
        <div class="stat"><b>30 / 60</b><span>Minimum fit score</span></div>
        <div class="stat"><b>15 / 40</b><span>Minimum engagement score</span></div>
        <div class="stat"><b>30 days</b><span>Engagement points decay to zero</span></div>
      </div>
    </div>
  </section>

  <section>
    <div class="head"><p class="eyebrow">The two halves</p><h2>How 100 points are earned</h2></div>
    <div class="score">
      <div class="panel"><h3>Fit <em>max 60</em></h3><p class="sub" style="margin-bottom:12px">Is this an account we want? Firmographic, mostly static, refreshed quarterly.</p>''' + ''.join(srow(a, b, c, 15) for a, b, c in fit) + '''</div>
      <div class="panel"><h3>Engagement <em>max 40</em></h3><p class="sub" style="margin-bottom:12px">Is this contact showing buying behaviour now? Behavioural, decays over 30 days.</p>''' + ''.join(srow(a, b, c, 15, ' tt') for a, b, c in eng) + '''</div>
    </div>
    <div class="callout2"><svg viewBox="0 0 24 24"><use href="#spark"/></svg><p><b>Why a quote request is worth 15 and a webinar 2.</b> The weights follow what converted to SQL in the last quarter, not what feels important. Engagement weights are re-fitted monthly from accepted and rejected MQLs; fit weights change quarterly.</p></div>
  </section>

  <section>
    <div class="head"><p class="eyebrow">Worked examples · Modeled</p><h2>Three leads, three outcomes</h2></div>
    <div class="grid g3">
      <div class="card"><div class="top"><h3>Facilities manager, 800 staff</h3><span class="pill p-live">MQL</span></div><p>Target industry, right size, buying role, no distributor overlap, new location announced: fit 50. Requested a sample and visited pricing twice: engagement 25. <b>Total 75.</b> Routed to a direct AE within the hour.</p></div>
      <div class="card"><div class="top"><h3>Procurement lead, 12,000 staff</h3><span class="pill p-when">Nurture</span></div><p>Great industry and role but above the size band and inside a distributor's territory: fit 40. Opened three emails, nothing else: engagement 5. <b>Total 45.</b> Shared with the distributor, stays in nurture.</p></div>
      <div class="card"><div class="top"><h3>Owner, 9-person studio</h3><span class="pill p-ramp">Self-serve</span></div><p>Outside the size band, no trigger: fit 20. Requested a quote: engagement 15. <b>Total 35.</b> Gets the online configurator and a reorder flow, not a rep's afternoon.</p></div>
    </div>
  </section>

  <section>
    <div class="head"><p class="eyebrow">Account layer</p><h2>Leads score contacts. Accounts rank companies.</h2><p class="lede">On top of lead scoring sits a ranked account universe: every target company gets a weighted demand score, and the top tier receives named outreach whether or not anyone there has filled in a form yet.</p></div>
    <div class="two">
      <div class="panel"><h3>Account demand score</h3><ul><li><b>Fit, 40%.</b> Industry, size, number of buying roles on LinkedIn.</li><li><b>Channel coverage, 20%.</b> Direct territory, distributor territory, or white space.</li><li><b>Trigger events, 20%.</b> Contracts, rebrands, expansions, event calendar.</li><li><b>Recurring demand, 20%.</b> Uniform cycles, seasonal programs, reorder history.</li></ul></div>
      <div class="panel"><h3>What the tiers get</h3><ul><li><b>Tier 1, top 10%.</b> Named outreach from an AE, samples, a pilot order offer.</li><li><b>Tier 2, next 30%.</b> Segment-specific nurture and retargeting until engagement lifts them.</li><li><b>Tier 3, the rest.</b> General campaigns and the self-serve path.</li><li>Tiers are recomputed monthly; a trigger event can promote an account overnight.</li></ul></div>
    </div>
  </section>

  <nav class="casenav" aria-label="More cases"><a class="pv" href="#overview"><svg><use href="#chev"/></svg><span><small>Previous</small><b>Dashboard</b></span></a><a class="all" href="/cases#b2b" data-ga="back_to_cases">All case studies</a><a class="nx" href="#playbook"><span><small>Next</small><b>90-day playbook</b></span><svg style="transform:rotate(180deg)"><use href="#chev"/></svg></a></nav>
</main>
'''

playbook = '''
<main class="view" id="v-playbook" hidden>
  <section class="first">
    <div class="hero">
      <div>
        <p class="tag">Playbook · First 90 days</p>
        <h1 style="margin-top:14px;font-size:clamp(1.9rem,5vw,3rem)">Definitions first, <span class="lime">dashboard by week ten</span></h1>
        <p class="lede">The order matters. Scoring built before sales agrees on the definitions gets ignored. A dashboard built before the CRM fields are clean reports noise. So the first two weeks are audit and agreement, and nothing automated ships until week three.</p>
      </div>
      <div class="stats" style="margin-top:0;grid-template-columns:1fr 1fr">
        <div class="stat hot"><b>Week 2</b><span>MQL and SQL definitions signed by both teams</span></div>
        <div class="stat"><b>Week 4</b><span>Scoring live on every new lead</span></div>
        <div class="stat"><b>Week 6</b><span>First MQL cohort routed with SLA alerts</span></div>
        <div class="stat"><b>Week 10</b><span>Executive dashboard in the Monday meeting</span></div>
      </div>
    </div>
  </section>

  <section>
    <div class="head"><p class="eyebrow">The handoff</p><h2>Five steps between an MQL and a sales conversation</h2></div>
    <div class="flow f5">
      <div class="step"><span class="n">01</span><svg class="i"><use href="#spark"/></svg><h3>Threshold cleared</h3><p>Fit and engagement both pass. The CRM stamps the MQL date and the segment.</p></div>
      <div class="step"><span class="n">02</span><svg class="i"><use href="#route"/></svg><h3>Routed in an hour</h3><p>Segment and territory rules assign an owner: AE, inside sales, partner team or self-serve.</p></div>
      <div class="step"><span class="n">03</span><svg class="i"><use href="#users"/></svg><h3>Contact inside 24 hours</h3><p>The SLA clock is visible to both teams. Misses are reviewed weekly, not punished, until the pattern is understood.</p></div>
      <div class="step"><span class="n">04</span><svg class="i"><use href="#doc"/></svg><h3>Qualify or recycle</h3><p>Need, decision role, timeline, quantity. All four confirmed means SQL. Otherwise a rejection reason is required.</p></div>
      <div class="step"><span class="n">05</span><svg class="i"><use href="#chart"/></svg><h3>Feed the weights</h3><p>Rejected MQLs go back to nurture with a review date. Monthly, the reasons reshape the scoring weights.</p></div>
    </div>
    <div class="callout2"><svg viewBox="0 0 24 24"><use href="#tag"/></svg><p><b>Rejection reasons are the product.</b> "Wrong fit", "no need now", "competitor in place" and "bad data" each trigger a different fix: a weight change, a nurture track, a battlecard, or an enrichment rule.</p></div>
  </section>

  <section>
    <div class="head"><p class="eyebrow">90-day rollout</p><h2>Six fortnights</h2></div>
    <div class="wk">
      <div class="card"><span class="n">Weeks 1 to 2</span><h3>Audit and agree</h3><p>CRM fields, UTM tagging, lead sources, current conversion. Sign MQL and SQL definitions.</p><div class="out">Output: signed definitions, data-gap list</div></div>
      <div class="card"><span class="n">Weeks 3 to 4</span><h3>Build scoring</h3><p>Fit and engagement scores in the CRM. Routing rules and SLA alerts configured.</p><div class="out">Output: live scoring on new leads</div></div>
      <div class="card"><span class="n">Weeks 5 to 6</span><h3>Launch motions</h3><p>Segment nurture tracks, named outreach to Tier 1 accounts, distributor lead sharing.</p><div class="out">Output: first MQL cohort, partner pilot</div></div>
      <div class="card"><span class="n">Weeks 7 to 8</span><h3>Tune</h3><p>Review rejection reasons, adjust weights, add quote-request and configurator tracking.</p><div class="out">Output: scoring v2</div></div>
      <div class="card"><span class="n">Weeks 9 to 10</span><h3>Dashboard</h3><p>Weekly executive view: volume, acceptance, speed to lead, cost per SQL by channel.</p><div class="out">Output: Monday dashboard in use</div></div>
      <div class="card"><span class="n">Weeks 11 to 12</span><h3>Plan the quarter</h3><p>Targets by channel and segment. Automation shortlist: enrichment, routing, reporting, personalisation.</p><div class="out">Output: quarterly plan with budget</div></div>
    </div>
  </section>

  <section>
    <div class="head"><p class="eyebrow">Metrics</p><h2>What gets reviewed, and how often</h2><p class="lede">Targets are starting points from the model. Real baselines replace them after the first full month of clean data.</p></div>
    <div class="chart"><div class="scroll" style="margin-top:0"><table style="min-width:680px">
      <thead><tr><th>Metric</th><th>Definition</th><th>Cadence</th><th>Starting target</th></tr></thead>
      <tbody>
        <tr><td>MQL volume by channel</td><td class="src">New MQLs by source and segment</td><td>Weekly</td><td>320 / month</td></tr>
        <tr><td>MQL to SQL acceptance</td><td class="src">SQLs divided by MQLs accepted by sales</td><td>Weekly</td><td>40%</td></tr>
        <tr><td>Speed to lead</td><td class="src">Median hours from MQL to first human contact</td><td>Weekly</td><td>Under 4h, SLA 24h</td></tr>
        <tr><td>SQL to opportunity</td><td class="src">Opportunities created divided by SQLs</td><td>Monthly</td><td>40%</td></tr>
        <tr><td>Weighted pipeline</td><td class="src">Opportunity value times stage probability</td><td>Monthly</td><td>$245K / month</td></tr>
        <tr><td>Cost per SQL by channel</td><td class="src">Channel spend divided by channel SQLs</td><td>Monthly</td><td>$188 blended</td></tr>
        <tr><td>Distributor-sourced pipeline</td><td class="src">Pipeline created or influenced by partners</td><td>Monthly</td><td>25% of SQLs</td></tr>
        <tr class="tot"><td>Online conversion</td><td class="src">Visit to quote request, visit to order, by page</td><td>Weekly</td><td>Baseline first</td></tr>
      </tbody></table></div></div>
  </section>

  <section>
    <div class="role">
      <span class="eyebrow">What I own in this model</span>
      <h3>Head of demand generation, end to end</h3>
      <div class="rg">
        <div><svg class="i"><use href="#chart"/></svg><b>Scoring</b><p>Design the weights, set the thresholds, re-fit them from accepted and rejected MQLs.</p></div>
        <div><svg class="i"><use href="#route"/></svg><b>Routing and SLAs</b><p>Segment rules, distributor territory rule, the 24-hour clock both teams can see.</p></div>
        <div><svg class="i"><use href="#coin"/></svg><b>Budget</b><p>Paid, content and partner spend allocated by cost per SQL, moved quarterly toward owned channels.</p></div>
        <div><svg class="i"><use href="#doc"/></svg><b>Executive reporting</b><p>The Monday dashboard, the monthly weight review, and the quarterly plan by channel and segment.</p></div>
      </div>
      <p class="fine">Built on the same tools I run elsewhere on this site: CRM scoring and routing, GA4 with a shared UTM convention, lifecycle email, attribution split by direct, distributor and online.</p>
    </div>
  </section>

  <section>
    <div class="head"><p class="eyebrow">How to read the numbers</p><h2>Modeled, then replaced</h2></div>
    <div class="two">
      <div class="panel"><h3>Modeled on this page</h3><ul><li>Funnel volumes and conversion rates sit inside published B2B manufacturing ranges and my own operating experience.</li><li>Channel mix and cost per SQL follow the usual order: owned and partner channels cheapest, events most expensive per SQL.</li><li>Seasonality assumes January budget resets and a September to November peak.</li></ul></div>
      <div class="panel"><h3>Replaced in a live engagement</h3><ul><li>Every volume and rate comes from the CRM after the week-two audit.</li><li>Scoring weights are re-fitted from the client's own accepted and rejected MQLs.</li><li>Targets are set from the first clean month, not from this page.</li></ul></div>
    </div>
    <p class="note">Benchmark context: B2B lead-to-MQL and MQL-to-SQL ranges from <a href="https://www.gartner.com/en/sales/topics/sales-pipeline" target="_blank" rel="noopener" style="color:var(--lime)">Gartner</a> and <a href="https://www.hubspot.com/marketing-statistics" target="_blank" rel="noopener" style="color:var(--lime)">HubSpot</a>; speed-to-lead research from <a href="https://hbr.org/2011/03/the-short-life-of-online-sales-leads" target="_blank" rel="noopener" style="color:var(--lime)">Harvard Business Review</a>.</p>
  </section>

  <nav class="casenav" aria-label="More cases"><a class="pv" href="#scoring"><svg><use href="#chev"/></svg><span><small>Previous</small><b>Scoring model</b></span></a><a class="all" href="/cases#b2b" data-ga="back_to_cases">All case studies</a><span></span></nav>
</main>
<section class="srcnote"><h3>Data sources</h3><p>This case study is an illustrative model of how I build B2B demand generation. All volumes, rates, costs and targets are Modeled from published benchmarks and my operating ranges; none come from a named client's CRM. The structure, the scoring logic, the handoff rules and the 90-day sequence are the ones I run.</p></section>

</div>
'''

script = '''
<script>
(function(){
  var tpl=document.getElementById('wflogo');
  document.querySelectorAll('[data-logo]').forEach(function(el){el.appendChild(tpl.content.cloneNode(true));});
  var views=['overview','scoring','playbook'];
  function show(){
    var h=(location.hash||'#overview').slice(1);if(views.indexOf(h)<0)h='overview';
    views.forEach(function(v){document.getElementById('v-'+v).hidden=(v!==h)});
    var upA=document.querySelector('.bar a.up');if(upA){var upS=upA.querySelector('span');if(h==='overview'){upA.setAttribute('href','/cases#b2b');upA.classList.remove('sub');upA.setAttribute('aria-label','Back to all cases');if(upS.getAttribute('data-k')!=='c'){upS.textContent='Cases'}upS.setAttribute('data-k','c')}else{upA.setAttribute('href','#overview');upA.classList.add('sub');upA.setAttribute('aria-label','Back to overview');if(upS.getAttribute('data-k')!=='s'){upS.textContent='B2B'}upS.setAttribute('data-k','s')}}
    document.querySelectorAll('#nav a').forEach(function(a){if(a.getAttribute('href')==='#'+h)a.setAttribute('aria-current','page');else a.removeAttribute('aria-current')});
    window.scrollTo(0,0);
    var cur=document.querySelector('#nav a[aria-current="page"]');
    var cc=document.getElementById('crumb-cur');if(cc&&cur)cc.textContent=cur.getAttribute('data-label');
    var swn=document.getElementById('sw-name'),swl=document.getElementById('sw-logo');if(swn&&cur){swn.textContent=cur.getAttribute('data-label');swl.innerHTML=''}
    document.querySelectorAll('.cgrid .ct').forEach(function(t){if(t.getAttribute('href')==='#'+h)t.setAttribute('aria-current','page');else t.removeAttribute('aria-current')});
    var sh=document.getElementById('csheet'),sb=document.querySelector('.switch');if(sh&&!sh.hidden){sh.hidden=true;sb.setAttribute('aria-expanded','false')}
  }
  window.addEventListener('hashchange',show);show();
  window.addEventListener('load',function(){setTimeout(function(){try{var u=new URLSearchParams(location.search);[...u.keys()].forEach(function(k){if(k.indexOf('utm_')===0)u.delete(k)});var q=u.toString();if(q!==location.search.slice(1))history.replaceState(null,'',location.pathname+(q?'?'+q:'')+location.hash)}catch(e){}},2500)});
  var jump=document.querySelector('[data-jump="results"]');
  if(jump)jump.addEventListener('click',function(e){e.preventDefault();var t=document.getElementById('b2b-results');if(t)t.scrollIntoView({behavior:'smooth'})});
  var mb=document.querySelector('.mbtn'),mm=document.getElementById('mmenu');if(mb)mb.addEventListener('click',function(){var o=mm.hidden;mm.hidden=!o;mb.setAttribute('aria-expanded',o?'true':'false')});
  var sb=document.querySelector('.switch'),sh=document.getElementById('csheet');if(sb)sb.addEventListener('click',function(){var o=sh.hidden;sh.hidden=!o;sb.setAttribute('aria-expanded',o?'true':'false')});
  document.addEventListener('keydown',function(e){if(e.key==='Escape'){if(sh&&!sh.hidden){sh.hidden=true;sb.setAttribute('aria-expanded','false')}if(mm&&!mm.hidden){mm.hidden=true;mb.setAttribute('aria-expanded','false')}}});
  document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('[data-ga]');if(a&&typeof gtag==='function')gtag('event','select_content',{content_type:'b2b_case',item_id:a.getAttribute('data-ga')})});
  var bar=document.querySelector('.bar'),last=window.scrollY||0,mq=matchMedia('(max-width:900px)');
  window.addEventListener('scroll',function(){var y=window.scrollY||0;var busy=(sh&&!sh.hidden)||(mm&&!mm.hidden);if(!mq.matches||busy||y<140){bar.classList.remove('hide')}else if(y>last+6){bar.classList.add('hide')}else if(y<last-6){bar.classList.remove('hide')}last=y},{passive:true});

  /* funnel calculator */
  var $=function(id){return document.getElementById(id)};
  var ids=['leads','mql','sql','win','spend'];
  function fmt(n){return Math.round(n).toLocaleString('en-US')}
  function money(n){return '$'+fmt(n)}
  function k(n){return n>=1000?'$'+(n/1000).toFixed(n>=10000?0:1).replace(/\\.0$/,'')+'K':'$'+fmt(n)}
  function calc(){
    var L=+$('i-leads').value,m=+$('i-mql').value/100,s=+$('i-sql').value/100,w=+$('i-win').value/100,S=+$('i-spend').value*1000;
    $('o-leads').textContent=fmt(L);$('o-mql').textContent=Math.round(m*100)+'%';$('o-sql').textContent=Math.round(s*100)+'%';$('o-win').textContent=Math.round(w*100)+'%';$('o-spend').textContent=k(S);
    var M=L*m,Q=M*s,O=Q*0.4,D=O*w;
    $('c-mql').textContent=fmt(M);$('c-sql').textContent=fmt(Q);$('c-opp').textContent=fmt(O);$('c-deal').textContent=fmt(D);
    $('c-cps').textContent=Q?money(S/Q):'–';$('c-cpd').textContent=D?money(S/D):'–';
    var rev=D*4800,pipe=O*4800*(w+0.65);
    $('c-note').textContent='At a $4,800 average first order, that is about '+k(rev)+' in new revenue per month and '+k(pipe)+' of weighted pipeline.';
    if(typeof gtag==='function'&&calc.t){clearTimeout(calc.t)}calc.t=setTimeout(function(){if(typeof gtag==='function')gtag('event','b2b_model_adjust',{leads:L,mql_rate:m,sql_rate:s,win_rate:w,spend:S})},1200);
  }

  /* region filter on the map */
  function setRegion(r){document.querySelectorAll('.usmap .st').forEach(function(g){g.classList.toggle('dim', r!=='all'&&g.getAttribute('data-r')!==r)});
    document.querySelectorAll('#mapkey button').forEach(function(b){b.setAttribute('aria-pressed', b.getAttribute('data-r')===r?'true':'false')});
    document.querySelectorAll('#regions .rg2').forEach(function(b){b.setAttribute('aria-pressed', b.getAttribute('data-r')===r?'true':'false')});
    if(typeof gtag==='function')gtag('event','b2b_map_region',{region:r})}
  document.querySelectorAll('#mapkey button, #regions .rg2').forEach(function(b){b.addEventListener('click',function(){var r=b.getAttribute('data-r');var on=b.getAttribute('aria-pressed')==='true'&&r!=='all';setRegion(on?'all':r)})});
  ids.forEach(function(i){var el=$('i-'+i);if(el)el.addEventListener('input',calc)});
  if($('i-leads'))calc();
})();
</script>
<script src="/b2b/wf-b2b-i18n.v2.js" defer></script>
<script src="/wf-totop.v1.js" defer></script>
'''

overview, scoring, playbook = label_tables(overview), label_tables(scoring), label_tables(playbook)
page = head + '<body>\n' + sprite + '\n\n' + logo_tpl + '\n\n' + header + '\n' + nav + overview + scoring + playbook + footer + '\n' + script + tail
open('b2b/index.html', 'w').write(page)
print(len(page))
