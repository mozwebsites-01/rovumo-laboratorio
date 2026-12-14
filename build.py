"""Gera o site Rovumo em português (raiz) e inglês (pasta en/).
Uso: python3 build.py .
Cada texto está escrito como t("português", "english")."""
import sys, os, re
ROOT = sys.argv[1] if len(sys.argv) > 1 else "."

TEL1 = "+258 84 381 4533"; TEL1H = "tel:+258843814533"
TEL2 = "+258 87 026 4533"; TEL2H = "tel:+258870264533"
MAIL = "info@rovumo.co.mz"
ARROW = '<span class="arrow"></span>'

L = "pt"      # idioma actual
R = ""        # prefixo para recursos (img/, css/)
def t(pt, en): return en if L == "en" else pt

def MORADA(): return t("EN7, Bairro Mutundo, Cidade de Tete, Moçambique", "EN7, Bairro Mutundo, Tete City, Mozambique")

# ---------------- serviços ----------------
def SERV():
    return [
 ("amostragem", t("Amostragem","Sampling"), "trabalho/amostragem-pilha.jpg",
  t("Planos de amostragem segundo a metodologia ISO, do stockpile ao canal, ao aterro e às águas.",
    "ISO-based sampling plans, from stockpile to channel, dump and water sampling."),
  [t("A amostragem é a parte mais fundamental de qualquer esquema de ensaios. É também onde mais problemas surgem: uma amostragem ineficaz leva a amostras incorrectas, resultados enganadores e desperdício de tempo e dinheiro.",
     "Sampling is the most fundamental part of any testing scheme. It is also where most problems arise: ineffective sampling leads to incorrect samples, misrepresented results and a waste of energy and funds."),
   t("Por isso, para cada esquema de amostragem, entregamos ao cliente um plano claro, conciso e baseado nas normas ISO. Gerimos actividades de amostragem para a maioria das necessidades normativas.",
     "That is why, for each sampling scheme, our clients receive a clear, concise, ISO-based sampling plan. We manage sampling activities for most normative sampling needs.")],
  [(t("Serviços de amostragem","Sampling services"), [
     t("Esquemas de gestão de projectos de amostragem","Sampling project management schemes"),
     t("Planos de amostragem","Sampling plans"),
     t("Amostragem de enviesamento (bias) e de eficiência da planta","Bias sampling and plant efficiency sampling"),
     t("Amostragem na planta (in-plant)","In-plant sampling"),
     t("Amostragem de stockpiles","Stockpile sampling"),
     t("Amostragem em ramais ferroviários (siding)","Siding sampling"),
     t("Densidade aparente (no local e fora do local)","Bulk density (on and off site)"),
     t("Determinação de humidade e granulometria (grossa e fina)","Moisture determination and particle size distribution (coarse and fine)"),
     t("Monitorização independente de amostragem e de carga/descarga","Third-party monitoring of sampling and load/discharge activities")]),
   (t("Tipos de amostragem","Sampling types"), [t("Stockpile","Stockpile"), t("Canal","Channel"), t("Aterro (dump)","Dump"), t("Águas","Water")])]),
 ("ensaios", t("Preparação e ensaios","Preparation and testing"), "trabalho/coque-forno-2.jpg",
  t("Preparação de amostras e análises de carvão, coque e minérios segundo ISO, ASTM e JIS.",
    "Sample preparation and coal, coke and mineral analysis to ISO, ASTM and JIS standards."),
  [t("A preparação da amostra é responsável por grande parte da variância e do erro nos ensaios. Por isso usamos apenas as melhores e mais recentes metodologias internacionais e equipamento de referência, para manter a variância de preparação no mínimo.",
     "Sample preparation accounts for a large share of testing variance and error. That is why we use only the best and latest international methodologies and industry-leading equipment, keeping preparation variance to a minimum."),
   t("Oferecemos preparação de amostras e serviços analíticos segundo os requisitos da ISO/IEC 17025, com gestão rigorosa e controlo técnico do sistema. Os ensaios são feitos no local, quando necessário, ou através da nossa rede de fornecedores monitorizados e acreditados, para que receba resultados aceites internacionalmente, imparciais e fiáveis.",
     "We offer sample preparation and analytical services in line with ISO/IEC 17025 requirements, through rigorous management and technical system controls. Testing is carried out on site where required, or through our network of monitored and accredited service suppliers, so you receive results that are internationally accepted, impartial and reputable.")],
  [(t("Processo de preparação","Preparation process"), [t("Britagem","Crushing"), t("Pulverização","Pulverising"), t("Peneiração","Sieving"), t("Amostra preparada","Prepared sample")]),
   (t("Análises laboratoriais","Laboratory analyses"), [
     t("Análise imediata: humidade, cinzas, matéria volátil, carbono fixo","Proximate analysis: moisture, ash, volatile matter, fixed carbon"),
     t("Poder calorífico (PCS / PCI)","Calorific value (GCV / NCV)"),
     t("Teor de enxofre","Sulphur content"),
     t("Análise elementar: carbono, hidrogénio, azoto e oxigénio","Ultimate analysis: carbon, hydrogen, nitrogen and oxygen"),
     t("Constituintes das cinzas (11 elementos maiores, incluindo fósforo)","Ash constituent analysis (11 majors, including phosphorus)"),
     t("Densidade relativa, aparente e humidade","Relative and bulk density and moisture content"),
     t("Índice de inchamento (CSN), índice Roga, Hardgrove (HGI) e abrasividade","Swelling index (CSN), Roga index, Hardgrove grindability (HGI) and abrasion index"),
     t("Flutuação e afundamento (float & sink): compósitos, projectos HQ e LD","Float and sink: composites, HQ and LD projects"),
     t("XRF (análise elementar) e CHN (combustão)","XRF (elemental analysis) and CHN (combustion analysis)")]),
   (t("Esquemas de ensaio","Testing schemes"), [
     t("Controlo de qualidade diário (planta / operações)","Daily quality control (in-plant / operations)"),
     t("Ensaios geológicos e de exploração","Geological and exploration testing"),
     t("Projectos mineiros de longo e curto prazo","Long-term and short-term mining projects"),
     t("Qualidade de carbonização e coqueificação","Carbonisation and coking quality"),
     t("Qualidade de stockpiles","Stockpile quality"),
     t("Controlo de qualidade da mina ao porto","Pit-to-port quality control"),
     t("Amostragem e ensaios em comboios e camiões","Train and truck sampling and testing"),
     t("Monitorização independente de programas de preparação e ensaio","Third-party monitoring of preparation and testing programmes")]),
   (t("Carbonização e qualidade do coque","Carbonisation and coke quality"), [
     t("Carbonização piloto (forno de ensaio / planta piloto)","Pilot carbonisation (test oven / pilot plant)"),
     t("Avaliação do desempenho de coqueificação","Coking performance evaluation"),
     t("Resistência do coque (CSR / CRI) e reactividade","Coke strength (CSR / CRI) and reactivity"),
     t("Tamanho e estabilidade do coque (drop shatter)","Coke size and stability (drop shatter)"),
     t("Propriedades termoplásticas (plastómetro Gieseler)","Thermoplastic properties (Gieseler plastometer)"),
     t("Dilatação e contracção","Dilatation and contraction"),
     t("Optimização da qualidade do coque e estudos de mistura","Coke quality optimisation and blending studies")])]),
 ("avaliacao-dados", t("Avaliação técnica de dados","Technical data evaluation"), "trabalho/operador-dados.jpg",
  t("Relatórios e interpretação de resultados para decisões operacionais com confiança.",
    "Reporting and interpretation of results for confident operational decisions."),
  [t("A avaliação técnica dos dados é uma das partes mais críticas do processo de verificação e ensaio. Os nossos relatórios são adaptados às necessidades de cada cliente.",
     "The technical evaluation of data is one of the most critical parts of the verification and testing process. Our reports are tailored to each client's specific needs."),
   t("Oferecemos informação que ajuda a tomar decisões críticas sobre a operação e o planeamento de longo prazo. Também fazemos interpretação de dados, para acrescentar valor às decisões, à poupança de custos e à direcção operacional.",
     "We provide information that helps you make critical decisions about your operation and long-term planning. We also offer data interpretation, adding value to decision-making, cost savings and operational direction.")],
  [(t("O que entregamos","What we deliver"), [
     t("Relatórios completos, com os dados estatísticos e controlos necessários","Comprehensive reports with the required statistical data and controls"),
     t("Verificação de relatórios: garantia de que os relatórios que recebe são sólidos","Report vetting: making sure the reports you receive are sound"),
     t("Comparação de relatórios com referências históricas de qualidade de carvão","Report comparison against historical coal quality data"),
     t("Relatórios de qualidade de carbonização e coqueificação","Carbonisation and coking quality reports"),
     t("Relatórios de qualidade de stockpiles e recomendações de mistura e movimentação","Stockpile quality reports with blending and movement recommendations"),
     t("Relatórios de qualidade da mina ao porto: controlo de toda a cadeia","Pit-to-port quality reports: control of the whole supply chain"),
     t("Relatórios de amostragem em comboios e camiões, para evitar disputas","Train and truck sampling reports, to avoid disputes"),
     t("Monitorização independente de projectos e relatórios","Third-party monitoring of projects and reporting")]),
   (t("Análise e controlo","Analysis and control"), [
     t("Validação de dados e garantia de qualidade (QA/QC)","Data validation and quality assurance (QA/QC)"),
     t("Análise de tendências e avaliação de desempenho","Trend analysis and performance evaluation"),
     t("Reconciliação de dados da mina, planta e expedição","Reconciliation of mine, plant and shipment data"),
     t("Painéis e resumos específicos para o cliente","Client-specific dashboards and summaries"),
     t("Recomendações de optimização de processos","Process optimisation recommendations")])]),
 ("gestao-laboratorio", t("Gestão de laboratórios","Laboratory management"), "lab-analise.jpg",
  t("Desenho, instalação, operação e auditoria de laboratórios industriais.",
    "Design, set-up, operation and auditing of industrial laboratories."),
  [t("Damos apoio completo à criação, operação e optimização de laboratórios industriais, para que funcionem de forma eficiente e fiável.",
     "We provide end-to-end support for setting up, operating and optimising industrial laboratories, so they run efficiently and reliably.")],
  [(t("Serviços","Services"), [
     t("Desenho, instalação e comissionamento de laboratórios","Laboratory design, set-up and commissioning"),
     t("Selecção e comissionamento de equipamento","Equipment selection and commissioning"),
     t("Operação e manutenção de laboratórios (O&M)","Laboratory operations and maintenance (O&M)"),
     t("Desenvolvimento e validação de métodos","Method development and validation"),
     t("Implementação de sistemas QA/QC (alinhados com a ISO 17025)","Implementation of QA/QC systems (ISO 17025 aligned)"),
     t("Recrutamento, formação e desenvolvimento de competências","Staff recruitment, training and competency development"),
     t("Auditorias e melhoria de desempenho","Laboratory audits and performance improvement"),
     t("Sistemas de gestão de informação laboratorial (LIMS)","Laboratory Information Management Systems (LIMS)")])]),
 ("beneficiacao", t("Beneficiação mineral","Mineral beneficiation"), "trabalho/minerio.jpg",
  t("Ensaios laboratoriais e piloto para avaliar e optimizar o processamento de minérios.",
    "Laboratory and pilot-scale testwork to evaluate and optimise mineral processing."),
  [t("Apoiamos a caracterização mineral e os ensaios de beneficiação, à escala laboratorial e piloto, para avaliar e optimizar o processamento.",
     "We support mineral characterisation and beneficiation testwork, at laboratory and pilot scale, to evaluate and optimise processing.")],
  [(t("Serviços","Services"), [
     t("Ensaios de beneficiação e desenvolvimento de fluxogramas","Beneficiation testwork and flowsheet development"),
     t("Ensaios de separação magnética (LIMS / WHIMS)","Magnetic separation testwork (LIMS / WHIMS)"),
     t("Separação por densidade (flutuação e afundamento)","Density separation (float and sink)"),
     t("Moagem e optimização granulométrica","Grinding and particle size optimisation"),
     t("Libertação e caracterização mineral","Mineral liberation and characterisation"),
     t("Avaliação da qualidade e recuperação do produto","Product quality and recovery evaluation"),
     t("Ensaios de beneficiação à escala piloto","Pilot-scale beneficiation trials"),
     t("Optimização de processos e recomendações","Process optimisation and recommendations")])]),
 ("equipamentos", t("Equipamento e consumíveis","Equipment and consumables"), "equipamentos.jpg",
  t("Equipamento de laboratório, peças e consumíveis para ensaios de carvão, coque e minérios.",
    "Laboratory equipment, spare parts and consumables for coal, coke and mineral testing."),
  [t("Fornecemos equipamento de laboratório fiável, peças sobresselentes e consumíveis para ensaios de carvão, coque e minérios, com instalação, comissionamento e apoio pós-venda.",
     "We supply reliable laboratory equipment, spare parts and consumables for coal, coke and mineral testing, with installation, commissioning and after-sales support.")],
  [(t("Equipamento e consumíveis","Equipment and consumables"), [
     t("Fornos de laboratório (cinzas, MV, CSN)","Laboratory furnaces (ash, VM, CSN)"),
     t("Calorímetros (PCS)","Calorimeters (GCV)"),
     t("Plastómetros (Gieseler PL2000)","Plastometers (Gieseler PL2000)"),
     t("Britadores, pulverizadores, divisores","Crushers, pulverisers, splitters"),
     t("Agitadores de peneiros e peneiros","Sieve shakers and sieves"),
     t("Balanças analíticas e de pesagem","Analytical and weighing balances"),
     t("Estufas de humidade e mesas de secagem","Moisture ovens and drying tables"),
     t("Cadinhos, material de vidro e consumíveis","Crucibles, glassware and consumables"),
     t("Reagentes e materiais de referência","Reagents and reference materials"),
     t("Instalação, comissionamento e apoio pós-venda","Installation, commissioning and after-sales support")]),
   (t("Outros serviços","Other services"), [
     t("Equipamentos de Protecção Individual (EPI)","Personal Protective Equipment (PPE)"),
     t("Manutenção de equipamentos de laboratório","Laboratory equipment maintenance"),
     t("Mecânica: manutenção preventiva e correctiva","Mechanical: preventive and corrective maintenance"),
     t("Pintura e lavagem de viaturas","Vehicle painting and washing")])]),
    ]

def PHOTOS():
    return {
     "amostragem":[("trabalho/amostragem-pilha.jpg",t("Amostragem de pilha","Stockpile sampling")),("trabalho/amostra-espalhada.jpg",t("Homogeneização da amostra","Sample homogenisation")),("trabalho/equipa-mina.jpg",t("Equipa no terreno","Field team")),("trabalho/reuniao-mina.jpg",t("Briefing de segurança na mina","Safety briefing on site"))],
     "ensaios":[("trabalho/coque-forno-1.jpg",t("Carbonização em forno de ensaio","Carbonisation in a test oven")),("trabalho/coque-incandescente.jpg",t("Coque incandescente","Glowing coke")),("trabalho/forno-chamas-1.jpg",t("Arranque do forno","Oven start-up")),("trabalho/coque-caixa-1.jpg",t("Coque após o ensaio","Coke after testing")),("trabalho/forno-ensaio.jpg",t("Forno de ensaio","Test furnace")),("trabalho/plataforma-forno.jpg",t("Descarga do forno","Oven discharge")),("trabalho/coque-caixa-2.jpg",t("Avaliação do coque","Coke evaluation")),("trabalho/forno-chamas-2.jpg",t("Forno em operação","Oven in operation"))],
     "avaliacao-dados":[("trabalho/operador-dados.jpg",t("Registo e controlo de dados","Data capture and control")),("trabalho/tecnico.jpg",t("Técnico da Rovumo","Rovumo technician"))],
     "beneficiacao":[("trabalho/minerio.jpg",t("Amostra de minério","Ore sample")),("trabalho/amostra-manica.jpg",t("Amostra CB-01, Manica","Sample CB-01, Manica"))],
     "gestao-laboratorio":[("trabalho/formacao.jpg",t("Formação da equipa","Team training")),("equipa/equipa-laboratorio.jpg",t("Equipa do laboratório","Laboratory team"))],
     "equipamentos":[("trabalho/forno-ensaio.jpg",t("Forno de ensaio","Test furnace")),("trabalho/lavagem-viatura.jpg",t("Lavagem de viaturas","Vehicle washing"))],
    }

def PAGES():
    return [("index.html",t("Início","Home")),("sobre-nos.html",t("Sobre nós","About us")),("servicos.html",t("Serviços","Services")),
            ("laboratorio-movel.html",t("Laboratório móvel","Mobile laboratory")),("galeria.html",t("Galeria","Gallery")),("contacto.html",t("Contacto","Contact"))]

import time; VER = int(time.time())
CUR = ""  # ficheiro actual (para o seletor de idioma)

def head(title, desc):
    other = "@@LANG:" + t("en","pt")
    return f'''<!DOCTYPE html>
<html lang="{t("pt","en")}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="alternate" hreflang="{t("en","pt")}" href="{other}">
<link rel="icon" href="{R}img/logo.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{R}css/style.css?v={VER}">
</head>
<body>
'''

def lang_switch():
    other = "@@LANG:" + t("en","pt")
    pt_cls = ' class="on"' if L == "pt" else ""
    en_cls = ' class="on"' if L == "en" else ""
    pt_href = "#" if L == "pt" else other
    en_href = "#" if L == "en" else other
    return f'<div class="lang"><a href="{pt_href}"{pt_cls} hreflang="pt" lang="pt" title="Português"><img src="{R}img/flags/mz.svg" alt="">PT</a><a href="{en_href}"{en_cls} hreflang="en" lang="en" title="English"><img src="{R}img/flags/gb.svg" alt="">EN</a></div>'

def header(active):
    on = ' class="on"'
    slugs = [s[0]+".html" for s in SERV()]
    items = []
    for h, n in PAGES():
        cls = on if h == active or (h == "servicos.html" and active in slugs) else ""
        if h == "servicos.html":
            sub = "".join(f'<a href="{s[0]}.html">{s[1]}</a>' for s in SERV())
            items.append(f'<div class="dd"><a href="{h}"{cls}>{n} ▾</a><div class="ddm">{sub}</div></div>')
        else:
            items.append(f'<a href="{h}"{cls}>{n}</a>')
    links = "\n      ".join(items)
    return f'''
<div class="top">
  <div class="wrap">
    <a href="mailto:{MAIL}"><span class="ic">✉</span>{MAIL}</a>
    <a href="{TEL1H}"><span class="ic">☎</span>{TEL1}</a>
    <span><span class="ic">⌖</span>EN7, Bairro Mutundo, Tete</span>
    {lang_switch()}
  </div>
</div>
<header>
  <div class="wrap nav">
    <a href="index.html" class="brand-full"><img src="{R}img/logo-full.png" alt="Rovumo Laboratório"></a>
    <nav class="links" id="links">
      {links}
      <div class="lang m">{lang_switch()}</div>
    </nav>
    <a href="contacto.html" class="btn">{t("Pedir proposta","Request a quote")} {ARROW}</a>
    <button class="menu" aria-label="{t("Abrir menu","Open menu")}" onclick="this.classList.toggle('x');document.getElementById('links').classList.toggle('open')"><span></span><span></span><span></span></button>
  </div>
</header>
<main>
'''

def footer():
    sv = "".join(f'<li><a href="{s[0]}.html">{s[1]}</a></li>' for s in SERV())
    pg = "".join(f'<li><a href="{h}">{n}</a></li>' for h, n in PAGES())
    return f'''</main>
<footer>
  <div class="wrap foot">
    <div>
      <a href="index.html" class="foot-logo"><img src="{R}img/logo-full.png" alt="Rovumo Laboratório"></a>
      <p>{t("Serviços analíticos, de verificação e de ensaio para a indústria mineira na África Austral e Oriental. Sediada em Tete, Moçambique.","Analytical, verification and testing services for the mining industry in Southern and East Africa. Based in Tete, Mozambique.")}</p>
    </div>
    <div><h4>{t("Páginas","Pages")}</h4><ul>{pg}</ul></div>
    <div><h4>{t("Serviços","Services")}</h4><ul>{sv}</ul></div>
    <div><h4>{t("Contacto","Contact")}</h4><ul><li><a href="{TEL1H}">{TEL1}</a></li><li><a href="{TEL2H}">{TEL2}</a></li><li><a href="mailto:{MAIL}">{MAIL}</a></li><li>{MORADA()}</li></ul></div>
  </div>
  <div class="wrap copy"><span>© 2026 Rovumo Laboratório, Lda. {t("Todos os direitos reservados.","All rights reserved.")}</span><span>NUIT 401739203 · {t("Alvará","Licence")} 6476/05/01/PS/2024</span></div>
</footer>
</body>
</html>
'''

def page_hero(title, img, crumbs):
    c = "".join(f'<span>/</span>{x}' for x in crumbs)
    return f'''<section class="page-hero" style="background-image:url({R}img/{img})">
  <div class="wrap"><h1>{title}</h1><div class="crumbs"><a href="index.html">{t("Início","Home")}</a>{c}</div></div>
</section>
'''

def CTA():
    return f'''<section class="block"><div class="wrap"><div class="cta-box">
  <div><h2>{t("Espere mais. Receba mais. Escolha a Rovumo Laboratório.","Expect better. Receive more. Choose Rovumo Laboratório.")}</h2><p>{t("Diga-nos o que precisa e enviamos uma proposta adaptada à sua operação.","Tell us what you need and we will send a proposal tailored to your operation.")}</p></div>
  <a href="contacto.html" class="btn">{t("Pedir proposta","Request a quote")} {ARROW}</a>
</div></div></section>
'''

def depth():
    return (1 if L == "en" else 0) + (0 if CUR == "index.html" else 1)

def url(slug, lang):
    """Endereço limpo (sem .html) da página `slug` no idioma `lang`, relativo à página actual."""
    path = ("en/" if lang == "en" else "") + ("" if slug == "index" else slug + "/")
    return ("../" * depth() + path) or "./"

def write(name, html):
    html = re.sub(r'href="([a-z0-9-]+)\.html', lambda m: 'href="' + url(m.group(1), L), html)
    html = re.sub(r'@@LANG:(pt|en)', lambda m: url(CUR[:-5], m.group(1)), html)
    d = ROOT if L == "pt" else os.path.join(ROOT, "en")
    if name != "index.html":
        d = os.path.join(d, name[:-5])
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(html)

def svc_cards(skip=None):
    return "\n        ".join(
        f'<a href="{s[0]}.html" class="card"><img src="{R}img/{s[2]}" alt="" loading="lazy"><div class="in"><span class="num">{i+1:02d}</span><h3>{s[1]}</h3><p>{s[3]}</p><span class="more">{t("Saber mais","Learn more")} {ARROW}</span></div></a>'
        for i, s in enumerate(SERV()) if s[0] != skip)

def photo_strip(slug):
    ph = PHOTOS().get(slug)
    if not ph: return ""
    figs = "".join(f'<figure><img src="{R}img/{f}" alt="{c}" loading="lazy"><figcaption>{c}</figcaption></figure>' for f, c in ph)
    return f'''<section class="block">
    <div class="wrap">
      <div class="center"><span class="label">{t("No terreno","In the field")}</span><h2>{t("O nosso trabalho, em fotografias","Our work, in pictures")}</h2></div>
      <div class="strip n{min(len(ph),4)}">{figs}</div>
    </div>
  </section>
'''

def page(name):
    global CUR, R
    CUR = name
    R = "../" * depth()

def build():
    QUOTE = t("Pedir proposta","Request a quote")
    # ---------------- INÍCIO ----------------
    page("index.html")
    rows = "\n          ".join(f'<a href="{s[0]}.html" class="row"><h3>{s[1]}</h3><p>{s[3]}</p><i>↗</i></a>' for s in SERV())
    write("index.html", head(t("Rovumo Laboratório — Serviços analíticos para mineração | Tete, Moçambique","Rovumo Laboratório — Analytical services for mining | Tete, Mozambique"),
      t("Amostragem, preparação e ensaios, avaliação de dados e gestão de laboratórios para a indústria mineira. Rovumo Laboratório, Tete, Moçambique.",
        "Sampling, preparation and testing, data evaluation and laboratory management for the mining industry. Rovumo Laboratório, Tete, Mozambique."))
     + header("index.html") + f'''  <section class="hero" style="background-image:url({R}img/mina.jpg)">
    <div class="wrap">
      <span class="badge">{t("Serviços analíticos · África Austral e Oriental","Analytical services · Southern and East Africa")}</span>
      <h1>{t("Da mina à planta, resultados em que pode <span>confiar</span>","From pit to plant, results you can <span>trust</span>")}</h1>
      <p>{t("Amostragem, preparação, ensaios e avaliação de dados para carvão, coque e minérios, segundo a metodologia ISO e os requisitos da ISO/IEC 17025.","Sampling, preparation, testing and data evaluation for coal, coke and minerals, following ISO methodology and ISO/IEC 17025 requirements.")}</p>
      <div class="hero-row">
        <a href="servicos.html" class="btn">{t("Ver serviços","Our services")} {ARROW}</a>
        <div class="trust"><span class="dot">ISO</span><div>{t("Metodologias internacionais","International methodologies")}<b>ISO · ASTM · AS · BS · JIS</b></div></div>
      </div>
    </div>
  </section>

  <div class="chain"><div class="wrap">
    <div><b>{t("Mina","Pit")}</b><span>{t("Amostragem no terreno","Field sampling")}</span></div><i>»</i>
    <div><b>{t("Verificação laboratorial","Laboratory verification")}</b><span>{t("Preparação e ensaios","Preparation and testing")}</span></div><i>»</i>
    <div><b>{t("Planta","Plant")}</b><span>{t("Controlo de qualidade e relatórios","Quality control and reporting")}</span></div>
  </div></div>

  <section class="about">
    <div class="wrap">
      <img src="{R}img/lab-analise.jpg" alt="{t("Analista da Rovumo no laboratório","Rovumo analyst in the laboratory")}">
      <div>
        <span class="label">{t("Quem somos","Who we are")}</span>
        <h2>Rovumo Laboratório, Lda.</h2>
        <p>{t("Empresa moçambicana de serviços e consultoria comercial, registada em Tete em 2021. Prestamos serviços de verificação e ensaio a clientes locais e regionais, com foco na qualidade e no profissionalismo em todo o processo.","A Mozambican services and commercial consultancy firm, registered in Tete in 2021. We provide verification and testing services to local and regional clients, with a core focus on quality and professionalism throughout.")}</p>
        <div class="stats">
          <div><b>2021</b><span>{t("Registada em Tete, Moçambique","Registered in Tete, Mozambique")}</span></div>
          <div><b>2–4</b><span>{t("Semanas para mobilizar um laboratório no local","Weeks to mobilise an on-site laboratory")}</span></div>
        </div>
        <a href="sobre-nos.html" class="btn">{t("Conhecer a Rovumo","About Rovumo")} {ARROW}</a>
      </div>
    </div>
  </section>

  <section class="services">
    <div class="wrap">
      <div class="sec-head">
        <div><span class="label">{t("Os nossos serviços","Our services")}</span><h2>{t("Serviços completos<br>ao longo da cadeia de valor.","Complete services<br>across the value chain.")}</h2></div>
        <a href="servicos.html" class="btn">{t("Todos os serviços","All services")} {ARROW}</a>
      </div>
      <div class="svc">
        <img src="{R}img/preparacao.jpg" alt="">
        <div class="rows">
          {rows}
        </div>
      </div>
    </div>
  </section>

  <section class="band" style="background-image:url({R}img/lab-movel.jpg)">
    <div class="wrap">
      <div><h2>{t("Laboratório móvel no seu local de operação, pronto em 2 a 4 semanas.","A mobile laboratory at your operation, ready in 2 to 4 weeks.")}</h2></div>
      <a href="laboratorio-movel.html" class="btn">{t("Saber mais","Learn more")} {ARROW}</a>
    </div>
  </section>

  <section class="block soft">
    <div class="wrap">
      <div class="sec-head">
        <div><span class="label">{t("A nossa equipa","Our team")}</span><h2>{t("Pessoas reais, no terreno e no laboratório","Real people, in the field and in the lab")}</h2></div>
        <a href="galeria.html" class="btn">{t("Ver galeria","View gallery")} {ARROW}</a>
      </div>
      <div class="team">
        <figure class="big"><img src="{R}img/equipa/equipa-laboratorio.jpg" alt="" loading="lazy"><figcaption>{t("A equipa no laboratório da operação","The team at the operation laboratory")}</figcaption></figure>
        <figure><img src="{R}img/equipa/reuniao-seguranca.jpg" alt="" loading="lazy"><figcaption>{t("Reunião de segurança antes do turno","Pre-shift safety meeting")}</figcaption></figure>
        <figure><img src="{R}img/trabalho/equipa-mina.jpg" alt="" loading="lazy"><figcaption>{t("A equipa no terreno","The team on site")}</figcaption></figure>
      </div>
    </div>
  </section>

  <section class="block">
    <div class="wrap">
      <div class="center"><span class="label">{t("Porquê a Rovumo","Why Rovumo")}</span><h2>{t("A diferença entre prestar um serviço e prestá-lo a sério está connosco","The difference between providing a service and true service provision rests with us")}</h2></div>
      <div class="vals five">
        <div class="val"><span class="dot">01</span><h3>{t("Qualidade e fiabilidade","Quality and reliability")}</h3><p>{t("Metodologias alinhadas com a ISO.","ISO-aligned methodologies.")}</p></div>
        <div class="val"><span class="dot">02</span><h3>{t("Equipa experiente","Experienced team")}</h3><p>{t("Profissionais qualificados e competentes.","Skilled and qualified professionals.")}</p></div>
        <div class="val"><span class="dot">03</span><h3>{t("Soluções completas","End-to-end solutions")}</h3><p>{t("Da amostragem ao relatório e à consultoria.","From sampling to reporting and consultancy.")}</p></div>
        <div class="val"><span class="dot">04</span><h3>{t("Presença local","Local presence")}</h3><p>{t("Sediada em Moçambique, com alcance regional.","Mozambique-based, with regional reach.")}</p></div>
        <div class="val"><span class="dot">05</span><h3>{t("Sustentabilidade","Sustainability")}</h3><p>{t("Práticas responsáveis e amigas do ambiente.","Responsible and eco-friendly practices.")}</p></div>
      </div>
    </div>
  </section>
''' + CTA() + footer())

    # ---------------- SOBRE ----------------
    page("sobre-nos.html")
    write("sobre-nos.html", head(t("Sobre nós — Rovumo Laboratório","About us — Rovumo Laboratório"),
      t("Rovumo Laboratório, Lda.: empresa moçambicana de serviços de verificação e ensaio, registada em Tete em 2021.","Rovumo Laboratório, Lda.: Mozambican verification and testing services company, registered in Tete in 2021."))
     + header("sobre-nos.html") + page_hero(t("Sobre nós","About us"), "lab-analise.jpg", [t("Sobre nós","About us")]) + f'''
  <section class="about">
    <div class="wrap">
      <img src="{R}img/lab-ensaio.jpg" alt="">
      <div>
        <span class="label">{t("Quem somos","Who we are")}</span>
        <h2>Rovumo Laboratório, Lda.</h2>
        <p>{t("A nossa empresa, sediada em Moçambique, é uma sociedade por quotas (Lda.) de serviços e consultoria comercial, registada em Tete em 2021.","Our Mozambique-based company is a duly registered LDA services and commercial consultancy firm, registered in Tete, Mozambique in 2021.")}</p>
        <p>{t("A Rovumo Laboratório presta uma vasta gama de serviços de verificação e ensaio a clientes locais e regionais, com foco na qualidade e no profissionalismo em todo o processo.","Rovumo Laboratório provides a wealth of verification and testing services to local and regional clients, with a core focus on quality and professionalism throughout.")}</p>
        <ul class="list">
          <li>{t("Sede","Head office")} <span>EN7, Bairro Mutundo, Tete</span></li>
          <li>{t("Registo","Registration")} <span>{t("2021 · Sociedade por Quotas (Lda.)","2021 · Private limited company (Lda.)")}</span></li>
          <li>{t("Área de actuação","Region")} <span>{t("África Austral e Oriental","Southern and East Africa")}</span></li>
        </ul>
      </div>
    </div>
  </section>

  <section class="block soft">
    <div class="wrap">
      <div class="center"><span class="label">{t("Equipa e comunidade","Team and community")}</span><h2>{t("Investimos nas pessoas de Tete","We invest in the people of Tete")}</h2><p>{t("Formamos e desenvolvemos talento local, dentro e fora do laboratório.","We train and develop local talent, inside and outside the laboratory.")}</p></div>
      <div class="team">
        <figure class="big"><img src="{R}img/equipa/graduacao.jpg" alt="" loading="lazy"><figcaption>{t("Cerimónia de graduação com a comunidade","Graduation ceremony with the community")}</figcaption></figure>
        <figure><img src="{R}img/equipa/equipa-laboratorio.jpg" alt="" loading="lazy"><figcaption>{t("A equipa no laboratório","The laboratory team")}</figcaption></figure>
        <figure><img src="{R}img/trabalho/formacao.jpg" alt="" loading="lazy"><figcaption>{t("Formação da equipa","Team training")}</figcaption></figure>
      </div>
    </div>
  </section>

  <section class="block soft">
    <div class="wrap">
      <div class="center"><span class="label">{t("O que defendemos","What we stand for")}</span><h2>{t("Missão e visão","Mission and vision")}</h2></div>
      <div class="vals two-col">
        <div class="val"><span class="dot">◎</span><h3>{t("Missão","Mission")}</h3><p>{t("Formular e desenvolver estratégias inovadoras, encontrando soluções únicas para problemas específicos. Assim, oferecer inovações de negócio e de serviço, construir uma equipa global de profissionais criativa e diversa, e ter um impacto positivo nas comunidades onde vivemos e trabalhamos, através de práticas de negócio sustentáveis.","Efficient formulation and cultivation of innovative strategies, finding unique solutions to distinctive problems. Thus enabling groundbreaking business and service innovations, building a creative and diverse global team of professionals, and making a positive impact in the communities where we live and work through sustainable business practices.")}</p></div>
        <div class="val"><span class="dot">◉</span><h3>{t("Visão","Vision")}</h3><p>{t("Evoluir de forma dinâmica para permitir que as próximas gerações liderem o caminho para o futuro. Tornarmo-nos a referência em confiança e satisfação do cliente, enriquecendo a vida das nossas famílias, colaboradores, parceiros e comunidades, dando tanto quanto recebemos e defendendo sempre práticas de negócio sustentáveis e amigas do ambiente.","To dynamically evolve deliverables that enable next-generation communities to lead the way into the future. Thus becoming the benchmark for trust and customer satisfaction, while enriching the lives of our families, employees, partners and communities by giving as much as we get and always advocating sustainable and eco-friendly business practices.")}</p></div>
      </div>
      <p class="motto">{t("“Liderar pelo exemplo, para que outros possam seguir.”","“Leading by example so that others may follow.”")}</p>
    </div>
  </section>

  <section class="block">
    <div class="wrap">
      <div class="center"><span class="label">{t("A nossa forma de trabalhar","How we work")}</span><h2>{t("Ética de verificação e ensaio","Verification and testing ethos")}</h2></div>
      <div class="vals">
        <div class="val" style="background:var(--soft)"><h3>{t("Gama completa de serviços","A full range of services")}</h3><p>{t("Oferecemos uma vasta gama de serviços analíticos aos nossos clientes.","We offer an extensive range of analytical services to our clients.")}</p></div>
        <div class="val" style="background:var(--soft)"><h3>{t("Gestão e certificação","Management and certification")}</h3><p>{t("Através da nossa rede, fazemos gestão de projectos, gestão de terceiros e certificação de esquemas de ensaio, com relatório e interpretação de resultados, para que decida com segurança.","Through our network we provide project management, third-party management and certification of testing schemes, with reporting and interpretation of results, so you can make decisions with surety.")}</p></div>
        <div class="val" style="background:var(--soft)"><h3>{t("Da mina à planta","Pit to plant")}</h3><p>{t("Serviços completos ao longo de toda a cadeia de valor, assumindo a responsabilidade pelos nossos ensaios.","Complete services throughout the value chain, taking accountability for our testing.")}</p></div>
      </div>
    </div>
  </section>

  <section class="block soft">
    <div class="wrap">
      <div class="center"><span class="label">{t("Compromisso","Commitment")}</span><h2>{t("Normas, segurança e compromisso","Standards, safety and commitment")}</h2></div>
      <div class="vals">
        <div class="val"><h3>{t("Normas e conformidade","Standards and compliance")}</h3><ul class="ticks small"><li>ISO 13909-4 ({t("amostragem","sampling")})</li><li>ISO 17246 ({t("ensaios de carvão","coal testing")})</li><li>ISO 1928 ({t("poder calorífico","calorific value")})</li><li>ISO 351 ({t("humidade","moisture")})</li><li>ASTM D2234, D2013, D3172, D5865, D4239, D3038</li><li>{t("Normas JIS (ensaio de tambor, coque)","JIS standards (drum test, coke)")}</li></ul></div>
        <div class="val"><h3>{t("Saúde, segurança e ambiente","Health, safety and environment")}</h3><ul class="ticks small"><li>{t("Cultura de zero danos","Zero harm culture")}</li><li>{t("Cumprimento da legislação HSE e dos requisitos do cliente","Compliance with HSE legislation and client requirements")}</li><li>{t("Operações seguras no laboratório e no terreno","Safe laboratory and field operations")}</li><li>{t("Responsabilidade ambiental e gestão de resíduos","Environmental responsibility and waste management")}</li><li>{t("Práticas sustentáveis e amigas do ambiente","Sustainable and eco-friendly practices")}</li></ul></div>
        <div class="val"><h3>{t("O nosso compromisso","Our commitment")}</h3><ul class="ticks small"><li>{t("Exactidão e fiabilidade","Accuracy and reliability")}</li><li>{t("Resultados imparciais e confidenciais","Impartial and confidential results")}</li><li>{t("Entrega dentro do prazo","On-time delivery")}</li><li>{t("Melhoria contínua","Continuous improvement")}</li><li>{t("Satisfação do cliente e parcerias de longo prazo","Client satisfaction and long-term partnerships")}</li></ul></div>
      </div>
    </div>
  </section>
''' + CTA() + footer())

    # ---------------- SERVIÇOS ----------------
    page("servicos.html")
    write("servicos.html", head(t("Serviços — Rovumo Laboratório","Services — Rovumo Laboratório"),
      t("Amostragem, preparação e ensaios, avaliação de dados, gestão de laboratórios, beneficiação mineral e fornecimento de equipamento.","Sampling, preparation and testing, data evaluation, laboratory management, mineral beneficiation and equipment supply."))
     + header("servicos.html") + page_hero(t("Serviços","Services"), "preparacao.jpg", [t("Serviços","Services")]) + f'''
  <section class="block soft">
    <div class="wrap">
      <div class="center"><span class="label">{t("O que fazemos","What we do")}</span><h2>{t("Serviços completos, da mina à planta","Complete services, from pit to plant")}</h2><p>{t("Todos os serviços são prestados segundo a metodologia ISO e os requisitos da ISO/IEC 17025.","All services follow ISO methodology and ISO/IEC 17025 requirements.")}</p></div>
      <div class="cards">
        {svc_cards()}
      </div>
    </div>
  </section>

  <section class="block">
    <div class="wrap">
      <div class="center"><span class="label">{t("Consultoria","Consulting")}</span><h2>{t("Também prestamos consultoria","We also provide consulting")}</h2></div>
      <div class="vals four">
        <div class="val" style="background:var(--soft)"><h3>{t("Geológica","Geological")}</h3><p>{t("Consultoria e análise geológica.","Geological consulting and analysis.")}</p></div>
        <div class="val" style="background:var(--soft)"><h3>{t("Metalúrgica","Metallurgical")}</h3><p>{t("Consultoria e análise metalúrgica.","Metallurgical consulting and analysis.")}</p></div>
        <div class="val" style="background:var(--soft)"><h3>{t("Logística","Logistics")}</h3><p>{t("Consultoria e prestação de serviços logísticos.","Logistics consulting and provision.")}</p></div>
        <div class="val" style="background:var(--soft)"><h3>LIMS</h3><p>{t("Sistemas de gestão de informação laboratorial.","Laboratory information management systems.")}</p></div>
      </div>
    </div>
  </section>
''' + CTA() + footer())

    # ---------------- SUBPÁGINAS ----------------
    for slug, title, img, summary, intro, groups in SERV():
        page(f"{slug}.html")
        paras = "".join(f"<p>{p}</p>" for p in intro)
        blocks = ""
        for i, (gt, items) in enumerate(groups):
            if slug == "ensaios" and i == 0:
                lis = "".join(f'<li><b>{k+1:02d}</b>{x}</li>' for k, x in enumerate(items)); cls = "steps"
            else:
                lis = "".join(f"<li>{x}</li>" for x in items); cls = "ticks cols"
            blocks += f'<div class="group"><h3>{gt}</h3><ul class="{cls}">{lis}</ul></div>\n      '
        write(f"{slug}.html", head(f"{title} — Rovumo Laboratório", summary)
         + header(f"{slug}.html") + page_hero(title, img, [f'<a href="servicos.html">{t("Serviços","Services")}</a>', title]) + f'''
  <section class="about">
    <div class="wrap">
      <img src="{R}img/{img}" alt="">
      <div>
        <span class="label">{title}</span>
        <h2>{summary}</h2>
        <div class="prose">{paras}</div>
        <a href="contacto.html?servico={slug}" class="btn">{QUOTE} {ARROW}</a>
      </div>
    </div>
  </section>

  <section class="block soft">
    <div class="wrap groups">
      {blocks}
    </div>
  </section>

  {photo_strip(slug)}
  <section class="block">
    <div class="wrap">
      <div class="sec-head"><div><span class="label">{t("Outros serviços","Other services")}</span><h2>{t("Veja também","See also")}</h2></div><a href="servicos.html" class="btn">{t("Todos os serviços","All services")} {ARROW}</a></div>
      <div class="cards">
        {svc_cards(skip=slug)}
      </div>
    </div>
  </section>
''' + CTA() + footer())

    # ---------------- LABORATÓRIO MÓVEL ----------------
    page("laboratorio-movel.html")
    write("laboratorio-movel.html", head(t("Laboratório móvel e parcerias — Rovumo Laboratório","Mobile laboratory and partnerships — Rovumo Laboratório"),
      t("Laboratórios no local da operação, mobilizados em 2 a 4 semanas, e ensaios comerciais segundo a ISO/IEC 17025.","On-site laboratories mobilised in 2 to 4 weeks, and commercial testing to ISO/IEC 17025 requirements."))
     + header("laboratorio-movel.html") + page_hero(t("Laboratório móvel","Mobile laboratory"), "lab-movel.jpg", [t("Laboratório móvel","Mobile laboratory")]) + f'''
  <section class="about">
    <div class="wrap">
      <img src="{R}img/lab-movel.jpg" alt="">
      <div>
        <span class="label">{t("No local da operação","On site")}</span>
        <h2>{t("Prontos para trabalhar na sua operação","Ready to work at your operation")}</h2>
        <div class="prose">
          <p>{t("A Rovumo Laboratório está preparada para se juntar a organizações na prestação dos seus serviços.","Rovumo Laboratório is in a position to join organisations in providing our services.")}</p>
          <p>{t("Podemos assegurar contratos de laboratório no local, nas suas áreas operacionais, com prazos de mobilização de 2 a 4 semanas (dependendo do local) e estruturas de preço adaptadas às necessidades e ao orçamento da sua operação.","We can fulfil on-site laboratory contracts in your operational areas, with mobilisation timeframes of 2 to 4 weeks (site dependent) and pricing structures designed to fit your operational needs and budget.")}</p>
        </div>
        <a href="contacto.html" class="btn">{t("Falar connosco","Talk to us")} {ARROW}</a>
      </div>
    </div>
  </section>

  <section class="block soft">
    <div class="wrap">
      <div class="center"><span class="label">{t("Mobilização","Mobilisation")}</span><h2>{t("Do contrato à operação em 2 a 4 semanas","From contract to operation in 2 to 4 weeks")}</h2></div>
      <ol class="timeline">
        <li><b>{t("Semana 0","Week 0")}</b><h3>{t("Contrato","Contract")}</h3><p>{t("Acordo de contrato e definição do âmbito.","Contract agreement and scope definition.")}</p></li>
        <li><b>{t("Semana 1","Week 1")}</b><h3>{t("Mobilização e logística","Mobilisation and logistics")}</h3><p>{t("Transporte de equipamento e contentores de laboratório.","Transport of equipment and laboratory containers.")}</p></li>
        <li><b>{t("Semanas 2–3","Weeks 2–3")}</b><h3>{t("Instalação e comissionamento","Installation and commissioning")}</h3><p>{t("Instalação, utilidades, comissionamento e calibração.","Installation, utilities, commissioning and calibration.")}</p></li>
        <li><b>{t("Semana 4","Week 4")}</b><h3>{t("Pronto a operar","Operational readiness")}</h3><p>{t("Início das operações no local.","On-site operations begin.")}</p></li>
      </ol>
    </div>
  </section>

  <section class="about">
    <div class="wrap">
      <div>
        <span class="label">{t("Comercial","Commercial")}</span>
        <h2>{t("Ensaios comerciais e consultoria","Commercial testing and consulting")}</h2>
        <div class="prose">
          <p>{t("Prestamos ensaios comerciais através das nossas instalações laboratoriais e de parceiros, segundo os requisitos da ISO/IEC 17025:2017, das Boas Práticas de Laboratório (GLP) e das metodologias internacionais aplicáveis (ISO, ASTM, AS, BS, etc.).","We provide commercial testing through our laboratory facilities and partners, under the requirements of ISO/IEC 17025:2017, Good Laboratory Practice (GLP) and the governing international methodologies (ISO, ASTM, AS, BS, etc.).")}</p>
          <p>{t("Prestamos também consultoria geológica, metalúrgica e logística, serviços de logística e sistemas de gestão de informação laboratorial (LIMS).","We also provide geological, metallurgical and logistics consulting, logistics provision and Laboratory Information Management Systems (LIMS).")}</p>
        </div>
        <ul class="list">
          <li>{t("Requisitos","Requirements")} <span>ISO/IEC 17025:2017 · GLP</span></li>
          <li>{t("Metodologias","Methodologies")} <span>ISO · ASTM · AS · BS</span></li>
          <li>{t("Consultoria","Consulting")} <span>{t("Geológica · Metalúrgica · Logística","Geological · Metallurgical · Logistics")}</span></li>
          <li>{t("Sistemas","Systems")} <span>LIMS</span></li>
        </ul>
      </div>
      <img src="{R}img/consultoria.jpg" alt="">
    </div>
  </section>

  <section class="band" style="background-image:url({R}img/logistica.jpg)">
    <div class="wrap"><h2>{t("Estamos prontos para acrescentar valor à sua organização.","We are ready to add value to your organisation.")}</h2><a href="contacto.html" class="btn">{QUOTE} {ARROW}</a></div>
  </section>
''' + footer())

    # ---------------- GALERIA ----------------
    page("galeria.html")
    C = {"Equipa":t("Equipa","Team"),"Carbonizacao":t("Carbonização","Carbonisation"),"Mina":t("Mina","Mine"),"Laboratório":t("Laboratório","Laboratory"),"Dados":t("Dados","Data"),"Outros":t("Outros","Other"),"Perfil":t("Perfil da empresa","Company profile")}
    GAL = [("equipa/equipa-laboratorio.jpg","Equipa",t("A equipa no laboratório","The laboratory team")),("equipa/graduacao.jpg","Equipa",t("Cerimónia de graduação","Graduation ceremony")),
           ("equipa/reuniao-seguranca.jpg","Equipa",t("Reunião de segurança","Safety meeting")),("equipa/transporte.jpg","Equipa",t("A caminho do local de trabalho","On the way to site")),
           ("trabalho/equipa-mina.jpg","Equipa",t("A equipa no terreno","The team on site")),("trabalho/tecnico.jpg","Equipa",t("Técnico da Rovumo","Rovumo technician")),
           ("trabalho/formacao.jpg","Equipa",t("Formação da equipa","Team training")),("trabalho/reuniao-mina.jpg","Equipa",t("Briefing de segurança na mina","Safety briefing on site")),
           ("trabalho/coque-forno-1.jpg","Carbonizacao",t("Carbonização em forno de ensaio","Carbonisation in a test oven")),("trabalho/coque-forno-2.jpg","Carbonizacao",t("Coque no forno","Coke in the oven")),
           ("trabalho/coque-incandescente.jpg","Carbonizacao",t("Coque incandescente","Glowing coke")),("trabalho/forno-chamas-1.jpg","Carbonizacao",t("Arranque do forno","Oven start-up")),
           ("trabalho/forno-chamas-2.jpg","Carbonizacao",t("Forno em operação","Oven in operation")),("trabalho/plataforma-forno.jpg","Carbonizacao",t("Descarga do forno","Oven discharge")),
           ("trabalho/coque-caixa-1.jpg","Carbonizacao",t("Coque após o ensaio","Coke after testing")),("trabalho/coque-caixa-2.jpg","Carbonizacao",t("Avaliação do coque","Coke evaluation")),
           ("trabalho/forno-ensaio.jpg","Laboratório",t("Forno de ensaio","Test furnace")),("trabalho/operador-dados.jpg","Laboratório",t("Registo e controlo de dados","Data capture and control")),
           ("trabalho/minerio.jpg","Laboratório",t("Amostra de minério","Ore sample")),("trabalho/amostra-manica.jpg","Laboratório",t("Amostra CB-01, Manica","Sample CB-01, Manica")),
           ("trabalho/amostragem-pilha.jpg","Mina",t("Amostragem de pilha","Stockpile sampling")),("trabalho/amostra-espalhada.jpg","Mina",t("Homogeneização da amostra","Sample homogenisation")),
           ("trabalho/lavagem-viatura.jpg","Outros",t("Lavagem de viaturas","Vehicle washing")),
           ("mina.jpg","Mina",t("Operação mineira","Mining operation")),("lab-analise.jpg","Laboratório",t("Análise laboratorial","Laboratory analysis")),("lab-ensaio.jpg","Laboratório",t("Preparação de amostras","Sample preparation")),
           ("amostragem.jpg","Mina",t("Amostragem no terreno","Field sampling")),("stockpile.jpg","Mina",t("Amostragem de stockpile","Stockpile sampling")),("preparacao.jpg","Laboratório",t("Preparação e ensaios","Preparation and testing")),
           ("lab-movel.jpg","Laboratório",t("Laboratório móvel","Mobile laboratory")),("dados.jpg","Dados",t("Avaliação técnica de dados","Technical data evaluation")),("logistica.jpg","Mina",t("Logística da mina ao porto","Pit-to-port logistics")),
           ("equipamentos.jpg","Laboratório",t("Equipamento de laboratório","Laboratory equipment")),("epi.jpg","Outros",t("Equipamento de protecção","Protective equipment")),("mecanica.jpg","Outros",t("Mecânica","Mechanical"))]
    figs = "\n        ".join(f'<figure data-cat="{c}"><img src="{R}img/{f}" alt="{tt}" loading="lazy"><figcaption><small>{C[c]}</small>{tt}</figcaption></figure>' for f, c, tt in GAL)
    perfil = "\n        ".join(f'<figure data-cat="Perfil"><img src="{R}img/perfil/{i:02d}.jpg" alt="{C["Perfil"]} {i}" loading="lazy"></figure>' for i in range(1, 14))
    btns = f'<button class="on" data-f="*">{t("Todos","All")}</button>' + "".join(f'<button data-f="{c}">{C[c]}</button>' for c in C)
    write("galeria.html", head(t("Galeria — Rovumo Laboratório","Gallery — Rovumo Laboratório"), t("Fotografias e perfil da empresa Rovumo Laboratório.","Photos and company profile of Rovumo Laboratório."))
     + header("galeria.html") + page_hero(t("Galeria","Gallery"), "stockpile.jpg", [t("Galeria","Gallery")]) + f'''
  <section class="block">
    <div class="wrap">
      <div class="center"><span class="label">{t("Galeria","Gallery")}</span><h2>{t("O nosso trabalho","Our work")}</h2></div>
      <div class="filters">{btns}</div>
      <div class="gallery">
        {figs}
        {perfil}
      </div>
    </div>
  </section>
  <div class="lb" id="lb" onclick="this.classList.remove('open')"><img alt=""></div>
  <script>
  document.querySelectorAll('.filters button').forEach(b=>b.onclick=()=>{{
    document.querySelectorAll('.filters button').forEach(x=>x.classList.toggle('on',x===b));
    document.querySelectorAll('.gallery figure').forEach(f=>f.style.display=(b.dataset.f==='*'||f.dataset.cat===b.dataset.f)?'':'none');
  }});
  document.querySelectorAll('.gallery figure').forEach(f=>f.onclick=()=>{{const l=document.getElementById('lb');l.querySelector('img').src=f.querySelector('img').src;l.classList.add('open')}});
  </script>
''' + CTA() + footer())

    # ---------------- CONTACTO ----------------
    page("contacto.html")
    opts = "".join(f'<option value="{s[0]}">{s[1]}</option>' for s in SERV()) + f'<option value="movel">{t("Laboratório móvel","Mobile laboratory")}</option><option value="consultoria">{t("Consultoria","Consulting")}</option><option value="outro">{t("Outro","Other")}</option>'
    subj = t("Pedido","Request")
    write("contacto.html", head(t("Contacto — Rovumo Laboratório","Contact — Rovumo Laboratório"), f"{TEL1}, {MAIL}, {MORADA()}")
     + header("contacto.html") + page_hero(t("Contacto","Contact"), "lab-ensaio.jpg", [t("Contacto","Contact")]) + f'''
  <section class="contact">
    <div class="wrap">
      <div>
        <span class="label">{t("Contacto","Contact")}</span>
        <h2>{t("Fale connosco","Get in touch")}</h2>
        <p>{t("Diga-nos o que precisa e enviamos uma proposta.","Tell us what you need and we will send you a proposal.")}</p>
        <div class="info">
          <div><span class="dot">⌖</span><div><small>{t("Sede","Head office")}</small><b>{MORADA()}</b></div></div>
          <a href="{TEL1H}"><span class="dot">☎</span><div><small>{t("Telefone","Phone")}</small><b>{TEL1}</b></div></a>
          <a href="{TEL2H}"><span class="dot">☎</span><div><small>{t("Telefone","Phone")}</small><b>{TEL2}</b></div></a>
          <a href="mailto:{MAIL}"><span class="dot">✉</span><div><small>Email</small><b>{MAIL}</b></div></a>
        </div>
        <p class="legal">NUIT 401739203 · {t("Alvará","Licence")} 6476/05/01/PS/2024</p>
      </div>
      <form id="f" onsubmit="event.preventDefault();var f=this;location.href='mailto:{MAIL}?subject='+encodeURIComponent('{subj}: '+f.s.options[f.s.selectedIndex].text)+'&body='+encodeURIComponent(f.m.value+'\\n\\n'+f.n.value+' — '+f.e.value+' — '+f.t.value)">
        <h3>{QUOTE}</h3>
        <div class="two"><input name="n" placeholder="{t("Nome","Name")}" required><input name="e" placeholder="{t("Empresa","Company")}"></div>
        <input name="t" placeholder="{t("Telefone ou email","Phone or email")}" required>
        <select name="s">{opts}</select>
        <textarea name="m" placeholder="{t("Descreva o que precisa","Describe what you need")}" required></textarea>
        <button class="btn" type="submit">{t("Enviar pedido","Send request")} {ARROW}</button>
      </form>
    </div>
  </section>
  <iframe class="map" title="{t("Mapa","Map")}: Bairro Mutundo, Tete" loading="lazy" src="https://www.google.com/maps?q=Bairro+Mutundo,+Tete,+Mo%C3%A7ambique&hl={t("pt","en")}&output=embed"></iframe>
  <script>var s=new URLSearchParams(location.search).get('servico');if(s)document.querySelector('#f select').value=s;</script>
''' + footer())

for L, R in (("pt", ""), ("en", "../")):
    build()
print("ok")
