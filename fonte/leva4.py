"""Recesso de fim de ano: 18/12/2026 a 03/01/2027 (retorno 04/01/2027)."""
RECESSO = {
 'N16-Recesso': dict(tema='escuro', eyebrow='Recesso de fim de ano', corpo="""
   <h1>Recesso de fim de <em>ano</em>.</h1>
   <div class="linha" style="grid-template-columns:repeat(2,1fr)"><div><b>18/12</b>início do recesso</div><div><b>04/01</b>retorno dos atendimentos</div></div>
   <p class="lead">A clínica não atenderá de <b>18 de dezembro de 2026 a 3 de janeiro de 2027</b>. Agende já a sua consulta para janeiro pelo site.</p>
   <div class="cta"><span class="k">AGENDE</span> dramichelethemis.com</div>"""),
 'S10-Recesso-amanha': dict(story=True, tema='claro', eyebrow='Recesso', corpo="""
   <h1>Nosso recesso começa <em>amanhã</em>.</h1>
   <p class="lead">Não atenderemos de <b>18/12 a 03/01</b>. Retorno dos atendimentos em <b>04/01</b>.</p>
   <div class="cta"><span class="k">AGENDE</span> dramichelethemis.com</div>"""),
 'S11-Boas-festas': dict(story=True, tema='escuro', eyebrow='Recesso', corpo="""
   <h1>Boas <em>festas</em>!</h1>
   <p class="lead">Estamos em recesso até <b>03/01</b>. Voltamos a atender em <b>04/01</b>.</p>"""),
 'S12-Voltamos-amanha': dict(story=True, tema='claro', eyebrow='Estamos de volta', corpo="""
   <h1>Voltamos <em>amanhã</em>!</h1>
   <p class="lead">Atendimentos a partir de <b>04/01/2027</b>. Agende a sua consulta.</p>
   <div class="cta"><span class="k">AGENDE</span> dramichelethemis.com</div>"""),
}
