# Instagram da Dra. Michele Themis — instruções para o Claude

Responda sempre em português do Brasil, de forma didática: um passo de cada vez, com o caminho exato dos menus.

Santa Catharina Clínica Otorrinolaringológica · Porto Seguro – BA.
Dra. Michele Themis · Otorrinolaringologista · CRM-BA 23.184 · RQE 10.209 (UF a confirmar).

## O que existe
- `GUIA.md` — identidade visual, regras do CFM (Res. 2.336/2023), rotina semanal, roteiro de respostas e pendências. Leia antes de criar qualquer peça.
- `fila.json` — fila de publicação (feed, carrossel, reel, story) com legendas; status `rascunho` até a aprovação.
  `{CONTATO}` nas legendas = link/telefone de agendamento (`config.contato_agendamento`); nunca publicar com ele vazio.
- `marca/` — logo em vetor (ameixa e branco) e a montanha do logo.
- `fonte/pecas.py` (textos e layout) → `node fonte/render.js` gera `posts/` (1080×1350) e `stories/` (1080×1920).
- Reels: HTML com `render(t)` em `fonte/html/`, gravado com `fonte/motor/rec.js` e montado com `fonte/motor/encode.sh` → `reels/`.

## Regras essenciais
- Toda peça: nome, especialidade, CRM e RQE; conteúdo de saúde sempre com fonte de sociedade médica/diretriz.
- Nada de "a melhor", promessa de resultado, preço, sorteio, antes/depois ou depoimento de paciente.
- Legenda termina com "Conteúdo informativo; não substitui a consulta médica." e uma palavra-chave para comentar.
- Nunca gravar dados de pacientes ou leads neste repositório.
- Este repositório é PRIVADO: a API do Instagram não consegue buscar imagens dele por URL.
  Antes de automatizar a publicação, definir uma hospedagem pública para as mídias.
