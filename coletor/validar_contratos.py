#!/usr/bin/env python3
"""Confere site/dados/contratos.json antes de gravar/publicar. Sai com código 1 se algo estiver errado."""
import json
import os
import re
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ARQ = os.path.join(RAIZ, "site", "dados", "contratos.json")


def cnpj_ok(c):
    if not c or not re.fullmatch(r"\d{14}", c) or len(set(c)) == 1:
        return False
    def dv(base, pesos):
        s = sum(int(a) * b for a, b in zip(base, pesos)) % 11
        return "0" if s < 2 else str(11 - s)
    p1 = [5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2]
    d1 = dv(c[:12], p1)
    d2 = dv(c[:12] + d1, [6] + p1)
    return c[12:] == d1 + d2


def main():
    d = json.load(open(ARQ, encoding="utf-8"))
    erros, avisos = [], []
    L = d["contratos"]
    if len(L) < 100:
        erros.append(f"poucos contratos ({len(L)})")
    ids = [c["id"] for c in L]
    if len(ids) != len(set(ids)):
        erros.append("contratos duplicados (mesmo número de controle PNCP)")
    for c in L:
        if c["orgao"] not in d["orgaos"]:
            erros.append(f"{c['id']}: órgão fora de Sorocaba")
        if c["fornecedor_tipo"] == "PF" and (c["fornecedor_doc"] or "Pessoa física" not in c["fornecedor"]):
            erros.append(f"{c['id']}: dado de pessoa física exposto")
        if c["fornecedor_tipo"] == "PJ" and not cnpj_ok(c["fornecedor_doc"]):
            avisos.append(f"{c['id']}: CNPJ do fornecedor com dígito verificador inválido ({c['fornecedor_doc']})")
        if c["valor_global"] < 0 or c["valor_inicial"] < 0:
            erros.append(f"{c['id']}: valor negativo")
        if c["vigencia_inicio"] and c["vigencia_fim"] and c["vigencia_fim"] < c["vigencia_inicio"]:
            avisos.append(f"{c['id']}: vigência termina antes de começar")
    for a in avisos[:20]:
        print("AVISO:", a)
    if erros:
        print("REPROVADO:")
        for e in erros[:30]:
            print(" -", e)
        sys.exit(1)
    print(f"Contratos aprovados: {len(L)} ({len(avisos)} avisos)")


if __name__ == "__main__":
    main()
