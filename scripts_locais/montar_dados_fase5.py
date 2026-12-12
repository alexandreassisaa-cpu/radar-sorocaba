#!/usr/bin/env python3
"""Fase 5 (Radar Cidadão): acrescenta ao dados.json os contatos institucionais verificados
(scripts_locais/contatos_oficiais.json). Pode rodar várias vezes."""
import json, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DADOS = os.path.join(R, "site", "dados", "dados.json")
d = json.load(open(DADOS, encoding="utf-8"))
c = json.load(open(os.path.join(R, "scripts_locais", "contatos_oficiais.json"), encoding="utf-8"))
ids = {str(v["id"]) for v in d["vereadores"]}
assert ids == set(c["vereadores"]), ids ^ set(c["vereadores"])
for v in d["vereadores"]:
    x = c["vereadores"][str(v["id"])]
    assert x["email"] and "@" in x["email"] and x["telefones"], v["id"]
    v["contato"] = x
d["contatos_info"] = {"verificado_em": c["verificado_em"], "fonte_ficha": c["fonte_ficha"], "fonte_formulario": c["fonte_formulario"], "obs": c["_info"]}
d["prefeitura_canais"] = c["prefeitura"]
json.dump(d, open(DADOS, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print("ok", len(d["vereadores"]))
