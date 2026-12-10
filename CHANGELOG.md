# CHANGELOG.md — histórico de alterações

## 10/12/2026 (19h30) — repositório no GitHub e publicação

- Arquivos enviados ao repositório `alexandreassisaa-cpu/radar-sorocaba` (PR nº 1).
- Teste de conexão: os servidores do GitHub não conseguem acessar a Câmara (tempo esgotado). O robô diário passa a rodar num computador no Brasil e fica parado, sem erro, até ele ser registrado. Horário mudou de 03:17 para 07:17, para facilitar que o computador esteja ligado.
- Novo workflow "Publicar site": publica a pasta `site/` no GitHub Pages com os dados já validados.

## 10/12/2026 (noite) — investigação das divergências, antes da publicação

- Conferência completa contra a lista oficial: 41 lotes iguais, 13 com 1 a 3 documentos a mais na API, nenhum faltando (AUDITORIA.md).
- Correção de texto: o site separa os documentos pelo ano do número oficial, não pela data de apresentação (diferença em 0,7% dos casos).
- Robô passa a registrar quantos documentos de cada ano foram apresentados em outro ano.

## 10/12/2026 — versão 0.1 (Fase 2, prévia)

- Primeira coleta real: 27 vereadores da legislatura 2025–2028, todas as proposições de 2025 e 2026 de cada um, lista de sessões. Fonte única: API de dados abertos da Câmara.
- Site com Início, Vereadores (página de cada um), Meu bairro (busca simples), Votações e Mais.
- Presença e votos marcados como "dado indisponível" (a Câmara não publica).
- Robô de coleta, validação e agendamento diário escritos. Ainda não executados no GitHub.
- Correção registrada antes da publicação: as contagens por tipo da ficha oficial do vereador (`porposicoesApresentadas`) foram descartadas por apresentarem valores repetidos; as contagens passaram a ser feitas a partir das proposições baixadas.
