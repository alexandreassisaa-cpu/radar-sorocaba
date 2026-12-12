# Fotografias dos vereadores

Esta pasta recebe as fotografias oficiais. O site só mostra uma foto quando **o registro está completo** no arquivo `fotos.json` e o arquivo da imagem está aqui. Sem isso, continua o ícone neutro.

## Antes de começar

- Use só fotos **oficiais** (Câmara Municipal ou TSE), nunca de redes sociais pessoais nem geradas por inteligência artificial.
- Tenha a **autorização** de reutilização (por exemplo, a resposta da Câmara a um pedido pela Ouvidoria ou pela Lei de Acesso à Informação) ou a sua decisão registrada sobre a fonte usada.
- Confira que a foto é da pessoa certa pelo **nome completo** (está no `fotos.json`), não só pelo nome parecido.

## Passo a passo (pelo navegador, sem programar)

1. Salve a foto no seu computador com o **número do vereador** no nome. Exemplo: Alexandre da Horta é o número 40, então o arquivo é `40.jpg`. Os números estão no `fotos.json`.
2. No GitHub, abra esta pasta: `site/assets/vereadores`.
3. Clique em **Add file → Upload files**, arraste as fotos e, embaixo, clique em **Commit changes**.
4. Volte a esta pasta, abra **fotos.json** e clique no lápis (**Edit this file**).
5. No número do vereador, troque cada `null` pelo texto entre aspas. Exemplo:

```json
"40": {
  "nome": "Alexandre da Horta",
  "nome_completo": "Alexandre Luiz Corrêa",
  "arquivo": "40.jpg",
  "fonte": "Câmara Municipal de Sorocaba",
  "url_origem": "https://sorocaba.camarasempapel.com.br/spl/parlamentar.aspx?id=40",
  "credito": "Foto: Câmara Municipal de Sorocaba",
  "autorizacao": "Autorizado pela Câmara em resposta de 15/12/2026 (protocolo nº ...)",
  "data_coleta": "15/12/2026"
},
```

6. Clique em **Commit changes**. Em poucos minutos o site é publicado de novo, já com as fotos.

## O que acontece automaticamente na publicação

- A foto é reduzida (até 600 pixels), convertida para WebP e salva **sem metadados** (como a localização de onde foi tirada).
- Se faltar qualquer campo ou o arquivo não for encontrado, a foto é ignorada e o motivo aparece no registro da publicação (aba Actions do GitHub).
- No site, a foto aparece nos cartões e no perfil, com o crédito e o link de origem.

Para retirar uma foto: apague o arquivo e volte os campos daquele número para `null`.
