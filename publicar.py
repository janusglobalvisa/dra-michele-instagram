"""Publica o próximo item pendente da fila no Instagram @clinicacoscportoseguro.

  python3 publicar.py --checar          # só valida acesso e cota, não publica
  python3 publicar.py --tipo feed       # próximo post de feed (imagem ou carrossel)
  python3 publicar.py --tipo reel       # próximo Reel
  python3 publicar.py --tipo story      # próximo Story
  python3 publicar.py --hoje            # tudo o que está "pendente" com data de hoje (America/Sao_Paulo)

O token NÃO fica neste repositório: o ambiente "COSC Dra Michele Themis" injeta a credencial
nas chamadas para graph.facebook.com. Para rodar em outro lugar, defina IG_TOKEN.
As mídias precisam estar num endereço público (repositório público no GitHub, branch main).
"""
import json, os, sys, time, urllib.parse, urllib.request, urllib.error
from datetime import datetime, timezone

FILA = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fila.json')
TOKEN = os.environ.get('IG_TOKEN', 'proxy-injected')


def carregar():
    with open(FILA, encoding='utf-8') as f:
        return json.load(f)


def salvar(fila):
    with open(FILA, 'w', encoding='utf-8') as f:
        json.dump(fila, f, ensure_ascii=False, indent=2)
        f.write('\n')


def api(fila, metodo, caminho, params=None):
    url = f"https://graph.facebook.com/{fila['config']['graph_version']}/{caminho}"
    dados = urllib.parse.urlencode(params or {}).encode()
    if metodo == 'GET' and params:
        url, dados = url + '?' + dados.decode(), None
    req = urllib.request.Request(url, data=dados if metodo == 'POST' else None, method=metodo,
                                 headers={'Authorization': f'Bearer {TOKEN}'})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        raise RuntimeError(f'{metodo} {caminho} -> HTTP {e.code}: {e.read().decode()[:500]}')


def esperar(fila, cid, tentativas=30):
    for _ in range(tentativas):
        st = api(fila, 'GET', cid, {'fields': 'status_code,status'})
        if st.get('status_code') == 'FINISHED':
            return
        if st.get('status_code') in ('ERROR', 'EXPIRED'):
            raise RuntimeError(f'Container {cid} falhou: {st}')
        time.sleep(5)
    raise RuntimeError(f'Container {cid} não ficou pronto a tempo')


def url_publica(url):
    """Recusa só quando o endereço comprovadamente não existe (ex.: repositório ainda privado)."""
    try:
        with urllib.request.urlopen(urllib.request.Request(url, method='HEAD'), timeout=30):
            return
    except urllib.error.HTTPError as e:
        if e.code == 404:
            raise RuntimeError(f'Mídia não está pública (404): {url} — o repositório está público e no main?')
    except Exception:
        pass  # rede desta sessão pode não alcançar o host; o Instagram valida de novo


def _chave(txt):
    return ' '.join((txt or '').split())[:90]


def sincronizar(fila):
    """Marca como publicado o que já está no Instagram (compara o início da legenda).
    Deixa o sistema correto mesmo quando a fila.json não pôde ser salva no GitHub."""
    ig = fila['config']['ig_user_id']
    midias = api(fila, 'GET', f'{ig}/media', {'fields': 'caption,permalink,timestamp', 'limit': 50}).get('data', [])
    vistos = {_chave(m.get('caption')): m for m in midias if m.get('caption')}
    n = 0
    for p in fila['posts']:
        if p['tipo'] != 'story' and p['status'] in ('pendente', 'erro') and _chave(p['legenda']) in vistos:
            m = vistos[_chave(p['legenda'])]
            p['status'], p['erro'], p['permalink'] = 'publicado', None, m.get('permalink')
            p['publicado_em'] = m.get('timestamp')
            n += 1
            # o Story de chamada do mesmo dia saiu junto
            for t in fila['posts']:
                if t['tipo'] == 'story' and t['id'].startswith('t-') and t.get('data') == p.get('data') and t['status'] == 'pendente':
                    t['status'], t['publicado_em'] = 'publicado', m.get('timestamp')
    if n:
        print(f'SINCRONIZADO: {n} item(ns) já estavam no Instagram e foram marcados como publicados.')
    return n


def publicar(fila, post):
    cfg, ig = fila['config'], fila['config']['ig_user_id']
    if post.get('tipo') != 'story':
        recentes = api(fila, 'GET', f'{ig}/media', {'fields': 'caption,permalink', 'limit': 25}).get('data', [])
        for m in recentes:
            if _chave(m.get('caption')) == _chave(post['legenda']):
                print(f"JÁ PUBLICADO (não repete): {post['id']}")
                return m.get('permalink')
    tipo = post.get('tipo')
    leg = post['legenda']
    if tipo in ('feed', 'carrossel') and ('{CONTATO}' in leg or ('Fonte:' in leg and 'Conteúdo informativo' not in leg)):
        raise RuntimeError('Legenda incompleta (contato ou aviso "Conteúdo informativo" ausente em post de saúde).')
    if tipo == 'reel':
        url = cfg['video_base_url'] + post['imagens'][0]
        url_publica(url)
        cid = api(fila, 'POST', f'{ig}/media', {'media_type': 'REELS', 'share_to_feed': 'true',
                                                'video_url': url, 'caption': post['legenda']})['id']
        esperar(fila, cid, tentativas=72)
    elif tipo == 'story':
        url = cfg['story_base_url'] + post['imagens'][0]
        url_publica(url)
        cid = api(fila, 'POST', f'{ig}/media', {'media_type': 'STORIES', 'image_url': url})['id']
        esperar(fila, cid)
    else:
        urls = [cfg['image_base_url'] + i for i in post['imagens']]
        for u in urls:
            url_publica(u)
        if len(urls) == 1:
            cid = api(fila, 'POST', f'{ig}/media', {'image_url': urls[0], 'caption': post['legenda']})['id']
        else:
            filhos = []
            for u in urls:
                fid = api(fila, 'POST', f'{ig}/media', {'image_url': u, 'is_carousel_item': 'true'})['id']
                esperar(fila, fid)
                filhos.append(fid)
            cid = api(fila, 'POST', f'{ig}/media', {'media_type': 'CAROUSEL', 'children': ','.join(filhos),
                                                    'caption': post['legenda']})['id']
        esperar(fila, cid)
    mid = api(fila, 'POST', f'{ig}/media_publish', {'creation_id': cid})['id']
    return api(fila, 'GET', mid, {'fields': 'permalink'}).get('permalink')


def hoje(fila):
    from zoneinfo import ZoneInfo
    dia = datetime.now(ZoneInfo('America/Sao_Paulo')).date().isoformat()
    sincronizar(fila)
    salvar(fila)
    ordem = {'feed': 0, 'carrossel': 0, 'reel': 1, 'story': 2}
    do_dia = sorted([p for p in fila['posts'] if p.get('data') == dia], key=lambda p: ordem[p['tipo']])
    erros = 0
    for p in do_dia:
        if p['status'] != 'pendente':
            print(f"IGNORADO: {p['id']} está \"{p['status']}\" (só \"pendente\" é publicado)")
            continue
        try:
            p['permalink'] = publicar(fila, p)
            p['status'], p['erro'] = 'publicado', None
            p['publicado_em'] = datetime.now(timezone.utc).isoformat(timespec='seconds')
            print(f"PUBLICADO: {p['id']} -> {p['permalink']}")
        except Exception as e:
            p['status'], p['erro'] = 'erro', str(e)[:800]
            print(f"ERRO: {p['id']}: {e}")
            erros += 1
        salvar(fila)
    if not do_dia:
        print(f'NADA_HOJE: nenhum item com data {dia}.')
    atrasados = [p['id'] for p in fila['posts'] if p.get('data') and p['data'] < dia and p['status'] in ('pendente', 'erro')]
    if atrasados:
        print('ATRASADOS (não publicados automaticamente):', ', '.join(atrasados))
    futuros = sorted({p['data'] for p in fila['posts'] if p.get('data') and p['data'] > dia and p['status'] == 'pendente'})
    print(f"AGENDA: {len(futuros)} dias com publicação pendente; último: {futuros[-1] if futuros else '—'}")
    rasc = [p['id'] for p in fila['posts'] if p['status'] == 'rascunho']
    if rasc:
        print(f'RASCUNHOS aguardando aprovação: {len(rasc)}')
    if erros:
        sys.exit(1)


def main():
    fila = carregar()
    if '--hoje' in sys.argv:
        return hoje(fila)
    ig = fila['config']['ig_user_id']
    if '--checar' in sys.argv:
        print(api(fila, 'GET', ig, {'fields': 'username,media_count,followers_count'}))
        print(api(fila, 'GET', f'{ig}/content_publishing_limit', {'fields': 'quota_usage,config'}))
        return
    tipo = sys.argv[sys.argv.index('--tipo') + 1] if '--tipo' in sys.argv else 'feed'
    grupos = {'feed': ('feed', 'carrossel'), 'reel': ('reel',), 'story': ('story',)}[tipo]
    pendentes = [p for p in fila['posts'] if p['status'] == 'pendente' and p.get('tipo') in grupos]
    if not pendentes:
        print(f'FILA_VAZIA: nenhum item "{tipo}" pendente.')
        return
    post = pendentes[0]
    try:
        post['permalink'] = publicar(fila, post)
        post['status'], post['erro'] = 'publicado', None
        post['publicado_em'] = datetime.now(timezone.utc).isoformat(timespec='seconds')
        print(f"PUBLICADO: {post['id']} -> {post['permalink']}")
    except Exception as e:
        post['status'], post['erro'] = 'erro', str(e)[:800]
        print(f"ERRO: {post['id']}: {e}")
        salvar(fila)
        sys.exit(1)
    salvar(fila)
    print(f'Restam {len(pendentes) - 1} itens "{tipo}" pendentes.')


if __name__ == '__main__':
    main()
