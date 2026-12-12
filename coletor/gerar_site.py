#!/usr/bin/env python3
"""
Embute os dados validados (site/dados/dados.json) dentro de site/index.html.

Por quê: a página passa a mostrar os números imediatamente, sem depender de uma
segunda requisição, e quem não executa JavaScript (leitores de tela antigos,
buscadores, ferramentas de consulta) vê um resumo estático com números reais
em vez de "Carregando".

Pode ser executado várias vezes: substitui sempre o mesmo trecho.
Uso: python3 coletor/gerar_site.py
"""
import html
import json
import os
import re
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGINA = os.path.join(RAIZ, "site", "index.html")
DADOS = os.path.join(RAIZ, "site", "dados", "dados.json")

GRUPOS = {"IND": "Pedidos de melhorias", "REQ": "Perguntas e cobranças", "CPI": "Perguntas e cobranças",
          "MOC": "Homenagens e decisões da Câmara", "PDL": "Homenagens e decisões da Câmara",
          "PLO": "Projetos de lei", "PLC": "Projetos de lei", "PELOM": "Projetos de lei"}


def fmt(n):
    return f"{n:,}".replace(",", ".")


def estatico(d):
    e = html.escape
    r = d["resumo"]
    tot = sum(x["total"] for x in r.values())
    grupos = {}
    for x in r.values():
        for s, n in x["tipos"].items():
            g = GRUPOS.get(s)
            if g:
                grupos[g] = grupos.get(g, 0) + n
    linhas = [f"<li>{e(g)}: {fmt(n)}</li>" for g, n in grupos.items()]
    vs = sorted(d["vereadores"], key=lambda v: v["nome"])
    lv = "".join(
        f"<li>{e(v['nome'])} ({e(v['partido'])}): {fmt(v['anos'].get('2025', {}).get('total', 0))} propostas em 2025, "
        f"{fmt(v['anos'].get('2026', {}).get('total', 0))} em 2026</li>" for v in vs)
    return (f'<div class="estatico"><h2>Resumo dos dados oficiais (atualizado em {e(d["coletado"])})</h2>'
            f"<p>Propostas apresentadas pelos vereadores em 2025 e 2026 (cada uma contada uma vez): <strong>{fmt(tot)}</strong>.</p>"
            f"<ul>{''.join(linhas)}</ul><p>Vereadores, em ordem alfabética:</p><ul>{lv}</ul>"
            f'<p>Fonte: <a href="https://sorocaba.camarasempapel.com.br/spl/dados-abertos.aspx">dados abertos da Câmara Municipal de Sorocaba</a>. '
            f'Dados completos: <a href="dados/dados.json">dados.json</a>. A versão completa da página precisa de JavaScript.</p></div>')


def main():
    d = json.load(open(DADOS, encoding="utf-8"))
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import fotos  # só entram fotos com registro completo e arquivo presente
    d["fotos"] = fotos.aprovadas(converter=False)
    for vid, f in d["fotos"].items():
        webp = os.path.join(RAIZ, "site", "assets", "vereadores", f"{vid}.webp")
        if os.path.isfile(webp):
            f["arquivo"] = f"assets/vereadores/{vid}.webp"
    pagina = open(PAGINA, encoding="utf-8").read()
    js = json.dumps(d, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")

    novo, n1 = re.subn(r'(<script id="dados-embutidos" type="application/json">).*?(</script>)',
                       lambda m: m.group(1) + js + m.group(2), pagina, count=1, flags=re.S)
    novo, n2 = re.subn(r'(<meta name="radar:atualizado" content=")[^"]*(">)',
                       lambda m: m.group(1) + html.escape(d["coletado"]) + m.group(2), novo, count=1)
    novo, n3 = re.subn(r'(<div class="wrap" id="estatico">).*?(</div>\s*\n\s*<!-- INÍCIO -->)',
                       lambda m: m.group(1) + estatico(d) + m.group(2), novo, count=1, flags=re.S)
    if (n1, n2, n3) != (1, 1, 1):
        print("ERRO: marcadores não encontrados em site/index.html", (n1, n2, n3))
        sys.exit(1)
    open(PAGINA, "w", encoding="utf-8").write(novo)
    print("ok: dados embutidos em site/index.html,", len(novo), "bytes")


if __name__ == "__main__":
    main()
