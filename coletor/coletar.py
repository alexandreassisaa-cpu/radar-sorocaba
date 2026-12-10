#!/usr/bin/env python3
"""
Robô de coleta do RADAR SOROCABA.

Fonte única desta versão: API pública do sistema "Câmara sem Papel" da
Câmara Municipal de Sorocaba (https://sorocaba.camarasempapel.com.br/spl/dados-abertos.aspx).

O que faz:
  1. Baixa a lista de vereadores da legislatura atual e os detalhes de cada um.
  2. Baixa a lista de sessões plenárias.
  3. Baixa, por vereador e por ano (desde 2025), todas as proposições em que ele aparece como autor.
  4. Guarda as respostas originais em dados_brutos/ (separadas dos dados tratados).
  5. Gera site/dados/dados.json e site/dados/pedidos.json para o site.

Não grava nada em site/ se alguma etapa falhar: quem decide se publica é validar.py.
Usa só a biblioteca padrão do Python 3.10+.

Uso:
    python3 coletor/coletar.py               # coleta completa
    python3 coletor/coletar.py --anos 2026   # só um ano (para testes)
"""
import argparse
import datetime as dt
import hashlib
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

BASE = "https://sorocaba.camarasempapel.com.br"
USER_AGENT = "RadarSorocaba-coletor/1.0 (projeto independente de transparencia; +https://github.com/radar-sorocaba)"
PAUSA = 1.0          # segundos entre requisições: o servidor da Câmara é lento, não o sobrecarregamos
TENTATIVAS = 4
TIMEOUT = 180
ANO_INICIAL = 2025   # início da legislatura 2025-2028

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BRUTOS = os.path.join(RAIZ, "dados_brutos")
SAIDA = os.path.join(RAIZ, "saida_coleta")  # validar.py copia para site/dados/ se estiver tudo certo


def log(*a):
    print(dt.datetime.now().strftime("%H:%M:%S"), *a, flush=True)


def get(caminho, **params):
    params = {k: v for k, v in params.items() if v is not None}
    url = BASE + caminho + ("?" + urllib.parse.urlencode(params) if params else "")
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "application/json"})
    ultimo = None
    for t in range(TENTATIVAS):
        try:
            with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
                corpo = r.read()
            time.sleep(PAUSA)
            return json.loads(corpo.decode("utf-8")), url
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as e:
            ultimo = e
            espera = 5 * (t + 1)
            log(f"  falha ({e}); nova tentativa em {espera}s")
            time.sleep(espera)
    raise RuntimeError(f"Falhou após {TENTATIVAS} tentativas: {url} ({ultimo})")


def guardar_bruto(nome, obj):
    os.makedirs(BRUTOS, exist_ok=True)
    texto = json.dumps(obj, ensure_ascii=False, indent=1)
    with open(os.path.join(BRUTOS, nome), "w", encoding="utf-8") as f:
        f.write(texto)
    return hashlib.sha256(texto.encode("utf-8")).hexdigest()


def coletar_vereadores():
    log("Vereadores…")
    lista, pag = [], 1
    while True:
        r, _ = get("/api/publico/parlamentar/", pag=pag, qtd=20)
        if r.get("erro"):
            raise RuntimeError(r.get("mensagem"))
        lista += r.get("parlamentares") or []
        if len(lista) >= r.get("total", 0) or not r.get("parlamentares"):
            break
        pag += 1
    det = []
    for p in lista:
        r, _ = get("/api/publico/parlamentar/", parlamentarID=p["parlamentarID"], detalhes="true")
        det.append(r["parlamentares"][0])
    guardar_bruto("vereadores.json", det)
    log(f"  {len(det)} vereadores")
    return det


def coletar_sessoes():
    log("Sessões…")
    todas, pag = [], 1
    while True:
        r, _ = get("/api/publico/spl/sessoes", pag=pag, qtd=200)
        todas += r.get("Data") or []
        if len(todas) >= r.get("total", 0) or not r.get("Data"):
            break
        pag += 1
    guardar_bruto("sessoes.json", todas)
    log(f"  {len(todas)} sessões")
    return todas


def coletar_proposicoes(autor_id, ano):
    itens, pag, total = [], 1, None
    while True:
        r, _ = get("/api/publico/proposicao/", qtd=100, ano=ano, autorID=autor_id, pag=pag)
        total = r.get("total", 0)
        dados = r.get("Data") or []
        itens += dados
        if not dados or len(itens) >= total:
            break
        pag += 1
    guardar_bruto(f"proposicoes_{autor_id}_{ano}.json", {"total": total, "Data": itens})
    return total, itens


# Código numérico de cada tipo na Câmara (usado nos links da consulta por tipo).
TIPO_ID = {"EME": 12, "PS": 13, "VET": 16, "PLO": 24, "PRE": 25, "PLC": 26, "PDL": 27, "MOC": 28,
           "PELOM": 29, "REQ": 30, "IND": 31, "CPI": 32, "OFLEG": 178, "EMELOA": 179, "SUBEM": 180, "OFLGEX": 192}


def total_camara(ano):
    """Total oficial por tipo, de todos os autores (vereadores, Prefeitura, comissões)."""
    out = {}
    for sigla, tid in TIPO_ID.items():
        r, _ = get("/api/publico/proposicao/", qtd=1, tipoID=tid, ano=ano)
        if r.get("total"):
            out[sigla] = r["total"]
    return out


def compacto(d):
    return {
        "id": d.get("id"), "s": d.get("sigla"), "t": (d.get("tipo") or "").strip(),
        "n": d.get("numero"), "a": d.get("ano"), "d": (d.get("data") or "")[:10],
        "sit": d.get("situacao"), "as": (d.get("assunto") or "").strip(),
        "autor": (d.get("AutorRequerenteDados") or {}).get("nomeRazao"),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--anos", nargs="*", type=int)
    a = ap.parse_args()
    hoje = dt.date.today()
    anos = a.anos or list(range(ANO_INICIAL, hoje.year + 1))

    vereadores = coletar_vereadores()
    sessoes = coletar_sessoes()

    saida_v, pedidos = [], []
    unicos_por_ano = {str(a): {} for a in anos}  # id -> sigla (deduplica coautorias)
    for v in vereadores:
        autor = v.get("autorID")
        reg = {
            "id": v["parlamentarID"], "autorID": autor, "nome": v.get("parlamentarNome"),
            "nomeCompleto": v.get("parlamentarRazaoSocial"), "partido": v.get("partidoSigla"),
            "legislatura": v.get("parlamentarLegislatura"), "situacao": v.get("parlamentarSituacao"),
            "mesa": v.get("parlamentarMesaCargo"), "gabinete": v.get("parlamentarGabinete"),
            "telefone": v.get("parlamentarTelefone"),
            "comissoes": [[(c.get("comissaoNome") or "").strip(), (c.get("comissaoCargo") or "").strip()]
                          for c in v.get("comissoesAtuantes") or []],
            "frequencia_publicada": any((f.get("frequenciaSituacaoAnos") or []) for f in v.get("frequenciaPlenario") or []),
            "anos": {}, "projetos": [],
        }
        for ano in anos:
            log(f"Proposições de {reg['nome']} em {ano}…")
            total, itens = coletar_proposicoes(autor, ano)
            tipos = {}
            for d in itens:
                tipos[d.get("sigla")] = tipos.get(d.get("sigla"), 0) + 1
                unicos_por_ano[str(ano)][d.get("id")] = d.get("sigla")
                c = compacto(d)
                if c["s"] in ("PLO", "PLC", "PELOM"):
                    reg["projetos"].append(c)
                if c["s"] == "IND":
                    pedidos.append([c["id"], autor, c["n"], c["a"], c["d"], c["as"], c["sit"]])
            outro_ano = sum(1 for d in itens if (d.get("data") or "")[6:10] not in ("", str(ano)))
            reg["anos"][str(ano)] = {"total": total, "baixados": len(itens), "tipos": tipos,
                                     "apresentados_em_outro_ano": outro_ano}
        saida_v.append(reg)

    resumo = {}
    for a, m in unicos_por_ano.items():
        t = {}
        for sigla in m.values():
            t[sigla] = t.get(sigla, 0) + 1
        resumo[a] = {"total": len(m), "tipos": t}
    sess_res = {}
    for x in sessoes:
        try:
            data = dt.datetime.strptime(x.get("data") or "", "%d/%m/%Y").date()
        except ValueError:
            continue
        if "CANCELAD" in (x.get("descricao") or "").upper():
            continue  # sessão cancelada não foi realizada
        if data.year >= ANO_INICIAL and data <= hoje:
            o = sess_res.setdefault(str(data.year), {})
            tipo = (x.get("tipo") or "").strip()
            o[tipo] = o.get(tipo, 0) + 1
    log("Totais oficiais por tipo (todos os autores)…")
    camara = {str(a): total_camara(a) for a in anos}

    resultado = {
        "versao": 1,
        "coletado": hoje.strftime("%d/%m/%Y"),
        "coletado_iso": hoje.isoformat(),
        "periodo_inicio": f"{ANO_INICIAL}-01-01",
        "ate": hoje.strftime("%d/%m/%Y"),
        "fonte": BASE + "/spl/dados-abertos.aspx",
        "vereadores": saida_v,
        "resumo": resumo,
        "camara_total": camara,
        "tipo_id": TIPO_ID,
        "sessoes_resumo": sess_res,
        "sessoes": [{"id": s.get("id"), "tipo": (s.get("tipo") or "").strip(), "numero": s.get("numero"),
                     "data": s.get("data"), "legislatura": s.get("legislatura"),
                     "descricao": (s.get("descricao") or "").strip()} for s in sessoes],
    }
    os.makedirs(SAIDA, exist_ok=True)
    with open(os.path.join(SAIDA, "dados.json"), "w", encoding="utf-8") as f:
        json.dump(resultado, f, ensure_ascii=False, separators=(",", ":"))
    # pedidos únicos (um pedido com coautores aparece uma vez por autor; guardamos todos os autores)
    unicos = {}
    for p in pedidos:
        u = unicos.setdefault(p[0], p[:1] + [[p[1]]] + p[2:])
        if p[1] not in u[1]:
            u[1].append(p[1])
    with open(os.path.join(SAIDA, "pedidos.json"), "w", encoding="utf-8") as f:
        json.dump(list(unicos.values()), f, ensure_ascii=False, separators=(",", ":"))
    log("Coleta terminada. Agora rode: python3 coletor/validar.py")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:  # falha = nada é publicado
        log("ERRO:", e)
        sys.exit(1)
