"""Gera o HTML animado dos Reels a partir de um roteiro simples (gancho, lista, frase final, palavra-chave).

Uso: python3 reels.py [ID ...]   -> fonte/html/<ID>.html e fonte/html/reels.json (duração e marcações de som)
Depois: node motor/rec.js html/<ID>.html <quadros> <dur> && bash motor/encode.sh <quadros> <dur> ../reels/<ID>.mp4 "<cues>"
"""
import json, os, sys
import pecas
from leva2 import REELS2

AQUI = os.path.dirname(os.path.abspath(__file__))


def roteiro(spec):
    """Calcula os tempos de cada cena."""
    t = {'gancho': (0.2, 3.4)}
    n = len(spec['itens'])
    if n:
        ini = 3.8
        itens = [ini + 0.8 + k * 1.8 for k in range(n)]
        fim_lista = itens[-1] + 2.4
        t['lista'] = (ini, fim_lista)
        t['itens'] = itens
        f0 = fim_lista + 0.4
    else:
        t['itens'] = []
        f0 = 3.8
    t['final'] = (f0, f0 + 3.4)
    t['cta'] = f0 + 3.8
    t['dur'] = round(t['cta'] + 4.2)
    t['cues'] = [round(x, 1) for x in t['itens']] + [round(t['cta'], 1)]
    return t


def html(rid, spec):
    t = roteiro(spec)
    itens = ''.join(f'<li class="it">{i}</li>' for i in spec['itens'])
    lista = (f'<div class="cena" id="c2"><h2 style="font-size:76px">{spec["titulo"]}</h2><ul class="pontos">{itens}</ul></div>'
             if spec['itens'] else '')
    chave = (f'<div class="cta" style="justify-content:center"><span class="k">{spec["chave"]}</span> comente para receber o link</div>'
             if spec['chave'] else '')
    fonte = f'<div class="fonte">Fonte: {spec["fonte"]}</div>' if spec['fonte'] else ''
    lst = f"show(c2,{t['lista'][0]},{t['lista'][1]},t);" if spec['itens'] else ''
    its = json.dumps(t['itens'])
    return f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">{pecas.FONTES}<style>{pecas.CSS}
body{{height:1920px}} .cena{{position:absolute;left:88px;right:88px;top:560px;opacity:0}}
.it{{opacity:0}} ul.pontos li{{font-size:40px;padding:30px 0 30px 50px}} ul.pontos li::before{{top:48px}}
</style></head><body class="escuro story"><img class="montanha" src="../../marca/montanha-branco.svg">
<div class="moldura"><header><img src="../../marca/logo-branco.svg"><div class="eyebrow">Otorrinolaringologia</div></header><main></main>
{fonte}<footer><span>Dra. Michele Themis · Otorrinolaringologista</span><span class="crm">{pecas.CRM}</span></footer></div>
<div class="cena" id="c1"><h1 style="font-size:124px">{spec['gancho']}</h1></div>
{lista}
<div class="cena" id="c3"><h1 style="font-size:100px">{spec['final']}</h1></div>
<div class="cena centro" id="c4" style="display:flex;flex-direction:column;top:520px"><img class="logo-grande" src="../../marca/logo-branco.svg" style="width:640px">
<h2 style="font-size:80px">Agende sua <em>consulta</em>.</h2><p class="lead" style="margin-top:0">dramichelethemis.com · Porto Seguro · BA</p>{chave}</div>
<script>
const E=x=>1-Math.pow(1-Math.min(Math.max(x,0),1),3);
function show(el,a,b,t){{const i=E((t-a)/.6),o=b?E((t-b)/.5):0;el.style.opacity=i*(1-o);el.style.transform=`translateY(${{(1-i)*40-o*30}}px)`}}
const ITS={its};
function render(t){{show(c1,{t['gancho'][0]},{t['gancho'][1]},t);{lst}
document.querySelectorAll('.it').forEach((el,k)=>show(el,ITS[k],0,t));
show(c3,{t['final'][0]},{t['final'][1]},t);show(c4,{t['cta']},0,t);
document.querySelector('.montanha').style.transform=`translateX(${{-t*4}}px)`}}
render(0);
</script></body></html>''', t


if __name__ == '__main__':
    ids = sys.argv[1:] or list(REELS2)
    info = {}
    for rid in ids:
        h, t = html(rid, REELS2[rid])
        open(os.path.join(AQUI, 'html', rid + '.html'), 'w', encoding='utf-8').write(h)
        info[rid] = {'dur': t['dur'], 'cues': ' '.join(str(c) for c in t['cues'])}
    json.dump(info, open(os.path.join(AQUI, 'html', 'reels.json'), 'w'), indent=1)
    print(json.dumps(info, indent=1))
