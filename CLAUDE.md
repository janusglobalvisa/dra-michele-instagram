# Instagram da Dra. Michele Themis — instruções para o Claude

Responda sempre em português do Brasil, de forma didática: um passo de cada vez, com o caminho exato dos menus.

Clínica Otorrinolaringológica Santa Catharina ("COSC") · Instagram @clinicacoscportoseguro
Rua do Cais, 92 (em frente à fila de entrada de carros da balsa), Centro, Porto Seguro – BA.
Agendamento: ligação e WhatsApp (73) 98874-0491 · www.dramichelethemis.com.
Dra. Michele Themis · Otorrinolaringologista · CRM-BA 23.184 · RQE 10.209 (UF a confirmar).

## O que existe
- `GUIA.md` — identidade visual, regras do CFM (Res. 2.336/2023), rotina semanal, roteiro de respostas e pendências. Leia antes de criar qualquer peça.
- `fila.json` — fila de publicação (feed, carrossel, reel, story) com legendas; status `rascunho` até a aprovação.
  Contatos já preenchidos nas legendas (`config.contato_agendamento`). Currículo na seção 7 do `GUIA.md`.
- `marca/` — logo em vetor (ameixa e branco) e a montanha do logo.
- `fonte/pecas.py` (textos e layout) → `node fonte/render.js` gera `posts/` (1080×1350) e `stories/` (1080×1920).
- `publicar.py` — publica o próximo pendente: `python3 publicar.py --tipo feed|reel|story` ou `--checar`.
  Token injetado pelo proxy (ambiente "COSC Dra Michele Themis", host graph.facebook.com). IG id 17841460703217260.
- `responder.py` — respostas automáticas a comentários com palavra-chave (público + direct), `--teste` não envia.
  Perguntas sem palavra-chave só são listadas para a clínica. Nada de comentários/leads gravado no repositório.
- Reels: HTML com `render(t)` em `fonte/html/`, gravado com `fonte/motor/rec.js` e montado com `fonte/motor/encode.sh` → `reels/`.

## Regras essenciais
- Toda peça: nome, especialidade, CRM e RQE; conteúdo de saúde sempre com fonte de sociedade médica/diretriz.
- Nada de "a melhor", promessa de resultado, preço, sorteio, antes/depois ou depoimento de paciente.
- Legenda termina com "Conteúdo informativo; não substitui a consulta médica." e uma palavra-chave para comentar.
- Nunca gravar dados de pacientes ou leads neste repositório.
- O repositório precisa ser PÚBLICO (o Instagram busca as mídias em raw.githubusercontent.com/…/main/).
  Por isso: nada de dados de pacientes, leads, preços ou tokens aqui.
