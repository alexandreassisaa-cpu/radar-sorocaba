#!/usr/bin/env python3
"""
Validação antes de publicar (RADAR SOROCABA).

Lê saida_coleta/dados.json e pedidos.json. Se TODAS as verificações passarem,
copia os arquivos para site/dados/. Se alguma falhar, sai com erro e o site
continua com a última versão válida.

Verificações:
  - estrutura e campos obrigatórios;
  - número de vereadores plausível (entre 20 e 40; a Câmara tem 20 cadeiras + suplentes);
  - para cada vereador e ano: itens baixados == total informado pela API;
  - nenhum total caiu mais de 10% em relação à versão publicada (dados antigos não somem);
  - nenhuma proposição repetida dentro do mesmo vereador e ano;
  - datas das proposições dentro do ano declarado;
  - data da coleta não está no futuro.
"""
import datetime as dt
import json
import os
import shutil
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOVO = os.path.join(RAIZ, "saida_coleta")
PUBLICADO = os.path.join(RAIZ, "site", "dados")
erros, avisos = [], []


def carregar(p):
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def main():
    d = carregar(os.path.join(NOVO, "dados.json"))
    pedidos = carregar(os.path.join(NOVO, "pedidos.json"))
    antigo = None
    if os.path.exists(os.path.join(PUBLICADO, "dados.json")):
        antigo = carregar(os.path.join(PUBLICADO, "dados.json"))

    for campo in ("coletado_iso", "vereadores", "sessoes", "periodo_inicio"):
        if campo not in d:
            erros.append(f"campo ausente: {campo}")
    if erros:
        return

    if dt.date.fromisoformat(d["coletado_iso"]) > dt.date.today():
        erros.append("data de coleta no futuro")

    n = len(d["vereadores"])
    if not 20 <= n <= 40:
        erros.append(f"número de vereadores fora do esperado: {n}")
    if len(d["sessoes"]) < 100:
        erros.append(f"poucas sessões: {len(d['sessoes'])}")

    ant = {}
    if antigo:
        for v in antigo["vereadores"]:
            for a, x in v["anos"].items():
                ant[(v["id"], a)] = x["total"]

    for v in d["vereadores"]:
        for campo in ("id", "autorID", "nome", "partido", "situacao", "anos"):
            if not v.get(campo) and v.get(campo) != 0:
                erros.append(f"{v.get('nome')}: campo vazio {campo}")
        for a, x in v["anos"].items():
            if x["baixados"] != x["total"]:
                erros.append(f"{v['nome']} {a}: baixados {x['baixados']} ≠ total {x['total']}")
            if sum(x["tipos"].values()) != x["baixados"]:
                erros.append(f"{v['nome']} {a}: soma dos tipos ≠ baixados")
            velho = ant.get((v["id"], a))
            if velho and x["total"] < velho * 0.9:
                erros.append(f"{v['nome']} {a}: total caiu de {velho} para {x['total']}")
        ids = [p["id"] for p in (v.get("projetos") or [])]
        if len(ids) != len(set(ids)):
            erros.append(f"{v['nome']}: projeto repetido")
        for p in (v.get("projetos") or []):
            if p["d"] and p["d"][-4:] != str(p["a"]):
                avisos.append(f"{v['nome']}: projeto {p['s']} {p['n']}/{p['a']} com data {p['d']}")

    # autoria principal nunca passa do total
    for v in d["vereadores"]:
        for a, x in v["anos"].items():
            if "principal" in x and x["principal"] > x["total"]:
                erros.append(f"{v['nome']} {a}: autor principal ({x['principal']}) maior que o total")

    # presença: cada sessão do relatório lista 25 cadeiras; presença + justificadas ≤ listadas
    pi = d.get("presenca_info")
    if pi:
        if set(pi.get("situacoes_encontradas", [])) - {"Presença", "Ausência Justificada"}:
            erros.append(f"presença: situação nova nos relatórios: {pi['situacoes_encontradas']} (revisar o site antes)")
        for ano, tipos in pi["sessoes_com_relatorio"].items():
            for t, nsess in tipos.items():
                soma = sum(v.get("presenca", {}).get(ano, {}).get(t, [0])[0] for v in d["vereadores"])
                if soma != 25 * nsess:
                    erros.append(f"presença {ano} {t}: {soma} registros para {nsess} sessões (esperado {25 * nsess})")
        for v in d["vereadores"]:
            for ano, tipos in v.get("presenca", {}).items():
                for t, (n, pr, aj) in tipos.items():
                    if pr + aj > n:
                        erros.append(f"presença {v['nome']} {ano} {t}: soma maior que sessões")

    # emendas: pago ≤ liquidado ≤ empenhado; totais batem com a soma por vereador
    ei = d.get("emendas_info")
    if ei:
        for ano, tot in ei["totais"].items():
            soma = sum(v.get("emendas", {}).get(ano, {}).get("n", 0) for v in d["vereadores"])
            if soma != tot["n"]:
                erros.append(f"emendas {ano}: soma por vereador {soma} ≠ total {tot['n']}")
        for v in d["vereadores"]:
            for ano, e in v.get("emendas", {}).items():
                if not e["pago"] <= e["liquidado"] <= e["empenhado"]:
                    erros.append(f"emendas {v['nome']} {ano}: pago/liquidado/empenhado fora de ordem")

    # despesas: valores anuais = soma dos meses; pago ≤ liquidado ≤ empenhado líquido (tolerância de restos)
    dc = d.get("despesas_camara")
    if dc:
        for ano, x in dc["anos"].items():
            ms = [m for m in dc["meses"] if m[0].startswith(ano + "-")]
            if sum(m[6] for m in ms) != x["pago"]:
                erros.append(f"despesas {ano}: pago anual ≠ soma dos meses")
            if x["pago"] < 0 or x["empenhado_liquido"] <= 0:
                erros.append(f"despesas {ano}: valores inválidos")
            if x["pago"] > x["liquidado"] * 1.02:
                avisos.append(f"despesas {ano}: pago maior que liquidado (restos a pagar?)")

    # eleição 2024 (TSE): soma dos grupos de bens = total; votos não negativos
    for v in d["vereadores"]:
        e = v.get("eleicao")
        if e:
            if sum(e["bens_grupos"].values()) != e["bens_total"]:
                erros.append(f"TSE {v['nome']}: soma dos grupos de bens diferente do total")
            if e["votos"] is None or e["votos"] < 0:
                erros.append(f"TSE {v['nome']}: votos inválidos")

    ids = [p[0] for p in pedidos]
    if len(ids) != len(set(ids)):
        erros.append("pedidos repetidos em pedidos.json")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        erros.append(f"falha ao validar: {e}")
    for a in avisos[:50]:
        print("AVISO:", a)
    if erros:
        for e in erros:
            print("ERRO:", e)
        print(f"\nValidação REPROVADA ({len(erros)} erros). Nada foi publicado.")
        sys.exit(1)
    os.makedirs(PUBLICADO, exist_ok=True)
    for nome in ("dados.json", "pedidos.json"):
        shutil.copy2(os.path.join(NOVO, nome), os.path.join(PUBLICADO, nome))
    print("Validação aprovada. Dados copiados para site/dados/.")
