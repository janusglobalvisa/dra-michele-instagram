"""Leva 3 — corpos estranhos retirados (fotos só do objeto, sem dados de pacientes; EXIF removido)."""

def grade(fotos, cols=2, tam=330):
    imgs = ''.join(f'<img src="../../fotos/ce/{f}.jpg" style="width:{tam}px;height:{tam}px;object-fit:cover;border-radius:22px">' for f in fotos)
    return f'<div style="display:grid;grid-template-columns:repeat({cols},{tam}px);gap:20px;margin:10px 0 34px">{imgs}</div>'

F_CE = 'Sociedade Brasileira de Pediatria; ABORL-CCF; AAO-HNS.'

LEVA3 = {
 'M13-CE-capa': dict(tema='escuro', eyebrow='Otorrino pediátrica', contador='1 / 6', corpo="""
   <h1 style="font-size:84px">O que já retiramos do nariz e do ouvido de <em>crianças</em>.</h1>""" +
   grade(['feijao', 'micanga-verde', 'dado', 'semente-vermelha', 'inseto-1', 'micanga-rosa'], cols=3, tam=250) +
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
   <h2>Insetos no <em>ouvido</em></h2>""" + grade(['inseto-1', 'inseto-2']) + """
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
}
