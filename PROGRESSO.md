# PROGRESSO.md — onde o trabalho está (para retomar sem repetir etapas)

Última atualização: 10/12/2026, noite.

## Pontos de recuperação

- Ramo `ponto-recuperacao-2026-12-10` no GitHub = versão publicada antes da reconstrução visual (o envio de tags é recusado pelo proxy; por isso é um ramo).
- Trabalho atual: ramo `fase-3-portal`.

## Concluído e publicado

1. Fase 2 (PR #1 e #2): site com propostas por vereador, validação, robô diário (precisa de computador no Brasil), GitHub Pages.
2. Segunda etapa (PR #3): dados embutidos na página, presença (PDFs oficiais), emendas (portal scmweb), despesas da Câmara (TCE-SP), autoria principal, identidade vermelho/amarelo/grafite.

## Concluído nesta etapa (comando mestre), ainda não publicado

- **Politicômetro:** sem API pública autorizada. O `robots.txt` do site proíbe `/api/` para todos os robôs; não há documentação nem licença de dados. Decisão: conectar direto às fontes oficiais que ele usa (TSE, Câmara, TCE).
- **RadarPTlândia:** analisado. Cartão do vereador com presença, salário, votos na eleição e propostas por grupo; votos nominais vêm da Câmara de lá (a de Sorocaba não publica).
- **TSE (eleição 2024):** código TSE de Sorocaba = 71455 (IBGE 3552205). Os 27 vereadores foram ligados ao registro do TSE (votos, % dos válidos, resultado, bens declarados por grupo, candidaturas anteriores). Prefeito e vice também. Arquivo: `scripts_locais/tse_eleicao_2024.jsonl`. Sem CPF, título, nascimento ou descrição dos bens.
- **Subsídio:** R$ 18.000,00 (vereador) e R$ 18.900,00 (presidente), Portaria 001/2026, valores em 31/12/2025.
- **IBGE:** população estimada 2025 = 762.172.
- **Imagens:** foto da Catedral (CC BY-SA 4.0, Ferik80) e bandeira oficial (domínio público), ambas da Wikimedia Commons, exibidas por link (o servidor de trabalho não consegue baixá-las).
- `scripts_locais/montar_dados_fase3.py` acrescenta tudo isso ao `dados.json`.

## Próximos passos (nesta ordem)

1. Reconstruir a página inicial no modelo da imagem enviada (cabeçalho branco, menu vermelho, "Você sabe quanto custa a Câmara?", painéis, rodapé grafite com bandeira).
2. Menu inferior: Início | Vereadores | Meu bairro | Dinheiro público | Mais.
3. Perfil em abas (Quem é, Eleições, Patrimônio declarado, Atividades, Presença, Emendas, Remuneração).
4. Seção Prefeito e vice (dados da eleição 2024).
5. Testar em 320, 375, 390, 430, 768 e 1440 px; publicar; conferir no ar.

Ver PENDENCIAS.md para o que depende de fontes ainda não integradas.
