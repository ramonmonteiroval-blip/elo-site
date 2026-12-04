#!/usr/bin/env python3
"""Gera o site estático da ELO Representação."""
import sys, pathlib, urllib.parse

OUT = pathlib.Path(sys.argv[1])
ZAP = "5575997098190"
RD_LOADER = "https://d335luupugsy2.cloudfront.net/js/loader-scripts/5c191806-e30f-46d2-954f-08f7e3413d24-loader.js"

def zap(msg):
    return f"https://wa.me/{ZAP}?text=" + urllib.parse.quote(msg)

import math
def simbolo(sfx, claro=False, extra=""):
    """Símbolo ELO (3 elos) em vetor, fiel ao logo aprovado."""
    c, sn = math.cos(math.radians(40)), math.sin(math.radians(40))
    d, x0, y0 = 48, 36, 96
    cent = [(x0 + i*d*c, y0 - i*d*sn) for i in range(3)]
    prata = ("#C3CBD3", "#8C97A3", "#5E6A77") if claro else ("#FFFFFF", "#C9D0D7", "#8E99A4")
    clips = ""
    for k, (a, b) in enumerate([(0, 1), (1, 2)]):
        mx, my = (cent[a][0]+cent[b][0])/2, (cent[a][1]+cent[b][1])/2
        sg = 1 if k == 0 else -1
        clips += f'<clipPath id="k{k}{sfx}"><circle cx="{mx+sg*sn*9:.1f}" cy="{my+sg*c*9:.1f}" r="7.5"/></clipPath>'
    cols = [f"url(#pr{sfx})", f"url(#la{sfx})", f"url(#lb{sfx})"]
    ids = [f"e{sfx}", f"m{sfx}", f"e{sfx}"]
    def use(i, clip=None):
        x, y = cent[i]
        cp = f' clip-path="url(#{clip}{sfx})"' if clip else ''
        return f'<use href="#{ids[i]}" transform="translate({x:.1f} {y:.1f}) rotate(-40)" stroke="{cols[i]}"{cp}/>'
    return (f'<svg viewBox="0 0 150 130" aria-hidden="true" {extra}><defs>'
            f'<linearGradient id="pr{sfx}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{prata[0]}"/><stop offset=".5" stop-color="{prata[1]}"/><stop offset="1" stop-color="{prata[2]}"/></linearGradient>'
            f'<linearGradient id="la{sfx}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FF9F45"/><stop offset="1" stop-color="#E5560B"/></linearGradient>'
            f'<linearGradient id="lb{sfx}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFA552"/><stop offset="1" stop-color="#EE6A16"/></linearGradient>'
            f'<rect id="e{sfx}" x="-31" y="-13" width="62" height="26" rx="13" fill="none" stroke-width="9"/>'
            f'<rect id="m{sfx}" x="-31" y="-6" width="62" height="12" rx="6" fill="none" stroke-width="9"/>'
            f'{clips}</defs>{use(2)}{use(1)}{use(2,"k1")}{use(0)}{use(1,"k0")}</svg>')

def logo(sfx, escuro=False):
    cor_elo = "#FFFFFF" if escuro else "#1F2A36"
    cor_sub = "#AEB9C5" if escuro else "#5B6B7C"
    return (f'<span class="logo">{simbolo(sfx, claro=not escuro)}'
            f'<span class="logo-txt"><b style="color:{cor_elo}">ELO</b><small style="color:{cor_sub}">GESTÃO COMERCIAL</small></span></span>')

ICO = {
 "reservatorios": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><ellipse cx="12" cy="5.5" rx="7" ry="2.5"/><path d="M5 5.5v11c0 1.4 3.1 2.5 7 2.5s7-1.1 7-2.5v-11"/><path d="M9 12.5c1 .8 2 .8 3 0s2-.8 3 0"/></svg>',
 "telhas": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M3 11 12 4l9 7"/><path d="M5 10v9h14v-9"/><path d="M5 14c1.2-1 2.3-1 3.5 0s2.3 1 3.5 0 2.3-1 3.5 0 2.3 1 3.5 0"/></svg>',
 "arames": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M2 12h20"/><path d="M7 9l3 6M10 9l-3 6"/><path d="M15 9l3 6M18 9l-3 6"/><path d="M2 7c4 0 4 2 8 2s4-2 8-2 4 2 4 2"/></svg>',
 "empilhadeiras": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M4 17V8h5l3 5v4"/><path d="M15 3v14h6"/><path d="M9 8V5"/><circle cx="6.5" cy="18" r="2"/><circle cx="12" cy="18" r="2"/></svg>',
 "fabrica": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M3 20V10l6 3V10l6 3V6h4v14z"/><path d="M7 16h2M12 16h2M17 16h0"/></svg>',
 "loja": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M4 9h16l-1-5H5z"/><path d="M5 9v11h14V9"/><path d="M10 20v-6h4v6"/></svg>',
 "zap": '<svg viewBox="0 0 24 24" fill="#fff"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm5.3 14.1c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .1-1.7-.1-.4-.1-.9-.3-1.5-.6-2.7-1.2-4.4-3.9-4.6-4.1-.1-.2-1.1-1.5-1.1-2.8s.7-2 1-2.3c.2-.3.5-.3.7-.3h.5c.2 0 .4 0 .6.5l.8 2c.1.2.1.4 0 .5l-.3.5-.4.4c-.1.1-.3.3-.1.6.2.3.7 1.2 1.5 1.9 1 .9 1.9 1.2 2.2 1.3.3.1.4.1.6-.1l.8-1c.2-.3.4-.2.6-.1l1.9.9c.3.1.5.2.5.3.1.2.1.7-.1 1.3z"/></svg>',
 "mail": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg>',
 "mapa": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg>',
}

LINHAS = [
 dict(slug="reservatorios", ico="reservatorios", rotulo="Linha 01", nome="Reservatórios",
      curto="Caixas d'água e tanques de polietileno e fibra, do uso residencial ao industrial.",
      titulo="Reservatórios para quem precisa de giro e de entrega certa.",
      capa="Caixas d'água e tanques de polietileno e fibra de fábrica parceira, com reposição planejada para a sua revenda e atendimento técnico para obras e indústria.",
      itens=[("Caixas d'água de polietileno","Capacidades para residência e comércio, leves e fáceis de instalar."),
             ("Reservatórios em fibra","Grandes volumes para condomínios, indústria e agronegócio."),
             ("Tanques industriais","Armazenamento de água e outros líquidos, sob consulta técnica."),
             ("Mix para revenda","Composição de pedido por giro, para não faltar o que vende.")],
      faq=[("Vocês vendem para consumidor final?","Não. A ELO atende revendas, construtoras e empresas. Indicamos a revenda mais próxima para o consumidor final."),
           ("Qual o pedido mínimo?","Depende da região e da composição da carga. O consultor monta o pedido com você para fechar o frete da melhor forma."),
           ("Como funciona a entrega?","O pedido sai da fábrica parceira e acompanhamos até a entrega, com previsão informada no fechamento.")]),
 dict(slug="telhas-pvc", ico="telhas", rotulo="Linha 02", nome="Telhas e forros PVC",
      curto="Coberturas e forros em PVC para obras rápidas, limpas e duráveis.",
      titulo="Telhas e forros PVC com reposição que acompanha a sua obra.",
      capa="Linha de coberturas e acabamentos em PVC para revendas de material de construção, com mix montado para o perfil da sua loja.",
      itens=[("Telhas de PVC","Leves, resistentes à corrosão e de instalação rápida."),
             ("Forros de PVC","Acabamento limpo, fácil de manter e de instalar."),
             ("Acessórios","Peças de acabamento e fixação para fechar a venda completa."),
             ("Mix por perfil de loja","Cores e medidas de maior giro na sua região.")],
      faq=[("Atendem obras diretamente?","Sim, construtoras e empresas com CNPJ. Para pessoa física, indicamos uma revenda parceira."),
           ("Consigo misturar telhas e forros no mesmo pedido?","Sim. O consultor monta o pedido combinado para aproveitar a carga."),
           ("Tem material de apoio para vender na loja?","Sim. Enviamos o material da linha para a sua equipe de balcão.")]),
 dict(slug="arames", ico="arames", rotulo="Linha 03", nome="Arames e aço",
      curto="Arames para cercamento, construção e agronegócio, com estoque regional.",
      titulo="Arames e aço para quem vende cerca, obra e campo.",
      capa="Arames para cercamento rural e urbano, construção civil e uso agropecuário, com abastecimento regional para não deixar a revenda sem estoque.",
      itens=[("Arame farpado","Cercamento rural com resistência e durabilidade."),
             ("Arame ovalado e liso","Cercas de alta tensão e divisas."),
             ("Arame recozido","Amarração na construção civil."),
             ("Linha agro","Itens para cercas, currais e manejo.")],
      faq=[("Vocês têm estoque na região?","Sim. Parte da linha sai de estoque regional na Bahia, o que reduz prazo de entrega."),
           ("Atendem cooperativas e agropecuárias?","Sim. É um dos nossos principais perfis de cliente."),
           ("Como é feita a cotação?","Pelo formulário ou WhatsApp. O consultor retorna com preço, prazo e frete.")]),
 dict(slug="empilhadeiras", ico="empilhadeiras", rotulo="Linha 04", nome="Empilhadeiras",
      curto="Empilhadeiras e equipamentos de movimentação para armazéns e indústrias.",
      titulo="Empilhadeiras com venda técnica, do dimensionamento à entrega.",
      capa="Equipamentos de movimentação de carga para centros de distribuição, indústrias e revendas, com a escolha feita a partir da sua operação.",
      itens=[("Empilhadeiras elétricas","Para ambientes internos, silenciosas e sem emissão."),
             ("Empilhadeiras a combustão","Para pátios e operações pesadas."),
             ("Dimensionamento","Capacidade, altura e tipo certos para a sua carga."),
             ("Acompanhamento","Do pedido à entrega, com um único responsável.")],
      faq=[("Vocês ajudam a escolher o modelo?","Sim. Levantamos carga, altura, piso e turnos antes de indicar o equipamento."),
           ("Qual o prazo de entrega?","Varia por modelo e disponibilidade. Informamos no orçamento."),
           ("Atendem fora da Bahia?","Sim, em todo o Nordeste.")]),
]

def cabeca(titulo, desc, raiz):
    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titulo}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{titulo}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta name="theme-color" content="#0E2A47">
<link rel="icon" href="{raiz}assets/img/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&family=Montserrat:wght@600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{raiz}assets/css/site.css">
</head>
<body>
<a class="sr" href="#conteudo">Ir para o conteúdo</a>
"""

def topo(raiz):
    itens = "".join(
        f'<a href="{raiz}linhas/{l["slug"]}.html"><span class="ico">{ICO[l["ico"]]}</span><span><strong>{l["nome"]}</strong><span>{l["curto"]}</span></span></a>'
        for l in LINHAS)
    return f"""<header class="topo">
 <div class="wrap">
  <a class="marca" href="{raiz}index.html" aria-label="ELO Gestão Comercial, página inicial">{logo("t")}</a>
  <button class="hamburger" aria-label="Abrir menu" aria-expanded="false" aria-controls="menu"><span></span><span></span><span></span></button>
  <nav class="menu" id="menu" aria-label="Principal">
   <div class="sub"><button aria-expanded="false">Linhas</button><div class="painel">{itens}</div></div>
   <a href="{raiz}index.html#revendas">Para revendas</a>
   <a href="{raiz}index.html#fabricas">Para fábricas</a>
   <a href="{raiz}index.html#trajetoria">A ELO</a>
   <a class="btn btn-laranja" href="{raiz}index.html#contato">Falar com um consultor</a>
  </nav>
 </div>
</header>
<main id="conteudo">
"""

def opcoes_linha(sel=None):
    ops = [("", "Selecione")] + [(l["slug"], l["nome"]) for l in LINHAS] + [("outras", "Outras linhas (eletrodos e importados)"), ("representacao", "Quero a ELO representando minha fábrica")]
    return "".join(f'<option value="{v}"{" selected" if v == sel else ""}>{t}</option>' for v, t in ops)

def formulario(ident, linha=None, botao="Enviar"):
    campo_linha = "" if linha else f"""<div class="campo todo"><label for="{ident}-linha">Linha de interesse *</label><select id="{ident}-linha" name="linha_interesse" required>{opcoes_linha()}</select></div>"""
    oculto_linha = f'<input type="hidden" name="linha_interesse" value="{linha}">' if linha else ""
    return f"""<form class="lead" id="{ident}" name="{ident}" novalidate>
 <div class="grade">
  <div class="campo"><label for="{ident}-nome">Nome *</label><input id="{ident}-nome" name="name" autocomplete="name" required></div>
  <div class="campo"><label for="{ident}-empresa">Empresa *</label><input id="{ident}-empresa" name="company" autocomplete="organization" required></div>
  <div class="campo"><label for="{ident}-email">E-mail *</label><input id="{ident}-email" type="email" name="email" autocomplete="email" required></div>
  <div class="campo"><label for="{ident}-tel">WhatsApp *</label><input id="{ident}-tel" type="tel" name="mobile_phone" autocomplete="tel" placeholder="(75) 90000-0000" required></div>
  <div class="campo"><label for="{ident}-cidade">Cidade / UF *</label><input id="{ident}-cidade" name="city" autocomplete="address-level2" required></div>
  <div class="campo"><label for="{ident}-perfil">Você é *</label><select id="{ident}-perfil" name="perfil" required><option value="">Selecione</option><option value="revenda">Revenda / loja</option><option value="construtora">Construtora / obra</option><option value="industria">Indústria / empresa</option><option value="fabrica">Fábrica buscando representação</option></select></div>
  {campo_linha}
  <div class="campo todo"><label for="{ident}-msg">Como podemos ajudar?</label><textarea id="{ident}-msg" name="mensagem" rows="3"></textarea></div>
  <label class="aceite"><input type="checkbox" name="aceite_lgpd" required> Autorizo a ELO Gestão Comercial a usar meus dados para retornar este contato, conforme a LGPD.</label>
  <input class="mel" type="text" name="website" tabindex="-1" autocomplete="off" aria-hidden="true">
  {oculto_linha}<input type="hidden" name="utm_source"><input type="hidden" name="utm_medium"><input type="hidden" name="utm_campaign">
  <div class="enviar"><small>Retornamos no horário comercial.</small><button class="btn btn-laranja" type="submit">{botao}</button></div>
  <div class="retorno" role="status" aria-live="polite"></div>
 </div>
</form>"""

def rodape(raiz):
    links = "".join(f'<li><a href="{raiz}linhas/{l["slug"]}.html">{l["nome"]}</a></li>' for l in LINHAS)
    return f"""</main>
<footer class="rodape">
 <div class="wrap">
  <div>
   <a class="marca" href="{raiz}index.html" aria-label="ELO Gestão Comercial">{logo("r", escuro=True)}</a>
   <p style="margin-top:16px;max-width:320px">Conectando empresas. Representação comercial e vendas B2B para fábricas e revendas em todo o Nordeste.</p>
   <span class="grupo">Uma empresa do Grupo <b>IMPROVAL</b></span>
  </div>
  <div><h4>Linhas</h4><ul>{links}</ul></div>
  <div><h4>A ELO</h4><ul><li><a href="{raiz}index.html#trajetoria">Trajetória</a></li><li><a href="{raiz}index.html#como">Como trabalhamos</a></li><li><a href="{raiz}index.html#fabricas">Para fábricas</a></li><li><a href="{raiz}index.html#revendas">Para revendas</a></li></ul></div>
  <div><h4>Contato</h4><ul><li><a href="{zap('Olá! Vim pelo site da ELO.')}" target="_blank" rel="noopener">WhatsApp (75) 99709-8190</a></li><li><a href="{raiz}index.html#contato">Formulário de contato</a></li><li>Bahia · Atendimento em todo o Nordeste</li></ul></div>
 </div>
 <div class="base"><span>© <span id="ano">2026</span> ELO Gestão Comercial · Grupo IMPROVAL</span><span>Seus dados são tratados conforme a LGPD.</span></div>
</footer>
<a class="zap" href="{zap('Olá! Vim pelo site da ELO e quero falar com um consultor.')}" target="_blank" rel="noopener" aria-label="Falar no WhatsApp">{ICO['zap']}</a>
<script src="{raiz}assets/js/site.js" defer></script>
<script src="{RD_LOADER}" async></script>
</body>
</html>
"""

ARTE = None


def home():
    cards = "".join(f"""<a class="linha revela" href="linhas/{l['slug']}.html"><span class="ico">{ICO[l['ico']]}</span><small>{l['rotulo']}</small><h3>{l['nome']}</h3><p>{l['curto']}</p><span class="ir seta">Conhecer a linha </span></a>""" for l in LINHAS)
    corpo = f"""<section class="abertura">
 <div class="wrap">
  <div>
   <span class="selo">Gestão comercial · Representação B2B</span>
   <h1>O elo entre quem <em>fabrica</em> e quem <em>vende</em>.</h1>
   <p class="lead">Há mais de 24 anos levamos a indústria até as revendas do Nordeste, com gente em campo e cada pedido acompanhado do primeiro contato ao pós-venda.</p>
   <div class="portas">
    <a class="btn btn-laranja seta" href="#revendas">Quero comprar para minha revenda </a>
    <a class="btn btn-linha seta" href="#fabricas">Quero a ELO na minha fábrica </a>
   </div>
  </div>
  <div class="elos-arte"><div class="brilho"></div>{simbolo("h", extra='class="simbolo-grande"')}<p class="mote">Conectando <em>Empresas</em></p></div>
 </div>
 <div class="trilho"></div>
</section>

<section class="provas" aria-label="Números da ELO">
 <div class="wrap">
  <div class="prova"><b>24+ anos</b><span>de estrada na representação comercial</span></div>
  <div class="prova"><b>Nordeste</b><span>atendido com presença em campo</span></div>
  <div class="prova"><b>4 linhas</b><span>reservatórios, coberturas, arames e empilhadeiras</span></div>
  <div class="prova"><b>1 responsável</b><span>por pedido, do fechamento à entrega</span></div>
 </div>
</section>

<section class="bloco" id="linhas">
 <div class="wrap">
  <div class="cabeca revela"><span class="selo">O que vendemos</span><h2>Linhas escolhidas para girar na sua prateleira.</h2><p>Cada linha tem um consultor que conhece o produto, a fábrica e o seu mercado. Escolha por onde começar.</p></div>
  <div class="linhas">{cards}</div>
  <p class="nota-linhas revela">Também trabalhamos com eletrodos e itens importados sob consulta. <a href="#contato">Fale com um consultor</a>.</p>
 </div>
</section>

<section class="bloco cinza" id="como">
 <div class="wrap">
  <div class="cabeca revela"><span class="selo">Como trabalhamos</span><h2>Você sabe com quem fala, quando chega e quem resolve depois.</h2><p>Representação séria é processo, não promessa. É assim que cada pedido anda.</p></div>
  <div class="passos">
   <div class="passo revela"><h3>Visita e diagnóstico</h3><p>O consultor entende o seu giro, a sua região e o que falta na prateleira.</p></div>
   <div class="passo revela"><h3>Pedido sob medida</h3><p>Mix e quantidades montados para aproveitar a carga e o frete.</p></div>
   <div class="passo revela"><h3>Entrega acompanhada</h3><p>Seguimos o pedido junto à fábrica e avisamos a previsão de chegada.</p></div>
   <div class="passo revela"><h3>Pós-venda de verdade</h3><p>Reposição planejada e um responsável para qualquer ajuste.</p></div>
  </div>
 </div>
</section>

<section class="bloco" id="revendas">
 <div class="wrap">
  <div class="dupla">
   <div class="cartao claro revela">
    <span class="selo" style="color:var(--laranja)">Para revendas</span>
    <h3>Compre de quem está perto e responde.</h3>
    <p>Para lojas de material de construção, agropecuárias, atacados e construtoras.</p>
    <ul><li>Linhas de fábrica, sem atravessador</li><li>Pedido montado pelo giro da sua loja</li><li>Acompanhamento até a entrega</li><li>Reposição planejada, sem ruptura</li></ul>
    <a class="btn btn-aco seta" href="#contato">Pedir uma visita </a>
   </div>
   <div class="cartao escuro revela" id="fabricas">
    <span class="selo">Para fábricas</span>
    <h3>Sua marca presente onde a compra acontece.</h3>
    <p>Para indústrias que querem crescer no Nordeste com uma equipe que conhece cada praça.</p>
    <ul><li>Cobertura regional com visitas programadas</li><li>Carteira de revendas ativa e qualificada</li><li>Relatório de campo e de pedidos</li><li>Gestão comercial com sistema próprio</li></ul>
    <a class="btn btn-laranja seta" href="?linha=representacao#contato">Apresentar minha fábrica </a>
   </div>
  </div>
 </div>
</section>

<section class="bloco cinza" id="trajetoria">
 <div class="wrap">
  <div class="cabeca revela"><span class="selo">Trajetória</span><h2>Duas décadas de estrada. Uma forma séria de vender.</h2><p>A ELO nasceu no campo, de porta em porta, e cresceu sem mudar o que a trouxe até aqui: palavra cumprida e pedido acompanhado.</p></div>
  <div class="tempo">
   <div class="marco revela"><small>Origem</small><h3>A estrada</h3><p>Representação de ferragens e aço pelo interior, construindo relacionamento cliente a cliente.</p></div>
   <div class="marco revela"><small>Crescimento</small><h3>Novas linhas</h3><p>Fábricas de reservatórios, coberturas e equipamentos passam a confiar a sua venda à equipe.</p></div>
   <div class="marco revela"><small>Gestão</small><h3>Processo e dados</h3><p>Pedidos digitais, carteira organizada e acompanhamento de cada venda.</p></div>
   <div class="marco agora revela"><small>Hoje</small><h3>ELO Gestão Comercial</h3><p>O braço comercial de campo do Grupo IMPROVAL, dedicado a representação e vendas B2B.</p></div>
  </div>
 </div>
</section>

<section class="bloco" id="bastidores">
 <div class="wrap bastidor">
  <div class="revela"><span class="selo" style="color:var(--laranja)">Nos bastidores</span><h2 style="font-size:clamp(28px,3.2vw,40px);margin:14px 0 16px">Gente em campo. Tecnologia por trás.</h2><p style="color:var(--suave);font-size:18px">A ELO conta com a estrutura de tecnologia do Grupo IMPROVAL. Para você, isso vira resposta rápida e informação certa sobre cada pedido.</p></div>
  <div class="lista-num">
   <div class="revela"><span class="ico">{ICO['loja']}</span><span><b>Pedido registrado em sistema</b><span>Cada pedido tem número, responsável e status.</span></span></div>
   <div class="revela"><span class="ico">{ICO['fabrica']}</span><span><b>Fábrica e cliente na mesma página</b><span>O pedido segue para a fábrica sem retrabalho, e você recebe a previsão.</span></span></div>
   <div class="revela"><span class="ico">{ICO['mapa']}</span><span><b>Histórico do seu cliente</b><span>Compras, prazos e preferências guardados para atender melhor.</span></span></div>
  </div>
 </div>
</section>

<section class="bloco contato" id="contato">
 <div class="wrap">
  <div>
   <div class="cabeca"><span class="selo">Fale com a ELO</span><h2>Conte o que você precisa. Um consultor retorna.</h2><p>Revenda, construtora, indústria ou fábrica: o seu contato vai direto para o consultor da linha certa.</p></div>
   <div class="canais">
    <a class="canal" href="{zap('Olá! Vim pelo site da ELO e quero falar com um consultor.')}" target="_blank" rel="noopener"><span class="ico">{ICO['zap']}</span>WhatsApp (75) 99709-8190</a>
    <div class="canal"><span class="ico">{ICO['mapa']}</span>Bahia · Atendimento em todo o Nordeste</div>
   </div>
  </div>
  {formulario('elo-contato-geral', botao='Enviar')}
 </div>
</section>
"""
    return (cabeca("ELO Gestão Comercial | Representação comercial e vendas B2B no Nordeste",
                   "Representação comercial B2B no Nordeste: reservatórios, telhas e forros PVC, arames e empilhadeiras. Mais de 24 anos conectando fábricas e revendas. Grupo IMPROVAL.", "")
            + topo("") + corpo + rodape(""))

def pagina_linha(l):
    itens = "".join(f'<div class="item revela"><h3>{t}</h3><p>{d}</p></div>' for t, d in l["itens"])
    faq = "".join(f'<details><summary>{p}</summary><p>{r}</p></details>' for p, r in l["faq"])
    corpo = f"""<section class="capa-linha">
 <div class="wrap">
  <div class="trilha"><a href="../index.html">Início</a> / <a href="../index.html#linhas">Linhas</a> / {l['nome']}</div>
  <span class="selo">{l['rotulo']} · {l['nome']}</span>
  <h1>{l['titulo']}</h1>
  <p>{l['capa']}</p>
 </div>
</section>
<section class="bloco">
 <div class="wrap colunas">
  <div>
   <div class="cabeca revela" style="margin-bottom:28px"><span class="selo">O que a linha oferece</span><h2>Do pedido à prateleira.</h2></div>
   <div class="itens">{itens}</div>
   <div class="cabeca revela" style="margin:64px 0 12px"><span class="selo">Perguntas frequentes</span></div>
   <div class="faq">{faq}</div>
  </div>
  <aside class="fixo">
   <h3>Cotação de {l['nome'].lower()}</h3>
   <p class="sub-form">Responda em 1 minuto. O consultor da linha retorna com preço, prazo e frete.</p>
   {formulario('elo-linha-' + l['slug'], linha=l['slug'], botao='Pedir cotação')}
  </aside>
 </div>
</section>
"""
    return (cabeca(f"{l['nome']} | ELO Gestão Comercial", l['capa'], "../") + topo("../") + corpo + rodape("../"))

OUT.joinpath("index.html").write_text(home(), encoding="utf-8")
for l in LINHAS:
    OUT.joinpath("linhas", f"{l['slug']}.html").write_text(pagina_linha(l), encoding="utf-8")
print("ok")
