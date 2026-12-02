"""Monta a fila com data de publicação (dez/2026–jan/2027): legendas da leva 2 + datas de todos os itens.

Uso: python3 fonte/calendario.py   (lê e regrava fila.json; itens novos entram como "rascunho")
"""
import json, os
from leva2 import REELS2

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILA = os.path.join(RAIZ, 'fila.json')
AVISO = 'Conteúdo informativo; não substitui a consulta médica.'
ASS = ('\n\nDra. Michele Themis · Otorrinolaringologista · CRM-BA 23.184 · RQE 10.209\n'
       'Clínica Otorrinolaringológica Santa Catharina\n📍 Rua do Cais, 92 – em frente à fila de entrada de carros da balsa · Centro · Porto Seguro/BA\n📲 Informações e agendamentos: ligação e WhatsApp (73) 98874-0491\n🔗 Agendamentos também pelo link: www.dramichelethemis.com')
BASE_TAGS = '\n.\n.\n#otorrino #otorrinolaringologia #portoseguro #portosegurobahia #extremosuldabahia '


def legenda(texto, fonte, tags):
    f = f'\n\nFonte: {fonte}' if fonte else ''
    return texto + f + '\n' + AVISO + ASS + BASE_TAGS + tags


NOVOS = {
 'n01-natal-seguro': ('feed', ['N01-Natal-seguro.jpg'],
  "Natal chegando, brinquedos novos em casa — e atenção redobrada com os pequenos. 🎁\n\n"
  "• Peças pequenas, contas e grãos podem ir parar no nariz ou no ouvido das crianças\n"
  "• Bateria de botão (de controles, brinquedos e relógios) engolida ou colocada no nariz ou ouvido é EMERGÊNCIA: vá direto ao pronto-socorro\n"
  "• Não tente retirar o objeto sozinho: ele pode ir mais para dentro\n"
  "• Secreção com mau cheiro saindo de uma narina só pode ser sinal de objeto esquecido no nariz\n\n"
  "Compartilhe com quem tem crianças em casa. Comente AGENDA para receber o link de agendamento.",
  'Sociedade Brasileira de Pediatria — alertas sobre ingestão de baterias de botão; ABORL-CCF.', '#natal #segurancainfantil #maternidade #otorrinopediatrico'),
 'n02-aviao': ('feed', ['N02-Aviao.jpg'],
  "Vai viajar de avião nas férias? ✈️ A mudança de pressão na descida é a principal causa de dor de ouvido no voo.\n\n"
  "→ Bebês: ofereça peito, mamadeira ou chupeta na decolagem e, principalmente, na descida\n"
  "→ Crianças maiores e adultos: engolir, bocejar e beber água ajudam a equilibrar a pressão\n"
  "→ Fique acordado durante a descida\n"
  "→ Gripe forte, otite ou cirurgia recente no ouvido? Converse com o otorrino antes de voar\n\n"
  "Salve para a viagem! Comente OUVIDO para tirar dúvidas.",
  'AAO-HNS — Ears and Altitude (barotrauma); American Academy of Pediatrics — HealthyChildren.org.', '#ferias #viagemcomcriancas #ouvido #barotrauma'),
 'n03-voz-nas-festas': ('feed', ['N03-Voz-nas-festas.jpg'],
  "Confraternizações, música alta, conversa animada… e no dia seguinte a voz some? 🎶\n\n"
  "• Beba água ao longo do dia\n• Não dispute com a música alta: aproxime-se em vez de gritar\n"
  "• Álcool e cigarro ressecam e irritam as pregas vocais\n• Rouquidão por mais de 4 semanas merece avaliação com o otorrino\n\n"
  "Comente VOZ com a sua dúvida.",
  'AAO-HNS — Clinical Practice Guideline: Hoarseness (Dysphonia) (2018); ABORL-CCF.', '#voz #rouquidao #saudevocal #canto'),
 'n04-feliz-natal': ('feed', ['N04-Feliz-Natal.jpg'],
  "Feliz Natal! 🎄\n\nQue a sua família tenha muitos motivos para ouvir, respirar e sorrir junta.\n\n"
  "Com carinho, Dra. Michele Themis e equipe da Clínica Otorrinolaringológica Santa Catharina.", '', '#feliznatal #natal2026'),
 'n05-som-alto': ('feed', ['N05-Som-alto.jpg'],
  "Fone o dia todo, festa com caixa de som potente… até quando o ouvido aguenta? 🎧\n\n"
  "• Fones: volume baixo — se quem está ao lado escuta, está alto demais\n• Faça pausas e limite o tempo de exposição\n"
  "• Em festas e shows, fique longe das caixas de som\n• Zumbido ou ouvido abafado depois do barulho é sinal de alerta\n\n"
  "A perda auditiva por ruído é permanente, mas pode ser prevenida. Comente OUVIDO para tirar dúvidas.",
  'Organização Mundial da Saúde — iniciativa Make Listening Safe.', '#saudeauditiva #fonedeouvido #zumbido'),
 'n06-fogos': ('feed', ['N06-Fogos.jpg'],
  "Réveillon em Porto Seguro é sinônimo de queima de fogos — e o ouvido merece cuidado. 🎆\n\n"
  "• Assista de longe: o estouro perto do ouvido pode causar lesão\n• Bebês e crianças: use protetor auricular do tipo abafador\n"
  "• Perda de audição súbita, zumbido ou ouvido abafado que não passa: procure atendimento com urgência\n\n"
  "Compartilhe com quem vai passar a virada com crianças. Comente OUVIDO para tirar dúvidas.",
  'OMS — Make Listening Safe; AAO-HNS — Clinical Practice Guideline: Sudden Hearing Loss (2019).', '#reveillon #reveillonportoseguro #fogos #saudeauditiva'),
 'n07-feliz-2027': ('feed', ['N07-Feliz-2027.jpg'],
  "Feliz 2027! ✨\n\nQue o novo ano traga saúde, boas notícias e muitas risadas para ouvir.\n\n"
  "Obrigada pela confiança em 2026. Dra. Michele Themis e equipe.", '', '#anonovo #feliz2027'),
 'n08-janeiro-branco': ('feed', ['N08-Janeiro-Branco.jpg'],
  "Janeiro Branco: mês de cuidar da saúde mental. 🤍\n\nO zumbido pode atrapalhar o sono e a concentração e vir acompanhado de ansiedade. "
  "A boa notícia: zumbido tem tratamento — e cuidar das emoções faz parte dele.\n\n"
  "Procure avaliação logo se o zumbido for em um ouvido só, pulsátil ou vier com perda de audição. Barulho, estresse e noites mal dormidas podem piorar o sintoma.\n\n"
  "Comente ZUMBIDO para tirar dúvidas.",
  'AAO-HNS — Clinical Practice Guideline: Tinnitus (2014); campanha Janeiro Branco.', '#janeirobranco #zumbido #saudemental'),
 'n09-mergulho': ('feed', ['N09-Mergulho.jpg'],
  "Recifes, piscinas naturais, mergulho… o verão no extremo sul da Bahia é um convite. 🐠 Mas o ouvido sente a pressão da água.\n\n"
  "→ Equalize cedo e com suavidade, antes de sentir dor\n→ Doeu? Pare, suba um pouco e tente de novo. Nunca force\n"
  "→ Gripado ou com o nariz entupido? Não mergulhe\n→ Dor forte, tontura ou sangramento depois do mergulho: procure atendimento\n\n"
  "Salve para o próximo passeio! Comente OUVIDO para tirar dúvidas.",
  'Divers Alert Network (DAN); AAO-HNS — Ears and Altitude (barotrauma).', '#mergulho #recifedefora #veraobahia #barotrauma'),
 'n10-sinusite': ('feed', ['N10-Sinusite.jpg'],
  "Resfriado ou sinusite? 🤧\n\n• O resfriado costuma melhorar em até 10 dias\n"
  "• Suspeite de sinusite bacteriana se os sintomas passam de 10 dias ou pioram depois de terem melhorado\n"
  "• Antibiótico só com indicação médica: a maioria dos casos é viral\n\nComente NARIZ com a sua dúvida.",
  'EPOS 2020 — European Position Paper on Rhinosinusitis; AAO-HNS — Clinical Practice Guideline: Adult Sinusitis (2015).', '#sinusite #resfriado #nariz'),
 'n11-sangramento-nasal': ('feed', ['N11-Sangramento-nasal.jpg'],
  "Sangramento no nariz: o que fazer? 🩸\n\n1. Sente e incline a cabeça para a FRENTE (nunca para trás)\n"
  "2. Aperte a parte mole do nariz por 10 a 15 minutos, sem soltar para olhar\n"
  "3. Não parou em 20 minutos, é muito intenso ou aconteceu depois de uma pancada? Procure atendimento\n\n"
  "Sangramentos frequentes merecem avaliação com o otorrino. Salve este post! Comente NARIZ para agendar.",
  'AAO-HNS — Clinical Practice Guideline: Nosebleed (Epistaxis) (2020).', '#sangramentonasal #epistaxe #primeirossocorros'),
 'n12-teste-da-linguinha': ('feed', ['N12-Teste-da-linguinha.jpg'],
  "Teste da linguinha 👶\n\nA avaliação do frênulo da língua é obrigatória nas maternidades do Brasil (Lei 13.002/2014).\n\n"
  "• Dificuldade para mamar, estalos durante a mamada ou dor no peito da mãe podem ser sinais\n"
  "• Nem todo frênulo curto precisa de cirurgia: a decisão é individual\n\nComente LINGUINHA para tirar dúvidas.",
  'Lei Federal 13.002/2014; Ministério da Saúde — nota técnica sobre avaliação do frênulo lingual em recém-nascidos (2018).', '#testedalinguinha #amamentacao #recemnascido #maternidade'),
 'n13-audicao-no-idoso': ('feed', ['N13-Audicao-no-idoso.jpg'],
  "Perda auditiva no idoso não é “coisa da idade”. 👂\n\n• Pedir para repetir, aumentar a TV e evitar conversas em grupo são sinais comuns\n"
  "• Tratar a perda auditiva melhora a comunicação e a qualidade de vida\n"
  "• Perda auditiva sem tratamento está entre os fatores de risco modificáveis para demência\n\n"
  "Marque alguém que precisa ver isso. Comente OUVIDO para agendar.",
  'OMS — World Report on Hearing (2021); Comissão Lancet sobre prevenção da demência (2020).', '#saudeauditiva #terceiraidade #audicao'),
 'n14-tontura': ('feed', ['N14-Tontura.jpg'],
  "Nem toda tontura é labirintite. 🌀\n\nA causa mais comum de vertigem é a VPPB (vertigem posicional paroxística benigna): crises curtas ao deitar, levantar ou virar na cama. "
  "Ela tem tratamento com manobras feitas no consultório.\n\n"
  "⚠️ Tontura com fala enrolada, fraqueza, visão dupla ou dor de cabeça forte: vá ao pronto-socorro.\n\nComente TONTURA para tirar dúvidas.",
  'AAO-HNS — Clinical Practice Guideline: Benign Paroxysmal Positional Vertigo (2017).', '#tontura #labirintite #vertigem #vppb'),
 'n15-volta-as-aulas': ('feed', ['N15-Volta-as-aulas.jpg'],
  "Volta às aulas: desatenção na escola? Olhe também a audição. 🎒\n\n"
  "• Pedir para repetir, falar alto ou se distrair com facilidade podem ser sinais de perda auditiva — às vezes por otite com secreção, sem dor\n"
  "• Ronco e respiração pela boca atrapalham o sono e o aprendizado\n• Uma avaliação com o otorrino ajuda a esclarecer\n\n"
  "Comente AGENDA para receber o link de agendamento.",
  'Sociedade Brasileira de Pediatria; AAO-HNS — Clinical Practice Guideline: Otitis Media with Effusion (2016).', '#voltaasaulas #otorrinopediatrico #audicaoinfantil'),
}

LEGENDA_REEL = {
 'R02-Sinais-perda-auditiva': ("Como perceber perda auditiva? Bebê que não se assusta com barulhos, criança que não atende quando chamada, TV sempre alta, dificuldade para conversar em lugares barulhentos. Perda auditiva tem tratamento — quanto antes, melhor.\n\nComente OUVIDO e enviamos o link de agendamento.", '#saudeauditiva #perdaauditiva'),
 'R04-Aviao-com-criancas': ("Vai viajar de avião com crianças? Na descida: peito, mamadeira ou chupeta para o bebê; beber água, engolir e bocejar para os maiores; e fique acordado. Gripe forte ou otite? Fale com o otorrino antes.\n\nComente OUVIDO para tirar dúvidas.", '#ferias #viagemcomcriancas'),
 'R05-Feliz-Natal': ("Feliz Natal! 🎄 Que a sua família tenha muitos motivos para ouvir, respirar e sorrir junta.", '#feliznatal'),
 'R06-Fogos': ("Fogos hoje à noite? Assista de longe, use abafador nos ouvidos de bebês e crianças, e procure atendimento se ficar com zumbido ou ouvido abafado que não passa. Feliz 2027, com saúde!\n\nComente OUVIDO para tirar dúvidas.", '#reveillon #reveillonportoseguro'),
 'R07-Sangramento-nasal': ("Sangrou o nariz? Sente, incline a cabeça para a frente e aperte a parte mole do nariz por 10 a 15 minutos. Nunca incline para trás. Não parou em 20 minutos? Procure atendimento.\n\nComente NARIZ para agendar.", '#primeirossocorros #epistaxe'),
 'R08-Zumbido': ("Ouve um chiado que ninguém mais ouve? Procure avaliação se o zumbido for em um ouvido só, pulsar com o coração, vier com perda de audição ou tontura, ou atrapalhar o sono e o humor. Zumbido tem tratamento.\n\nComente ZUMBIDO para tirar dúvidas.", '#zumbido #janeirobranco'),
 'R09-Mergulho': ("Mergulho nos recifes de Porto Seguro? Equalize cedo e com suavidade; doeu, pare e suba um pouco; gripado, não mergulhe. Dor forte ou tontura depois: procure atendimento.\n\nComente OUVIDO para tirar dúvidas.", '#mergulho #veraobahia'),
 'R03-Mitos-do-ouvido': ("3 mitos sobre o ouvido: cotonete limpa, vela de ouvido remove a cera, pingar remédio por conta própria resolve a dor. A cera protege — dor ou ouvido tampado? Procure o otorrino.\n\nComente OUVIDO para tirar dúvidas.", '#cotonete #ceradeouvido #mitoouverdade'),
}

# data de publicação de cada item (feed seg/qua/sex · reel qui · stories)
DATAS = {
 'm01-apresentacao': '2026-12-01', 's04-prazer': '2026-12-01',
 'm12-curriculo': '2026-12-02', 'r01-boca-aberta': '2026-12-03', 'm02-ronco-infantil': '2026-12-04',
 'm04-ouvido-de-nadador': '2026-12-07', 's05-onde-estamos': '2026-12-08', 'm03-mito-cotonete': '2026-12-09',
 'r02-sinais-perda-auditiva': '2026-12-10', 'n01-natal-seguro': '2026-12-11',
 'm05-teste-da-orelhinha': '2026-12-14', 's02-agende': '2026-12-15', 'm06-amigdalas-adenoide': '2026-12-16',
 'r04-aviao-com-criancas': '2026-12-17', 'n02-aviao': '2026-12-18',
 'm11-formacao': '2026-12-21', 's06-bateria': '2026-12-22', 'n03-voz-nas-festas': '2026-12-23',
 'r05-feliz-natal': '2026-12-24', 'n04-feliz-natal': '2026-12-25',
 'n05-som-alto': '2026-12-28', 's07-abafador': '2026-12-29', 'n06-fogos': '2026-12-30',
 'r06-fogos': '2026-12-31', 'n07-feliz-2027': '2027-01-01',
 'n08-janeiro-branco': '2027-01-04', 's08-janeiro-branco': '2027-01-05', 'm07-rinite': '2027-01-06',
 'r07-sangramento-nasal': '2027-01-07', 'n09-mergulho': '2027-01-08',
 'm08-dor-de-ouvido': '2027-01-11', 's03-orelhinha': '2027-01-12', 'n10-sinusite': '2027-01-13',
 'r08-zumbido': '2027-01-14', 'm09-clinica': '2027-01-15',
 'n11-sangramento-nasal': '2027-01-18', 's09-repetir': '2027-01-19', 'n12-teste-da-linguinha': '2027-01-20',
 'r09-mergulho': '2027-01-21', 'm10-ouvir-respirar': '2027-01-22',
 'n13-audicao-no-idoso': '2027-01-25', 's01-ronco': '2027-01-26', 'n14-tontura': '2027-01-27',
 'r03-mitos-do-ouvido': '2027-01-28', 'n15-volta-as-aulas': '2027-01-29',
}


def item(id_, tipo, imgs, leg, status='rascunho'):
    return dict(id=id_, tipo=tipo, imagens=imgs, legenda=leg, status=status, publicado_em=None, permalink=None, erro=None)


if __name__ == '__main__':
    fila = json.load(open(FILA, encoding='utf-8'))
    ids = {p['id'] for p in fila['posts']}
    for k, (tipo, imgs, texto, fonte, tags) in NOVOS.items():
        if k not in ids:
            fila['posts'].append(item(k, tipo, imgs, legenda(texto, fonte, tags)))
    for rid, (texto, tags) in LEGENDA_REEL.items():
        k = rid.lower()
        if k not in ids:
            f = REELS2[rid]['fonte']
            fila['posts'].append(item(k, 'reel', [rid + '.mp4'], legenda(texto, f, tags)))
    for s in ('S06-Bateria', 'S07-Abafador', 'S08-Janeiro-Branco', 'S09-Repetir'):
        if s.lower() not in ids:
            fila['posts'].append(item(s.lower(), 'story', [s + '.jpg'], ''))
    # stories automáticos de chamada (T-*) no dia de cada post de feed e de cada reel
    por_id = {p['id']: p for p in fila['posts']}
    for k, d in list(DATAS.items()):
        p = por_id.get(k)
        if not p or p['tipo'] == 'story' or k in ('m01-apresentacao',):
            continue
        base = p['imagens'][0].rsplit('.', 1)[0]
        tid = 't-' + base.lower()
        if tid not in por_id:
            fila['posts'].append(item(tid, 'story', ['T-' + base + '.jpg'], '', status=p['status']))
        DATAS[tid] = d
    for p in fila['posts']:
        p['data'] = DATAS.get(p['id'])
    sem = [p['id'] for p in fila['posts'] if not p['data']]
    assert not sem, f'sem data: {sem}'
    fila['posts'].sort(key=lambda p: (p['data'], {'feed': 0, 'carrossel': 0, 'reel': 1, 'story': 2}[p['tipo']]))
    json.dump(fila, open(FILA, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    from collections import Counter
    print(Counter((p['tipo'], p['status']) for p in fila['posts']))
