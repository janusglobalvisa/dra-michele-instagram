"""Respostas automáticas a comentários com palavra-chave no Instagram @clinicacoscportoseguro.

  python3 responder.py --teste    # mostra o que faria, não envia nada
  python3 responder.py            # responde (comentário público + mensagem no direct)

Regras (GUIA.md, seção 5): comentários com palavra-chave (público + direct) e perguntas sobre valor/convênio/
horário (só resposta pública com WhatsApp e telefone, sem citar valores), dos últimos 7 dias, ainda sem resposta da clínica.
Textos fixos, sem diagnóstico, preço, prazo ou convênio. Nada sobre os comentários é gravado no repositório.
Comentários sem palavra-chave que pareçam perguntas são apenas listados (resumo) para a clínica responder.
"""
import json, re, sys, urllib.parse, urllib.request, urllib.error
from datetime import datetime, timedelta, timezone

API = 'https://graph.facebook.com/v23.0/'
IG = '17841460703217260'
PAGINA = '138046352925681'
CONTA = 'clinicacoscportoseguro'
CHAVES = ['AGENDA', 'AGENDE', 'SONO', 'OUVIDO', 'NARIZ', 'VOZ', 'ZUMBIDO', 'TONTURA', 'LINGUINHA',
          'ORELHINHA', 'CIRURGIA']
CONTATO = 'ligação e WhatsApp (73) 98874-0491 · www.dramichelethemis.com'

CONTATOS = 'Informações e agendamentos, seguem os contatos: ligação e WhatsApp: (73) 98874-0491. Endereço: Rua do Cais, 92. Em frente à fila de entrada de carros da balsa. Centro. Porto Seguro. Bahia. Agendamentos também pelo link: http://www.dramichelethemis.com'

PUBLICA_DM = 'Olá! 💜 ' + CONTATOS + ' O link está na nossa bio e também enviamos no seu direct.'
PUBLICA_SEM_DM = 'Olá! 💜 ' + CONTATOS + ' O link está na nossa bio.'
DIRECT = ('Olá! Obrigada pelo interesse. 💜\n\n' + CONTATOS + '\n\n'
          'Dra. Michele Themis · Otorrinolaringologista · CRM-BA 23.184 · RQE 10.209')
PUBLICA_INFO = 'Olá! 💜 ' + CONTATOS + ' O link está na nossa bio.'
# perguntas administrativas (valor, convênio, horário, agendamento): resposta automática só com o contato
INFO = re.compile(r'\b(valor(es)?|pre[cç]os?|quanto (custa|[eé]|fica|sai)|custa|conv[eê]nios?|planos?( de sa[uú]de)?|'
                  r'particular|unimed|hapvida|bradesco|sulam[eé]rica|cassi|aceita|atende[m]? (pelo|por|plano|conv)|'
                  r'hor[aá]rios?|marcar|agendar|agendamento|telefone|whats(app)?|zap)\b', re.I)
RECESSO = ('2026-12-18', '2027-01-03')
AVISO_RECESSO = ('\n\n🎄 Estamos em recesso de 18/12/2026 a 03/01/2027; os atendimentos retornam em 04/01/2027. '
                 'Você já pode agendar pelo site.')


def em_recesso():
    from zoneinfo import ZoneInfo
    hoje = datetime.now(ZoneInfo('America/Sao_Paulo')).date().isoformat()
    return RECESSO[0] <= hoje <= RECESSO[1]


PERGUNTA = re.compile(r'\?|\b(como|onde|qual|quando|pode|posso|devo|normal)\b', re.I)


def api(metodo, caminho, params=None, token=None):
    params = dict(params or {})
    url = API + caminho
    dados = None
    if metodo == 'GET':
        url += '?' + urllib.parse.urlencode(params)
    else:
        dados = urllib.parse.urlencode(params).encode()
    req = urllib.request.Request(url, data=dados, method=metodo,
                                 headers={'Authorization': f'Bearer {token or "proxy-injected"}'})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        raise RuntimeError(f'{metodo} {caminho} -> HTTP {e.code}: {e.read().decode()[:300]}')


def comentarios_recentes(dias=7):
    limite = datetime.now(timezone.utc) - timedelta(days=dias)
    midias = api('GET', f'{IG}/media', {'fields': 'id,permalink,timestamp', 'limit': 25})['data']
    for m in midias:
        cs = api('GET', f"{m['id']}/comments",
                 {'fields': 'id,text,timestamp,username,replies{username}', 'limit': 50}).get('data', [])
        for c in cs:
            quando = datetime.strptime(c['timestamp'], '%Y-%m-%dT%H:%M:%S%z')
            if quando < limite or c.get('username') == CONTA:
                continue
            ja = any(r.get('username') == CONTA for r in c.get('replies', {}).get('data', []))
            yield m, c, ja


AGRADECIMENTO = 'Obrigada pelo carinho e pela confiança! 💜 Foi um prazer cuidar de você. — Dra. Michele Themis e equipe'


def agradecer_marcacoes(teste):
    """Uma vez por dia (execução das 20h, Brasília): agradece posts das últimas 24 h que marcaram a clínica.
    A janela de 24 h evita agradecer duas vezes sem guardar nenhum dado de pacientes."""
    from zoneinfo import ZoneInfo
    agora = datetime.now(timezone.utc)
    if not teste and datetime.now(ZoneInfo('America/Sao_Paulo')).hour != 20:
        return 0, []
    feitos, falhas = 0, []
    midias = api('GET', f'{IG}/tags', {'fields': 'id,timestamp,permalink', 'limit': 25}).get('data', [])
    for m in midias:
        quando = datetime.strptime(m['timestamp'], '%Y-%m-%dT%H:%M:%S%z')
        if agora - quando > timedelta(hours=24):
            continue
        if teste:
            print(f"[TESTE] agradeceria marcação em {m.get('permalink')}")
            feitos += 1
            continue
        try:
            api('POST', f'{IG}/mentions', {'media_id': m['id'], 'message': AGRADECIMENTO})
            feitos += 1
            print(f"AGRADECIDO: {m.get('permalink')}")
        except Exception as e:
            falhas.append(f"- {m.get('permalink')} (agradecer manualmente: {str(e)[:120]})")
    return feitos, falhas


def stories_para_repostar(horas=24):
    """Menções da clínica em Stories de pacientes (últimas 24 h, enquanto o Story ainda está no ar).
    Só leitura: a API não permite repostar; a clínica reposta pelo app."""
    limite = datetime.now(timezone.utc) - timedelta(hours=horas)
    try:
        conv = api('GET', f'{IG}/conversations', {
            'fields': 'messages.limit(10){created_time,from,story}', 'limit': 25}).get('data', [])
    except Exception as e:
        return [f'(não foi possível ler as menções: {str(e)[:120]})']
    out = []
    for c in conv:
        for m in c.get('messages', {}).get('data', []):
            if not (m.get('story') or {}).get('mention'):
                continue
            quem = (m.get('from') or {}).get('username', '')
            quando = datetime.strptime(m['created_time'], '%Y-%m-%dT%H:%M:%S%z')
            if quem == CONTA or quando < limite:
                continue
            ate = (quando + timedelta(hours=24)).astimezone(timezone(timedelta(hours=-3)))
            out.append(f'- 📌 @{quem} marcou a clínica em um Story · dá para repostar até {ate:%d/%m %H:%M}')
    return out


def directs_sem_resposta(horas=12):
    """Lista conversas do direct (inclui respostas a Stories) cuja última mensagem é do paciente.
    Só leitura: nada é enviado e nada é gravado no repositório."""
    limite = datetime.now(timezone.utc) - timedelta(hours=horas)
    try:
        conv = api('GET', f'{IG}/conversations', {
            'fields': 'updated_time,messages.limit(1){from,message,created_time}', 'limit': 25}).get('data', [])
    except Exception as e:
        return [f'(não foi possível ler o direct: {str(e)[:120]})']
    out = []
    for c in conv:
        msgs = c.get('messages', {}).get('data', [])
        if not msgs:
            continue
        m = msgs[0]
        quando = datetime.strptime(m['created_time'], '%Y-%m-%dT%H:%M:%S%z')
        quem = (m.get('from') or {}).get('username', '')
        if quando < limite or quem == CONTA:
            continue
        txt = (m.get('message') or '[mídia, resposta a story ou figurinha]').replace('\n', ' ')[:160]
        out.append(f'- {quando.astimezone(timezone(timedelta(hours=-3))):%d/%m %H:%M} · "{txt}"')
    return out


def main():
    global DIRECT, PUBLICA_INFO, PUBLICA_SEM_DM
    if em_recesso():
        DIRECT += AVISO_RECESSO
        PUBLICA_INFO += '\n\n🎄 Recesso de 18/12 a 03/01; retorno dos atendimentos em 04/01.'
        PUBLICA_SEM_DM += '\n\n🎄 Recesso de 18/12 a 03/01; retorno dos atendimentos em 04/01.'
    teste = '--teste' in sys.argv
    agradecidos, sem_agradecer = agradecer_marcacoes(teste)
    token_pagina = None
    respondidos, perguntas, erros = 0, [], []
    for m, c, ja in comentarios_recentes():
        texto = c.get('text', '')
        chave = next((k for k in CHAVES if re.search(rf'\b{k}\b', texto, re.I)), None)
        if not chave and not ja and INFO.search(texto):
            if teste:
                print(f"[TESTE] responderia (INFO) em {m['permalink']}")
            else:
                try:
                    api('POST', f"{c['id']}/replies", {'message': PUBLICA_INFO})
                    print(f"RESPONDIDO (INFO, só contato): {m['permalink']}")
                except Exception as e:
                    erros.append(f'resposta pública falhou (INFO): {str(e)[:160]}')
                    continue
            respondidos += 1
            continue
        if not chave:
            if not ja and PERGUNTA.search(texto):
                perguntas.append(f"- {m['permalink']} : \"{texto[:140]}\"")
            continue
        if ja:
            continue
        if teste:
            print(f"[TESTE] responderia ({chave}) em {m['permalink']}")
            respondidos += 1
            continue
        dm_ok = False
        try:
            if token_pagina is None:
                token_pagina = api('GET', PAGINA, {'fields': 'access_token'})['access_token']
            api('POST', f'{PAGINA}/messages', {'recipient': json.dumps({'comment_id': c['id']}),
                                                'message': json.dumps({'text': DIRECT})}, token=token_pagina)
            dm_ok = True
        except Exception as e:
            erros.append(f'direct não enviado ({chave}): {str(e)[:160]}')
        try:
            api('POST', f"{c['id']}/replies", {'message': PUBLICA_DM if dm_ok else PUBLICA_SEM_DM})
            respondidos += 1
            print(f"RESPONDIDO ({chave}{', direct' if dm_ok else ', sem direct'}): {m['permalink']}")
        except Exception as e:
            erros.append(f'resposta pública falhou ({chave}): {str(e)[:160]}')
    print(f'RESUMO: {respondidos} comentário(s) respondido(s); {agradecidos} marcação(ões) agradecida(s).')
    if sem_agradecer:
        print('MARCAÇÕES NÃO AGRADECIDAS AUTOMATICAMENTE:')
        print('\n'.join(sem_agradecer))
    if perguntas:
        print('PERGUNTAS SEM PALAVRA-CHAVE (responder manualmente, sem preço/diagnóstico):')
        print('\n'.join(perguntas))
    repostar = stories_para_repostar()
    if repostar:
        print('STORIES PARA REPOSTAR (direct → "mencionou você no story" → Adicionar ao seu story; sem resultado de tratamento, antes/depois ou exames):')
        print('\n'.join(repostar))
    pendentes_dm = directs_sem_resposta()
    if pendentes_dm:
        print('DIRECTS SEM RESPOSTA (últimas 12 h — responder pelo app):')
        print('\n'.join(pendentes_dm))
    if erros:
        print('ERROS:\n' + '\n'.join(erros))
        sys.exit(1)


if __name__ == '__main__':
    main()
