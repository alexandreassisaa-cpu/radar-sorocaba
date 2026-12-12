# PROGRESSO.md — onde o trabalho está (para retomar sem repetir etapas)

Última atualização: 10/12/2026, noite.

## Pontos de recuperação

- Ramo `ponto-recuperacao-2026-12-10` no GitHub = versão publicada antes da reconstrução visual (o envio de tags é recusado pelo proxy; por isso é um ramo).
- Trabalho atual: ramo `fase-3-portal`.

## Concluído e publicado

1. Fase 2 (PR #1 e #2): site com propostas por vereador, validação, robô diário (precisa de computador no Brasil), GitHub Pages.
2. Segunda etapa (PR #3): dados embutidos na página, presença (PDFs oficiais), emendas (portal scmweb), despesas da Câmara (TCE-SP), autoria principal, identidade vermelho/amarelo/grafite.

## Fase 3 — publicada em 10/12/2026 (PR #4), conferida no ar

- Página inicial no modelo enviado, com números reais; foto da Catedral e bandeira carregam no site publicado.
- TSE 2024 (votos, bens por tipo, candidaturas anteriores) para os 27 nomes; prefeito e vice.
- Subsídio (Portaria 001/2026), IBGE 2025, Dinheiro público (por habitante, mês, dia, cadeira; divisão por credor; comparação com o mesmo período de 2025).
- Perfil em abas; menu do celular com Dinheiro público; CSV dos vereadores.
- Politicômetro: sem API autorizada (robots.txt proíbe /api/). Não usado.
- Testes: 320, 375, 390, 430, 768 e 1440 px sem rolagem lateral nem erros de JavaScript; validar.py aprovado; busca ao vivo e abas conferidas no site publicado.

## Fase 4 — contratos e Prefeitura (11/12/2026, PR seguinte ao #5)

- PNCP: coletor `coletor/pncp.py` + `validar_contratos.py`, robô semanal `coletar-pncp.yml` (funciona nos servidores do GitHub). 1.329 contratos conferidos contra coleta independente no navegador.
- TCE-SP (todos os órgãos, receitas) e SICONFI (RREO) registrados em `scripts_locais/` e montados por `scripts_locais/montar_dados_fase4.py`.
- Site: seções #contratos e #prefeitura.

## Fase 5 — Radar Cidadão, fase 1 (11/12/2026)

- Contatos: `scripts_locais/contatos_oficiais.json` → `scripts_locais/montar_dados_fase5.py` → `dados.json` (chaves `contato`, `contatos_info`, `prefeitura_canais`).
- Site: view `#cidadao` (subrotas `nova[/id]`, `falar`, `meus`, `direitos`, `esclarecer[/id]`, `retorno/<id>`), destaque na home, botões no perfil, `btnEscl()` nos documentos.
- Histórico: `localStorage` chave `radar-cidadao-v1`, só com consentimento.
- Fase 2: só estudo (RADAR_CIDADAO_FASE2.md); aguarda aprovação e infraestrutura.

## Fotografias (11/12/2026)

- Estrutura pronta: `site/assets/vereadores/fotos.json` + `README.md`, `coletor/fotos.py` (validação e conversão), integração em `gerar_site.py` (`D.fotos`) e no `publicar.yml` (instala Pillow). Testada com imagem de teste (não publicada). Falta: autorização e upload das fotos pelo responsável.

## Próximos passos sugeridos (nesta ordem)

1. Pedidos que se repetem: baixar todas as Indicações (API da Câmara, `sigla=IND`) e agrupar por logradouro normalizado + tipo de pedido; publicar só depois de revisar uma amostra.
2. Remuneração paga e assessores: portal de transparência da Câmara (Vencimentos).
3. Campanhas 2024: arquivos de prestação de contas do TSE (dadosabertos.tse.jus.br), filtrando município 71455.
4. Pagamentos de todos os fornecedores por CNPJ (TCE-SP) e termos aditivos (PNCP).
5. Despesa da Prefeitura por secretaria (portal de transparência da Prefeitura).
6. Correção pela inflação (IPCA, IBGE/SIDRA).

Ver PENDENCIAS.md.
