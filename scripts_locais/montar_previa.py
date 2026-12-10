import json
info = """39|2459|Toninho Corredor|(Toninho Corredor) Antonio Cicero da Silva|AGIR|19|ATIVO|não participa|25|(15) 3238-1194
40|2457|Alexandre da Horta|Alexandre Luiz Corrêa|SOLIDARIEDADE|19|ATIVO|não participa||(15) 3238-1193
3|2094|Silvano Júnior|Antônio Carlos Silvano Júnior|REPUBLICANOS|19|ATIVO|não participa|01|(15) 3238-1131
5|2145|Cícero João|Cícero João da Silva|PSB|19|ATIVO|não participa|14|
7|2148|Dylan Dantas|Dylan Roberto Viana Dantas|PL|19|ATIVO|não participa|04|
10|2088|Fernanda Garcia|Fernanda Schlic Garcia|PSOL|19|ATIVO|não participa|17|
11|2023|Fernando Dini|Fernando Alves Lisboa Dini|PP|19|ATIVO|não participa|18|
43|2458|Henri Arida|Henri José Arida|MDB|19|ATIVO|não participa||(15) 3238-1191
23|2090|Iara Bernardi|Iara Bernardi|PT|19|ATIVO|não participa|13|
2|2144|Ítalo Moreira|Ítalo Gabriel Moreira|MISSÃO|19|ATIVO|não participa|05|(15) 3238-1111
47|2010|Izídio de Brito|Izídio de Brito Correia|PT|19|ATIVO|não participa||(15) 3238-1133
17|2146|Vinícius Aith|José Vinícius Campos Aith|REPUBLICANOS|19|ATIVO|não participa|10|
38|2460|Jussara Fernandes|Jussara Aparecida Fernandes|REPUBLICANOS|19|ATIVO|não participa|9|(15) 3238-1151
19|2091|Péricles Régis|Péricles Régis Mendonça de Lima|AGIR|19|LICENCIADO|não participa|14|
48|2095|Rafael Militão|Rafael Domingos Militão|REPUBLICANOS|19|INATIVO|não participa|10|(15) 3238-1140
41|2115|Raul Marcelo|Raul Marcelo de Souza|PSOL|19|ATIVO|não participa||(15) 3238-1190
44|2461|Roberto Freitas|Roberto Machado de Freitas|PL|19|ATIVO|não participa|22|(15) 3238-1192
45|2462|Rodolfo Oliveira|Rodolfo Antônio Lima de Oliveira|PODEMOS|19|ATIVO|não participa||(15) 3238-1142
46|2463|Rogério Marques|Rogério Pereira Marques|MDB|19|ATIVO|não participa||(15) 3238-1145
42|2464|Tatiane Costa|Tatiane Costa dos Santos|PL|19|ATIVO|não participa||(15) 3238-1136
18|2015|Pr. Luís Santos|Luís Santos Pereira Filho|REPUBLICANOS|19|ATIVO|Presidente|07|
4|2158|Caio Oliveira|Caio de Oliveira Egea Silveira|REPUBLICANOS|19|ATIVO|1º Vice-Presidente|19|
13|2008|Cláudio Sorocaba|Gervino Cláudio Gonçalves|PSD|19|ATIVO|2º Vice-Presidente|16|
6|2147|Cristiano Passos|Cristiano Anunciação dos Passos|REPUBLICANOS|19|ATIVO|3º Vice-Presidente|11|(15) 3238-1141
9|2087|Fausto Peres|Fausto Salvador Peres|PODEMOS|19|ATIVO|1º Secretário|08|
22|2011|João Donizeti|João Donizeti Silvestre|UNIÃO|19|ATIVO|2º Secretário|20|(15) 3238-1147
8|2149|Fábio Simoa|Fábio Simoa Mendes Do Carmo Leite|REPUBLICANOS|19|ATIVO|3º Secretário|02|"""
cont = """39|2025|470|470|EME:17 EMELOA:48 IND:202 OFLEG:7 PDL:14 PLO:11 REQ:171
39|2026|569|569|EMELOA:30 IND:481 OFLEG:1 PDL:4 PLO:2 REQ:51
40|2025|569|569|EME:23 EMELOA:44 IND:379 MOC:3 OFLEG:12 PDL:7 PLO:25 PRE:1 PS:7 REQ:68
40|2026|603|603|EME:10 EMELOA:43 IND:420 OFLEG:6 PDL:6 PLO:13 PS:2 REQ:103
3|2025|143|143|EME:10 EMELOA:47 IND:1 OFLEG:6 PDL:2 PLO:11 REQ:66
3|2026|74|74|EME:3 EMELOA:32 OFLEG:2 PDL:1 PELOM:3 PLO:10 PS:1 REQ:22
5|2025|238|238|EME:10 EMELOA:23 IND:143 MOC:2 OFLEG:8 PDL:4 PLO:9 REQ:39
5|2026|186|186|CPI:1 EME:1 EMELOA:23 IND:106 MOC:1 OFLEG:3 PDL:5 PLO:4 REQ:42
7|2025|573|573|CPI:1 EME:13 EMELOA:39 IND:139 MOC:6 OFLEG:19 PDL:18 PLO:25 PS:1 REQ:312
7|2026|594|594|CPI:1 EME:4 EMELOA:32 IND:227 MOC:2 OFLEG:4 PDL:18 PELOM:1 PLO:19 PRE:1 PS:1 REQ:284
10|2025|338|338|EME:32 EMELOA:48 IND:54 MOC:7 OFLEG:12 PLO:10 PRE:1 PS:2 REQ:172
10|2026|192|192|CPI:1 EME:3 EMELOA:36 IND:38 OFLEG:4 PDL:2 PLO:6 REQ:102
11|2025|483|483|EME:6 EMELOA:73 IND:281 MOC:2 OFLEG:13 PDL:25 PLO:22 PRE:2 REQ:59
11|2026|332|332|EME:3 EMELOA:31 IND:189 MOC:1 OFLEG:7 PDL:18 PLO:10 PRE:1 REQ:72
43|2025|218|218|EME:15 EMELOA:29 IND:31 MOC:4 OFLEG:16 PDL:11 PLO:17 PRE:1 REQ:94
43|2026|308|308|CPI:1 EME:5 EMELOA:32 IND:3 MOC:1 OFLEG:13 PDL:10 PELOM:2 PLO:15 PS:1 REQ:225
23|2025|255|255|EME:35 EMELOA:54 IND:2 MOC:4 OFLEG:55 PDL:3 PLO:13 PS:2 REQ:87
23|2026|128|128|CPI:1 EME:23 EMELOA:27 IND:2 MOC:2 OFLEG:5 PDL:2 PLO:3 PRE:2 REQ:61
2|2025|1693|1693|EME:84 EMELOA:50 IND:928 MOC:10 OFLEG:71 PDL:48 PELOM:3 PLO:125 PRE:5 PS:30 REQ:339
2|2026|1078|1078|CPI:1 EME:66 EMELOA:48 IND:491 MOC:18 OFLEG:28 PDL:42 PELOM:1 PLO:91 PS:3 REQ:286 SUBEM:3
47|2025|383|383|EME:49 EMELOA:34 IND:76 MOC:2 OFLEG:16 PDL:5 PLO:15 PRE:1 PS:4 REQ:181
47|2026|430|430|CPI:2 EME:3 EMELOA:36 IND:200 MOC:4 OFLEG:4 PDL:3 PLO:6 PRE:1 REQ:171
17|2025|2|2|OFLEG:2
17|2026|263|263|CPI:1 EME:1 EMELOA:28 IND:128 OFLEG:8 PDL:4 PELOM:1 PLO:5 PS:1 REQ:86
38|2025|364|364|EME:23 EMELOA:53 IND:86 MOC:3 OFLEG:24 PLO:34 PRE:1 PS:7 REQ:133
38|2026|223|223|EME:1 EMELOA:18 IND:81 MOC:4 OFLEG:6 PDL:5 PELOM:3 PLO:6 REQ:99
19|2025|15|15|IND:9 PLO:1 REQ:5
19|2026|0|0|
48|2025|564|564|EME:12 EMELOA:47 IND:223 MOC:5 OFLEG:24 PDL:8 PLO:27 PS:3 REQ:215
48|2026|12|12|IND:9 REQ:3
41|2025|721|721|EME:11 EMELOA:31 IND:364 MOC:1 OFLEG:13 PDL:2 PLO:11 PRE:2 PS:4 REQ:282
41|2026|556|556|EME:15 EMELOA:34 IND:345 OFLEG:6 PLO:6 REQ:150
44|2025|443|443|CPI:1 EME:65 EMELOA:32 IND:134 MOC:11 OFLEG:26 PDL:31 PLO:43 PRE:2 PS:7 REQ:91
44|2026|242|242|CPI:1 EME:4 EMELOA:22 IND:88 OFLEG:5 PDL:15 PLO:10 PS:1 REQ:96
45|2025|284|284|EME:7 EMELOA:62 IND:113 OFLEG:27 PDL:2 PLO:38 REQ:35
45|2026|399|399|EME:1 EMELOA:30 IND:272 OFLEG:4 PDL:3 PELOM:2 PLO:4 PRE:1 REQ:82
46|2025|561|561|EME:12 EMELOA:19 IND:451 MOC:1 OFLEG:3 PDL:1 PLO:25 REQ:49
46|2026|450|450|EME:2 EMELOA:24 IND:366 OFLEG:3 PDL:12 PELOM:1 PLO:14 REQ:28
42|2025|273|273|CPI:1 EME:9 EMELOA:23 IND:65 MOC:8 OFLEG:17 PDL:4 PLO:17 PS:2 REQ:127
42|2026|305|305|EME:1 EMELOA:22 IND:5 MOC:7 OFLEG:3 PDL:4 PLO:2 REQ:261
18|2025|415|415|EME:2 EMELOA:66 IND:131 MOC:2 OFLEG:31 OFLGEX:1 PDL:9 PELOM:1 PLO:57 PRE:15 REQ:100
18|2026|388|388|EME:7 EMELOA:45 IND:63 MOC:3 OFLEG:14 PDL:14 PELOM:3 PLO:44 PRE:10 REQ:185
4|2025|148|148|EME:12 EMELOA:31 OFLEG:13 PDL:14 PELOM:3 PLO:27 PRE:14 PS:3 REQ:31
4|2026|105|105|EME:2 EMELOA:31 IND:1 OFLEG:5 PDL:12 PELOM:3 PLO:8 PRE:7 REQ:36
13|2025|323|323|EME:3 EMELOA:61 IND:144 OFLEG:4 PDL:2 PELOM:1 PLO:13 PRE:14 PS:1 REQ:80
13|2026|276|276|EME:1 EMELOA:40 IND:134 OFLEG:5 PDL:13 PELOM:3 PLO:13 PRE:7 REQ:60
6|2025|535|535|EME:13 EMELOA:56 IND:151 OFLEG:15 PDL:6 PELOM:2 PLO:25 PRE:15 PS:1 REQ:251
6|2026|538|538|EME:4 EMELOA:27 IND:148 MOC:3 OFLEG:6 PDL:16 PELOM:3 PLO:12 PRE:8 PS:1 REQ:310
9|2025|327|327|EME:24 EMELOA:54 IND:113 MOC:3 OFLEG:19 PDL:5 PELOM:1 PLO:23 PRE:14 REQ:71
9|2026|248|248|CPI:1 EME:8 EMELOA:49 IND:64 MOC:3 OFLEG:3 PDL:18 PELOM:3 PLO:13 PRE:7 REQ:79
22|2025|650|650|EME:55 EMELOA:54 IND:226 OFLEG:31 PDL:11 PELOM:1 PLO:43 PRE:14 PS:5 REQ:210
22|2026|585|585|CPI:1 EME:18 EMELOA:44 IND:249 OFLEG:10 PDL:14 PELOM:3 PLO:35 PRE:7 PS:2 REQ:202
8|2025|1360|1360|EME:15 EMELOA:52 IND:927 OFLEG:9 PDL:6 PELOM:1 PLO:122 PRE:15 PS:3 REQ:210
8|2026|1949|1949|CPI:1 EME:11 EMELOA:77 IND:1522 MOC:2 OFLEG:11 PDL:16 PELOM:3 PLO:47 PRE:8 REQ:251"""
com = open('scripts_locais/comissoes.txt', encoding='utf-8').read().strip().splitlines()
comis = {}
for l in com:
    i, n, c = l.split('|')
    comis.setdefault(int(i), []).append([n, 'Membro' if c == 'M' else c])
anos = {}
for l in cont.splitlines():
    i, y, tot, baix, tp = l.split('|')
    tipos = {k: int(n) for k, n in (x.split(':') for x in tp.split())} if tp.strip() else {}
    assert sum(tipos.values()) == int(baix) == int(tot), l
    anos.setdefault(int(i), {})[y] = {"total": int(tot), "baixados": int(baix), "tipos": tipos}
vs = []
for l in info.splitlines():
    f = l.split('|')
    i = int(f[0])
    vs.append({"id": i, "autorID": f[1], "nome": f[2], "nomeCompleto": f[3], "partido": f[4], "legislatura": f[5],
               "situacao": f[6], "mesa": f[7], "gabinete": f[8], "telefone": f[9], "comissoes": comis.get(i, []),
               "frequencia_publicada": False, "anos": anos[i], "projetos": None})
resumo = {"2025": {"total": 12136, "tipos": {"OFLEG": 490, "PDL": 231, "IND": 5373, "REQ": 3453, "PLO": 736, "EMELOA": 1130, "EME": 541, "PS": 72, "MOC": 69, "PRE": 32, "CPI": 1, "PELOM": 7, "OFLGEX": 1}},
          "2026": {"total": 10815, "tipos": {"IND": 5631, "EMELOA": 861, "REQ": 3285, "PLO": 370, "PDL": 221, "OFLEG": 162, "EME": 191, "PS": 13, "PELOM": 5, "CPI": 8, "MOC": 47, "PRE": 18, "SUBEM": 3}}}
for a, r in resumo.items():
    assert sum(r["tipos"].values()) == r["total"], a
camara = {"2025": {"EME": 610, "PS": 74, "VET": 22, "PLO": 840, "PRE": 33, "PDL": 231, "MOC": 69, "PELOM": 7, "REQ": 3457, "IND": 5374, "CPI": 1, "OFLEG": 498, "EMELOA": 1130, "OFLGEX": 47},
          "2026": {"EME": 216, "PS": 14, "VET": 5, "PLO": 415, "PRE": 18, "PLC": 1, "PDL": 222, "MOC": 47, "PELOM": 5, "REQ": 3286, "IND": 5631, "CPI": 8, "OFLEG": 164, "EMELOA": 861, "SUBEM": 3, "OFLGEX": 22}}
tipo_id = {"EME": 12, "PS": 13, "VET": 16, "PLO": 24, "PRE": 25, "PLC": 26, "PDL": 27, "MOC": 28, "PELOM": 29, "REQ": 30, "IND": 31, "CPI": 32, "OFLEG": 178, "EMELOA": 179, "SUBEM": 180, "OFLGEX": 192}
sr = {"2025": {"Ordinária": 79, "Extraordinária": 21, "Solene": 127}, "2026": {"Ordinária": 80, "Extraordinária": 10, "Solene": 114}}
out = {"versao": 1, "coletado": "10/12/2026", "coletado_iso": "2026-12-10", "periodo_inicio": "2025-01-01", "ate": "10/12/2026",
       "fonte": "https://sorocaba.camarasempapel.com.br/spl/dados-abertos.aspx",
       "observacao": "Prévia: coleta feita em 10/12/2026 pelo navegador, com o mesmo método do robô. A lista de projetos de lei e o arquivo de pedidos serão gerados pela primeira coleta automática.",
       "vereadores": vs, "resumo": resumo, "camara_total": camara, "tipo_id": tipo_id, "sessoes_resumo": sr}
# conferências internas
assert len(vs) == 27 and sum(len(v["comissoes"]) for v in vs) == 174
soma = sum(v["anos"][a]["total"] for v in vs for a in v["anos"])
assert soma == 23381, soma
json.dump(out, open('site/dados/dados.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print('ok', len(vs), soma, sum(len(v["comissoes"]) for v in vs))
