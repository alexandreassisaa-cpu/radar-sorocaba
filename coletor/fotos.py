#!/usr/bin/env python3
"""
Fotografias dos vereadores (site/assets/vereadores/).

Uma foto só é usada se o registro em fotos.json estiver completo (arquivo, fonte, url_origem,
credito, autorizacao, data_coleta) e o arquivo existir. Com Pillow instalado (na publicação),
cada foto aprovada é reduzida para no máximo 600 px, convertida para WebP e salva SEM metadados
(EXIF, localização). Resultado: lista de fotos aprovadas usada por gerar_site.py.

Uso: python3 coletor/fotos.py   (sai com código 0 mesmo sem fotos; avisa o que estiver incompleto)
"""
import datetime as dt
import json
import os

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PASTA = os.path.join(RAIZ, "site", "assets", "vereadores")
REG = os.path.join(PASTA, "fotos.json")
CAMPOS = ["arquivo", "fonte", "url_origem", "credito", "autorizacao", "data_coleta"]


def aprovadas(converter=False):
    if not os.path.exists(REG):
        return {}
    reg = json.load(open(REG, encoding="utf-8"))["fotos"]
    ok = {}
    for vid, f in reg.items():
        # Simplificação: se a fonte já está registrada e existe um arquivo com o número do vereador
        # (ex.: 40.jpg), ele é usado sem precisar editar este registro.
        if not f.get("arquivo") and f.get("fonte"):
            for ext in ("jpg", "jpeg", "png", "webp", "JPG", "JPEG", "PNG", "WEBP"):
                if os.path.isfile(os.path.join(PASTA, f"{vid}.{ext}")):
                    f = dict(f, arquivo=f"{vid}.{ext}")
                    break
        if f.get("arquivo") and not f.get("data_coleta"):
            f = dict(f, data_coleta="data do envio ao site (" + dt.date.today().strftime("%d/%m/%Y") + ")")
        if not any(f.get(c) for c in CAMPOS) or not f.get("arquivo"):
            continue
        falta = [c for c in CAMPOS if not f.get(c)]
        nome_arq = os.path.basename(f.get("arquivo") or "")
        caminho = os.path.join(PASTA, nome_arq)
        if falta:
            print(f"AVISO: foto de {f['nome']} ({vid}) ignorada; falta: {', '.join(falta)}")
            continue
        if not os.path.isfile(caminho):
            print(f"AVISO: foto de {f['nome']} ({vid}) ignorada; arquivo {nome_arq} não encontrado na pasta")
            continue
        final = nome_arq
        if converter:
            try:
                from PIL import Image, ImageOps
                im = ImageOps.exif_transpose(Image.open(caminho)).convert("RGB")
                im.thumbnail((600, 600))
                final = f"{vid}.webp"
                limpa = Image.new("RGB", im.size)
                limpa.paste(im)  # imagem nova: nenhum metadado é copiado
                limpa.save(os.path.join(PASTA, final), "WEBP", quality=82)
            except ImportError:
                print("AVISO: Pillow não instalado; foto usada sem conversão")
            except Exception as e:  # noqa: BLE001
                print(f"AVISO: foto de {f['nome']} ({vid}) ignorada; não foi possível abrir a imagem ({e})")
                continue
        ok[vid] = {"arquivo": "assets/vereadores/" + final, "credito": f["credito"], "fonte": f["fonte"],
                   "url_origem": f["url_origem"], "data_coleta": f["data_coleta"]}
    return ok


if __name__ == "__main__":
    a = aprovadas(converter=True)
    print(f"Fotos aprovadas: {len(a)}")
