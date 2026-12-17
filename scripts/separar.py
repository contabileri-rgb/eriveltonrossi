#!/usr/bin/env python3
"""Gera novo-adv/ e novo-contabil/ a partir do site atual (raiz do repositório).

Uso: python3 separar.py /caminho/do/repo
Cada substituição é verificada: se o trecho esperado não existir, o script para.
"""
import os
import re
import shutil
import sys

REPO = os.path.abspath(sys.argv[1])
ADV = os.path.join(REPO, "novo-adv")
CTB = os.path.join(REPO, "novo-contabil")
OAB = "OAB/SC nº [inscrição]"

def ler(rel):
    with open(os.path.join(REPO, rel), encoding="utf-8") as f:
        return f.read()

def gravar(base, rel, txt):
    p = os.path.join(base, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        f.write(txt)

def sub(txt, velho, novo, conta=None, nome=""):
    n = txt.count(velho)
    if n == 0 or (conta is not None and n != conta):
        raise SystemExit(f"[ERRO] trecho não encontrado ({n}x) em {nome}: {velho[:90]!r}")
    return txt.replace(velho, novo)

def corta(txt, inicio, fim, novo="", nome=""):
    """Remove (ou troca) do marcador inicio até o fim (inclusive)."""
    i = txt.find(inicio)
    j = txt.find(fim, i)
    if i < 0 or j < 0:
        raise SystemExit(f"[ERRO] bloco não encontrado em {nome}: {inicio[:60]!r}")
    return txt[:i] + novo + txt[j + len(fim):]

# ── Textos comuns ─────────────────────────────────────────────
SUB_ORIG = "Bacharel em Direito &nbsp;·&nbsp; Contador (CRC ativo) &nbsp;·&nbsp; Herval d'Oeste / SC"
SUB_ADV = f"Advocacia previdenciária &nbsp;·&nbsp; {OAB} &nbsp;·&nbsp; Herval d'Oeste / SC"
SUB_CTB = "Contador &nbsp;·&nbsp; CRC/SC ativo &nbsp;·&nbsp; Herval d'Oeste / SC"

AUTOR_ORIG = " O autor é bacharel em Direito e contador com registro ativo no CRC, ainda não inscrito na OAB. Demandas que exijam atuação privativa de advogado são encaminhadas a profissional habilitado."
AUTOR_ADV = f" O autor é advogado inscrito na {OAB}. Conteúdo informativo, publicado conforme o Provimento 205/2021 do Conselho Federal da OAB."
AUTOR_CTB = " O autor é contador com registro ativo no CRC/SC."

RODAPE_ORIG = "© 2026 Erivelton Rossi. Bacharel em Direito, não inscrito na OAB, e contador com registro ativo no CRC. Conteúdo protegido pela Lei 9.610/98."
RODAPE_ADV = f"© 2026 Erivelton Rossi · Advogado, {OAB}. Conteúdo protegido pela Lei 9.610/98."
RODAPE_CTB = "© 2026 Erivelton Rossi · Contador, CRC/SC ativo. Conteúdo protegido pela Lei 9.610/98."

CTA_ORIG_H = "<h2>Quer ajuda com o seu caso?</h2>"
CTA_ORIG_P = "<p>Atendimento virtual, com agendamento, para produtores rurais, trabalhadores e pequenos negócios de Herval d'Oeste, Joaçaba, Campos Novos e região.</p>"
CTA_ADV_H = "<h2>Contato e agendamento</h2>"
CTA_ADV_P = "<p>Consultas com agendamento prévio, em ambiente virtual, para segurados do INSS e suas famílias de Herval d'Oeste, Joaçaba, Campos Novos e região.</p>"
CTA_CTB_H = "<h2>Precisa declarar ou regularizar?</h2>"
CTA_CTB_P = "<p>Declaração de IRPF e ITR, inclusive para produtores rurais, com atendimento virtual e agendamento, em Herval d'Oeste, Joaçaba, Campos Novos e região.</p>"

DOM_ORIG = "www.eriveltonrossi.com.br"
DOM_ADV = "www.eriveltonrossi.adv.br"

# Paleta da contabilidade: troca o vinho por verde-escuro (o dourado continua).
PALETA = [
    ("#7a0c1f", "#1d5446"), ("#9e1228", "#2a7360"), ("#4d0712", "#0f3329"),
    ("#3d060f", "#0b2a22"), ("#6b0c1c", "#18493c"), ("#8b1020", "#226352"),
    ("#fdf2f4", "#eef6f3"), ("#fdf5f6", "#f1f7f5"), ("#4a2f36", "#2f4540"),
    ("#6b4f56", "#4f6560"), ("#1a1210", "#121a18"),
    ("rgba(122,12,31", "rgba(29,84,70"), ("rgba(77,7,18", "rgba(15,51,41"),
    ("rgba(158,18,40", "rgba(42,115,96"), ("#280409", "#082019"), ("rgba(26,8,12", "rgba(8,26,21"),
]

def recolorir(txt):
    for a, b in PALETA:
        txt = txt.replace(a, b).replace(a.upper(), b)
    return txt

AUTORIA_ORIG = "acadêmico de Direito na 10ª fase do curso de Direito da UNOESC — Universidade do Oeste de Santa Catarina, campus Joaçaba/SC,"

def comum_adv(txt, nome):
    txt = txt.replace(AUTORIA_ORIG, f"advogado inscrito na {OAB},")
    txt = txt.replace(SUB_ORIG, SUB_ADV)
    txt = txt.replace(AUTOR_ORIG, AUTOR_ADV)
    txt = txt.replace(RODAPE_ORIG, RODAPE_ADV)
    txt = txt.replace(CTA_ORIG_H, CTA_ADV_H).replace(CTA_ORIG_P, CTA_ADV_P)
    txt = txt.replace(DOM_ORIG, DOM_ADV).replace("eriveltonrossi.com.br", "eriveltonrossi.adv.br")
    txt = re.sub(r'\n\s*<a href="\.\./#irpf">IR e ITR</a>', "", txt)
    return txt

def comum_ctb(txt, nome):
    txt = txt.replace(AUTORIA_ORIG, "contador com registro ativo no CRC/SC,")
    txt = txt.replace(SUB_ORIG, SUB_CTB)
    txt = txt.replace(AUTOR_ORIG, AUTOR_CTB)
    txt = txt.replace(RODAPE_ORIG, RODAPE_CTB)
    txt = txt.replace(CTA_ORIG_H, CTA_CTB_H).replace(CTA_ORIG_P, CTA_CTB_P)
    txt = re.sub(r" [^.>]*advogado parceiro\.", "", txt)
    txt = txt.replace("<br>Bacharel em Direito, pós-graduando em Direito Previdenciário e contador (CRC ativo)",
                      "<br>Contador com registro ativo no CRC/SC")
    # Boletins: textos de chamada variam por edição; trocar o parágrafo inteiro do bloco cta.
    txt = re.sub(r'(<section class="cta">\s*<h2>[^<]*</h2>\s*)<p>[^<]*(?:<[^/][^>]*>[^<]*</[^>]+>[^<]*)*</p>',
                 r'\1' + CTA_CTB_P, txt)
    txt = txt.replace('href="../assets/identidade-juridica.css"', 'href="../assets/identidade-contabil.css"')
    txt = txt.replace('href="assets/identidade-juridica.css"', 'href="assets/identidade-contabil.css"')
    return recolorir(txt)

# ── Limpa e prepara pastas ───────────────────────────────────
for d in (ADV, CTB):
    if os.path.exists(d):
        shutil.rmtree(d)
    shutil.copytree(os.path.join(REPO, "assets"), os.path.join(d, "assets"))
    os.makedirs(os.path.join(d, "boletins"))
    shutil.copy(os.path.join(REPO, "banner-erivelton.png"), d)

# ══════════════════════════════════════════════════════════════
# SITE DA ADVOCACIA
# ══════════════════════════════════════════════════════════════
idx = ler("index.html")
a = idx
n = "adv/index"
a = sub(a, "<title>Erivelton Rossi | IRPF, ITR e informação previdenciária em Herval d'Oeste/SC</title>",
        "<title>Erivelton Rossi | Advocacia previdenciária em Herval d'Oeste/SC</title>", nome=n)
a = sub(a, 'content="Erivelton Rossi, contador (CRC ativo) e bacharel em Direito em Herval d\'Oeste/SC: declaração de IRPF e ITR para produtores rurais, guias e ferramentas gratuitas sobre Previdência e boletim semanal."',
        f'content="Erivelton Rossi, advogado ({OAB}) em Herval d\'Oeste/SC, com atuação em Direito Previdenciário: aposentadoria rural, auxílios e BPC/LOAS. Guias, ferramentas gratuitas e boletim semanal."', nome=n)
a = sub(a, 'content="Erivelton Rossi | IRPF, ITR e informação previdenciária"', 'content="Erivelton Rossi | Advocacia previdenciária"', nome=n)
a = sub(a, 'content="Declaração de IRPF e ITR para produtores rurais, guias e ferramentas gratuitas sobre Previdência e boletim semanal. Herval d\'Oeste/SC."',
        'content="Direito Previdenciário em Herval d\'Oeste/SC: guias, ferramentas gratuitas e boletim semanal."', nome=n)
# JSON-LD: pessoa como advogado; remove o bloco do serviço contábil
a = sub(a, '"jobTitle": "Contador e bacharel em Direito", "description": "Contador com registro ativo no CRC, bacharel em Direito e pós-graduando em Direito Previdenciário."',
        f'"jobTitle": "Advogado", "description": "Advogado inscrito na {OAB}, pós-graduando em Direito Previdenciário."', nome=n)
a = sub(a, '"knowsAbout": ["Imposto de Renda Pessoa Física", "ITR", "Atividade rural", "Direito Previdenciário"]',
        '"knowsAbout": ["Direito Previdenciário", "Aposentadoria rural", "Benefícios por incapacidade", "BPC/LOAS"]', nome=n)
a = re.sub(r'  <script type="application/ld\+json">\{"@context": "https://schema.org", "@type": "AccountingService".*?</script>\n', "", a, flags=re.S)
a = comum_adv(a, n)
a = sub(a, "<div class=\"logo-sub\">Bacharel em Direito &nbsp;·&nbsp; Herval d'Oeste / SC</div>", f'<div class="logo-sub">{SUB_ADV}</div>', nome=n)
# Navegação
a = sub(a, '      <a href="#irpf">IR e ITR</a>\n', "", nome=n)
a = sub(a, '\n      <a href="#comentarios">Comentários</a>', "", 1, nome=n)
a = sub(a, '<div class="stat-num">6+</div>\n          <div class="stat-label">Áreas</div>', '<div class="stat-num">INSS</div>\n          <div class="stat-label">Adm. e judicial</div>', nome=n)
a = sub(a, 'data-tooltip="Temas cobertos"', 'data-tooltip="Atuação administrativa e judicial"', nome=n)
# Aviso do topo
a = sub(a, "⚠️ Este espaço tem caráter estritamente informativo e institucional. As informações disponibilizadas não constituem consultoria jurídica, advocacia ou assessoria formal. Erivelton Rossi é bacharel em Direito, ainda não inscrito na OAB.",
        f"Erivelton Rossi é advogado inscrito na {OAB}. O conteúdo deste site é informativo e não substitui a análise individual de cada caso.", nome=n)
# Boletim: a advocacia começa uma série nova (as edições antigas ficam no site da contabilidade)
a = corta(a, "<!-- BOLETIM-DESTAQUE-INICIO", "<!-- BOLETIM-DESTAQUE-FIM -->",
          """<!-- BOLETIM-DESTAQUE-INICIO (atualizado a cada edição) -->
    <a class="boletim-card reveal" href="boletins/">
      <div class="boletim-card-topo">
        <span class="boletim-data">Em breve</span>
      </div>
      <h3>Novidades do Direito Previdenciário, toda semana</h3>
      <ul class="boletim-lista">
        <li>Mudanças nas regras do INSS e prazos importantes</li>
        <li>Decisões do STF, do STJ, da TNU e do TRF4</li>
        <li>Temas de interesse do trabalhador rural e urbano</li>
      </ul>
      <span class="boletim-ler">Ver o boletim →</span>
    </a>
    <!-- BOLETIM-DESTAQUE-FIM -->""", nome=n)
a = sub(a, "Toda semana, as novidades em Previdência, Reforma Tributária e Meio Rural que podem afetar você, explicadas em linguagem simples e com datas e prazos.",
        "Toda semana, as novidades do Direito Previdenciário que podem afetar você, explicadas em linguagem simples e com datas e prazos.", nome=n)
# Ferramentas e guias: só os previdenciários
a = sub(a, '      <a class="recurso" href="ferramentas/multa-ir-itr.html"><span class="tipo">Calculadora</span><h3>Multa por atraso do IR e do ITR</h3><p>Perdeu o prazo? Veja quanto fica a multa, mês a mês.</p></a>\n', "", nome=n)
a = sub(a, '<h3>Documentos para INSS, IR e ITR</h3>', '<h3>Documentos para o INSS</h3>', nome=n)
a = sub(a, '      <a class="recurso" href="guias/itr-atrasado.html"><span class="tipo">Guia</span><h3>ITR atrasado: como regularizar</h3><p>Multa, consequências e passo a passo.</p></a>\n', "", nome=n)
a = sub(a, '      <a class="recurso" href="guias/imposto-de-renda-produtor-rural.html"><span class="tipo">Guia</span><h3>IR do produtor rural</h3><p>Resultado real ou 20% da receita bruta?</p></a>\n', "", nome=n)
# Como funciona
a = sub(a, "<p class=\"secao-sub\">O atendimento orientativo segue um caminho estruturado para que você chegue à informação certa de forma organizada.</p>",
        "<p class=\"secao-sub\">Um caminho simples, da primeira mensagem à definição do que fazer no seu caso.</p>", nome=n)
a = sub(a, "<p>Entenda qual tipo de organização documental ou informação jurídica você precisa antes do contato.</p>",
        "<p>Use os guias e o checklist para reunir os documentos que você já tem.</p>", nome=n)
a = sub(a, "<h4>Orientação e encaminhamento</h4>\n        <p>Você recebe informações organizadas e, quando necessário, é orientado sobre os encaminhamentos adequados.</p>",
        "<h4>Consulta e proposta</h4>\n        <p>Na consulta o caso é analisado. Se houver atuação, você recebe a proposta e o contrato de honorários por escrito.</p>", nome=n)
# Sobre
a = sub(a, "Sou <strong>Erivelton Rossi</strong>, <strong>bacharel em Direito</strong> pela Unoesc (Campus Joaçaba), com TCC defendido sobre inimputabilidade penal e medidas de segurança. Concluí o estágio no Núcleo de Prática Jurídica (NPJ) e o estágio em escritório de advocacia, e atualmente curso pós-graduação em <strong>Direito Previdenciário</strong>, aprofundando estudos jurídicos, organização documental e desenvolvimento de conteúdo informativo nas áreas administrativa e jurídica.",
        f"Sou <strong>Erivelton Rossi</strong>, <strong>advogado</strong> inscrito na {OAB}, formado em Direito pela Unoesc (Campus Joaçaba), com TCC sobre inimputabilidade penal e medidas de segurança. Fiz estágio no Núcleo de Prática Jurídica (NPJ) e em escritório de advocacia, e curso pós-graduação em <strong>Direito Previdenciário</strong>.", nome=n)
a = sub(a, "<p>Sou também <strong>contador com registro ativo no CRC</strong>, prestando serviços de declaração de Imposto de Renda Pessoa Física, inclusive para produtores rurais. Meu trabalho neste espaço tem foco em clareza, responsabilidade e boa organização de informações — facilitando a compreensão de pessoas que buscam orientação sobre temas documentais e administrativos.</p>",
        "<p>Atuo principalmente com benefícios do INSS para a população do Meio-Oeste catarinense, com foco em clareza, organização dos documentos e acompanhamento próximo de cada caso.</p>", nome=n)
a = sub(a, "<p>Todo conteúdo deste espaço é produzido com responsabilidade acadêmica. Quando um caso exige atendimento jurídico formal, o encaminhamento ao profissional adequado é sempre indicado.</p>",
        "<p>Os textos deste site são informativos e produzidos a partir de fontes oficiais. Nenhum conteúdo promete resultado: cada caso depende da análise dos documentos.</p>", nome=n)
# Áreas
a = sub(a, "<h2 class=\"secao-h2\">Áreas de atuação informativa</h2>", "<h2 class=\"secao-h2\">Áreas de atuação</h2>", nome=n)
a = sub(a, "<p class=\"secao-sub\" style=\"margin-bottom:20px;\">Conteúdo orientativo organizado por temas. Nenhuma das áreas abaixo representa prestação de serviços jurídicos.</p>",
        "<p class=\"secao-sub\" style=\"margin-bottom:20px;\">Principais áreas de atuação do escritório.</p>", nome=n)
a = corta(a, '      <div class="area-card">\n        <span class="area-icone">🧾</span>', "      </div>\n", "", nome=n)
a = sub(a, "<h4>Organização documental</h4>\n        <p>Estruturação de documentos, conferência inicial de dados e preparação documental para encaminhamentos futuros.</p>",
        "<h4>Requerimentos e recursos no INSS</h4>\n        <p>Pedido administrativo de benefícios, cumprimento de exigências e recursos ao Conselho de Recursos da Previdência Social.</p>", nome=n)
a = sub(a, "<h4>Temas administrativos</h4>\n        <p>Informações sobre processos administrativos, regularizações e procedimentos junto a órgãos públicos.</p>",
        "<h4>Ações previdenciárias</h4>\n        <p>Atuação judicial na Justiça Federal quando o benefício é negado ou concedido com erro.</p>", nome=n)
a = sub(a, "<h4>Conteúdo jurídico informativo</h4>\n        <p>Materiais educativos sobre temas jurídicos gerais, com linguagem acessível ao cidadão comum.</p>",
        "<h4>Planejamento previdenciário</h4>\n        <p>Contagem do tempo pelo CNIS, conferência de vínculos e simulação das regras de aposentadoria.</p>", nome=n)
a = sub(a, "<h4>Regularizações e imóveis</h4>\n        <p>Orientações gerais sobre documentação imobiliária, registros e regularizações cadastrais.</p>",
        "<h4>Regularização de imóveis</h4>\n        <p>Usucapião, inventário, contratos e regularização da documentação de imóveis urbanos e rurais.</p>", nome=n)
a = sub(a, "<p>Área de especialização em curso (pós-graduação). Informações sobre BPC/LOAS, aposentadorias, auxílios e benefícios previdenciários em geral.</p>",
        "<p>Aposentadoria rural e urbana, aposentadoria especial, auxílios por incapacidade, pensão por morte e BPC/LOAS.</p>", nome=n)
a = corta(a, '      <div class="area-card">\n        <span class="area-icone">⚕️</span>', "      </div>\n", "", nome=n)
# Remove a seção do IRPF/ITR inteira
a = corta(a, "<!-- ── DECLARAÇÃO DE IMPOSTO DE RENDA E ITR", "</section>\n\n", "", nome=n)
# Fluxo
a = sub(a, "<h5>Encaminhamento</h5>\n        <p>Direcionamento ao profissional ou órgão adequado quando necessário</p>",
        "<h5>Atuação</h5>\n        <p>Requerimento, recurso ou ação, conforme o caso</p>", nome=n)
# Comentários: o formulário não enviava nada (só gravava no navegador); fora da advocacia
a = corta(a, '<!-- ── COMENTÁRIOS', "</section>\n\n", "", nome=n)
a = corta(a, "  /* ── COMENTÁRIOS ── */", "\n  renderComentarios();\n", "", nome=n)
# Rodapé
a = sub(a, "<p>Bacharel em Direito · Pós-graduando em Direito Previdenciário · Contador (CRC ativo)</p>",
        f"<p>Advogado · {OAB} · Pós-graduando em Direito Previdenciário</p>", nome=n)
a = sub(a, "<p style=\"margin-top:8px;\">Este espaço tem caráter estritamente informativo quanto a temas jurídicos, e não constitui advocacia ou consultoria jurídica. Os serviços de declaração de IRPF são prestados na condição de contador com registro ativo no CRC.</p>",
        "<p style=\"margin-top:8px;\">O conteúdo deste site é informativo e não substitui a análise individual de cada caso.</p>", nome=n)
a = sub(a, '        <a href="#comentarios">Comentários</a>\n', "", nome=n)
a = sub(a, "<p>Erivelton Rossi é bacharel em Direito, não inscrito na OAB, e contador com registro ativo no CRC. As informações jurídicas deste site não constituem aconselhamento jurídico. Para questões jurídicas formais, consulte um advogado inscrito na OAB. — ",
        f"<p>Erivelton Rossi · Advogado · {OAB}. Publicidade informativa conforme o Provimento 205/2021 do CFOAB. · ", nome=n)
a = sub(a, "© 2025 Erivelton Rossi — Todos os direitos reservados.", "© 2026 Erivelton Rossi. Todos os direitos reservados.", nome=n)
assert 'id="comentarios"' not in a and "enviarComentario" not in a and "#comentarios" not in a, "sobrou referência a comentários"
gravar(ADV, "index.html", a)

# Páginas internas da advocacia
for rel in ["guias/aposentadoria-rural-documentos.html", "ferramentas/tempo-de-contribuicao.html",
            "politica.html", "direitos.html", "boletins/boletim.css"]:
    t = ler(rel)
    t = comum_adv(t, rel) if rel.endswith(".html") else t
    gravar(ADV, rel, t)

g = comum_adv(ler("guias/index.html"), "adv/guias")
g = sub(g, "Guias práticos: Previdência rural, IR e ITR", "Guias práticos de Direito Previdenciário", nome="adv/guias")
g = sub(g, "Guias em linguagem simples sobre aposentadoria rural, ITR atrasado e Imposto de Renda do produtor rural, para o Meio-Oeste catarinense.",
        "Guias em linguagem simples sobre aposentadoria rural e benefícios do INSS, para o Meio-Oeste catarinense.", nome="adv/guias")
g = corta(g, '    <a class="hub-card" href="itr-atrasado.html">', "</a>\n", "", nome="adv/guias")
g = corta(g, '    <a class="hub-card" href="imposto-de-renda-produtor-rural.html">', "</a>\n", "", nome="adv/guias")
gravar(ADV, "guias/index.html", g)

f = comum_adv(ler("ferramentas/index.html"), "adv/ferr")
f = sub(f, "Ferramentas gratuitas: IR, ITR e Previdência", "Ferramentas gratuitas de Previdência", nome="adv/ferr")
f = re.sub(r'content="Calculadoras e checklists gratuitos:[^"]*"',
           'content="Ferramentas gratuitas: somador de tempo de contribuição e lista de documentos para pedidos ao INSS. Herval d&#x27;Oeste/SC."', f)
f = sub(f, "Ferramentas simples para estimar multas, somar tempo de trabalho e separar os documentos certos.",
        "Ferramentas simples para somar tempo de trabalho e separar os documentos certos.", nome="adv/ferr")
f = corta(f, '    <a class="hub-card" href="multa-ir-itr.html">', "</a>\n", "", nome="adv/ferr")
f = sub(f, "Lista interativa para aposentadoria rural, auxílio por incapacidade, BPC/LOAS, IRPF e ITR.",
        "Lista interativa para aposentadoria rural, auxílio por incapacidade e BPC/LOAS.", nome="adv/ferr")
gravar(ADV, "ferramentas/index.html", f)

CHK_IR_ITR = re.compile(r', "irpf": \["IRPF".*?\]\]\]\]\], "itr": \["ITR".*?\]\]\]\]\]\}', re.S)
c = comum_adv(ler("ferramentas/checklist-documentos.html"), "adv/chk")
c, k = CHK_IR_ITR.subn("}", c)
assert k == 1, "checklist adv: blocos IRPF/ITR não encontrados"
c = re.sub(r'(<title>)Checklist de documentos:[^<|]*', r'\1Checklist de documentos: aposentadoria rural, auxílio e BPC ', c)
c = re.sub(r'(name="description" content=")[^"]*"', r'\1Lista interativa de documentos para aposentadoria rural, auxílio por incapacidade e BPC/LOAS. Marque o que já tem e imprima."', c)
c = sub(c, "o INSS e a Receita Federal podem pedir outros documentos", "o INSS pode pedir outros documentos", nome="adv/chk")
DESC_CHK_ORIG = "Lista interativa de documentos para aposentadoria rural, auxílio por incapacidade, BPC/LOAS, declaração de IRPF e ITR. Marque o que já tem e imprima."
c = c.replace(DESC_CHK_ORIG, "Lista interativa de documentos para aposentadoria rural, auxílio por incapacidade e BPC/LOAS. Marque o que já tem e imprima.")
c = sub(c, "Checklist de documentos: aposentadoria rural, auxílio, BPC, IR e ITR | Erivelton Rossi", "Checklist de documentos: aposentadoria rural, auxílio e BPC | Erivelton Rossi", nome="adv/chk")
c = sub(c, '"name": "Checklist de documentos para INSS e Receita Federal"', '"name": "Checklist de documentos para o INSS"', nome="adv/chk")
c = sub(c, '"description": "Lista interativa de documentos para pedidos ao INSS e declarações de IRPF e ITR."', '"description": "Lista interativa de documentos para pedidos ao INSS."', nome="adv/chk")
gravar(ADV, "ferramentas/checklist-documentos.html", c)

b = comum_adv(ler("boletins/index.html"), "adv/bol")
b = re.sub(r'<div class="edicoes">.*?</div>\n',
           '<div class="edicoes">\n    <!-- NOVAS EDIÇÕES: inserir logo abaixo desta linha, a mais recente primeiro -->\n'
           '    <p class="lead" style="color:var(--texto-mid);">A primeira edição do boletim de Direito Previdenciário será publicada em breve.</p>\n  </div>\n',
           b, count=1, flags=re.S)
b = sub(b, "Toda semana, as mudanças em Previdência, Reforma Tributária e Meio Rural que podem afetar produtores rurais, trabalhadores, aposentados e pequenos negócios do Meio-Oeste catarinense",
        "Toda semana, as mudanças do Direito Previdenciário que podem afetar trabalhadores rurais e urbanos, aposentados e suas famílias no Meio-Oeste catarinense", nome="adv/bol")
b = re.sub(r'(name="description" content=")[^"]*"', r'\1Boletim semanal com as novidades do Direito Previdenciário explicadas em linguagem simples para o Meio-Oeste catarinense."', b)
gravar(ADV, "boletins/index.html", b)

# ══════════════════════════════════════════════════════════════
# SITE DA CONTABILIDADE
# ══════════════════════════════════════════════════════════════
c0 = idx
n = "ctb/index"
c0 = sub(c0, "<title>Erivelton Rossi | IRPF, ITR e informação previdenciária em Herval d'Oeste/SC</title>",
         "<title>Erivelton Rossi | Contador: IRPF e ITR para produtores rurais em Herval d'Oeste/SC</title>", nome=n)
c0 = sub(c0, 'content="Erivelton Rossi, contador (CRC ativo) e bacharel em Direito em Herval d\'Oeste/SC: declaração de IRPF e ITR para produtores rurais, guias e ferramentas gratuitas sobre Previdência e boletim semanal."',
         'content="Erivelton Rossi, contador com CRC ativo em Herval d\'Oeste/SC: declaração de IRPF e ITR, inclusive para produtores rurais, guias, calculadoras gratuitas e boletim semanal."', nome=n)
c0 = sub(c0, 'content="Erivelton Rossi | IRPF, ITR e informação previdenciária"', 'content="Erivelton Rossi | Contador: IRPF e ITR"', nome=n)
c0 = sub(c0, 'content="Declaração de IRPF e ITR para produtores rurais, guias e ferramentas gratuitas sobre Previdência e boletim semanal. Herval d\'Oeste/SC."',
         'content="Declaração de IRPF e ITR, inclusive para produtores rurais, guias e calculadoras gratuitas. Herval d\'Oeste/SC."', nome=n)
c0 = sub(c0, '"jobTitle": "Contador e bacharel em Direito", "description": "Contador com registro ativo no CRC, bacharel em Direito e pós-graduando em Direito Previdenciário."',
         '"jobTitle": "Contador", "description": "Contador com registro ativo no CRC/SC."', nome=n)
c0 = sub(c0, '"knowsAbout": ["Imposto de Renda Pessoa Física", "ITR", "Atividade rural", "Direito Previdenciário"]',
         '"knowsAbout": ["Imposto de Renda Pessoa Física", "ITR", "Atividade rural"]', nome=n)
c0 = sub(c0, "<div class=\"logo-sub\">Bacharel em Direito &nbsp;·&nbsp; Herval d'Oeste / SC</div>", f'<div class="logo-sub">{SUB_CTB}</div>', nome=n)
# Logo sem a balança
c0 = re.sub(r'(<span class="logo-linha"></span>\n)\s*<svg width="22".*?</svg>\n', r'\1        <span style="color:#c49a2a;font-size:18px;opacity:.85">✦</span>\n', c0, count=1, flags=re.S)
c0 = sub(c0, "<h2 class=\"secao-h2\">Perfil acadêmico e profissional</h2>", "<h2 class=\"secao-h2\">Perfil profissional</h2>", nome=n)
c0 = sub(c0, "<h4>Formação e trajetória</h4>", "<h4>Quem sou</h4>", nome=n)
# Navegação
c0 = sub(c0, """      <a href="#sobre">Sobre</a>
      <a href="#atuacao">Atuação</a>
      <a href="#irpf">IR e ITR</a>
      <a href="boletins/">Boletins</a>
      <a href="guias/">Guias</a>
      <a href="ferramentas/">Ferramentas</a>
      <a href="#como-funciona">Como funciona</a>
      <a href="#portais">Portais Jurídicos</a>
      <a href="#referencias">Referências</a>
      <a href="#comentarios">Comentários</a>
      <a href="politica.html">Privacidade</a>
      <a href="#contato">Contato</a>""",
         """      <a href="#sobre">Sobre</a>
      <a href="#atuacao">Serviços</a>
      <a href="#irpf">IR e ITR</a>
      <a href="boletins/">Boletins</a>
      <a href="guias/">Guias</a>
      <a href="ferramentas/">Ferramentas</a>
      <a href="#como-funciona">Como funciona</a>
      <a href="politica.html">Privacidade</a>
      <a href="#contato">Contato</a>""", nome=n)
# Hero
c0 = corta(c0, '      <p class="hero-epigrafe">', "</p>\n", "", nome=n)
c0 = sub(c0, """O conhecimento jurídico não deveria<br>
        ser <em>privilégio de poucos.</em>""", """Imposto de Renda e ITR<br>
        <em>sem complicação.</em>""", nome=n)
c0 = sub(c0, """Este espaço existe para mudar isso. Conteúdo jurídico e documental apresentado
        com clareza, responsabilidade e respeito por quem busca entender.""",
         """Declaração de IRPF e ITR, inclusive para produtores rurais, com organização
        das notas, comparação dos regimes de tributação e envio dentro do prazo.""", nome=n)
c0 = sub(c0, '<div class="stat-num">Pós</div>\n          <div class="stat-label">Previdenciário</div>',
         '<div class="stat-num">IRPF</div>\n          <div class="stat-label">Pessoa física</div>', nome=n)
c0 = sub(c0, '<div class="stat-num">6+</div>\n          <div class="stat-label">Áreas</div>',
         '<div class="stat-num">ITR</div>\n          <div class="stat-label">Imóvel rural</div>', nome=n)
c0 = sub(c0, '<div class="stat-num">9</div>\n          <div class="stat-label">Portais</div>',
         '<div class="stat-num">CRC</div>\n          <div class="stat-label">Registro ativo</div>', nome=n)
c0 = re.sub(r'data-tooltip="[^"]*"', "", c0)
c0 = sub(c0, "⚠️ Este espaço tem caráter estritamente informativo e institucional. As informações disponibilizadas não constituem consultoria jurídica, advocacia ou assessoria formal. Erivelton Rossi é bacharel em Direito, ainda não inscrito na OAB.",
         "Serviços contábeis prestados por Erivelton Rossi, contador com registro ativo no CRC/SC. Atendimento virtual, com agendamento.", nome=n)
c0 = corta(c0, '    <div class="hero-emblema" aria-hidden="true">', "</p>\n    </div>\n",
           """    <div class="hero-emblema" aria-hidden="true">
      <div class="emblema-circulo"><span class="emblema-emoji">🧾</span></div>
      <div class="emblema-icones"><span>🌾</span><span>📊</span><span>🏡</span></div>
      <p class="emblema-lema">Organização e prazo em dia</p>
    </div>
""", nome=n)
# Boletim
c0 = sub(c0, "Toda semana, as novidades em Previdência, Reforma Tributária e Meio Rural que podem afetar você, explicadas em linguagem simples e com datas e prazos.",
         "Toda semana, as novidades de Imposto de Renda, Reforma Tributária, Contabilidade e Meio Rural que podem afetar você, com datas e prazos.", nome=n)
# Ferramentas e guias: só IR e ITR
c0 = sub(c0, '      <a class="recurso" href="ferramentas/tempo-de-contribuicao.html"><span class="tipo">Calculadora</span><h3>Somador de tempo de contribuição</h3><p>Some seus períodos sem contar duas vezes o tempo simultâneo.</p></a>\n', "", nome=n)
c0 = sub(c0, '<h3>Documentos para INSS, IR e ITR</h3>', '<h3>Documentos para o IR e o ITR</h3>', nome=n)
c0 = sub(c0, '      <a class="recurso" href="guias/aposentadoria-rural-documentos.html"><span class="tipo">Guia</span><h3>Aposentadoria rural: documentos</h3><p>Quais papéis comprovam o trabalho no campo.</p></a>\n', "", nome=n)
# Como funciona
c0 = sub(c0, "<p class=\"secao-sub\">O atendimento orientativo segue um caminho estruturado para que você chegue à informação certa de forma organizada.</p>",
         "<p class=\"secao-sub\">Um caminho simples para a sua declaração sair certa e no prazo.</p>", nome=n)
c0 = sub(c0, "<p>Entenda qual tipo de organização documental ou informação jurídica você precisa antes do contato.</p>",
         "<p>Use o checklist para separar informes, notas e comprovantes antes do contato.</p>", nome=n)
c0 = sub(c0, "<h4>Orientação e encaminhamento</h4>\n        <p>Você recebe informações organizadas e, quando necessário, é orientado sobre os encaminhamentos adequados.</p>",
         "<h4>Declaração e entrega</h4>\n        <p>A declaração é conferida com você antes do envio, e você recebe o recibo de entrega.</p>", nome=n)
# Sobre
c0 = sub(c0, "Sou <strong>Erivelton Rossi</strong>, <strong>bacharel em Direito</strong> pela Unoesc (Campus Joaçaba), com TCC defendido sobre inimputabilidade penal e medidas de segurança. Concluí o estágio no Núcleo de Prática Jurídica (NPJ) e o estágio em escritório de advocacia, e atualmente curso pós-graduação em <strong>Direito Previdenciário</strong>, aprofundando estudos jurídicos, organização documental e desenvolvimento de conteúdo informativo nas áreas administrativa e jurídica.",
         "Sou <strong>Erivelton Rossi</strong>, <strong>contador com registro ativo no CRC/SC</strong>, em Herval d'Oeste. Presto serviços de declaração de Imposto de Renda Pessoa Física e de ITR, com atenção especial aos produtores rurais da região.", nome=n)
c0 = sub(c0, "<p>Sou também <strong>contador com registro ativo no CRC</strong>, prestando serviços de declaração de Imposto de Renda Pessoa Física, inclusive para produtores rurais. Meu trabalho neste espaço tem foco em clareza, responsabilidade e boa organização de informações — facilitando a compreensão de pessoas que buscam orientação sobre temas documentais e administrativos.</p>",
         "<p>Meu trabalho tem foco em organização das notas e comprovantes, cálculo correto e entrega dentro do prazo, para evitar multa e malha fina.</p>", nome=n)
c0 = sub(c0, "<h4>Em que estou me especializando agora</h4>\n        <p>Curso atualmente <strong>pós-graduação em Direito Previdenciário</strong>, aprofundando o estudo de aposentadorias, auxílios, BPC/LOAS e benefícios rurais — área que já concentra parte relevante do conteúdo deste espaço.</p>",
         "<h4>Produtor rural</h4>\n        <p>A declaração da atividade rural exige apuração própria de receitas e despesas e a escolha entre o resultado real e os 20% da receita bruta. Por isso o cálculo é feito caso a caso.</p>", nome=n)
c0 = sub(c0, "<p>Todo conteúdo deste espaço é produzido com responsabilidade acadêmica. Quando um caso exige atendimento jurídico formal, o encaminhamento ao profissional adequado é sempre indicado.</p>",
         "<p>Os guias e calculadoras deste site são informativos e produzidos a partir de fontes oficiais da Receita Federal.</p>", nome=n)
c0 = corta(c0, "  <!-- Citação filosófica — Sobre -->", "</blockquote>\n", "", nome=n)
# Áreas → Serviços (só os contábeis)
c0 = corta(c0, '<section class="areas-secao" id="atuacao">', "</section>\n",
           """<section class="areas-secao" id="atuacao">
  <div class="areas-inner">
    <p class="secao-titulo">Serviços</p>
    <h2 class="secao-h2">O que eu faço por você</h2>
    <p class="secao-sub" style="margin-bottom:20px;">Serviços contábeis prestados com registro ativo no CRC/SC.</p>
    <div class="areas-grid reveal">
      <div class="area-card">
        <span class="area-icone">🧾</span>
        <h4>Declaração de IRPF</h4>
        <p>Assalariados, autônomos e aposentados, com conferência de informes, deduções e bens.</p>
      </div>
      <div class="area-card">
        <span class="area-icone">🌾</span>
        <h4>IRPF do produtor rural</h4>
        <p>Apuração da atividade rural a partir das notas (NF-e e DFE), livro-caixa e comparação dos regimes.</p>
      </div>
      <div class="area-card">
        <span class="area-icone">🏡</span>
        <h4>ITR</h4>
        <p>Declaração do imóvel rural no prazo e regularização de declarações em atraso.</p>
      </div>
      <div class="area-card">
        <span class="area-icone">📂</span>
        <h4>Organização fiscal</h4>
        <p>Organização de notas, recibos e comprovantes ao longo do ano, para a declaração sair sem correria.</p>
      </div>
    </div>
  </div>
</section>
""", nome=n)
c0 = sub(c0, "<p class=\"secao-sub\">Diferente do conteúdo jurídico informativo deste site, a declaração de IRPF e do ITR é um <strong>serviço contábil efetivamente prestado</strong>, na condição de contador com registro ativo no CRC — inclusive para produtores rurais.</p>",
         "<p class=\"secao-sub\">Declaração de IRPF e do ITR feita por contador com registro ativo no CRC/SC, inclusive para produtores rurais.</p>", nome=n)
# Remove Visual Law, portais jurídicos, referências e comentários
c0 = corta(c0, "<!-- ── FLUXOGRAMA VISUAL LAW", "</section>\n\n", "", nome=n)
c0 = corta(c0, "<!-- ── PORTAIS JURÍDICOS", "</section>\n\n", "", nome=n)
c0 = corta(c0, "<!-- ── REFERÊNCIAS", "</section>\n\n", "", nome=n)
c0 = corta(c0, "<!-- ── COMENTÁRIOS", "</section>\n\n", "", nome=n)
c0 = corta(c0, "  /* ── COMENTÁRIOS ── */", "\n  renderComentarios();\n", "", nome=n)
c0 = re.sub(r'<div class="ornamento" aria-hidden="true">.*?</div>\n', "", c0)
# Contato
c0 = corta(c0, "      <!-- Citação filosófica — Contato -->", "</blockquote>\n", "", nome=n)
c0 = sub(c0, "@rossi_e2026 · Conteúdo informativo", "@rossi_e2026", nome=n)
# Rodapé
c0 = sub(c0, "<p>Bacharel em Direito · Pós-graduando em Direito Previdenciário · Contador (CRC ativo)</p>",
         "<p>Contador · CRC/SC ativo</p>", nome=n)
c0 = sub(c0, "<p style=\"margin-top:8px;\">Este espaço tem caráter estritamente informativo quanto a temas jurídicos, e não constitui advocacia ou consultoria jurídica. Os serviços de declaração de IRPF são prestados na condição de contador com registro ativo no CRC.</p>",
         "<p style=\"margin-top:8px;\">Declaração de IRPF e ITR, inclusive para produtores rurais.</p>", nome=n)
c0 = sub(c0, """        <a href="#sobre">Sobre</a>
        <a href="#atuacao">Áreas de atuação</a>
        <a href="boletins/">Boletins semanais</a>
        <a href="guias/">Guias práticos</a>
        <a href="ferramentas/">Ferramentas gratuitas</a>
        <a href="#como-funciona">Como funciona</a>
        <a href="#portais">Portais jurídicos</a>
        <a href="#referencias">Referências</a>
        <a href="#comentarios">Comentários</a>
        <a href="#contato">Contato</a>""", """        <a href="#sobre">Sobre</a>
        <a href="#atuacao">Serviços</a>
        <a href="#irpf">IR e ITR</a>
        <a href="boletins/">Boletins semanais</a>
        <a href="guias/">Guias práticos</a>
        <a href="ferramentas/">Ferramentas gratuitas</a>
        <a href="#contato">Contato</a>""", nome=n)
c0 = corta(c0, "        <h5>Portais oficiais</h5>", "</div>",
           """        <h5>Links oficiais</h5>
        <a href="https://www.gov.br/receitafederal/pt-br" target="_blank" rel="noopener">Receita Federal</a>
        <a href="https://cav.receita.fazenda.gov.br" target="_blank" rel="noopener">e-CAC</a>
        <a href="https://www.gov.br/receitafederal/pt-br/assuntos/meu-imposto-de-renda" target="_blank" rel="noopener">Meu Imposto de Renda</a>
        <a href="https://www.car.gov.br" target="_blank" rel="noopener">CAR</a>
      </div>""", nome=n)
c0 = sub(c0, "<p>Erivelton Rossi é bacharel em Direito, não inscrito na OAB, e contador com registro ativo no CRC. As informações jurídicas deste site não constituem aconselhamento jurídico. Para questões jurídicas formais, consulte um advogado inscrito na OAB. — ",
         "<p>Erivelton Rossi · Contador com registro ativo no CRC/SC. · ", nome=n)
c0 = sub(c0, '        <a href="#portais">Portais</a>\n', "", nome=n)
c0 = sub(c0, "© 2025 Erivelton Rossi — Todos os direitos reservados.", "© 2026 Erivelton Rossi. Todos os direitos reservados.", nome=n)
c0 = comum_ctb(c0, n)
gravar(CTB, "index.html", c0)

for rel in ["guias/itr-atrasado.html", "guias/imposto-de-renda-produtor-rural.html", "ferramentas/multa-ir-itr.html",
            "politica.html", "direitos.html", "boletins/boletim.css", "boletins/index.html"]:
    t = ler(rel)
    t = comum_ctb(t, rel) if rel.endswith(".html") else recolorir(t)
    gravar(CTB, rel, t)
for nomearq in sorted(os.listdir(os.path.join(REPO, "boletins"))):
    if re.match(r"\d{4}-\d{2}-\d{2}\.html$", nomearq):
        gravar(CTB, "boletins/" + nomearq, comum_ctb(ler("boletins/" + nomearq), nomearq))

g = comum_ctb(ler("guias/index.html"), "ctb/guias")
g = sub(g, "Guias práticos: Previdência rural, IR e ITR", "Guias práticos: Imposto de Renda e ITR", nome="ctb/guias")
g = sub(g, "Guias em linguagem simples sobre aposentadoria rural, ITR atrasado e Imposto de Renda do produtor rural, para o Meio-Oeste catarinense.",
        "Guias em linguagem simples sobre ITR atrasado e Imposto de Renda do produtor rural, para o Meio-Oeste catarinense.", nome="ctb/guias")
g = corta(g, '    <a class="hub-card" href="aposentadoria-rural-documentos.html">', "</a>\n", "", nome="ctb/guias")
g = sub(g, "Respostas organizadas para as dúvidas mais comuns de produtores rurais, trabalhadores e famílias da região.",
        "Respostas organizadas para as dúvidas mais comuns de produtores rurais e contribuintes da região.", nome="ctb/guias")
gravar(CTB, "guias/index.html", g)

f = comum_ctb(ler("ferramentas/index.html"), "ctb/ferr")
f = sub(f, "Ferramentas gratuitas: IR, ITR e Previdência", "Ferramentas gratuitas: IR e ITR", nome="ctb/ferr")
f = re.sub(r'content="Calculadoras e checklists gratuitos:[^"]*"',
           'content="Calculadora gratuita de multa por atraso do IR e do ITR e lista de documentos para a declaração. Herval d&#x27;Oeste/SC."', f)
f = sub(f, "Ferramentas simples para estimar multas, somar tempo de trabalho e separar os documentos certos.",
        "Ferramentas simples para estimar multas e separar os documentos certos.", nome="ctb/ferr")
f = corta(f, '    <a class="hub-card" href="tempo-de-contribuicao.html">', "</a>\n", "", nome="ctb/ferr")
f = sub(f, "Lista interativa para aposentadoria rural, auxílio por incapacidade, BPC/LOAS, IRPF e ITR.",
        "Lista interativa de documentos para a declaração de IRPF e de ITR.", nome="ctb/ferr")
gravar(CTB, "ferramentas/index.html", f)

CHK_INSS = re.compile(r'\{"rural": \["Aposentadoria rural".*?\]\]\]\]\], "irpf"', re.S)
c = comum_ctb(ler("ferramentas/checklist-documentos.html"), "ctb/chk")
c, k = CHK_INSS.subn('{"irpf"', c)
assert k == 1, "checklist ctb: blocos do INSS não encontrados"
c = sub(c, "var atual = 'rural'", "var atual = 'irpf'", nome="ctb/chk")
c = re.sub(r'(<title>)Checklist de documentos:[^<|]*', r'\1Checklist de documentos: IRPF e ITR ', c)
c = re.sub(r'(name="description" content=")[^"]*"', r'\1Lista interativa de documentos para a declaração de IRPF, inclusive do produtor rural, e do ITR. Marque o que já tem e imprima."', c)
c = sub(c, "o INSS e a Receita Federal podem pedir outros documentos", "a Receita Federal pode pedir outros documentos", nome="ctb/chk")
c = c.replace("Lista interativa de documentos para aposentadoria rural, auxílio por incapacidade, BPC/LOAS, declaração de IRPF e ITR. Marque o que já tem e imprima.",
              "Lista interativa de documentos para a declaração de IRPF, inclusive do produtor rural, e do ITR. Marque o que já tem e imprima.")
c = sub(c, "Checklist de documentos: aposentadoria rural, auxílio, BPC, IR e ITR | Erivelton Rossi", "Checklist de documentos: IRPF e ITR | Erivelton Rossi", nome="ctb/chk")
c = sub(c, '"name": "Checklist de documentos para INSS e Receita Federal"', '"name": "Checklist de documentos para IRPF e ITR"', nome="ctb/chk")
c = sub(c, '"description": "Lista interativa de documentos para pedidos ao INSS e declarações de IRPF e ITR."', '"description": "Lista interativa de documentos para as declarações de IRPF e ITR."', nome="ctb/chk")
c = sub(c, 'Saiba mais no guia <a href="../guias/aposentadoria-rural-documentos.html">Aposentadoria rural: documentos que comprovam a atividade</a>.',
        'Saiba mais no guia <a href="../guias/imposto-de-renda-produtor-rural.html">Imposto de Renda do produtor rural</a>.', nome="ctb/chk")
gravar(CTB, "ferramentas/checklist-documentos.html", c)

# Identidade visual da contabilidade: sem os símbolos do Direito
idj = ler("assets/identidade-juridica.css")
corte = idj.find("/* ── Padrão de símbolos")
emb = idj.find("/* ── Emblema que substitui a foto")
idc = idj[:corte] + recolorir(idj[emb:])
idc = idc.replace("Identidade jurídica compartilhada", "Identidade da contabilidade compartilhada")
idc += """
.emblema-emoji { font-size: 96px; line-height: 1; }
.emblema-icones span { font-size: 30px; opacity: 0.85; }
@media (max-width: 768px) { .emblema-emoji { font-size: 64px; } }
"""
gravar(CTB, "assets/identidade-contabil.css", idc)
os.remove(os.path.join(CTB, "assets/identidade-juridica.css"))
shutil.rmtree(os.path.join(CTB, "assets/simbolos"))
gravar(CTB, "boletins/boletim.css", ler("boletins/boletim.css").replace("identidade-juridica.css", "identidade-contabil.css"))
gravar(CTB, "boletins/boletim.css", recolorir(open(os.path.join(CTB, "boletins/boletim.css"), encoding="utf-8").read()))
gravar(CTB, "assets/ferramentas.css", recolorir(ler("assets/ferramentas.css")))

# Páginas antigas que mudam de domínio: aviso + redirecionamento para o site da advocacia
REDIR = """<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <title>Página transferida</title>
  <link rel="canonical" href="https://www.eriveltonrossi.adv.br/{rel}">
  <meta http-equiv="refresh" content="0; url=https://www.eriveltonrossi.adv.br/{rel}">
  <meta name="robots" content="noindex">
</head>
<body>
  <p>Esta página foi transferida para <a href="https://www.eriveltonrossi.adv.br/{rel}">www.eriveltonrossi.adv.br/{rel}</a>.</p>
</body>
</html>
"""
for rel in ["guias/aposentadoria-rural-documentos.html", "ferramentas/tempo-de-contribuicao.html"]:
    gravar(CTB, rel, REDIR.format(rel=rel))

# CNAME, robots e sitemap de cada site
def sitemap(dom, paginas):
    linhas = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for p in paginas:
        linhas.append(f"  <url><loc>https://{dom}/{p}</loc></url>")
    linhas.append("</urlset>\n")
    return "\n".join(linhas)

gravar(ADV, "CNAME", DOM_ADV + "\n")
gravar(CTB, "CNAME", DOM_ORIG + "\n")
for base, dom in ((ADV, DOM_ADV), (CTB, DOM_ORIG)):
    gravar(base, "robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: https://{dom}/sitemap.xml\n")
paginas_adv = ["", "guias/", "guias/aposentadoria-rural-documentos.html", "ferramentas/",
               "ferramentas/tempo-de-contribuicao.html", "ferramentas/checklist-documentos.html",
               "boletins/", "politica.html", "direitos.html"]
paginas_ctb = ["", "guias/", "guias/itr-atrasado.html", "guias/imposto-de-renda-produtor-rural.html",
               "ferramentas/", "ferramentas/multa-ir-itr.html", "ferramentas/checklist-documentos.html",
               "boletins/"] + ["boletins/" + x for x in sorted(os.listdir(os.path.join(CTB, "boletins"))) if re.match(r"\d{4}", x)] + ["politica.html", "direitos.html"]
gravar(ADV, "sitemap.xml", sitemap(DOM_ADV, paginas_adv))
gravar(CTB, "sitemap.xml", sitemap(DOM_ORIG, paginas_ctb))
print("ok")
