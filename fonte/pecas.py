"""Gera o HTML de cada peça (feed 1080x1350, stories 1080x1920) da Dra. Michele Themis.

Uso: python3 pecas.py            -> cria fonte/html/*.html
     node render.js              -> fotografa tudo em posts/ e stories/
"""
import json, os

AQUI = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(AQUI, 'html')
CRM = 'CRM-BA 23.184 · RQE 10.209'

CSS = """
*{box-sizing:border-box;margin:0;padding:0}
:root{--ameixa:#A04275;--vinho:#3B1530;--perola:#FBF7F4;--rose:#F2E4EA;--rose2:#E7B8CF;--texto:#3B1530;--suave:#6E5664}
body{width:1080px;height:1350px;overflow:hidden;font-family:Jost,sans-serif;background:var(--perola);color:var(--texto);position:relative}
body.story{height:1920px}
body.escuro{background:radial-gradient(120% 90% at 85% 0%,#5A2148 0%,var(--vinho) 55%,#2C0F24 100%);color:#FBF1F5;--texto:#FBF1F5;--suave:#D9C1CD}
.moldura{position:absolute;inset:0;padding:84px 88px 0;display:flex;flex-direction:column}
.story .moldura{padding-top:190px}
header{display:flex;justify-content:space-between;align-items:center}
header img{height:132px}
.eyebrow{font-size:21px;letter-spacing:.32em;text-transform:uppercase;color:var(--ameixa);font-weight:500;text-align:right;max-width:520px;line-height:1.5}
.escuro .eyebrow{color:var(--rose2)}
main{flex:1;display:flex;flex-direction:column;justify-content:center;padding-bottom:40px;position:relative;z-index:2}
h1{font-family:'Cormorant Garamond',serif;font-weight:500;font-size:100px;line-height:1.02;letter-spacing:-.01em}
h1 em{font-style:italic;color:var(--ameixa)}
.escuro h1 em{color:var(--rose2)}
h2{font-family:'Cormorant Garamond',serif;font-weight:500;font-size:68px;line-height:1.08;margin-bottom:34px}
h2 em{font-style:italic;color:var(--ameixa)} .escuro h2 em{color:var(--rose2)}
.lead{font-size:36px;line-height:1.45;font-weight:300;margin-top:44px;max-width:860px;color:var(--suave)}
.lead b{font-weight:500;color:var(--texto)}
.fio{width:120px;height:2px;background:var(--ameixa);margin:44px 0 0}
.escuro .fio{background:var(--rose2)}
ol{list-style:none;counter-reset:n}
ol li{counter-increment:n;display:grid;grid-template-columns:96px 1fr;gap:8px;padding:30px 0;border-top:1px solid rgba(160,66,117,.25);font-size:34px;line-height:1.38;font-weight:300}
.escuro ol li{border-color:rgba(231,184,207,.25)}
ol li::before{content:counter(n);font-family:'Cormorant Garamond',serif;font-size:76px;line-height:.8;color:var(--ameixa);font-style:italic}
.escuro ol li::before{color:var(--rose2)}
ol[start="3"]{counter-reset:n 2} ol[start="5"]{counter-reset:n 4}
ol li b{font-weight:500;display:block;font-size:40px;margin-bottom:6px}
ul.pontos{list-style:none} ul.pontos li{padding:22px 0 22px 44px;position:relative;font-size:33px;line-height:1.4;font-weight:300;border-top:1px solid rgba(160,66,117,.25)}
.escuro ul.pontos li{border-color:rgba(231,184,207,.25)}
ul.pontos li::before{content:"";position:absolute;left:0;top:38px;width:16px;height:16px;border-radius:50%;background:var(--ameixa)}
.escuro ul.pontos li::before{background:var(--rose2)}
ul.pontos li b{font-weight:500}
.selo{display:inline-block;font-size:24px;letter-spacing:.3em;text-transform:uppercase;font-weight:500;padding:16px 30px;border:2px solid currentColor;border-radius:999px;color:var(--ameixa);margin-bottom:40px;align-self:flex-start}
.escuro .selo{color:var(--rose2)}
.selo.cheio{background:var(--ameixa);color:#fff;border-color:var(--ameixa)}
.cta{margin-top:50px;display:flex;align-items:center;gap:26px;font-size:30px;font-weight:400}
.cta span.k{background:var(--ameixa);color:#fff;padding:18px 34px;border-radius:999px;letter-spacing:.18em;font-weight:500;font-size:28px}
.escuro .cta span.k{background:var(--rose2);color:var(--vinho)}
.linha{display:grid;grid-template-columns:repeat(3,1fr);gap:22px;margin-top:56px}
.linha div{border-top:2px solid var(--rose2);padding-top:22px;font-size:28px;line-height:1.35;font-weight:300}
.linha div b{display:block;font-family:'Cormorant Garamond',serif;font-size:62px;font-weight:500;font-style:italic;color:var(--rose2);line-height:1;margin-bottom:10px}
.nota{margin-top:36px;font-size:28px;font-style:italic;font-weight:300;color:var(--suave)}
.montanha{position:absolute;left:-40px;right:-40px;bottom:150px;width:1160px;opacity:.07;z-index:1}
.escuro .montanha{opacity:.09}
.story .montanha{bottom:420px}
.fonte{position:relative;z-index:2;font-size:19px;line-height:1.45;color:var(--suave);padding-bottom:22px;font-weight:300;max-width:900px}
footer{position:relative;z-index:2;display:flex;justify-content:space-between;align-items:center;border-top:1px solid rgba(160,66,117,.35);padding:26px 0 40px;font-size:18px;letter-spacing:.1em;white-space:nowrap;gap:20px;text-transform:uppercase;font-weight:500}
.escuro footer{border-color:rgba(231,184,207,.35)}
footer .crm{color:var(--ameixa)} .escuro footer .crm{color:var(--rose2)}
.story footer{padding-bottom:230px}
.contador{position:absolute;right:88px;bottom:250px;z-index:3;font-size:22px;letter-spacing:.25em;color:var(--suave)}
.centro{align-items:center;text-align:center}.centro .lead{margin-left:auto;margin-right:auto}
.foto{position:absolute;left:0;right:0;top:0;background-size:cover;z-index:0}
.foto::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(44,15,36,.92) 0%,rgba(44,15,36,.55) 16%,rgba(44,15,36,0) 32%,rgba(44,15,36,0) 62%,#2C0F24 100%)}
.comfoto{background:#2C0F24}.comfoto main{justify-content:flex-end;padding-bottom:30px}.comfoto .montanha{display:none}
.comfoto h1{font-size:92px}.comfoto .lead{margin-top:30px}
.previa{display:block;width:780px;margin:0 auto;border-radius:28px;box-shadow:0 30px 80px rgba(59,21,48,.35)}
.logo-grande{width:560px;margin:0 auto 70px}
"""

FONTES = ('<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;1,500'
          '&family=Jost:wght@300;400;500&display=swap" rel="stylesheet">')


def pagina(corpo, tema='claro', eyebrow='', fonte='', story=False, contador='', logo=True, foto=None):
    cor = 'branco' if tema == 'escuro' else 'ameixa'
    cls = ('escuro ' if tema == 'escuro' else '') + ('story' if story else '')
    cab = f'<header><img src="../../marca/logo-{cor}.svg"><div class="eyebrow">{eyebrow}</div></header>' if logo else \
          f'<header><span></span><div class="eyebrow">{eyebrow}</div></header>'
    fnt = f'<div class="fonte">Fonte: {fonte}</div>' if fonte else ''
    cont = f'<div class="contador">{contador}</div>' if contador else ''
    fot = ''
    if foto:
        arq, alt, pos, tam = (list(foto) + ['cover'])[:4]
        fot = (f'<div class="foto" style="height:{alt}px;background-image:url(../../fotos/{arq});'
               f'background-position:{pos};background-size:{tam}"></div>')
        cls += ' comfoto'
    return (f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">{FONTES}<style>{CSS}</style></head>'
            f'<body class="{cls}">{fot}<img class="montanha" src="../../marca/montanha-{cor}.svg"><div class="moldura">{cab}'
            f'<main>{corpo}</main>{fnt}<footer><span>Dra. Michele Themis · Otorrinolaringologista</span>'
            f'<span class="crm">{CRM}</span></footer></div>{cont}</body></html>')


F_SONO = 'American Academy of Pediatrics — Diagnóstico e manejo da apneia obstrutiva do sono na infância (2012); ABORL-CCF.'
F_AMIG = 'AAO-HNS — Diretriz de Tonsilectomia em Crianças (2019); ABORL-CCF.'

PECAS = {
 # ---------------- FEED ----------------
 'M10-Ouvir-respirar': dict(tema='escuro', eyebrow='Otorrinolaringologia<br>Porto Seguro · BA', corpo="""
   <h1>Ouvir, respirar e falar <em>bem</em> em todas as fases da vida.</h1>
   <div class="fio"></div>
   <p class="lead">Cuidado especializado em ouvido, nariz e garganta — de bebês a adultos — com atenção especial à <b>otorrino pediátrica</b> e à <b>cirurgia</b>.</p>
   <p class="nota">Para Porto Seguro e todo o extremo sul da Bahia.</p>"""),

 'M01-Apresentacao': dict(tema='escuro', eyebrow='Otorrinolaringologia<br>Porto Seguro · BA', foto=('dra-michele-consultorio.jpg', 940, '42% 62%', '175%'), corpo="""
   <h1>Prazer, sou a Dra. Michele <em>Themis</em>.</h1>
   <p class="lead">Otorrinolaringologista, com dedicação especial à <b>otorrino pediátrica</b> e à <b>cirurgia</b>. Cuidando de ouvido, nariz e garganta de crianças e adultos no extremo sul da Bahia.</p>"""),

 'M11-Formacao': dict(tema='escuro', eyebrow='Formação contínua', foto=('dra-michele-consultorio.jpg', 730, 'center 0%', '100%'), corpo="""
   <h1>Atualização <em>constante</em>.</h1>
   <p class="lead">Cada certificado representa horas de estudo em congressos e cursos, <b>no Brasil e no exterior</b> — para um cuidado baseado nas evidências mais atuais.</p>"""),

 'M12-Curriculo-capa': dict(tema='escuro', eyebrow='Formação e trajetória', contador='1 / 4', foto=('dra-michele-consultorio.jpg', 940, '50% 58%', '150%'), corpo="""
   <h1>Formação, <em>trajetória</em> e atualização.</h1>
   <p class="lead">Conheça a formação da Dra. Michele Themis <b>→</b></p>"""),
 'M12-Curriculo-2': dict(tema='claro', eyebrow='Formação e trajetória', contador='2 / 4', corpo="""
   <h2>Formação</h2>
   <ul class="pontos">
    <li><b>Medicina</b><br>UNIFESP – Escola Paulista de Medicina</li>
    <li><b>Otorrinolaringologia</b><br>UNIFESP – Escola Paulista de Medicina</li>
    <li><b>Título de Especialista em Otorrinolaringologia</b><br>ABORL-CCF</li></ul>"""),
 'M12-Curriculo-3': dict(tema='claro', eyebrow='Formação e trajetória', contador='3 / 4', corpo="""
   <h2><em>Especializações</em></h2>
   <ul class="pontos">
    <li><b>Otorrinolaringologia Infantil</b><br>UNIFESP – Escola Paulista de Medicina</li>
    <li><b>Rinologia e Cirurgia Estética Facial</b><br>Santa Casa de São Paulo (FCMSCSP)</li>
    <li><b>Rinologia e Cirurgia Endoscópica Nasossinusal</b><br>Universidade de Graz – Áustria</li>
    <li><b>Pós-graduação em Cirurgia Plástica Facial</b><br>Instituto Jurado</li></ul>"""),
 'M12-Curriculo-4': dict(tema='escuro', eyebrow='Formação e trajetória', contador='4 / 4', corpo="""
   <h2>Sociedades <em>científicas</em></h2>
   <ul class="pontos" style="font-size:30px">
    <li>Associação Brasileira de Otorrinolaringologia e Cirurgia Cérvico-Facial (ABORL-CCF)</li>
    <li>Academia Brasileira de Otorrino Pediátrica</li>
    <li>IAPO – Interamerican Association of Pediatric Otorhinolaryngology (membro efetivo)</li>
    <li>IFFPSS – International Federation of Facial Plastic Surgery Societies</li>
    <li>Academia Brasileira de Cirurgia Plástica da Face (membro efetivo)</li></ul>"""),

 'M02-Ronco-capa': dict(tema='claro', eyebrow='Otorrino pediátrica', contador='1 / 5', corpo="""
   <span class="selo">Sono infantil</span>
   <h1>Ronco na infância <em>não</em> é normal.</h1>
   <p class="lead">6 sinais de que o sono do seu filho merece uma avaliação <b>→</b></p>"""),
 'M02-Ronco-2': dict(tema='claro', eyebrow='Otorrino pediátrica', contador='2 / 5', corpo="""
   <h2>Durante a <em>noite</em></h2>
   <ol><li><div><b>Ronco frequente</b>Três ou mais noites por semana.</div></li>
   <li><div><b>Pausas ou engasgos</b>A respiração para por alguns segundos e volta com um ronco forte.</div></li></ol>"""),
 'M02-Ronco-3': dict(tema='claro', eyebrow='Otorrino pediátrica', contador='3 / 5', corpo="""
   <h2>Durante a <em>noite</em></h2>
   <ol start="3"><li><div><b>Boca aberta</b>Respira pela boca dormindo — e, muitas vezes, também acordado.</div></li>
   <li><div><b>Sono agitado</b>Muda de posição o tempo todo, dorme com o pescoço esticado ou sentado.</div></li></ol>"""),
 'M02-Ronco-4': dict(tema='claro', eyebrow='Otorrino pediátrica', contador='4 / 5', corpo="""
   <h2>E também de <em>dia</em></h2>
   <ol start="5"><li><div><b>Xixi na cama</b>Volta a acontecer depois que a criança já tinha desfraldado.</div></li>
   <li><div><b>Cansaço e desatenção</b>Sonolência, irritabilidade, agitação ou dificuldade de atenção na escola.</div></li></ol>"""),
 'M02-Ronco-5': dict(tema='escuro', eyebrow='Otorrino pediátrica', contador='5 / 5', fonte=F_SONO, corpo="""
   <h2>Uma causa comum: amígdalas e adenoide <em>aumentadas</em>.</h2>
   <p class="lead">O diagnóstico é feito pelo otorrinolaringologista. Tratar cedo protege o <b>sono</b>, o <b>crescimento</b> e o <b>aprendizado</b>.</p>
   <div class="cta"><span class="k">SONO</span> comente para receber o link de agendamento</div>"""),

 'M03-Mito-cotonete': dict(tema='escuro', eyebrow='Mito ou verdade', fonte='AAO-HNS — Diretriz de Cerúmen / Cera de Ouvido (2017); ABORL-CCF.', corpo="""
   <span class="selo cheio">Mito</span>
   <h1>“Cotonete <em>limpa</em> o ouvido.”</h1>
   <p class="lead">A cera é uma proteção natural e sai sozinha. O cotonete <b>empurra a cera para dentro</b>, pode formar tampão e até ferir o canal ou o tímpano.</p>
   <p class="nota">Limpe só a parte de fora, com a toalha, depois do banho.</p>"""),

 'M04-Ouvido-de-nadador': dict(tema='claro', eyebrow='Verão no extremo sul', fonte='AAO-HNS — Diretriz de Otite Externa Aguda (2014).', corpo="""
   <h1>Praia, piscina e o ouvido de <em>nadador</em>.</h1>
   <p class="lead" style="margin-bottom:40px">A água que fica no ouvido favorece a otite externa — muito comum nesta época.</p>
   <ul class="pontos">
    <li><b>Seque a parte de fora</b> com a toalha e incline a cabeça para a água escorrer.</li>
    <li><b>Nada de cotonete</b> ou objetos dentro do ouvido.</li>
    <li><b>Dor ao tocar a orelha, coceira ou secreção?</b> Procure o otorrino e não pingue remédios por conta própria.</li></ul>"""),

 'M05-Teste-da-orelhinha': dict(tema='escuro', eyebrow='Recém-nascidos', fonte='Lei Federal 12.303/2010; Ministério da Saúde — Diretrizes de Atenção da Triagem Auditiva Neonatal (2012).', corpo="""
   <h1>Teste da orelhinha: até o <em>1º mês</em> de vida.</h1>
   <p class="lead">É <b>obrigatório e gratuito</b> em todo o Brasil. Identificar cedo uma perda auditiva protege o desenvolvimento da fala e da linguagem.</p>
   <div class="linha"><div><b>1 mês</b>triagem auditiva</div><div><b>3 meses</b>diagnóstico, se necessário</div><div><b>6 meses</b>início do tratamento</div></div>"""),

 'M06-Amigdalas-capa': dict(tema='claro', eyebrow='Cirurgia pediátrica', contador='1 / 4', corpo="""
   <span class="selo">Amígdalas e adenoide</span>
   <h1>Quando a <em>cirurgia</em> é indicada?</h1>
   <p class="lead">O que dizem as diretrizes — e por que a decisão é sempre individual <b>→</b></p>"""),
 'M06-Amigdalas-2': dict(tema='claro', eyebrow='Cirurgia pediátrica', contador='2 / 4', corpo="""
   <h2>O que <em>são</em></h2>
   <p class="lead" style="margin-top:0">As <b>amígdalas</b> (no fundo da garganta) e a <b>adenoide</b> (atrás do nariz) fazem parte das defesas do organismo.</p>
   <p class="lead">Elas aumentam naturalmente na infância — e <b>nem sempre precisam ser retiradas</b>.</p>"""),
 'M06-Amigdalas-3': dict(tema='claro', eyebrow='Cirurgia pediátrica', contador='3 / 4', fonte=F_AMIG, corpo="""
   <h2>Principais <em>indicações</em></h2>
   <ol><li><div><b>Distúrbio respiratório do sono</b>Ronco com pausas, apneia, respiração pela boca.</div></li>
   <li><div><b>Amigdalites de repetição</b>7 ou mais episódios em 1 ano, 5 ou mais por ano em 2 anos, ou 3 ou mais por ano em 3 anos.</div></li></ol>"""),
 'M06-Amigdalas-4': dict(tema='escuro', eyebrow='Cirurgia pediátrica', contador='4 / 4', fonte=F_AMIG, corpo="""
   <h2>Uma decisão <em>individual</em></h2>
   <p class="lead" style="margin-top:0">Ela é tomada após consulta, exame e, quando necessário, exame do sono.</p>
   <p class="lead">É uma das cirurgias mais realizadas na infância — com preparo, cuidado e acompanhamento em cada etapa.</p>
   <div class="cta"><span class="k">CIRURGIA</span> comente para tirar dúvidas e agendar</div>"""),

 'M07-Rinite': dict(tema='escuro', eyebrow='Rinite alérgica', fonte='IV Consenso Brasileiro sobre Rinites — ASBAI, ABORL-CCF e SBP (2017).', corpo="""
   <h1>Nariz entupido o ano <em>todo</em>?</h1>
   <ul class="pontos" style="margin-top:50px">
    <li><b>Lavagem nasal com soro fisiológico</b> ajuda a limpar e aliviar.</li>
    <li><b>Menos ácaros:</b> capas no colchão, roupa de cama lavada com frequência, menos tapetes e pelúcias no quarto.</li>
    <li><b>Descongestionante nasal de farmácia:</b> o uso prolongado pode piorar a obstrução (efeito rebote).</li>
    <li><b>Sintomas persistentes</b> merecem avaliação — o tratamento é individual.</li></ul>"""),

 'M08-Dor-de-ouvido': dict(tema='claro', eyebrow='Otorrino pediátrica', fonte='American Academy of Pediatrics — Diretriz de Otite Média Aguda (2013); Sociedade Brasileira de Pediatria.', corpo="""
   <h1>Dor de ouvido na criança: quando <em>procurar</em> o otorrino?</h1>
   <ul class="pontos" style="margin-top:46px">
    <li>Febre alta ou dor intensa</li>
    <li>Secreção saindo do ouvido</li>
    <li>Dor que não melhora em 48 horas</li>
    <li>Vermelhidão ou inchaço atrás da orelha</li>
    <li>Bebês com menos de 6 meses</li></ul>
   <p class="nota">Não pingue nada no ouvido sem orientação médica.</p>"""),

 'M09-Clinica': dict(tema='escuro', eyebrow='', logo=False, corpo="""
   <div class="centro" style="display:flex;flex-direction:column">
   <img class="logo-grande" src="../../marca/logo-branco.svg">
   <h2 style="font-size:76px">Cuidado especializado, <em>perto</em> de você.</h2>
   <p class="lead" style="margin-top:10px">Para pacientes de Porto Seguro, Arraial d'Ajuda, Trancoso, Santa Cruz Cabrália, Eunápolis e de todo o extremo sul da Bahia.</p>
   <p class="nota" style="margin-top:26px;font-style:normal">Av. Raimundo Costa Sampaio, 92 · Centro · Porto Seguro – BA<br>WhatsApp (73) 98874-0491 · Tel. (73) 98861-2201</p>
   <div class="cta" style="justify-content:center"><span class="k">AGENDE</span> dramichelethemis.com</div></div>"""),

 # ---------------- STORIES ----------------
 'S04-Prazer': dict(story=True, tema='escuro', eyebrow='Prazer!', foto=('dra-michele-consultorio.jpg', 1560, '45% 60%', 'auto 190%'), corpo="""
   <h1>Dra. Michele <em>Themis</em></h1>
   <p class="lead">Otorrinolaringologista em Porto Seguro · crianças e adultos.</p>"""),
 'S01-Ronco': dict(story=True, tema='claro', eyebrow='Sono infantil', corpo="""
   <span class="selo">Sono infantil</span>
   <h1>Seu filho <em>ronca</em>?</h1>
   <p class="lead">Veja os 6 sinais de que o sono dele merece uma avaliação com o otorrino.</p>
   <div class="cta"><span class="k">NO FEED</span> post completo no perfil</div>"""),
 'S02-Agende': dict(story=True, tema='escuro', eyebrow='Agendamento', corpo="""
   <h1>Agende sua <em>consulta</em>.</h1>
   <p class="lead">Otorrinolaringologia para crianças e adultos em Porto Seguro.</p>
   <ul class="pontos" style="margin-top:60px">
    <li><b>Site</b> · dramichelethemis.com</li>
    <li><b>WhatsApp</b> · (73) 98874-0491</li>
    <li><b>Telefone</b> · (73) 98861-2201</li></ul>"""),
 'S05-Onde-estamos': dict(story=True, tema='claro', eyebrow='Onde estamos', corpo="""
   <h1>Clínica Otorrinolaringológica <em>Santa Catharina</em></h1>
   <p class="lead">Av. Raimundo Costa Sampaio, 92<br>(antiga Rua do Cais) · Centro<br>Porto Seguro – BA</p>
   <p class="nota">Em frente à fila de entrada de carros da balsa.</p>
   <div class="cta"><span class="k">AGENDE</span> dramichelethemis.com</div>"""),
 'S03-Orelhinha': dict(story=True, tema='claro', eyebrow='Você sabia?', fonte='Lei Federal 12.303/2010.', corpo="""
   <h1>O teste da orelhinha é <em>obrigatório</em> e gratuito.</h1>
   <p class="lead">O ideal é fazer até o 1º mês de vida. Seu bebê já fez?</p>"""),
}

from leva2 import LEVA2  # noqa: E402
from leva3 import LEVA3  # noqa: E402
from leva4 import RECESSO  # noqa: E402
PECAS.update(LEVA2)
PECAS.update(LEVA3)
PECAS.update(RECESSO)


def teasers():
    """Story automático de chamada para cada post de feed (1ª imagem) e cada Reel (capa)."""
    import glob, re
    raiz = os.path.dirname(AQUI)
    out = {}
    for i, f in enumerate(sorted(glob.glob(os.path.join(raiz, 'posts', '*.jpg')))):
        base = os.path.basename(f)[:-4]
        if re.search(r'-[2-9]$', base):
            continue
        out['T-' + base] = dict(story=True, tema='escuro' if i % 2 else 'claro', eyebrow='Novo no feed',
                                corpo=f'<img class="previa" src="../../posts/{base}.jpg">'
                                      '<div class="cta" style="justify-content:center"><span class="k">NOVO POST</span> veja no perfil</div>')
    for f in sorted(glob.glob(os.path.join(raiz, 'reels', 'capas', '*.jpg'))):
        base = os.path.basename(f)[:-4]
        out['T-' + base] = dict(story=True, tema='claro', eyebrow='Novo reel',
                                corpo=f'<img class="previa" src="../../reels/capas/{base}.jpg" style="width:600px">'
                                      '<div class="cta" style="justify-content:center"><span class="k">NOVO REEL</span> assista no perfil</div>')
    return out


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    PECAS.update(teasers())
    lista = []
    for nome, p in PECAS.items():
        p = dict(p)
        corpo = p.pop('corpo')
        open(os.path.join(OUT, nome + '.html'), 'w', encoding='utf-8').write(pagina(corpo, **p))
        lista.append({'nome': nome, 'story': p.get('story', False)})
    json.dump(lista, open(os.path.join(OUT, 'lista.json'), 'w'))
    print(len(lista), 'peças geradas')
