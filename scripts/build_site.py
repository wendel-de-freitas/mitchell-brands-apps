#!/usr/bin/env python3
"""Builds site/case-page.html (EN/ES/PT) and site/cases-app-card.snippet.html."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAW = "https://raw.githubusercontent.com/wendel-de-freitas/mitchell-brands-apps/main/docs"
REPO = "https://github.com/wendel-de-freitas/mitchell-brands-apps"
URL = "https://www.wendelfreitas.com/mitchell-brands-apps/"

APPS = [
    dict(id="mb", name="Mitchell Brands", store="https://apps.apple.com/us/app/mitchell-brands/id6447674691",
         rating="4.8", count="604", since="2023", shots=["mb-02", "mb-03", "mb-04", "mb-05", "mb-06"]),
    dict(id="fw", name="Fair & White", store="https://apps.apple.com/us/app/fair-white/id6478007405",
         rating="4.7", count="1.1K", since="2024", shots=["fw-07", "fw-08", "fw-09", "fw-10", "fw-11"]),
    dict(id="bh", name="Mitchell Beauty Hub", store="https://apps.apple.com/us/app/mitchell-beauty-hub/id6745685823",
         rating="", count="", since="2025", shots=["bh-12", "bh-13", "bh-14", "bh-15", "bh-16"]),
]

# key: [English, Spanish, Portuguese]
C = {
    "title": ["Mitchell Brands apps — Mobile commerce case study | Wendel Freitas",
              "Apps de Mitchell Brands — Caso de estudio de comercio móvil | Wendel Freitas",
              "Apps da Mitchell Brands — Case de mobile commerce | Wendel Freitas"],
    "back": ["← Cases / App", "← Casos / App", "← Cases / App"],
    "eyebrow": ["Shipped product · Mobile commerce · Beauty and skincare",
                "Producto lanzado · Comercio móvil · Belleza y cuidado de la piel",
                "Produto lançado · Mobile commerce · Beleza e skincare"],
    "lede": ["Three shopping apps for a skincare group, live on the App Store and running on one Shopify back end. Each app connects the store to loyalty, email, SMS, push and an AI face scan, so a shopper moves from a skin concern to a repeat order without leaving the app.",
             "Tres apps de compra para un grupo de skincare, publicadas en el App Store y conectadas a un mismo back end en Shopify. Cada app une la tienda con lealtad, email, SMS, push y un escaneo facial con IA, para que el cliente pase de una necesidad de la piel a una recompra sin salir de la app.",
             "Três apps de compra para um grupo de skincare, publicados na App Store e rodando em um único back end Shopify. Cada app conecta a loja a fidelidade, e-mail, SMS, push e um scan facial com IA, para que o cliente vá de uma necessidade da pele a uma recompra sem sair do app."],
    "b1": ["See the three apps ↓", "Ver las tres apps ↓", "Ver os três apps ↓"],
    "b2": ["How it connects ↓", "Cómo se conecta ↓", "Como se conecta ↓"],
    "b3": ["View on GitHub ↗", "Ver en GitHub ↗", "Ver no GitHub ↗"],
    "f1": ["Apps live on the App Store", "Apps publicadas en el App Store", "Apps publicados na App Store"],
    "f2": ["Mitchell Brands · 604 ratings", "Mitchell Brands · 604 valoraciones", "Mitchell Brands · 604 avaliações"],
    "f3": ["Fair & White · 1.1K ratings", "Fair & White · 1,1 mil valoraciones", "Fair & White · 1,1 mil avaliações"],
    "f4": ["Languages in Fair & White", "Idiomas en Fair & White", "Idiomas no Fair & White"],
    "pe": ["The problem", "El problema", "O problema"],
    "ph": ["Skincare is bought again and again. The mobile web was not built for that.",
           "El skincare se compra una y otra vez. La web móvil no fue pensada para eso.",
           "Skincare se compra de novo e de novo. A web mobile não foi feita para isso."],
    "p1": ["The group sells several skincare brands through Shopify stores. Most shoppers arrive on a phone, and most of them need the same products again a few weeks later. On the mobile web that second order depends on a paid click or an email being opened.",
           "El grupo vende varias marcas de skincare en tiendas Shopify. La mayoría de los clientes llega desde el teléfono y casi todos necesitan los mismos productos unas semanas después. En la web móvil esa segunda compra depende de un clic pagado o de que alguien abra un email.",
           "O grupo vende várias marcas de skincare em lojas Shopify. A maioria dos clientes chega pelo celular e quase todos precisam dos mesmos produtos algumas semanas depois. Na web mobile essa segunda compra depende de um clique pago ou de um e-mail aberto."],
    "p2": ["An app changes who owns that moment. It sits on the home screen, it can send a push for free, and it keeps the cart, the points and the routine in one place.",
           "Una app cambia quién controla ese momento. Vive en la pantalla de inicio, puede enviar un push sin costo y guarda el carrito, los puntos y la rutina en un solo lugar.",
           "Um app muda quem controla esse momento. Ele fica na tela inicial, envia push sem custo e guarda o carrinho, os pontos e a rotina em um só lugar."],
    "p3": ["The brief was three apps for three audiences, without three back ends to maintain.",
           "El encargo: tres apps para tres públicos, sin tres back ends que mantener.",
           "O briefing: três apps para três públicos, sem três back ends para manter."],
    "ae": ["The apps", "Las apps", "Os apps"],
    "ah": ["One group, three storefronts in your pocket.", "Un grupo, tres tiendas en el bolsillo.", "Um grupo, três lojas no bolso."],
    "mb_t": ["The multi-brand store", "La tienda multimarca", "A loja multimarcas"],
    "mb_d": ["The group's full catalog in one app: LightenUp, Fair & White, Carotis, Geisha, Neoprosone, Clovate and Organic Extract. Shoppers browse by category or by skin concern, and find best sellers, bundles and offers on the home screen.",
             "Todo el catálogo del grupo en una app: LightenUp, Fair & White, Carotis, Geisha, Neoprosone, Clovate y Organic Extract. El cliente navega por categoría o por necesidad de la piel y encuentra los más vendidos, kits y ofertas en la pantalla de inicio.",
             "Todo o catálogo do grupo em um app: LightenUp, Fair & White, Carotis, Geisha, Neoprosone, Clovate e Organic Extract. O cliente navega por categoria ou por necessidade da pele e encontra os mais vendidos, kits e ofertas na tela inicial."],
    "mb_m": ["On the App Store since April 2023 · 4.8 from 604 ratings", "En el App Store desde abril de 2023 · 4,8 con 604 valoraciones", "Na App Store desde abril de 2023 · 4,8 com 604 avaliações"],
    "fw_t": ["The flagship brand", "La marca insignia", "A marca principal"],
    "fw_d": ["The official US app for Fair & White: creams, serums and treatments, with sale countdowns, app-exclusive offers, a wishlist and a short checkout. Available in 25 languages.",
             "La app oficial de Fair & White en EE. UU.: cremas, sérums y tratamientos, con cuenta regresiva de ofertas, promociones exclusivas de la app, lista de deseos y un checkout corto. Disponible en 25 idiomas.",
             "O app oficial da Fair & White nos EUA: cremes, séruns e tratamentos, com contagem regressiva de ofertas, promoções exclusivas do app, lista de desejos e um checkout curto. Disponível em 25 idiomas."],
    "fw_m": ["On the App Store since February 2024 · 4.7 from 1.1K ratings", "En el App Store desde febrero de 2024 · 4,7 con 1,1 mil valoraciones", "Na App Store desde fevereiro de 2024 · 4,7 com 1,1 mil avaliações"],
    "bh_t": ["The wholesale store", "La tienda mayorista", "A loja de atacado"],
    "bh_d": ["A storefront for Mitchell Brand Wholesale, built for buyers who reorder in volume: brand shortcuts, in-app messages, gift cards, discount codes and app-only deals.",
             "Una tienda para Mitchell Brand Wholesale, pensada para compradores que reponen en volumen: accesos por marca, mensajes dentro de la app, tarjetas de regalo, códigos de descuento y ofertas exclusivas de la app.",
             "Uma loja para a Mitchell Brand Wholesale, feita para compradores que repõem em volume: atalhos por marca, mensagens no app, vales-presente, cupons e ofertas exclusivas do app."],
    "bh_m": ["On the App Store since May 2025", "En el App Store desde mayo de 2025", "Na App Store desde maio de 2025"],
    "dl": ["Download on the App Store ↗", "Descargar en el App Store ↗", "Baixar na App Store ↗"],
    "ie": ["Integrations", "Integraciones", "Integrações"],
    "ih": ["Six systems behind every screen.", "Seis sistemas detrás de cada pantalla.", "Seis sistemas por trás de cada tela."],
    "i1h": ["Shopify", "Shopify", "Shopify"],
    "i1": ["The source of truth. Catalog, prices, inventory, customers and checkout live in Shopify, so the apps and the websites never disagree.",
           "La fuente única de datos. Catálogo, precios, inventario, clientes y checkout viven en Shopify, así las apps y los sitios web nunca se contradicen.",
           "A fonte única de dados. Catálogo, preços, estoque, clientes e checkout ficam no Shopify, então os apps e os sites nunca divergem."],
    "i2h": ["Shopney", "Shopney", "Shopney"],
    "i2": ["The native app layer on top of Shopify. It let a marketing team design, launch and update three apps without a separate engineering roadmap.",
           "La capa de app nativa sobre Shopify. Permitió que un equipo de marketing diseñara, lanzara y actualizara tres apps sin un roadmap de ingeniería aparte.",
           "A camada de app nativo sobre o Shopify. Permitiu que um time de marketing desenhasse, lançasse e atualizasse três apps sem um roadmap de engenharia à parte."],
    "i3h": ["Klaviyo", "Klaviyo", "Klaviyo"],
    "i3": ["Lifecycle messaging. App events feed the same profiles as the website, so welcome, replenishment and win-back flows know what a shopper did in the app.",
           "Mensajería de ciclo de vida. Los eventos de la app alimentan los mismos perfiles que el sitio web, así los flujos de bienvenida, reposición y recuperación saben qué hizo el cliente en la app.",
           "Mensagens de ciclo de vida. Os eventos do app alimentam os mesmos perfis do site, então os fluxos de boas-vindas, reposição e reativação sabem o que o cliente fez no app."],
    "i4h": ["Smile.io rewards", "Recompensas con Smile.io", "Recompensas com Smile.io"],
    "i4": ["Points, rewards and referrals. A shopper earns on every order and can see and redeem the balance inside the app.",
           "Puntos, recompensas y referidos. El cliente gana en cada pedido y puede ver y canjear su saldo dentro de la app.",
           "Pontos, recompensas e indicações. O cliente ganha a cada pedido e pode ver e resgatar o saldo dentro do app."],
    "i5h": ["SMS and push", "SMS y push", "SMS e push"],
    "i5": ["Two direct channels for launches, restocks and sale countdowns, timed with email so the same offer does not arrive three times.",
           "Dos canales directos para lanzamientos, reposiciones y cuentas regresivas, coordinados con el email para que la misma oferta no llegue tres veces.",
           "Dois canais diretos para lançamentos, reposições e contagens regressivas, coordenados com o e-mail para que a mesma oferta não chegue três vezes."],
    "i6h": ["AI face scan", "Escaneo facial con IA", "Scan facial com IA"],
    "i6": ["A skin analysis step. The shopper scans their face, the app reads the main concerns and points to matching products through Shop by Concern.",
           "Un paso de análisis de piel. El cliente escanea su rostro, la app identifica las principales necesidades y lo lleva a los productos indicados en Comprar por necesidad.",
           "Uma etapa de análise de pele. O cliente escaneia o rosto, o app identifica as principais necessidades e leva aos produtos indicados em Comprar por necessidade."],
    "se": ["Screens", "Pantallas", "Telas"],
    "sh": ["From the App Store listings.", "De las fichas del App Store.", "Das páginas da App Store."],
    "de": ["Decisions", "Decisiones", "Decisões"],
    "dh": ["Four choices that shaped the program.", "Cuatro decisiones que dieron forma al programa.", "Quatro decisões que moldaram o programa."],
    "d1h": ["Shop by concern, not by brand", "Comprar por necesidad, no por marca", "Comprar por necessidade, não por marca"],
    "d1": ["Shoppers think in problems: dark spots, uneven tone, dry skin. The navigation starts there, and the brands come second.",
           "El cliente piensa en problemas: manchas, tono desigual, piel seca. La navegación empieza ahí y las marcas vienen después.",
           "O cliente pensa em problemas: manchas, tom desigual, pele seca. A navegação começa aí e as marcas vêm depois."],
    "d2h": ["One back end", "Un solo back end", "Um só back end"],
    "d2": ["Every app reads the same Shopify data. A price change or a new product is made once.",
           "Cada app lee los mismos datos de Shopify. Un cambio de precio o un producto nuevo se hace una sola vez.",
           "Cada app lê os mesmos dados do Shopify. Uma mudança de preço ou um produto novo é feito uma única vez."],
    "d3h": ["A reason to open the app", "Una razón para abrir la app", "Um motivo para abrir o app"],
    "d3": ["App-exclusive offers, sale countdowns and a points balance give the app something the website does not have.",
           "Ofertas exclusivas, cuentas regresivas y un saldo de puntos le dan a la app algo que el sitio web no tiene.",
           "Ofertas exclusivas, contagens regressivas e um saldo de pontos dão ao app algo que o site não tem."],
    "d4h": ["A different app for wholesale", "Una app distinta para mayoristas", "Um app diferente para atacado"],
    "d4": ["Wholesale buyers reorder, compare and message. They got their own storefront instead of a hidden section of the consumer app.",
           "El comprador mayorista repone, compara y escribe. Recibió su propia tienda en lugar de una sección oculta en la app de consumo.",
           "O comprador de atacado repõe, compara e manda mensagem. Ele ganhou a própria loja em vez de uma seção escondida no app de consumo."],
    "re": ["My role", "Mi rol", "Meu papel"],
    "rh": ["I led the app program from strategy to launch.", "Lideré el programa de apps, de la estrategia al lanzamiento.", "Liderei o programa de apps, da estratégia ao lançamento."],
    "r1": ["As Global E-Commerce and Growth Lead at Mitchell Group, I owned the mobile app program: the business case, the UX and information architecture, the Shopify and Shopney setup, the Klaviyo, SMS and push lifecycle, the Smile.io rewards program and the App Store launches.",
           "Como Global E-Commerce and Growth Lead en Mitchell Group, estuve a cargo del programa de apps móviles: el caso de negocio, la UX y la arquitectura de información, la configuración de Shopify y Shopney, el ciclo de vida en Klaviyo, SMS y push, el programa de recompensas con Smile.io y los lanzamientos en el App Store.",
           "Como Global E-Commerce and Growth Lead na Mitchell Group, fui responsável pelo programa de apps: o business case, a UX e a arquitetura de informação, a configuração de Shopify e Shopney, o ciclo de vida em Klaviyo, SMS e push, o programa de recompensas com Smile.io e os lançamentos na App Store."],
    "r2": ["The apps belong to Mitchell Group USA LLC. Screenshots, ratings and dates on this page come from the public App Store listings as of December 2026.",
           "Las apps pertenecen a Mitchell Group USA LLC. Las capturas, valoraciones y fechas de esta página vienen de las fichas públicas del App Store a diciembre de 2026.",
           "Os apps pertencem à Mitchell Group USA LLC. As capturas, avaliações e datas desta página vêm das páginas públicas da App Store em dezembro de 2026."],
    "fh": ["Want your store in your customer's pocket?", "¿Quieres tu tienda en el bolsillo de tu cliente?", "Quer sua loja no bolso do seu cliente?"],
    "fp": ["I plan and launch Shopify mobile apps with the loyalty, lifecycle and data connections that make them pay back.",
           "Planifico y lanzo apps móviles en Shopify con las conexiones de lealtad, ciclo de vida y datos que las hacen rentables.",
           "Planejo e lanço apps mobile em Shopify com as conexões de fidelidade, ciclo de vida e dados que fazem o investimento voltar."],
    "fb": ["Start a conversation →", "Iniciar una conversación →", "Iniciar uma conversa →"],
    "all": ["All cases", "Todos los casos", "Todos os cases"],
}

CSS = """
:root{--bg:#080808;--panel:#111;--line:#232323;--ink:#f4f4f1;--mute:#9a9a94;--lime:#c8f135;--red:#8f0c0c}
*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;background:var(--bg);color:var(--ink);font:400 17px/1.6 Inter,system-ui,sans-serif;-webkit-font-smoothing:antialiased}
a{color:inherit}.wrap{max-width:1120px;margin:0 auto;padding:0 24px}
:focus-visible{outline:2px solid var(--lime);outline-offset:3px}
header{position:sticky;top:0;z-index:5;background:rgba(8,8,8,.86);backdrop-filter:blur(10px);border-bottom:1px solid var(--line)}
header .wrap{display:flex;align-items:center;gap:22px;min-height:64px}
.logo{font:800 22px Syne,sans-serif;text-decoration:none;letter-spacing:-.02em}.logo span{color:var(--lime)}
nav{display:flex;gap:22px;margin-left:auto;flex-wrap:wrap;align-items:center}nav a{font:500 12px 'JetBrains Mono',monospace;letter-spacing:.12em;text-transform:uppercase;text-decoration:none;color:var(--mute)}nav a:hover,nav a[aria-current]{color:var(--ink)}
.cta{background:var(--lime);color:#080808!important;padding:10px 16px;border-radius:6px;font:600 13px Inter,sans-serif!important;letter-spacing:0!important;text-transform:none!important}
.eyebrow{font:500 12px 'JetBrains Mono',monospace;letter-spacing:.16em;text-transform:uppercase;color:var(--lime);margin:0 0 10px}
h1{font:800 clamp(38px,9vw,80px)/1 Syne,sans-serif;letter-spacing:-.03em;margin:14px 0 20px;text-wrap:balance}h1 em{font-style:normal;color:var(--lime)}
h2{font:700 clamp(26px,3.6vw,38px)/1.1 Syne,sans-serif;letter-spacing:-.02em;margin:0 0 18px;text-wrap:balance}
.hero{padding-top:72px;padding-bottom:40px}.lede{max-width:760px;font-size:19px;color:#c9c9c3;margin:0 0 28px}
.back{font:500 12px 'JetBrains Mono',monospace;letter-spacing:.12em;text-transform:uppercase;text-decoration:none;color:var(--mute)}.back:hover{color:var(--lime)}
.btns{display:flex;gap:12px;flex-wrap:wrap;margin-bottom:40px}
.btn{display:inline-flex;align-items:center;min-height:46px;padding:12px 18px;border-radius:8px;border:1px solid #3a3a3a;text-decoration:none;font:600 14px Inter,sans-serif}.btn:hover{border-color:var(--lime);color:var(--lime)}.btn.p{background:var(--lime);border-color:var(--lime);color:#080808}.btn.p:hover{color:#080808;filter:brightness(1.06)}
.cover img{width:100%;height:auto;display:block;border-radius:14px;border:1px solid var(--line)}
.facts{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:1px;background:var(--line);border:1px solid var(--line);border-radius:10px;overflow:hidden;margin-top:28px}
.facts div{background:var(--panel);padding:20px}.facts b{font:800 34px Syne,sans-serif;display:block;letter-spacing:-.02em}.facts span{font:500 11px 'JetBrains Mono',monospace;letter-spacing:.08em;text-transform:uppercase;color:var(--mute)}
section{padding:64px 0;border-top:1px solid var(--line)}
.two{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:48px}.two p{margin:0 0 16px;color:#c9c9c3}
.apps{display:grid;gap:22px;margin-top:28px}
.app{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:32px;background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:28px;align-items:center}
.app h3{font:800 30px Syne,sans-serif;letter-spacing:-.02em;margin:6px 0 10px}.app p{color:#c9c9c3;margin:0 0 14px}
.app .meta{font:500 12px 'JetBrains Mono',monospace;letter-spacing:.06em;color:var(--mute);margin-bottom:20px}
.strip{display:flex;gap:12px;overflow-x:auto;scroll-snap-type:x mandatory;padding-bottom:6px}
.strip img{width:150px;height:auto;aspect-ratio:900/1948;flex:none;border-radius:14px;border:1px solid #2a2a2a;scroll-snap-align:start;background:#151515}
.list{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:1px;background:var(--line);border:1px solid var(--line);border-radius:10px;overflow:hidden;margin-top:28px}
.list.four{grid-template-columns:repeat(2,minmax(0,1fr))}
.list div{background:var(--panel);padding:24px}.list h3{font:700 18px Syne,sans-serif;margin:8px 0 6px}.list p{margin:0;color:var(--mute);font-size:15px}.num{font:500 12px 'JetBrains Mono',monospace;color:var(--lime)}
.flow{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:26px 0 0;font:500 12px 'JetBrains Mono',monospace;letter-spacing:.06em}
.flow span{border:1px solid #333;border-radius:999px;padding:8px 14px;color:#c9c9c3}.flow span.hub{background:var(--lime);border-color:var(--lime);color:#080808}.flow i{color:var(--lime);font-style:normal}
.grid6{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:12px;margin-top:28px}.grid6 img{width:100%;height:auto;aspect-ratio:900/1948;border-radius:14px;border:1px solid #2a2a2a;display:block;background:#151515}
footer{border-top:1px solid var(--line);padding:36px 0 56px;color:var(--mute);font-size:14px}footer .wrap{display:flex;gap:18px;flex-wrap:wrap;justify-content:space-between}
@media(max-width:979px){.list{grid-template-columns:1fr 1fr}.app{grid-template-columns:1fr}.grid6{grid-template-columns:repeat(3,minmax(0,1fr))}}
@media(max-width:820px){.two{grid-template-columns:1fr;gap:20px}.facts{grid-template-columns:repeat(2,minmax(0,1fr))}.list,.list.four{grid-template-columns:1fr}.hide-m{display:none}.hero{padding-top:44px;padding-bottom:28px}section{padding:44px 0}.app{padding:20px}.strip img{width:132px}}
@media(max-width:450px){nav .cta{padding:9px 12px}.grid6{grid-template-columns:repeat(2,minmax(0,1fr))}}
"""


def k(key, tag="p", cls=""):
    c = f' class="{cls}"' if cls else ""
    return f'<{tag}{c} data-k="{key}">{C[key][0]}</{tag}>'


def app_card(a):
    shots = "".join(
        f'<img src="{RAW}/screens/{s}.jpg" alt="{a["name"]} app screen {i + 1}" loading="lazy" width="600" height="1299">'
        for i, s in enumerate(a["shots"]))
    return (f'<article class="app" id="{a["id"]}"><div>{k(a["id"] + "_t", "p", "eyebrow")}<h3>{a["name"]}</h3>'
            f'{k(a["id"] + "_d")}{k(a["id"] + "_m", "p", "meta")}'
            f'<a class="btn p" href="{a["store"]}" target="_blank" rel="noopener" data-k="dl">{C["dl"][0]}</a></div>'
            f'<div class="strip" tabindex="0">{shots}</div></article>')


def page():
    integ = "".join(
        f'<div><span class="num">0{i}</span><h3 data-k="i{i}h">{C[f"i{i}h"][0]}</h3>{k(f"i{i}")}</div>' for i in range(1, 7))
    dec = "".join(
        f'<div><span class="num">0{i}</span><h3 data-k="d{i}h">{C[f"d{i}h"][0]}</h3>{k(f"d{i}")}</div>' for i in range(1, 5))
    grid = "".join(
        f'<img src="{RAW}/screens/{s}.jpg" alt="App screen" loading="lazy" width="600" height="1299">'
        for s in ["mb-03", "mb-04", "mb-06", "fw-08", "fw-09", "bh-15"])
    desc = C["lede"][0]
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{C["title"][0]}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="Mitchell Brands apps — Mobile commerce case study"><meta property="og:description" content="Three Shopify shopping apps with loyalty, lifecycle messaging and an AI face scan."><meta property="og:image" content="{RAW}/cover.jpg">
<link rel="canonical" href="{URL}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Syne:wght@600;700;800&family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>
<header><div class="wrap"><a class="logo" href="/">W<span>F</span></a><nav><a class="hide-m" href="/">Home</a><a class="hide-m" href="/services">Services</a><a href="/cases" aria-current="page">Cases</a><a class="hide-m" href="/about">About</a><a class="cta" href="/contact">Get Free Audit →</a></nav></div></header>
<main>
<div class="wrap hero">
<a class="back" href="/cases" data-k="back">{C["back"][0]}</a>
<p class="eyebrow" style="margin-top:28px" data-k="eyebrow">{C["eyebrow"][0]}</p>
<h1>Mitchell Brands <em>apps</em></h1>
{k("lede", "p", "lede")}
<div class="btns"><a class="btn p" href="#apps" data-k="b1">{C["b1"][0]}</a><a class="btn" href="#stack" data-k="b2">{C["b2"][0]}</a><a class="btn" href="{REPO}" target="_blank" rel="noopener" data-k="b3">{C["b3"][0]}</a></div>
<div class="cover"><img src="{RAW}/cover.jpg" alt="Screens from the Mitchell Brands, Fair &amp; White and Mitchell Beauty Hub apps" width="1600" height="1000"></div>
<div class="facts"><div><b>3</b><span data-k="f1">{C["f1"][0]}</span></div><div><b>4.8★</b><span data-k="f2">{C["f2"][0]}</span></div><div><b>4.7★</b><span data-k="f3">{C["f3"][0]}</span></div><div><b>25</b><span data-k="f4">{C["f4"][0]}</span></div></div>
</div>
<section><div class="wrap two"><div>{k("pe", "p", "eyebrow")}{k("ph", "h2")}</div><div>{k("p1")}{k("p2")}{k("p3")}</div></div></section>
<section id="apps"><div class="wrap">{k("ae", "p", "eyebrow")}{k("ah", "h2")}<div class="apps">{"".join(app_card(a) for a in APPS)}</div></div></section>
<section id="stack"><div class="wrap">{k("ie", "p", "eyebrow")}{k("ih", "h2")}
<div class="flow" aria-label="Integration flow"><span>AI face scan</span><i>→</i><span>Shopney app</span><i>↔</i><span class="hub">Shopify</span><i>↔</i><span>Klaviyo</span><i>→</i><span>Email · SMS · Push</span><i>+</i><span>Smile.io rewards</span></div>
<div class="list">{integ}</div></div></section>
<section><div class="wrap">{k("se", "p", "eyebrow")}{k("sh", "h2")}<div class="grid6">{grid}</div></div></section>
<section><div class="wrap">{k("de", "p", "eyebrow")}{k("dh", "h2")}<div class="list four">{dec}</div></div></section>
<section><div class="wrap two"><div>{k("re", "p", "eyebrow")}{k("rh", "h2")}</div><div>{k("r1")}{k("r2")}</div></div></section>
<section><div class="wrap" style="text-align:center">{k("fh", "h2")}<p style="color:var(--mute);max-width:540px;margin:0 auto 24px" data-k="fp">{C["fp"][0]}</p><a class="btn p" href="/contact" data-k="fb">{C["fb"][0]}</a></div></section>
</main>
<footer><div class="wrap"><span>© 2026 Wendel Freitas · Miami</span><span><a href="/cases" data-k="all">{C["all"][0]}</a> · <a href="https://linkedin.com/in/wendel-de-freitas">LinkedIn</a> · <a href="https://github.com/wendel-de-freitas">GitHub</a></span></div></footer>
<script>
const C={json.dumps(C, ensure_ascii=False)};
const LG=['en','es','pt'];
function applyLang(){{const l=(document.documentElement.lang||'en').toLowerCase().slice(0,2);const li=Math.max(0,LG.indexOf(l));document.title=C.title[li];document.querySelectorAll('[data-k]').forEach(n=>{{const v=C[n.dataset.k]&&C[n.dataset.k][li];if(v&&n.textContent!==v)n.textContent=v}})}}
new MutationObserver(applyLang).observe(document.documentElement,{{attributes:true,attributeFilter:['lang']}});applyLang();
</script>
<script src="/wf-site.v13.js" defer></script>
</body></html>
"""


SNIPPET = """    <script>
      // wf-case-mitchell-apps: adds the Mitchell Brands apps card to Cases > App; the case page is standalone HTML at /mitchell-brands-apps/
      (function () {
        var busy = false;
        function sync() {
          if (busy) return; busy = true;
          try {
            var card = document.getElementById('wf-mitchell-apps-card');
            var src = document.querySelector('a[href="/cases/rundate-miami"]');
            if (!src) { if (card) card.remove(); return; }
            if (card && card.parentElement === src.parentElement) return;
            if (card) card.remove();
            card = src.cloneNode(true); card.id = 'wf-mitchell-apps-card'; card.setAttribute('href', '/mitchell-brands-apps/');
            var media = card.children[0], body = card.children[1];
            if (media) { media.innerHTML = '<img src="%s/thumb.webp" alt="Mitchell Brands app screens" style="width:100%%;height:100%%;object-fit:cover;display:block">'; }
            if (body) {
              var k = body.children;
              if (k[0]) k[0].textContent = 'Shipped product · Mobile commerce · Beauty';
              if (k[1]) k[1].textContent = 'Mitchell Brands apps';
              if (k[2]) k[2].textContent = 'Three shopping apps for a skincare group, live on the App Store and running on one Shopify back end, with Shopney, Klaviyo, Smile.io rewards, SMS, push and an AI face scan.';
              if (k[3] && k[3].children.length) { var tags = ['Mobile app', 'Shopify', 'Klaviyo', 'Loyalty', 'AI']; var t0 = k[3].children[0]; k[3].innerHTML = ''; tags.forEach(function (t) { var n = t0.cloneNode(false); n.textContent = t; k[3].appendChild(n); }); }
            }
            src.parentElement.appendChild(card);
          } catch (e) {} finally { busy = false; }
        }
        function start() { new MutationObserver(sync).observe(document.body, { childList: true, subtree: true }); sync(); }
        if (document.body) start(); else document.addEventListener('DOMContentLoaded', start);
      })();
    </script>
""" % RAW

(ROOT / "site").mkdir(exist_ok=True)
(ROOT / "site" / "case-page.html").write_text(page())
(ROOT / "site" / "cases-app-card.snippet.html").write_text(SNIPPET)
print("built", len(page()))
