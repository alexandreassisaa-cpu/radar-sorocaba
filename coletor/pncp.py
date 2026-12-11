#!/usr/bin/env python3
"""
Coleta os contratos publicados no PNCP (Portal Nacional de Contratações Públicas)
pela Câmara Municipal e pela Prefeitura (Município) de Sorocaba.

API pública de consulta, sem senha: https://pncp.gov.br/api/consulta/swagger-ui/index.html
Endpoint: /v1/contratos?dataInicial=AAAAMMDD&dataFinal=AAAAMMDD&cnpjOrgao=...&pagina=N&tamanhoPagina=100
(o período é a data de publicação no PNCP). Consulta mês a mês: janelas grandes dão erro 504.

CNPJs conferidos no próprio PNCP (órgãos com unidade em Sorocaba, 10/12/2026):
  50333616000152  CAMARA MUNICIPAL DE SOROCABA
  46634044000174  MUNICIPIO DE SOROCABA (Prefeitura)

Privacidade: quando o contratado é pessoa física, o nome e o CPF não são gravados.
Saída: site/dados/contratos.json (só é escrito se a coleta inteira der certo).
Uso: python3 coletor/pncp.py [AAAA-MM-inicial]
"""
import datetime as dt
import json
import os
import sys
import time
import urllib.error
import urllib.request

UA = "RadarSorocaba-coletor/1.0 (projeto independente de transparencia; github.com/alexandreassisaa-cpu/radar-sorocaba)"
BASE = "https://pncp.gov.br/api/consulta/v1/contratos"
ORGAOS = {"50333616000152": "Câmara Municipal de Sorocaba", "46634044000174": "Prefeitura de Sorocaba"}
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SAIDA = os.path.join(RAIZ, "site", "dados", "contratos.json")


def baixar(url, tentativas=6):
    erro = None
    for t in range(tentativas):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
            with urllib.request.urlopen(req, timeout=120) as r:
                corpo = r.read()
                if r.status == 204 or not corpo:
                    return {"data": [], "totalPaginas": 0, "totalRegistros": 0}
                return json.loads(corpo)
        except urllib.error.HTTPError as e:
            if e.code == 204:
                return {"data": [], "totalPaginas": 0, "totalRegistros": 0}
            erro = f"HTTP {e.code}"
        except Exception as e:  # noqa: BLE001
            erro = str(e)
        time.sleep(5 * (t + 1))
    raise RuntimeError(f"Falhou: {url} ({erro})")


def meses(inicio, fim):
    a, m = inicio
    while (a, m) <= fim:
        ultimo = (dt.date(a + (m == 12), m % 12 + 1, 1) - dt.timedelta(days=1)).day
        yield f"{a}{m:02d}01", f"{a}{m:02d}{ultimo:02d}"
        a, m = (a + 1, 1) if m == 12 else (a, m + 1)


def enxuto(c):
    pf = (c.get("tipoPessoa") or "").upper() == "PF"
    cnpj, ano, seq = c["orgaoEntidade"]["cnpj"], c.get("anoContrato"), c.get("sequencialContrato")
    return {
        "id": c.get("numeroControlePNCP"),
        "orgao": cnpj,
        "unidade": (c.get("unidadeOrgao") or {}).get("nomeUnidade"),
        "numero": c.get("numeroContratoEmpenho"),
        "ano": ano,
        "processo": c.get("processo"),
        "tipo": (c.get("tipoContrato") or {}).get("nome"),
        "categoria": (c.get("categoriaProcesso") or {}).get("nome"),
        "objeto": (c.get("objetoContrato") or "").strip(),
        "fornecedor_tipo": c.get("tipoPessoa"),
        "fornecedor_doc": None if pf else c.get("niFornecedor"),
        "fornecedor": "Pessoa física (nome não publicado pelo Radar)" if pf else c.get("nomeRazaoSocialFornecedor"),
        "assinatura": c.get("dataAssinatura"),
        "vigencia_inicio": c.get("dataVigenciaInicio"),
        "vigencia_fim": c.get("dataVigenciaFim"),
        "publicacao": (c.get("dataPublicacaoPncp") or "")[:10],
        "atualizacao": (c.get("dataAtualizacaoGlobal") or c.get("dataAtualizacao") or "")[:10],
        "valor_inicial": round((c.get("valorInicial") or 0) * 100),
        "valor_global": round((c.get("valorGlobal") or 0) * 100),
        "valor_acumulado": round((c.get("valorAcumulado") or 0) * 100) if c.get("valorAcumulado") is not None else None,
        "retificacoes": c.get("numeroRetificacao"),
        "receita": c.get("receita"),
        "url": f"https://pncp.gov.br/app/contratos/{cnpj}/{ano}/{seq}",
    }


def main():
    hoje = dt.date.today()
    ini = sys.argv[1] if len(sys.argv) > 1 else "2025-01"
    inicio = (int(ini[:4]), int(ini[5:7]))
    contratos, log = {}, []
    for cnpj in ORGAOS:
        for di, df in meses(inicio, (hoje.year, hoje.month)):
            pag = 1
            while True:
                j = baixar(f"{BASE}?dataInicial={di}&dataFinal={df}&cnpjOrgao={cnpj}&pagina={pag}&tamanhoPagina=100")
                for c in j.get("data") or []:
                    e = enxuto(c)
                    contratos[e["id"]] = e  # mesmo id em dois meses = mesma publicação (dedup)
                log.append(f"{cnpj} {di} p{pag}: {len(j.get('data') or [])}/{j.get('totalRegistros')}")
                if pag >= (j.get("totalPaginas") or 0):
                    break
                pag += 1
                time.sleep(0.5)
            time.sleep(0.5)
    lista = sorted(contratos.values(), key=lambda c: (c["orgao"], c["publicacao"], c["id"]))
    if not lista:
        print("ERRO: nenhum contrato coletado; nada foi gravado")
        sys.exit(1)
    saida = {
        "fonte": "Portal Nacional de Contratações Públicas (PNCP) — API de consulta",
        "url": "https://pncp.gov.br/app/contratos",
        "api": BASE,
        "orgaos": ORGAOS,
        "periodo": f"contratos publicados no PNCP de {inicio[1]:02d}/{inicio[0]} até {hoje.strftime('%d/%m/%Y')}",
        "coletado_em": hoje.strftime("%d/%m/%Y"),
        "aviso": "O PNCP reúne principalmente contratos da nova Lei de Licitações (14.133/2021). Contratos antigos ainda vigentes podem não estar aqui. Valor contratado não é valor pago.",
        "contratos": lista,
    }
    os.makedirs(os.path.dirname(SAIDA), exist_ok=True)
    tmp = SAIDA + ".tmp"
    json.dump(saida, open(tmp, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    os.replace(tmp, SAIDA)
    por = {k: sum(1 for c in lista if c["orgao"] == k) for k in ORGAOS}
    print("ok:", len(lista), "contratos", por)
    print("\n".join(log[-5:]))


if __name__ == "__main__":
    main()
