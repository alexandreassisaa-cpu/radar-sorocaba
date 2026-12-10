#!/usr/bin/env python3
"""
Acrescenta ao site/dados/dados.json, a partir dos registros brutos desta pasta:
  - autoria principal x conjunta por tipo (contagens_2025_2026_principal.txt)
  - presença nas sessões (presenca_2025_2026.txt)
  - emendas parlamentares (emendas_por_vereador.txt)
  - despesas da Câmara pelo TCE-SP (despesas_camara_tce.txt)
Confere somas e para com erro se algo não bater. Uso: python3 scripts_locais/montar_dados_fase2b.py
"""
import json
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
DADOS = os.path.join(RAIZ, "site", "dados", "dados.json")


def linhas(nome):
    with open(os.path.join(AQUI, nome), encoding="utf-8") as f:
        return [l.rstrip("\n") for l in f if l.strip() and not l.startswith("#")]


def main():
    d = json.load(open(DADOS, encoding="utf-8"))
    por_id = {v["id"]: v for v in d["vereadores"]}
    por_nome = {v["nomeCompleto"].replace("(Toninho Corredor) ", ""): v for v in d["vereadores"]}

    # 1. autoria principal
    for l in linhas("contagens_2025_2026_principal.txt"):
        i, ano, total, baix, outro, tp = l.split("|")
        v = por_id[int(i)]
        a = v["anos"][ano]
        tipos, princ = {}, {}
        for x in tp.split():
            s, n, p = x.split(":")
            tipos[s] = int(n)
            princ[s] = int(p)
        assert int(total) == a["total"] and tipos == a["tipos"], (v["nome"], ano, "contagem diferente da publicada")
        a["tipos_principal"] = princ
        a["principal"] = sum(princ.values())
        a["apresentados_em_outro_ano"] = int(outro)

    # 2. presença — correspondência revisada nome do relatório -> id
    mapa = {
        "ALEXANDRE LUIZ CORREA": 40, "ANTONIO CARLOS SILVANO JUNIOR": 3, "ANTONIO CICERO DA SILVA": 39,
        "CAIO DE OLIVEIRA EGEA SLVEIRA": 4, "CRISTIANO ANUNCIAÇÃO DOS PASSOS": 6, "CÍCERO JOÃO DA SILVA": 5,
        "DYLAN ROBERTO VIANA DANTAS": 7, "FABIO SIMOA MENDES DO CARMO": 8, "FAUSTO SALVADOR PERES": 9,
        "FERNANDA SCHLIC GARCIA": 10, "FERNANDO ALVES LISBOA DINI": 11, "GERVINO CLÁUDIO GONÇALVES": 13,
        "HENRI JOSE ARIDA": 43, "IARA BERNARDI": 23, "ITALO GABRIEL MOREIRA": 2, "IZÍDIO DE BRITO CORREIA": 47,
        "JOSÉ VINÍCIUS CAMPOS AITH": 17, "JOÃO DONIZETI SILVESTRE": 22, "JUSSARA APARECIDA FERNANDES": 38,
        "LUÍS SANTOS PEREIRA FILHO": 18, "PÉRICLES RÉGIS MENDONÇA DE LIMA": 19, "RAFAEL DOMINGOS MILITÃO": 48,
        "RAUL MARCELO DE SOUZA": 41, "ROBERTO MACHADO DE FREITAS": 44, "RODOLFO ANTONIO LIMA DE OLIVEIRA": 45,
        "ROGERIO PEREIRA MARQUES": 46, "TATIANE COSTA DOS SANTOS": 42,
    }
    assert len(set(mapa.values())) == len(mapa) == 27
    por_sessao = {}
    for v in d["vereadores"]:
        v["presenca"] = {}
    for l in linhas("presenca_2025_2026.txt"):
        nome, ano, tipo, n, p, aj = l.split("|")
        n, p, aj = int(n), int(p), int(aj)
        assert p + aj == n, l
        v = por_id[mapa[nome]]
        v["presenca"].setdefault(ano, {})[tipo] = [n, p, aj]
        por_sessao.setdefault((ano, tipo), 0)
        por_sessao[(ano, tipo)] += n
    sessoes = {"2025": {"O": 79, "E": 19}, "2026": {"O": 68, "E": 8}}
    for (ano, tipo), soma in por_sessao.items():
        assert soma == sessoes[ano][tipo] * 25, (ano, tipo, soma)  # cada sessão lista 25 vereadores
    d["presenca_info"] = {
        "fonte": "Câmara Municipal de Sorocaba — Arquivos Públicos — Lista de presença dos Vereadores (relatórios mensais em PDF)",
        "url": "https://www.camarasorocaba.sp.gov.br/arquivos_publicos.html?id=5e3f0d0305d7040f28b44772",
        "periodo": "janeiro de 2025 a outubro de 2026",
        "lido_em": "10/12/2026",
        "sessoes_com_relatorio": sessoes,
        "sem_relatorio": [
            "Sessão Extraordinária nº 19/2025 (27/11/2025): o arquivo de novembro de 2025 não tem texto legível",
            "Sessão Extraordinária nº 20/2025 (02/12/2025): não aparece no relatório de dezembro de 2025",
            "Sessões solenes: a Câmara não publica relatório de presença",
            "Novembro e dezembro de 2026: relatórios ainda não publicados",
        ],
        "situacoes_encontradas": ["Presença", "Ausência Justificada"],
    }

    # 3. emendas — por nome completo (associação já conferida pelo número da emenda)
    tot = {}
    for v in d["vereadores"]:
        v["emendas"] = {}
    for l in linhas("emendas_por_vereador.txt"):
        nome, ex, n, ent, sec, valor, emp, liq, pago = l.split("|")
        v = por_nome[nome]
        reg = dict(n=int(n), entidades=int(ent), secretarias=int(sec), valor=int(valor),
                   empenhado=int(emp), liquidado=int(liq), pago=int(pago))
        assert reg["pago"] <= reg["liquidado"] <= reg["empenhado"], l
        v["emendas"][ex] = reg
        t = tot.setdefault(ex, dict(n=0, valor=0, empenhado=0, liquidado=0, pago=0))
        for k in t:
            t[k] += reg[k]
    assert tot["2026"]["n"] == 950 and tot["2027"]["n"] == 679, tot
    d["emendas_info"] = {
        "fonte": "Portal de Transparência — Emendas Parlamentares da Câmara Municipal de Sorocaba",
        "url": "https://www.scmweb.com.br/processos/index.php?p289=&page=sobre&pg=transparencia_emendas",
        "baixado_em": "10/12/2026",
        "totais": tot,
        "observacoes": [
            "Exercício 2025: o portal não tem emendas cadastradas.",
            "Exercício 2027: orçamento do ano que vem; ainda não há execução (empenho, liquidação, pagamento).",
            "No portal, Rodolfo Oliveira aparece como \"RODOLFO GANEM\"; a correspondência foi conferida pelo número oficial de cada emenda.",
            "Rafael Militão (2026): valor empenhado (R$ 3.941.131,68) maior que o valor destinado (R$ 3.351.140,32), como publicado no portal.",
            "1 emenda de 2026 (nº 543, Fausto Peres, R$ 100,00) não tem tipo informado no portal.",
        ],
    }

    # 4. despesas da Câmara (TCE-SP)
    meses, forn = [], {}
    for l in linhas("despesas_camara_tce.txt"):
        p = l.split("|")
        if p[0] == "FORN":
            forn.setdefault(p[1], []).append([p[2], p[3], int(p[4])])
        else:
            meses.append([p[0]] + [int(x) for x in p[1:]])
    anos = {}
    for m in meses:
        a = anos.setdefault(m[0][:4], dict(meses=0, empenhado=0, reforco=0, anulacao=0, liquidado=0, pago=0, pago_pf=0))
        a["meses"] += 1
        for k, i in (("empenhado", 2), ("reforco", 3), ("anulacao", 4), ("liquidado", 5), ("pago", 6), ("pago_pf", 7)):
            a[k] += m[i]
    for a in anos.values():
        a["empenhado_liquido"] = a["empenhado"] + a["reforco"] - a["anulacao"]
    assert anos["2025"]["empenhado_liquido"] == 8163112156, anos["2025"]["empenhado_liquido"]
    d["despesas_camara"] = {
        "fonte": "Tribunal de Contas do Estado de São Paulo — API do Portal da Transparência Municipal (dados enviados pela Câmara)",
        "url": "https://transparencia.tce.sp.gov.br/municipio/sorocaba",
        "api": "https://transparencia.tce.sp.gov.br/api/json/despesas/sorocaba/{ano}/{mes}",
        "baixado_em": "10/12/2026",
        "periodo": "janeiro de 2025 a outubro de 2026",
        "meses": meses,
        "anos": anos,
        "fornecedores": forn,
        "conferencia": "2025: empenhado líquido calculado (R$ 81.631.121,56) igual ao valor \"Realizado\" do resumo de despesas do portal de transparência da Câmara (R$ 81.631.122). 2026: R$ 102,1 milhões até outubro (TCE) e R$ 103,3 milhões até 09/12/2026 (portal da Câmara).",
    }
    d["atualizacoes"] = {
        "proposicoes": "10/12/2026", "presenca": "10/12/2026", "emendas": "10/12/2026", "despesas": "10/12/2026",
    }
    with open(DADOS, "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, separators=(",", ":"))
    print("ok: dados.json atualizado", os.path.getsize(DADOS), "bytes")


if __name__ == "__main__":
    try:
        main()
    except AssertionError as e:
        print("ERRO de conferência:", e)
        sys.exit(1)
