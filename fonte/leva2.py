"""Leva 2 — dezembro/2026 e janeiro/2027 (datas comemorativas, verão, festas, Janeiro Branco)."""

LOGO_CENTRO = '<img class="logo-grande" src="../../marca/logo-{cor}.svg">'

LEVA2 = {
 'N01-Natal-seguro': dict(tema='claro', eyebrow='Natal seguro',
   fonte='Sociedade Brasileira de Pediatria — alertas sobre ingestão de baterias de botão; ABORL-CCF.', corpo="""
   <h1>Brinquedos novos, atenção <em>redobrada</em>.</h1>
   <ul class="pontos" style="margin-top:46px">
    <li><b>Peças pequenas</b>, contas e grãos podem ir parar no nariz ou no ouvido das crianças.</li>
    <li><b>Bateria de botão</b> (controles, brinquedos, relógios) engolida ou no nariz/ouvido é <b>emergência</b>: vá ao pronto-socorro.</li>
    <li><b>Não tente retirar sozinho</b>: o objeto pode ir mais para dentro.</li>
    <li><b>Secreção com mau cheiro</b> saindo de uma narina só pode ser sinal de objeto no nariz.</li></ul>"""),

 'N02-Aviao': dict(tema='escuro', eyebrow='Férias',
   fonte='AAO-HNS — Ears and Altitude (barotrauma); American Academy of Pediatrics — HealthyChildren.org.', corpo="""
   <h1>Viagem de avião sem dor de <em>ouvido</em>.</h1>
   <ul class="pontos" style="margin-top:46px">
    <li><b>Bebês:</b> ofereça peito, mamadeira ou chupeta na decolagem e, principalmente, na descida.</li>
    <li><b>Crianças maiores e adultos:</b> engolir, bocejar e beber água ajudam a equilibrar a pressão.</li>
    <li><b>Fique acordado</b> durante a descida.</li>
    <li><b>Gripe forte, otite ou cirurgia recente no ouvido?</b> Converse com o otorrino antes de voar.</li></ul>"""),

 'N03-Voz-nas-festas': dict(tema='claro', eyebrow='Cuidados com a voz',
   fonte='AAO-HNS — Diretriz de Rouquidão/Disfonia (2018); ABORL-CCF.', corpo="""
   <h1>Festas de fim de ano sem <em>rouquidão</em>.</h1>
   <ul class="pontos" style="margin-top:46px">
    <li><b>Beba água</b> ao longo do dia.</li>
    <li><b>Não dispute com a música alta:</b> aproxime-se em vez de gritar.</li>
    <li><b>Álcool e cigarro</b> ressecam e irritam as pregas vocais.</li>
    <li><b>Rouquidão por mais de 4 semanas</b> merece avaliação com o otorrino.</li></ul>"""),

 'N04-Feliz-Natal': dict(tema='escuro', eyebrow='', logo=False, corpo="""
   <div class="centro" style="display:flex;flex-direction:column">""" + LOGO_CENTRO.format(cor='branco') + """
   <h1 style="font-size:120px">Feliz <em>Natal</em>.</h1>
   <p class="lead">Que a sua família tenha muitos motivos para ouvir, respirar e sorrir junta.</p>
   <p class="nota">Dra. Michele Themis e equipe · Clínica Otorrinolaringológica Santa Catharina</p></div>"""),

 'N05-Som-alto': dict(tema='claro', eyebrow='Saúde auditiva',
   fonte='Organização Mundial da Saúde — iniciativa Make Listening Safe.', corpo="""
   <h1>Música alta: até quando o ouvido <em>aguenta</em>?</h1>
   <ul class="pontos" style="margin-top:46px">
    <li><b>Fones:</b> volume baixo. Se quem está ao lado escuta, está alto demais.</li>
    <li><b>Faça pausas</b> e limite o tempo de exposição.</li>
    <li><b>Em festas e shows,</b> fique longe das caixas de som.</li>
    <li><b>Zumbido ou ouvido abafado</b> depois do barulho é sinal de alerta.</li></ul>"""),

 'N06-Fogos': dict(tema='escuro', eyebrow='Réveillon',
   fonte='OMS — Make Listening Safe; AAO-HNS — Diretriz de Perda Auditiva Súbita (2019).', corpo="""
   <h1>Fogos de artifício e <em>audição</em>.</h1>
   <ul class="pontos" style="margin-top:46px">
    <li><b>Assista de longe:</b> o estouro perto do ouvido pode causar lesão.</li>
    <li><b>Bebês e crianças:</b> use protetor auricular do tipo abafador.</li>
    <li><b>Perda de audição súbita</b>, zumbido ou ouvido abafado que não passa: procure atendimento com urgência.</li></ul>"""),

 'N07-Feliz-2027': dict(tema='claro', eyebrow='', logo=False, corpo="""
   <div class="centro" style="display:flex;flex-direction:column">""" + LOGO_CENTRO.format(cor='ameixa') + """
   <h1 style="font-size:120px">Feliz <em>2027</em>!</h1>
   <p class="lead">Que o novo ano traga saúde, boas notícias e muitas risadas para ouvir.</p>
   <p class="nota">Dra. Michele Themis e equipe · Clínica Otorrinolaringológica Santa Catharina</p></div>"""),

 'N08-Janeiro-Branco': dict(tema='escuro', eyebrow='Janeiro Branco',
   fonte='AAO-HNS — Diretriz de Zumbido (2014); campanha Janeiro Branco.', corpo="""
   <h1>O zumbido também mexe com as <em>emoções</em>.</h1>
   <p class="lead">Ele pode atrapalhar o sono e a concentração e vir acompanhado de ansiedade. <b>Zumbido tem tratamento</b> — e cuidar da saúde emocional faz parte.</p>
   <ul class="pontos" style="margin-top:40px">
    <li><b>Em um ouvido só, pulsátil ou com perda de audição:</b> avalie logo.</li>
    <li><b>Barulho, estresse e noites mal dormidas</b> podem piorar o sintoma.</li></ul>"""),

 'N09-Mergulho': dict(tema='claro', eyebrow='Verão no extremo sul',
   fonte='Divers Alert Network (DAN); AAO-HNS — Ears and Altitude (barotrauma).', corpo="""
   <h1>Mergulho nos recifes sem dor de <em>ouvido</em>.</h1>
   <ul class="pontos" style="margin-top:46px">
    <li><b>Equalize cedo</b> e com suavidade, antes de sentir dor.</li>
    <li><b>Doeu?</b> Pare, suba um pouco e tente de novo. Nunca force.</li>
    <li><b>Gripado ou com o nariz entupido?</b> Não mergulhe.</li>
    <li><b>Dor forte, tontura ou sangramento</b> depois do mergulho: procure atendimento.</li></ul>"""),

 'N10-Sinusite': dict(tema='escuro', eyebrow='Nariz e seios da face',
   fonte='EPOS 2020 — European Position Paper on Rhinosinusitis; AAO-HNS — Diretriz de Rinossinusite em Adultos (2015).', corpo="""
   <h1>Resfriado ou <em>sinusite</em>?</h1>
   <ul class="pontos" style="margin-top:50px">
    <li><b>Resfriado</b> costuma melhorar em até 10 dias.</li>
    <li><b>Suspeite de sinusite bacteriana</b> se os sintomas passam de 10 dias ou pioram depois de terem melhorado.</li>
    <li><b>Antibiótico só com indicação médica:</b> a maioria dos casos é viral.</li></ul>"""),

 'N11-Sangramento-nasal': dict(tema='claro', eyebrow='Primeiros socorros',
   fonte='AAO-HNS — Diretriz de Epistaxe / Sangramento Nasal (2020).', corpo="""
   <h1>Sangramento no nariz: o que <em>fazer</em>.</h1>
   <ol style="margin-top:40px"><li><div><b>Sente e incline a cabeça para a frente</b>Nunca para trás.</div></li>
   <li><div><b>Aperte a parte mole do nariz</b>Por 10 a 15 minutos, sem soltar para olhar.</div></li>
   <li><div><b>Não parou em 20 minutos?</b>Muito intenso ou depois de pancada: procure atendimento.</div></li></ol>"""),

 'N12-Teste-da-linguinha': dict(tema='escuro', eyebrow='Recém-nascidos',
   fonte='Lei Federal 13.002/2014; Ministério da Saúde — nota técnica sobre avaliação do frênulo lingual em recém-nascidos (2018).', corpo="""
   <h1>Teste da <em>linguinha</em>.</h1>
   <p class="lead">A avaliação do frênulo da língua é <b>obrigatória</b> nas maternidades do Brasil.</p>
   <ul class="pontos" style="margin-top:40px">
    <li><b>Dificuldade para mamar</b>, estalos durante a mamada ou dor no peito da mãe podem ser sinais.</li>
    <li><b>Nem todo frênulo curto precisa de cirurgia:</b> a decisão é individual.</li></ul>"""),

 'N13-Audicao-no-idoso': dict(tema='claro', eyebrow='Saúde auditiva',
   fonte='OMS — Relatório Mundial sobre a Audição (2021); Comissão Lancet sobre prevenção da demência (2020).', corpo="""
   <h1>Perda auditiva no idoso não é “coisa da <em>idade</em>”.</h1>
   <ul class="pontos" style="margin-top:46px">
    <li><b>Pedir para repetir</b>, aumentar a TV e evitar conversas em grupo são sinais comuns.</li>
    <li><b>Tratar a perda auditiva</b> melhora a comunicação e a qualidade de vida.</li>
    <li><b>Perda auditiva sem tratamento</b> está entre os fatores de risco modificáveis para demência.</li></ul>"""),

 'N14-Tontura': dict(tema='escuro', eyebrow='Tontura e equilíbrio',
   fonte='AAO-HNS — Diretriz de Vertigem Posicional Paroxística Benigna (2017).', corpo="""
   <h1>Nem toda tontura é <em>labirintite</em>.</h1>
   <p class="lead">A causa mais comum de vertigem é a <b>VPPB</b>: crises curtas ao deitar, levantar ou virar na cama. Ela tem tratamento com manobras feitas no consultório.</p>
   <p class="nota" style="font-style:normal"><b>Tontura com fala enrolada, fraqueza, visão dupla ou dor de cabeça forte: vá ao pronto-socorro.</b></p>"""),

 'N15-Volta-as-aulas': dict(tema='claro', eyebrow='Volta às aulas',
   fonte='Sociedade Brasileira de Pediatria; AAO-HNS — Diretriz de Otite Média com Efusão (2016).', corpo="""
   <h1>Desatenção na escola? Olhe também a <em>audição</em>.</h1>
   <ul class="pontos" style="margin-top:46px">
    <li><b>Pedir para repetir</b>, falar alto ou se distrair fácil podem ser sinais de perda auditiva — às vezes por otite com secreção, sem dor.</li>
    <li><b>Ronco e respiração pela boca</b> atrapalham o sono e o aprendizado.</li>
    <li><b>Uma avaliação com o otorrino</b> ajuda a esclarecer.</li></ul>"""),

 # ---------- STORIES (terças) ----------
 'S06-Bateria': dict(story=True, tema='claro', eyebrow='Você sabia?', fonte='Sociedade Brasileira de Pediatria.', corpo="""
   <h1>Bateria de botão engolida é <em>emergência</em>.</h1>
   <p class="lead">Vá direto ao pronto-socorro. Não espere aparecer sintoma.</p>"""),
 'S07-Abafador': dict(story=True, tema='escuro', eyebrow='Réveillon', fonte='OMS — Make Listening Safe.', corpo="""
   <h1>Bebê na queima de fogos? Use <em>abafador</em>.</h1>
   <p class="lead">E assista de longe. Ouvido de criança é mais sensível ao barulho.</p>"""),
 'S08-Janeiro-Branco': dict(story=True, tema='claro', eyebrow='Janeiro Branco', corpo="""
   <h1>Cuidar da mente também é cuidar da <em>saúde</em>.</h1>
   <p class="lead">Zumbido, insônia e ansiedade costumam andar juntos — e têm tratamento.</p>"""),
 'S09-Repetir': dict(story=True, tema='escuro', eyebrow='Volta às aulas', corpo="""
   <h1>Seu filho pede para <em>repetir</em> o que você diz?</h1>
   <p class="lead">Pode ser hora de avaliar a audição.</p>
   <div class="cta"><span class="k">AGENDE</span> dramichelethemis.com</div>"""),
}

# Reels: gancho, título da lista, itens, frase final, palavra-chave, fonte
REELS2 = {
 'R02-Sinais-perda-auditiva': dict(gancho='Como perceber perda <em>auditiva</em>?', titulo='Fique atento a:', itens=[
    'Bebê que <b>não se assusta</b> com barulhos', 'Criança que <b>não atende</b> quando chamada',
    '<b>TV e celular</b> sempre no volume alto', '<b>Dificuldade para conversar</b> em lugares barulhentos'],
    final='Perda auditiva tem tratamento. Quanto antes, <em>melhor</em>.', chave='OUVIDO',
    fonte='OMS — Relatório Mundial sobre a Audição (2021); ABORL-CCF.'),
 'R04-Aviao-com-criancas': dict(gancho='Vai viajar de avião com <em>crianças</em>?', titulo='Na descida:', itens=[
    'Bebê: <b>peito, mamadeira ou chupeta</b>', 'Crianças maiores: <b>beber água, engolir, bocejar</b>',
    '<b>Fique acordado</b> durante a descida', 'Gripe forte ou otite? <b>Fale com o otorrino antes</b>'],
    final='Boas férias e boa <em>viagem</em>!', chave='OUVIDO',
    fonte='AAO-HNS — Ears and Altitude; American Academy of Pediatrics.'),
 'R05-Feliz-Natal': dict(gancho='Feliz <em>Natal</em>!', titulo='', itens=[],
    final='Que a sua família tenha muitos motivos para ouvir, respirar e <em>sorrir</em> junta.', chave='',
    fonte=''),
 'R06-Fogos': dict(gancho='Fogos hoje à <em>noite</em>?', titulo='Proteja os ouvidos:', itens=[
    '<b>Assista de longe</b>', 'Bebês e crianças: <b>abafador</b> nos ouvidos',
    'Zumbido ou ouvido abafado que não passa: <b>procure atendimento</b>'],
    final='Feliz 2027, com <em>saúde</em>!', chave='OUVIDO',
    fonte='OMS — Make Listening Safe; AAO-HNS — Perda Auditiva Súbita (2019).'),
 'R07-Sangramento-nasal': dict(gancho='Sangrou o <em>nariz</em>?', titulo='Faça assim:', itens=[
    'Sente e <b>incline a cabeça para a frente</b>', '<b>Aperte a parte mole</b> do nariz por 10 a 15 minutos',
    '<b>Nunca</b> incline a cabeça para trás', 'Não parou em 20 minutos? <b>Procure atendimento</b>'],
    final='Sangramentos frequentes merecem <em>avaliação</em>.', chave='NARIZ',
    fonte='AAO-HNS — Diretriz de Epistaxe (2020).'),
 'R08-Zumbido': dict(gancho='Ouve um chiado que ninguém mais <em>ouve</em>?', titulo='Procure avaliação se o zumbido:', itens=[
    'É <b>em um ouvido só</b>', '<b>Pulsa</b> junto com o coração',
    'Vem com <b>perda de audição ou tontura</b>', '<b>Atrapalha</b> o sono ou o humor'],
    final='Zumbido tem tratamento. Janeiro Branco: cuide também da <em>mente</em>.', chave='ZUMBIDO',
    fonte='AAO-HNS — Diretriz de Zumbido (2014).'),
 'R09-Mergulho': dict(gancho='Mergulho nos recifes de <em>Porto Seguro</em>?', titulo='Sem dor de ouvido:', itens=[
    '<b>Equalize cedo</b> e com suavidade', 'Doeu? <b>Pare, suba um pouco</b> e tente de novo',
    'Gripado ou nariz entupido? <b>Não mergulhe</b>', 'Dor forte ou tontura depois: <b>procure atendimento</b>'],
    final='Aproveite o verão com <em>segurança</em>.', chave='OUVIDO',
    fonte='Divers Alert Network (DAN); AAO-HNS — Ears and Altitude.'),
 'R03-Mitos-do-ouvido': dict(gancho='3 mitos sobre o <em>ouvido</em>', titulo='Não caia nessa:', itens=[
    'Mito: <b>cotonete</b> limpa o ouvido', 'Mito: <b>vela de ouvido</b> (cone) remove a cera',
    'Mito: <b>pingar remédio</b> por conta própria resolve a dor'],
    final='A cera protege. Dor ou ouvido tampado? Procure o <em>otorrino</em>.', chave='OUVIDO',
    fonte='AAO-HNS — Diretriz de Cerúmen (2017).'),
}
