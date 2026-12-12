# CHANGELOG.md — histórico de alterações

## 12/12/2026 — Taxímetro da Câmara

- Novo painel ao vivo na página inicial com três medidas rotuladas: estimativa dos subsídios dos 25 vereadores desde a posse (cálculo do Radar), custo da Câmara desde que a página foi aberta (média de 2025) e valor pago desde janeiro de 2025 (dado oficial do TCE-SP). Conta explicada em "Como calculamos".
- Corrigido o estouro de largura do painel de custo em telas de 900 a 1100 pixels.

## 11/12/2026 (noite) — estrutura para fotografias

- Pasta `site/assets/vereadores/` com registro `fotos.json` e passo a passo. O site mostra a foto só com registro completo (fonte, origem, crédito, autorização, data) e exibe o crédito no perfil. Na publicação, as fotos são reduzidas, convertidas para WebP e ficam sem metadados. Nenhuma foto foi adicionada.

## 11/12/2026 (noite) — Radar Cidadão, fase 1

- Novo módulo **Radar Cidadão — sua cidade, sua voz**: destaque na página inicial, menu do topo e do celular.
- Formulário de melhoria (sem CPF, telefone, e-mail ou endereço do cidadão), consulta de pedidos oficiais já feitos para o local, gerador de mensagem editável, envio pelo próprio cidadão (e-mail, formulário oficial da Câmara, WhatsApp com escolha do contato, telefone, Central 156).
- Histórico opcional só no aparelho, com situações, origem de cada informação, pedido de retorno, lembretes de 7/15/30 dias (arquivo de agenda), exportação, importação e exclusão.
- Contatos oficiais de todos os 27 nomes e canais da Prefeitura verificados em 11/12/2026.
- Botão "Pedir esclarecimentos ao vereador" em projetos de lei, indicações, emendas, contratos e despesas da Câmara.
- Estudo da fase 2 em RADAR_CIDADAO_FASE2.md (nada contratado).

## 11/12/2026 — contratos, Prefeitura e orçamento da cidade

- **Contratos e fornecedores:** 1.329 contratos da Câmara e da Prefeitura publicados no PNCP desde jan/2025, com busca por empresa, CNPJ e objeto, filtros e ficha do fornecedor. Coletor automático semanal no GitHub Actions.
- **Quanto a cidade arrecada e gasta:** orçamento consolidado (SICONFI), despesa por área, receitas por origem, gastos da Prefeitura por mês, maiores recebedores e todos os órgãos do município (TCE-SP).
- **Divergência registrada** entre a função Legislativa (SICONFI) e a despesa da Câmara (TCE-SP): ver AUDITORIA.md, seção 9.
- Publicação automática passa a rodar também depois do robô do PNCP.

## 10/12/2026 (madrugada) — comando mestre, fase 3

- **Página inicial reconstruída** no modelo enviado: cabeçalho branco com logotipo próprio, menu vermelho, “Você sabe quanto custa a Câmara de Sorocaba?” com o valor pago em 2025 (TCE-SP) dividido por credor, cartões de subsídio, busca por bairro e pedidos repetidos (em preparação), atividades dos vereadores e rodapé grafite.
- **Novas fontes:** TSE (votos e bens declarados em 2024, candidaturas anteriores; prefeito e vice), subsídio oficial (Portaria 001/2026), população do IBGE.
- **Novas seções:** Dinheiro público (custo por habitante, mensal, diário, por cadeira, comparação com o mesmo período de 2025), Prefeito e vice, perfil do vereador em abas.
- **Menu do celular:** Início, Vereadores, Meu bairro, Dinheiro público, Mais.
- **Bandeira oficial** no rodapé (domínio público) e foto da Catedral (CC BY-SA 4.0) com créditos. Regra do CLAUDE.md ajustada.
- **Dados abertos:** download de planilha CSV dos vereadores.
- **Politicômetro:** verificado; sem API autorizada. Não é usado.

## 10/12/2026 (noite) — segunda etapa

- **Carregamento:** os dados validados passam a ser embutidos na página (`coletor/gerar_site.py`). O site não depende mais de uma segunda requisição; se algo falhar, aparece uma mensagem com a data da última atualização, nunca "Carregando" sem fim. Quem não executa JavaScript vê um resumo estático.
- **Correção (presença):** o site e a documentação diziam que a Câmara não publica presença. Ela publica relatórios mensais em PDF, encontrados nesta etapa. A presença passou a ser mostrada por vereador, com fórmula e exclusões. Motivo: informação anterior incompleta.
- **Novas fontes:** emendas parlamentares (portal de emendas da Câmara) e despesas da Câmara (TCE-SP), com conferência descrita em AUDITORIA.md.
- **Autoria:** cada número de propostas mostra quantos documentos têm o vereador como autor principal.
- **Meu bairro e projetos de lei:** consulta direta ao sistema oficial da Câmara (o arquivo `pedidos.json`, que não existia, deixou de ser necessário).
- **Identidade visual:** vermelho, amarelo-ouro e grafite, inspirados na bandeira de Sorocaba, sem brasão nem símbolo oficial; aviso "Site independente" fixo no topo. Regra do CLAUDE.md atualizada.
- **Fotografias:** não incluídas por falta de autorização de reutilização localizada; ícone neutro igual para todos.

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
