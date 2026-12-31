#!/usr/bin/env python3
"""Auditoria do dicionário do ERP Mlegate (reconstruída na revisão 68, documento 279).
Uso: python3 -I audit.py <pasta com os arquivos de módulo 01..13 e 21> [saida.json]
Só lê. Não altera nenhum arquivo. Mede: entidades, campos, FK, mestres (versionadas),
domínios (lista de Cad_Classe_Sistema.Dominio) e roda verificações de integridade."""
import re, os, sys, json, collections
FK = re.compile(r'refer[eê]ncia\s*\(\s*([A-Za-z0-9_]+)')
NAME = re.compile(r'^[A-Z][A-Za-z0-9]*(?:_[A-Za-z0-9]+)+$')
DASH = re.compile(r'^\s+-{3,}( +-{3,})+\s*$')
SEP = re.compile(r'^\|[\s:|-]+\|\s*$')
HDR = re.compile(r'^\|\s*\*\*Campo\*\*\s*\|')
ROW = re.compile(r'^\|\s*\*\*([^*|]+?)\*\*\s*\|\s*(.*?)\s*\|')

def name_back(L, i):
    j = i - 1
    while j >= 0 and i - j < 80:
        t = L[j].strip()
        if NAME.match(t) or (re.match(r'^[A-Z][A-Za-z0-9]{3,}$', t) and not t.startswith('Revis')):
            return t
        j -= 1
    return None

def parse_simple(L):  # tabela "simples" do pandoc (colunas por posição)
    out = []; i = 0
    while i < len(L):
        if DASH.match(L[i]) and i + 1 < len(L) and '**Campo**' in L[i + 1]:
            cols = [(m.start(), m.end()) for m in re.finditer(r'-+', L[i])]
            name = name_back(L, i); i += 2; rows = []; cur = None
            while i < len(L) and not DASH.match(L[i]):
                t = L[i]
                if not t.strip(): cur = None; i += 1; continue
                c0 = t[cols[0][0]:cols[1][0]].strip() if len(t) > cols[0][0] else ''
                c1 = t[cols[1][0]:cols[2][0] if len(cols) > 2 else None].strip() if len(t) > cols[1][0] else ''
                m = re.match(r'^\*\*([^*]+)\*\*', c0)
                if m: cur = [m.group(1).strip(), c1]; rows.append(cur)
                elif cur is not None: cur[1] += ' ' + c1
                i += 1
            out.append(dict(name=name, fields=[r[0] for r in rows], types=[r[1] for r in rows]))
        i += 1
    return out

def parse_pipe(L):  # tabela de barras; em 06/07/09 o cabeçalho vem sem linha separadora
    out = []; i = 0
    while i < len(L):
        if HDR.match(L[i]):
            name = name_back(L, i); i += 1
            if i < len(L) and SEP.match(L[i]): i += 1
            f = []; ty = []
            while i < len(L) and L[i].startswith('|'):
                m = ROW.match(L[i])
                if m: f.append(m.group(1).strip()); ty.append(m.group(2))
                i += 1
            out.append(dict(name=name, fields=f, types=ty))
        else: i += 1
    return out

def main(d, outp=None):
    ents = []
    for f in sorted(os.listdir(d)):
        m = re.match(r'(\d\d)-.*\.md$', f)
        if not m: continue
        L = open(os.path.join(d, f), encoding='utf-8').read().split('\n')
        for e in parse_simple(L) + parse_pipe(L): e['mod'] = m.group(1); ents.append(e)
    N = {}; dup = []
    for e in ents:
        if e['name'] in N: dup.append(e['name'])
        N[e['name']] = e
    r = {'entidades': len(N), 'campos': sum(len(e['fields']) for e in ents),
         'fk_regex': sum(len(FK.findall(t)) for e in ents for t in e['types'])}
    r['fk_alvo_entidade'] = sum(1 for e in ents for t in e['types'] for m in FK.findall(t) if m in N)
    r['fk_alvo_fora'] = sorted({(e['name'], f, m) for e in ents for f, t in zip(e['fields'], e['types'])
                                 for m in FK.findall(t) if m not in N})
    r['por_modulo'] = {k: [sum(1 for e in ents if e['mod'] == k), sum(len(e['fields']) for e in ents if e['mod'] == k),
                           sum(len(FK.findall(t)) for e in ents if e['mod'] == k for t in e['types'])]
                       for k in sorted({e['mod'] for e in ents})}
    ver = [e for e in ents if any(f.endswith('_Versao') and 'versão' in t.lower() for f, t in zip(e['fields'], e['types']))]
    r['mestres_versionadas'] = len(ver)
    cs = N.get('Cad_Classe_Sistema'); doms = []
    if cs and 'Dominio' in cs['fields']:
        mm = re.search(r'\{(.*)\}', cs['types'][cs['fields'].index('Dominio')], re.S)
        doms = [x.strip() for x in mm.group(1).split(',')]
    r['dominios'] = len(doms)
    ref = collections.Counter(m for e in ents for t in e['types'] for m in re.findall(r'dom[ií]nio\s*=\s*`?([a-z0-9_]+)', t))
    c = {}
    c['nome_repetido'] = dup
    c['campo_duplicado'] = [(e['name'], f) for e in ents for f, n in collections.Counter(e['fields']).items() if n > 1]
    c['primeiro_campo_sem_ID'] = [e['name'] for e in ents if not e['fields'][0].startswith('ID_')]
    c['versionada_sem_vigencia'] = [e['name'] for e in ver if any(x not in e['fields'] for x in ('Vigencia_Inicio', 'Vigencia_Fim', 'Motivo_Vigencia'))]
    c['versao_fora_do_padrao'] = [e['name'] for e in ver if e['fields'][1] != e['fields'][0] + '_Versao']
    c['dominio_referenciado_fora_da_lista'] = sorted(set(ref) - set(doms))
    c['dominio_na_lista_sem_campo'] = sorted(set(doms) - set(ref))
    refd = collections.Counter(m for e in ents for t in e['types'] for m in FK.findall(t))
    out = collections.Counter(e['name'] for e in ents for t in e['types'] if FK.search(t))
    c['entidade_isolada'] = sorted(n for n in N if refd[n] == 0 and out[n] == 0)
    r['verificacoes'] = c
    if outp: json.dump(r, open(outp, 'w'), ensure_ascii=False, indent=1)
    return r

if __name__ == '__main__':
    r = main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
    print('entidades', r['entidades'], '| campos', r['campos'], '| FK', r['fk_regex'], '(alvo entidade:', r['fk_alvo_entidade'], ')',
          '| mestres', r['mestres_versionadas'], '| dominios', r['dominios'])
    for k, v in r['por_modulo'].items(): print(' ', k, v)
    for k, v in r['verificacoes'].items(): print(k, len(v), v[:6] if len(v) < 60 else '')
