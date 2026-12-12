#!/usr/bin/env python3
"""Fase 3: acrescenta ao site/dados/dados.json os dados do TSE (eleição 2024), o subsídio
oficial dos vereadores, a população do IBGE e os créditos das imagens.
Fonte dos registros: scripts_locais/tse_eleicao_2024.jsonl (coletado em 10/12/2026).
Pode ser executado várias vezes (substitui as mesmas chaves)."""
import json, os

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DADOS = os.path.join(RAIZ, "site", "dados", "dados.json")
TSE = os.path.join(RAIZ, "scripts_locais", "tse_eleicao_2024.jsonl")
CAND = "https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/SP/2045202024/{}/2024/71455"

d = json.load(open(DADOS, encoding="utf-8"))
linhas = [json.loads(l) for l in open(TSE, encoding="utf-8") if l.strip()]
info = linhas[0]
vs = [l for l in linhas if isinstance(l, list)]
extra = {k: l for l in linhas if isinstance(l, dict) for k in l if k.startswith("_")}

por_id = {v["id"]: v for v in d["vereadores"]}
assert len(vs) == len(por_id) == 27 and {x[0] for x in vs} == set(por_id)
for (vid, tse_id, urna, num, partido, res, votos, pct, bens, nbens, grupos, ant) in vs:
    assert sum(grupos.values()) == bens, (vid, bens, grupos)
    por_id[vid]["eleicao"] = {
        "ano": 2024, "tse_id": tse_id, "nome_urna": urna, "numero": num, "partido": partido,
        "resultado": res, "votos": votos, "pct_validos": pct,
        "bens_total": bens, "bens_qtd": nbens, "bens_grupos": grupos,
        "outras": ant, "url": CAND.format(tse_id)}

ex = extra["_executivo"]
def pessoa(x, cargo):
    tse_id, urna, nome, partido, num, res, votos, pct, bens, nbens, grupos, ant = x
    return {"cargo": cargo, "tse_id": tse_id, "nome_urna": urna, "nome": nome, "partido": partido,
            "numero": num, "resultado": res, "votos": votos, "pct_validos": pct, "bens_total": bens,
            "bens_qtd": nbens, "bens_grupos": grupos, "outras": ant, "url": CAND.format(tse_id)}
d["executivo"] = {
    "eleicao": 2024, "prefeito": pessoa(ex["prefeito"], "Prefeito"), "vice": pessoa(ex["vice"], "Vice-prefeito"),
    "votos_validos": 356709, "outros_candidatos": ex["outros_candidatos"], "resultado_url": ex["resultado_url"],
    "aviso": "Dados da eleição de 2024 (TSE). Partido e situação atuais do mandato não foram conferidos em fonte oficial nesta versão."}
d["eleicao_info"] = {
    "fonte": "Tribunal Superior Eleitoral — DivulgaCandContas e resultados oficiais",
    "url": "https://divulgacandcontas.tse.jus.br/divulga/", "resultado_url": info["resultado_url"],
    "codigo_tse": "71455", "codigo_ibge": "3552205", "coletado_em": "10/12/2026",
    "votos_validos": info["votos_validos"], "votos_nominais": info["votos_nominais"], "votos_legenda": info["votos_legenda"],
    "identidade": "Cada vereador foi ligado ao registro do TSE pelo nome completo, dentro das candidaturas a vereador de Sorocaba em 2024 (correspondência única para os 27)."}
s = extra["_subsidio"]
d["subsidio"] = {"vereador": s["valor_vereador_centavos"], "presidente": s["valor_presidente_centavos"],
                 "documento": "Portaria nº 001/2026 da Câmara Municipal (05/01/2026)", "referencia": "valores em 31/12/2025",
                 "url": s["url"], "pasta": s["pasta"],
                 "aviso": "Subsídio legal mensal bruto. A remuneração efetivamente paga a cada vereador (com descontos e líquido) ainda não foi integrada."}
i = extra["_ibge"]
d["ibge"] = {"populacao": i["populacao_2025"], "ano": 2025, "censo_2022": i["censo_2022"], "url": i["url"]}
d["imagens"] = {
    "cidade": {"url": "https://upload.wikimedia.org/wikipedia/commons/thumb/5/5a/Catedral_Metropolitana_de_Sorocaba_-_Sorocaba_-_20240919105254.jpg/1280px-Catedral_Metropolitana_de_Sorocaba_-_Sorocaba_-_20240919105254.jpg",
               "credito": "Catedral Metropolitana de Sorocaba. Foto: Ferik80, Wikimedia Commons, licença CC BY-SA 4.0",
               "pagina": "https://commons.wikimedia.org/wiki/File:Catedral_Metropolitana_de_Sorocaba_-_Sorocaba_-_20240919105254.jpg"},
    "bandeira": {"url": "https://upload.wikimedia.org/wikipedia/commons/6/61/BandeiraSorocaba.svg",
                 "credito": "Bandeira do Município de Sorocaba (domínio público; autor indicado: Prefeitura de Sorocaba), Wikimedia Commons",
                 "pagina": "https://commons.wikimedia.org/wiki/File:BandeiraSorocaba.svg"}}
json.dump(d, open(DADOS, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print("ok", os.path.getsize(DADOS), "bytes; votos somados", sum(v["eleicao"]["votos"] for v in d["vereadores"]))
