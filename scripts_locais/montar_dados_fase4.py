#!/usr/bin/env python3
"""Fase 4: acrescenta ao site/dados/dados.json as finanças da Prefeitura e do município:
- despesas e receitas por órgão (API do TCE-SP), mensal da Prefeitura, maiores recebedores;
- balanço orçamentário e despesa por função (RREO, SICONFI).
Fontes: scripts_locais/prefeitura_tce.txt e scripts_locais/siconfi_rreo.txt. Pode rodar várias vezes."""
import json, os

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DADOS = os.path.join(R, "site", "dados", "dados.json")
d = json.load(open(DADOS, encoding="utf-8"))
NOMES = {"PM": "Prefeitura (administração direta)", "CM": "Câmara Municipal", "SAAE": "SAAE (água e esgoto)",
         "FPREV": "FUNSERV — Previdência", "FASSM": "FUNSERV — Assistência Médica",
         "PTS": "Parque Tecnológico de Sorocaba", "URBES": "URBES (trânsito e transporte)"}
RT_COD = {"URBES": "URBES", "PTS": "PTS", "FASSM": "FASSM", "FPREV": "FPREV", "PM": "PM", "SAAE": "SAAE"}

orgaos, meses, forn, pj, rec, recg, reca = {}, [], {}, {}, {}, {}, {}
for l in open(os.path.join(R, "scripts_locais", "prefeitura_tce.txt"), encoding="utf-8"):
    if l.startswith("#") or not l.strip():
        continue
    p = l.rstrip("\n").split("|")
    if p[0] == "A":
        ano, o = p[1], p[2]
        n, e, rf, an, li, pg = map(int, p[4:10])
        orgaos.setdefault(o, {})[ano] = {"meses": int(p[3]), "registros": n, "empenhado_liquido": e + rf - an, "liquidado": li, "pago": pg}
    elif p[0] == "M":
        meses.append([p[1], int(p[2]), int(p[3]), int(p[4]), int(p[5])])
    elif p[0] == "PJTOT":
        pj[p[1]] = {"qtd_pj": int(p[2]), "pago_pj": int(p[3]), "pago_pf": int(p[5]), "registros_pf": int(p[6])}
    elif p[0] == "F":
        forn.setdefault(p[1], []).append([p[2], p[3], int(p[4])])
    elif p[0] == "RT":
        rec.setdefault(p[2], {})[p[1]] = int(p[3])
    elif p[0] == "RG":
        recg.setdefault(p[1], {})[p[2] or "sem natureza"] = int(p[3])
    elif p[0] == "RA":
        reca.setdefault(p[1], []).append([p[2], int(p[3])])

# conferências internas
for ano in ("2025", "2026"):
    pm = [m for m in meses if m[0].startswith(ano + "-")]
    assert sum(m[4] for m in pm) == orgaos["PM"][ano]["pago"], ano
    assert sum(m[3] for m in pm) == orgaos["PM"][ano]["liquidado"], ano
    assert pj[ano]["pago_pj"] + pj[ano]["pago_pf"] == orgaos["PM"][ano]["pago"], ("PJ+PF", ano)
    assert sum(recg[ano].values()) == rec["PM"][ano], ("receita grupos", ano)
    # Câmara: o mesmo valor que já está publicado em despesas_camara
    assert orgaos["CM"][ano]["pago"] == d["despesas_camara"]["anos"][ano]["pago"], ("CM", ano)

sic = {"R": {}, "F": {}}
for l in open(os.path.join(R, "scripts_locais", "siconfi_rreo.txt"), encoding="utf-8"):
    if l.startswith("#") or not l.strip():
        continue
    p = l.rstrip("\n").split("|")
    if p[0] == "R":
        sic["R"].setdefault(p[1], {})[p[2]] = {k: int(v) for k, v in (x.split("=") for x in p[3].split(","))}
    elif p[0] == "F":
        sic["F"].setdefault(p[1], []).append([p[2], int(p[3]), int(p[4]), int(p[5]), int(p[6])])
for ano, fs in sic["F"].items():
    tot = [f for f in fs if f[0] == "TOTAL"][0]
    resto = [f for f in fs if f[0] != "TOTAL"]
    assert sum(f[3] for f in resto) == tot[3] and sum(f[4] for f in resto) == tot[4], ("funções", ano)

d["municipio"] = {
    "tce": {"fonte": "TCE-SP — API do Portal da Transparência Municipal (despesas e receitas)",
            "url": "https://transparencia.tce.sp.gov.br/municipio/sorocaba",
            "baixado_em": "10/12/2026", "periodo": "janeiro de 2025 a outubro de 2026",
            "nomes": NOMES, "orgaos": orgaos, "meses_prefeitura": meses,
            "fornecedores_prefeitura": forn, "credores_prefeitura": pj,
            "receitas": rec, "receitas_grupos_prefeitura": recg, "receitas_maiores_prefeitura": reca,
            "aviso": "Os valores de cada órgão vêm como foram enviados ao TCE. Repasses entre órgãos do próprio município (por exemplo, da Prefeitura para a previdência) aparecem como despesa de um e receita de outro: por isso os órgãos não devem ser somados entre si."},
    "siconfi": {"fonte": "Tesouro Nacional — SICONFI, Relatório Resumido da Execução Orçamentária (RREO)",
                "url": "https://siconfi.tesouro.gov.br/siconfi/pages/public/consulta_finbra_rreo/finbra_rreo_list.jsf",
                "api": "https://apidatalake.tesouro.gov.br/ords/siconfi/tt/rreo",
                "baixado_em": "10/12/2026", "periodos": {"2025": "ano completo (6º bimestre)", "2026": "janeiro a outubro (5º bimestre)"},
                "balanco": sic["R"], "funcoes": sic["F"],
                "aviso": "O RREO é consolidado: inclui Prefeitura, Câmara, autarquias e fundações. Valores sem as despesas intraorçamentárias (repasses entre órgãos do município). A diferença entre a soma das funções e o total da dotação é a reserva de contingência, que não pertence a nenhuma função."},
}
json.dump(d, open(DADOS, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print("ok", os.path.getsize(DADOS))
