#!/usr/bin/env python3
"""
Coletores das fontes oficiais além da API de proposições (RADAR SOROCABA).

  presenca()        — relatórios mensais de presença (PDF) dos Arquivos Públicos da Câmara
  emendas()         — Portal de Transparência de Emendas Parlamentares (exportação JSON oficial)
  despesas_camara() — despesas da Câmara na API do TCE-SP

Regras (CLAUDE.md): só dados oficiais; nomes associados a vereadores só por correspondência
exata do nome completo ou por tabela revisada à mão (MAPA_NOMES); qualquer nome desconhecido
interrompe a coleta (melhor não publicar do que publicar errado).
Pagamentos a pessoas físicas são somados, sem nomes.
"""
import datetime as dt
import json
import re
import unicodedata
import urllib.parse
import urllib.request
import zlib

UA = "RadarSorocaba-coletor/1.0 (projeto independente de transparencia)"
CAMARA = "https://www.camarasorocaba.sp.gov.br"
ARQUIVOS = CAMARA + ":8183/publicFiles/file/"
PASTA_PRESENCA = "5e3f0d0305d7040f28b44772"
EMENDAS = "https://www.scmweb.com.br/processos/index.php"
TCE = "https://transparencia.tce.sp.gov.br/api/json/despesas/sorocaba/{ano}/{mes}"
API = "https://sorocaba.camarasempapel.com.br/api/publico/proposicao/"

# Grafias diferentes encontradas nos relatórios oficiais, revisadas uma a uma (ver METODOLOGIA.md).
MAPA_NOMES = {
    "CAIO DE OLIVEIRA EGEA SLVEIRA": "CAIO DE OLIVEIRA EGEA SILVEIRA",
    "FABIO SIMOA MENDES DO CARMO": "FABIO SIMOA MENDES DO CARMO LEITE",
    "RODOLFO GANEM": "RODOLFO ANTONIO LIMA DE OLIVEIRA",  # portal de emendas; conferido também pelo número das emendas
}
MESES = ["janeiro", "fevereiro", "marco", "abril", "maio", "junho", "julho", "agosto",
         "setembro", "outubro", "novembro", "dezembro"]


def norm(s):
    s = unicodedata.normalize("NFD", str(s or ""))
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    s = re.sub(r"\(.*?\)", "", s)
    return re.sub(r"\s+", " ", s).strip().upper()


def baixar(url, tentativas=4, timeout=120):
    import time
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    erro = None
    for t in range(tentativas):
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                corpo = r.read()
            time.sleep(1.0)
            return corpo
        except Exception as e:  # noqa: BLE001
            erro = e
            time.sleep(5 * (t + 1))
    raise RuntimeError(f"Falhou: {url} ({erro})")


# ---------------------------------------------------------------- PDF (texto simples)
def textos_pdf(conteudo):
    """Extrai, em ordem, as strings mostradas pelos operadores Tj/TJ de um PDF com fontes WinAnsi."""
    saida = []
    for m in re.finditer(rb"stream\r?\n", conteudo):
        ini = m.end()
        fim = conteudo.find(b"endstream", ini)
        if fim < 0:
            continue
        try:
            dados = zlib.decompressobj().decompress(conteudo[ini:fim])
        except zlib.error:
            continue
        txt = dados.decode("latin-1")
        if "Tj" in txt or "TJ" in txt:
            saida.extend(_tokens(txt))
    return saida


def _tokens(t):
    out, i, cur, arr, n = [], 0, None, None, len(t)
    while i < n:
        c = t[i]
        if c == "(":
            s, d = [], 1
            i += 1
            while i < n and d > 0:
                ch = t[i]
                if ch == "\\":
                    s.append(t[i + 1] if i + 1 < n else "")
                    i += 2
                    continue
                if ch == "(":
                    d += 1
                elif ch == ")":
                    d -= 1
                    if d == 0:
                        break
                s.append(ch)
                i += 1
            i += 1
            if arr is not None:
                arr += "".join(s)
            else:
                cur = "".join(s)
            continue
        if c == "[":
            arr, i = "", i + 1
            continue
        if c == "]":
            cur, arr, i = arr, None, i + 1
            continue
        if c == "T" and i + 1 < n and t[i + 1] in "jJ":
            if cur is not None and cur.strip():
                out.append(cur.strip())
            cur, i = None, i + 2
            continue
        i += 1
    return out


def registros_presenca(tokens):
    """Converte a sequência do relatório em (nome, situação, data, sessão)."""
    regs, nome, i = [], None, 0
    while i < len(tokens):
        s = tokens[i]
        if s == "Vereador" and i + 1 < len(tokens):
            nome, i = tokens[i + 1], i + 2
            continue
        if (nome and i + 2 < len(tokens) and re.fullmatch(r"\d\d/\d\d/\d{4}", tokens[i + 1])
                and re.fullmatch(r"\d+/\d{4}", tokens[i + 2])):
            regs.append((nome, s, tokens[i + 1], tokens[i + 2]))
            i += 3
            continue
        i += 1
    return regs


# ---------------------------------------------------------------- presença
def _pasta(id_):
    h = baixar(f"{CAMARA}/arquivos_publicos.html?id={id_}").decode("utf-8", "replace")
    pastas, arquivos = [], []
    for m in re.finditer(r'<a href="\?id=([0-9a-f]{24})">(.*?)</a>', h, re.S):
        pastas.append((re.sub(r"<[^>]+>|&nbsp;|\s+", " ", m.group(2)).strip(), m.group(1)))
    for m in re.finditer(r'href="[^"]*publicFiles/file/([0-9a-f]{24})"[^>]*>(.*?)</a>', h, re.S):
        arquivos.append((re.sub(r"<[^>]+>|\s+", " ", m.group(2)).strip(), m.group(1)))
    return pastas, arquivos


def presenca(vereadores, ano_inicial=2025):
    """Retorna (por_id, info). por_id[id][ano][O|E] = [listadas, presenca, ausencia_justificada]."""
    por_nome = {norm(v["nomeCompleto"]): v["id"] for v in vereadores}
    hoje = dt.date.today()
    raiz, _ = _pasta(PASTA_PRESENCA)
    anos = {t: i for t, i in raiz if re.fullmatch(r"20\d\d", t) and ano_inicial <= int(t) <= hoje.year}
    por_id, sessoes, situacoes, lidos, ilegiveis = {}, {}, set(), 0, []
    for ano, aid in sorted(anos.items()):
        meses, _ = _pasta(aid)
        for mes, mid in meses:
            if norm(mes).lower() not in MESES:
                continue
            _, arquivos = _pasta(mid)
            for nome_arq, fid in arquivos:
                tipo = "E" if "EXTRA" in norm(nome_arq) else ("O" if "ORDIN" in norm(nome_arq) else None)
                if not tipo:
                    continue
                tokens = textos_pdf(baixar(ARQUIVOS + fid))
                lidos += 1
                if not tokens:
                    ilegiveis.append(f"{mes}/{ano} {nome_arq}")
                    continue
                for nome, sit, data, sessao in registros_presenca(tokens):
                    chave = MAPA_NOMES.get(norm(nome), norm(nome))
                    if chave not in por_nome:
                        raise RuntimeError(f"Nome do relatório sem correspondência revisada: {nome!r}")
                    vid = por_nome[chave]
                    sessoes.setdefault((ano, tipo), set()).add(sessao)
                    situacoes.add(sit)
                    x = por_id.setdefault(vid, {}).setdefault(ano, {}).setdefault(tipo, [0, 0, 0])
                    x[0] += 1
                    if sit == "Presença":
                        x[1] += 1
                    elif sit == "Ausência Justificada":
                        x[2] += 1
                    else:
                        raise RuntimeError(f"Situação desconhecida no relatório: {sit!r}")
    info = {
        "fonte": "Câmara Municipal de Sorocaba — Arquivos Públicos — Lista de presença dos Vereadores (relatórios mensais em PDF)",
        "url": f"{CAMARA}/arquivos_publicos.html?id={PASTA_PRESENCA}",
        "lido_em": hoje.strftime("%d/%m/%Y"),
        "arquivos_lidos": lidos,
        "sessoes_com_relatorio": {a: {"O": len(sessoes.get((a, "O"), ())), "E": len(sessoes.get((a, "E"), ()))} for a in anos},
        "sem_relatorio": [f"Arquivo sem texto legível: {x}" for x in ilegiveis] + ["Sessões solenes: a Câmara não publica relatório de presença"],
        "situacoes_encontradas": sorted(situacoes),
    }
    return por_id, info


# ---------------------------------------------------------------- emendas
def emendas(vereadores, ano_inicial=2025):
    por_nome = {norm(v["nomeCompleto"]): v["id"] for v in vereadores}
    hoje = dt.date.today()
    por_id, totais = {}, {}
    for ano in range(ano_inicial, hoje.year + 2):
        q = urllib.parse.urlencode({"pg": "transparencia_emendas", "p289": "", "page": "emendas", "ano": ano,
                                    "export": "json", "suppressHeaders": 1})
        lista = json.loads(baixar(f"{EMENDAS}?{q}").decode("utf-8"))
        if not lista:
            continue
        grupos = {}
        for e in lista:
            grupos.setdefault(e["parlamentar"].strip(), []).append(e)
        for nome, es in grupos.items():
            # conferência pelo número oficial: 3 emendas de cada nome precisam ter o mesmo autor na API da Câmara
            autores = set()
            for e in (es[0], es[len(es) // 2], es[-1]):
                r = json.loads(baixar(f"{API}?sigla=EMELOA&numero={e['numero']}&ano={ano - 1}&qtd=3").decode("utf-8"))
                if r.get("total") != 1:
                    raise RuntimeError(f"Emenda {e['numero']}/{ano - 1} sem correspondência única")
                autores.add(norm(r["Data"][0]["AutorRequerenteDados"]["nomeRazao"]))
            if len(autores) != 1:
                raise RuntimeError(f"Emendas de {nome!r} com autores diferentes: {autores}")
            autor = autores.pop()
            if autor not in por_nome:
                raise RuntimeError(f"Autor de emendas fora da lista de vereadores: {autor!r}")
            reg = dict(n=0, entidades=0, secretarias=0, valor=0, empenhado=0, liquidado=0, pago=0)
            for e in es:
                reg["n"] += 1
                reg["entidades"] += "Entidade" in (e.get("tipo") or "")
                reg["secretarias"] += "Secretaria" in (e.get("tipo") or "")
                for k, c in (("valor", "valor"), ("empenhado", "empenhado"), ("liquidado", "liquidado"), ("pago", "pago")):
                    reg[k] += round(float(e.get(c) or 0) * 100)
            por_id.setdefault(por_nome[autor], {})[str(ano)] = reg
            t = totais.setdefault(str(ano), dict(n=0, valor=0, empenhado=0, liquidado=0, pago=0))
            for k in t:
                t[k] += reg[k]
    info = {"fonte": "Portal de Transparência — Emendas Parlamentares da Câmara Municipal de Sorocaba",
            "url": f"{EMENDAS}?p289=&page=sobre&pg=transparencia_emendas",
            "baixado_em": hoje.strftime("%d/%m/%Y"), "totais": totais, "observacoes": []}
    return por_id, info


# ---------------------------------------------------------------- despesas (TCE-SP)
def despesas_camara(ano_inicial=2025):
    hoje = dt.date.today()
    meses, forn = [], {}
    for ano in range(ano_inicial, hoje.year + 1):
        for mes in range(1, 13):
            if dt.date(ano, mes, 1) > hoje:
                break
            lista = json.loads(baixar(TCE.format(ano=ano, mes=mes), timeout=300).decode("utf-8"))
            cam = [d for d in lista if d.get("orgao") == "CÂMARA MUNICIPAL DE SOROCABA"]
            if not cam:
                continue  # mês ainda não enviado ao TCE: não vira zero
            ev = {}
            pf = npf = 0
            for d in cam:
                v = round(float(str(d["vl_despesa"]).replace(".", "").replace(",", ".")) * 100)
                ev[d["evento"]] = ev.get(d["evento"], 0) + v
                if d["evento"] == "Valor Pago":
                    if str(d.get("id_fornecedor", "")).upper().startswith("PESSOA F"):
                        pf += v
                        npf += 1
                    else:
                        cnpj = re.sub(r"\D", "", d.get("id_fornecedor", ""))[-14:]
                        k = (cnpj, d.get("nm_fornecedor", ""))
                        forn.setdefault(str(ano), {}).setdefault(k, 0)
                        forn[str(ano)][k] += v
            meses.append([f"{ano}-{mes}", len(cam), ev.get("Empenhado", 0), ev.get("Reforço", 0), ev.get("Anulação", 0),
                          ev.get("Valor Liquidado", 0), ev.get("Valor Pago", 0), pf, npf])
    anos = {}
    for m in meses:
        a = anos.setdefault(m[0][:4], dict(meses=0, empenhado=0, reforco=0, anulacao=0, liquidado=0, pago=0, pago_pf=0))
        a["meses"] += 1
        for k, i in (("empenhado", 2), ("reforco", 3), ("anulacao", 4), ("liquidado", 5), ("pago", 6), ("pago_pf", 7)):
            a[k] += m[i]
    for a in anos.values():
        a["empenhado_liquido"] = a["empenhado"] + a["reforco"] - a["anulacao"]
    top = {a: [[c, n, v] for (c, n), v in sorted(f.items(), key=lambda x: -x[1])[:10]] for a, f in forn.items()}
    ultimo = meses[-1][0] if meses else ""
    return {"fonte": "Tribunal de Contas do Estado de São Paulo — API do Portal da Transparência Municipal (dados enviados pela Câmara)",
            "url": "https://transparencia.tce.sp.gov.br/municipio/sorocaba",
            "api": TCE, "baixado_em": hoje.strftime("%d/%m/%Y"),
            "periodo": f"janeiro de {ano_inicial} a {MESES[int(ultimo.split('-')[1]) - 1].replace('marco', 'março')} de {ultimo[:4]}" if ultimo else "",
            "meses": meses, "anos": anos, "fornecedores": top,
            "conferencia": "Conferir o total anual com o resumo de despesas do portal de transparência da Câmara (ver AUDITORIA.md)."}
