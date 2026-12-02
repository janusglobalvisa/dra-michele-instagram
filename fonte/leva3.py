"""Leva 3 — corpos estranhos retirados (fotos só do objeto, sem dados de pacientes; EXIF removido)."""

def grade(fotos, cols=2, tam=330):
    imgs = ''.join(f'<img src="../../fotos/ce/{f}.jpg" style="width:{tam}px;height:{tam}px;object-fit:cover;border-radius:22px">' for f in fotos)
    return f'<div style="display:grid;grid-template-columns:repeat({cols},{tam}px);gap:20px;margin:10px 0 34px">{imgs}</div>'

F_CE = 'Sociedade Brasileira de Pediatria; ABORL-CCF; AAO-HNS.'

LEVA3 = {
 'M13-CE-capa': dict(tema='escuro', eyebrow='Otorrino pediátrica', contador='1 / 6', corpo="""
   <h1 style="font-size:84px">O que já retiramos do nariz e do ouvido de <em>crianças</em>.</h1>""" +
   grade(['feijao', 'micanga-verde', 'dado', 'semente-vermelha', 'inseto-3', 'micanga-rosa'], cols=3, tam=250) +
   """<p class="lead" style="margin-top:0">Objetos reais, retirados no consultório <b>→</b></p>"""),
 'M13-CE-2': dict(tema='claro', eyebrow='Otorrino pediátrica', contador='2 / 6', corpo="""
   <h2>Grãos e <em>sementes</em></h2>""" + grade(['feijao', 'semente-vermelha', 'grao-1', 'semente']) +
   """<p class="lead" style="margin-top:0;font-size:32px">Grãos <b>incham com a umidade</b> e ficam mais difíceis de retirar com o tempo.</p>"""),
 'M13-CE-3': dict(tema='claro', eyebrow='Otorrino pediátrica', contador='3 / 6', corpo="""
   <h2>Miçangas, contas e <em>pérolas</em></h2>""" + grade(['micanga-verde', 'micanga-rosa', 'perola', 'conta-vermelha']) +
   """<p class="lead" style="margin-top:0;font-size:32px">Peças redondas e lisas <b>escorregam para dentro</b> quando se tenta pegar.</p>"""),
 'M13-CE-4': dict(tema='claro', eyebrow='Otorrino pediátrica', contador='4 / 6', corpo="""
   <h2>Peças de brinquedo e <em>bijuteria</em></h2>""" + grade(['dado', 'bijuteria', 'peca-preta', 'bolinha-laranja']) +
   """<p class="lead" style="margin-top:0;font-size:32px">Brinquedos com <b>peças pequenas</b> só com supervisão e na idade indicada.</p>"""),
 'M13-CE-5': dict(tema='escuro', eyebrow='Otorrino pediátrica', contador='5 / 6', fonte=F_CE, corpo="""
   <h2>Insetos no <em>ouvido</em></h2>""" + grade(['inseto-3', 'inseto-4']) + """
   <ul class="pontos"><li><b>Não coloque</b> cotonete, pinça ou outros objetos no ouvido.</li>
   <li><b>Procure o otorrino</b> para a retirada segura.</li></ul>"""),
 'M13-CE-6': dict(tema='escuro', eyebrow='Otorrino pediátrica', contador='6 / 6', fonte=F_CE, corpo="""
   <h2>Suspeitou? <em>Não tente retirar.</em></h2>
   <ul class="pontos">
    <li><b>Pinça e cotonete</b> podem empurrar o objeto mais para dentro e machucar.</li>
    <li><b>Secreção com mau cheiro</b> saindo de uma narina só pode ser sinal de objeto esquecido.</li>
    <li><b>Bateria de botão</b> no nariz ou no ouvido é <b>emergência</b>: pronto-socorro imediatamente.</li>
    <li><b>Falta de ar ou engasgo</b>: emergência.</li></ul>
   <div class="cta"><span class="k">AGENDA</span> comente para receber o link</div>"""),

 'M14-Camera-capa': dict(tema='escuro', eyebrow='Otorrino pediátrica', contador='1 / 4', corpo="""
   <img src="../../fotos/ce/endo-3.jpg" style="width:520px;height:520px;object-fit:cover;border-radius:50%;margin:0 0 40px;box-shadow:0 0 0 10px rgba(231,184,207,.25)">
   <h1 style="font-size:84px">Como o otorrino <em>encontra</em> o que ficou lá dentro?</h1>"""),
 'M14-Camera-2': dict(tema='claro', eyebrow='Exame com câmera', contador='2 / 4', corpo="""
   <h2>Com uma câmera, o otorrino <em>enxerga</em> o objeto</h2>""" + grade(['endo-1', 'endo-2', 'endo-3'], cols=3, tam=290) +
   """<p class="lead" style="margin-top:0;font-size:32px">Imagens reais de exames: um grão, uma conta azul e uma pérola, <b>escondidos entre as paredes</b> do nariz ou do ouvido.</p>"""),
 'M14-Camera-3': dict(tema='claro', eyebrow='Exame com câmera', contador='3 / 4', corpo="""
   <h2>Depois, a retirada com <em>segurança</em></h2>""" + grade(['micanga-azul', 'larva-grao', 'algodao', 'inseto-5']) +
   """<p class="lead" style="margin-top:0;font-size:32px">Com visão direta e instrumentos adequados — <b>sem empurrar o objeto</b> para dentro.</p>"""),
 'M14-Camera-4': dict(tema='escuro', eyebrow='Exame com câmera', contador='4 / 4', fonte=F_CE, corpo="""
   <h2>Por que não tentar <em>em casa</em>?</h2>
   <ul class="pontos">
    <li>Sem enxergar, <b>pinça e cotonete</b> costumam empurrar o objeto mais para dentro.</li>
    <li>A criança se mexe: <b>risco de machucar</b> o canal do ouvido, o tímpano ou o nariz.</li>
    <li>Objetos podem estar <b>nos dois lados</b> ou ser mais de um.</li>
    <li><b>Bateria de botão, falta de ar ou engasgo</b>: pronto-socorro imediatamente.</li></ul>
   <div class="cta"><span class="k">AGENDA</span> comente para receber o link</div>"""),

 'M15-Inseto-capa': dict(tema='escuro', eyebrow='Ouvido', contador='1 / 5', corpo="""
   <img src="../../fotos/ce/endo-inseto-1.jpg" style="width:520px;height:520px;object-fit:cover;border-radius:50%;margin:0 0 40px;box-shadow:0 0 0 10px rgba(231,184,207,.25)">
   <h1 style="font-size:88px">Inseto no ouvido: o que <em>fazer</em>?</h1>"""),
 'M15-Inseto-2': dict(tema='claro', eyebrow='Ouvido', contador='2 / 5', corpo="""
   <h2>O que o exame <em>mostra</em></h2>""" + grade(['endo-inseto-2', 'endo-inseto-3']) +
   """<p class="lead" style="margin-top:0;font-size:32px">Imagem real de exame com câmera: um inseto <b>preso no canal do ouvido</b>, bem perto do tímpano.</p>"""),
 'M15-Inseto-3': dict(tema='claro', eyebrow='Ouvido', contador='3 / 5', corpo="""
   <h2>E o que foi <em>retirado</em></h2>
   <img src="../../fotos/ce/besouro-regua.jpg" style="width:560px;height:560px;object-fit:cover;border-radius:22px;margin:6px 0 34px">
   <p class="lead" style="margin-top:0;font-size:32px">Um besouro de cerca de <b>1 cm</b> — retirado inteiro, com visão direta e instrumentos adequados.</p>"""),
 'M15-Inseto-4': dict(tema='claro', eyebrow='Ouvido', contador='4 / 5', corpo="""
   <h2>Baratas, besouros e até <em>carrapatos</em></h2>""" + grade(['inseto-3', 'carrapato', 'inseto-4', 'besouro-regua']) +
   """<p class="lead" style="margin-top:0;font-size:32px">Acontece mais à noite, durante o sono — e em <b>crianças e adultos</b>.</p>"""),
 'M15-Inseto-5': dict(tema='escuro', eyebrow='Ouvido', contador='5 / 5', fonte='AAO-HNS — Foreign Bodies of the Ear (informação ao paciente); ABORL-CCF; Sociedade Brasileira de Pediatria.', corpo="""
   <h2>O que <em>fazer</em></h2>
   <ul class="pontos">
    <li><b>Mantenha a calma</b> e não coloque cotonete, pinça ou o dedo no ouvido.</li>
    <li><b>Não pingue nada</b> sem orientação médica.</li>
    <li><b>Procure o otorrino</b> ou um pronto-atendimento o quanto antes.</li>
    <li><b>Dor forte, sangramento ou tontura</b>: atendimento imediato.</li></ul>
   <div class="cta"><span class="k">OUVIDO</span> comente para receber o link</div>"""),

 'M16-Brinco': dict(tema='claro', eyebrow='Otorrino pediátrica', fonte='Sociedade Brasileira de Pediatria; ABORL-CCF; AAO-HNS.', corpo="""
   <span class="selo">Caso real</span>
   <h1 style="font-size:80px">Um brinco dentro do <em>ouvido</em>.</h1>
   <div style="display:flex;gap:40px;align-items:center;margin:34px 0 10px">
    <img src="../../fotos/ce/brinco.jpg" style="width:440px;height:440px;object-fit:cover;border-radius:24px">
    <ul class="pontos" style="flex:1"><li><b>Menina, 4 anos</b></li><li><b>Ouvido direito</b></li><li>Retirado no consultório, com visão direta</li></ul></div>
   <p class="lead" style="margin-top:20px;font-size:32px">Brincos, tarraxas e bijuterias pequenas <b>ficam longe do alcance</b> das crianças. Suspeitou? <b>Não tente retirar.</b></p>"""),
}
