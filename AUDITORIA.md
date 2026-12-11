# AUDITORIA.md — conferências e resultados

Conferências feitas em 10/12/2026 sobre a prévia da Fase 2. Os números abaixo vieram de testes realmente executados; o que não foi testado está marcado como **não verificado**.

## 1. Integridade da coleta

| Verificação | Resultado |
|---|---|
| Lotes coletados (27 vereadores × 2025 e 2026) | 54 de 54 |
| Registros baixados = total informado pela API, em cada lote | 54 de 54 iguais (23.381 registros) |
| Proposição repetida dentro de um mesmo lote | Nenhuma |
| Soma dos tipos = total, por vereador e ano | 54 de 54 (conferido também ao montar `dados.json`) |
| Participações em comissões | 174, iguais à API |

## 2. Comparação com a lista oficial da Câmara (página "produção por autor")

Comparação documento a documento, pelo ID oficial, nos 54 lotes (27 vereadores × 2 anos). Para 49 lotes usou-se a exportação CSV da Câmara; para os 4 lotes acima de 1.000 registros, que a Câmara não exporta ("Não é possível imprimir acima de 1000 registros"), a lista oficial foi percorrida página por página (100 por página); 1 lote tem zero documentos nas duas fontes.

| Resultado | Lotes |
|---|---|
| Exatamente os mesmos documentos | 41 |
| API com 1 a 3 documentos a mais que a lista oficial | 13 |
| Lista oficial com documento que a API não tem | 0 |

**Os documentos a mais (13 documentos distintos, 19 ocorrências):**
- 7 pedidos de CPI apresentados em 13 e 17/11/2026 (CPI nº 2 a 8/2026), ligados ao autor e, em alguns casos, também a signatários (ex.: CPI nº 5/2026, de Vinícius Aith, aparece também para Dylan Dantas e Roberto Freitas).
- 3 ofícios de 2026: relatórios finais de comissão especial (nº 194 e 200/2026) e uma juntada de declaração (nº 192/2026, de Pr. Luís Santos).
- 3 emendas de 2025 de Fausto Peres (apresentadas em 05/09/2025).

**Motivo:** não identificado. Não é o tipo (o pedido de CPI nº 1/2025 aparece na lista) nem a autoria (há documentos do próprio autor). **Decisão:** manter a contagem da API, que é a fonte estruturada oficial, e avisar no site que a lista pública pode ter até 3 itens a menos. Pergunta registrada para a Câmara (ROADMAP.md).

**Segunda coleta independente:** os 4 lotes maiores foram baixados de novo pela API em outro horário; as contagens por tipo foram idênticas às da primeira coleta.

**Correção registrada:** na primeira comparação, um lote pareceu ter 68 documentos a menos na lista oficial. A causa era a leitura do CSV da Câmara, que tem aspas malformadas. Contando os IDs linha a linha, os documentos são idênticos.

### 2.1 Ano do documento × data de apresentação

O filtro `ano` da API (e as listas da Câmara) usa o ano do número oficial do documento. Em 160 de 23.364 documentos conferidos (0,7%) a data de apresentação é de outro ano: 100 ofícios, 21 emendas, 12 projetos substitutivos e 7 projetos de decreto legislativo (ex.: Ofício nº 167/2025 apresentado em 22/06/2026; PDL nº 238/2026 com data de 31/12/2025). O site passou a dizer explicitamente que separa pelo ano do número. Antes dizia "pela data de apresentação", o que estava inexato; corrigido antes da publicação.

### 2.2 Outras verificações da fonte

- Detalhe de sessão (`/api/publico/spl/sessoes?id=`): erro 500 novamente em 10/12/2026 às 19h, para as sessões 900, 1321 e 1355.
- Frequência na ficha do vereador: continua vazia.
- Contagens da ficha do vereador (`porposicoesApresentadas`): não coincidem com as proposições (ex.: Alexandre da Horta, Indicações 802 na ficha × 799 nas proposições de 2025–2026) e trazem o mesmo valor em tipos sem documentos. Seguem descartadas.

## 3. Conferência independente por tipo

30 combinações sorteadas (vereador, ano, tipo), comparando a contagem do Radar com a consulta oficial filtrada (`?autorID=&ano=&sigla=`): **30 de 30 iguais**.

## 4. Totais da página inicial

| Número | Conferência |
|---|---|
| 22.951 propostas (2025 + 2026, sem duplicidade) | 12.136 + 10.815 documentos únicos por ID |
| 11.004 pedidos de melhorias | Igual à contagem de Indicações únicas por ID |
| 1.118 propostas de lei | Igual à contagem de PLO + PELOM únicos por ID |
| 431 sessões realizadas | 227 em 2025 + 204 em 2026, até 10/12/2026, sem a sessão cancelada e sem as 2 agendadas |
| Indicações de 2026: 5.631 de vereadores = 5.631 no total oficial da Câmara | Coerente |

## 5. Funcionamento do site

- Testado no Chrome sem interface, em 390 px de largura (celular): sem rolagem lateral (largura da página = 390 px) e sem erros de JavaScript. Os dois avisos no console são esperados: fonte externa bloqueada no ambiente de teste e `pedidos.json` ainda inexistente.
- Telas conferidas: Início, Vereadores, perfil (Alexandre da Horta), Votações e Mais.
- Links oficiais testados (todos responderam 200 com o conteúdo esperado): `processo.aspx?id=`, `consulta-producao.aspx?autor=&ano=`, `consulta-producao.aspx?tipo=&ano_proposicao=`, ficha do parlamentar na API, lista de parlamentares, `sessoes.aspx`, `/legislacao/`.

## 6. Imparcialidade

- Mesma estrutura e mesmos critérios para os 27 nomes; ordem alfabética; nenhum ranking, nota ou destaque.
- Nenhum texto opinativo; presença e votos marcados como "dado indisponível", nunca zero.

## 7. Teste de conexão do robô (10/12/2026, 19h23)

Execução nº 48661775450 do workflow "Testar conexão com a Câmara", nos servidores do GitHub: `curl: (28) Connection timed out after 120002 milliseconds` na primeira consulta. Resultado: **falhou**. Consequência: o robô diário foi configurado para rodar num computador no Brasil e fica parado até esse computador ser registrado. O site foi publicado com os dados validados de 10/12/2026.

## 8. Segunda etapa (10/12/2026, noite)

- **Coleta repetida:** terceira coleta completa das proposições, idêntica à publicada nos 54 lotes.
- **Autor principal:** 490 dos 23.381 registros (2,1%) têm outro autor principal. Conferido que total e tipos continuam iguais aos publicados.
- **Presença:** 44 PDFs, 4.350 registros; todas as sessões com exatamente 25 nomes. Sessões com relatório: 2025 — 79 ordinárias (igual à lista oficial de sessões) e 19 de 21 extraordinárias; 2026 — 68 ordinárias e 8 extraordinárias (iguais à lista de sessões até outubro).
- **Emendas:** todos os nomes do portal (2026 e 2027) ligados ao autor pela API, sem falha. 2026: 950 emendas, R$ 66.242.941,39 previstos, R$ 26.065.872,88 pagos. 2027: 679 emendas, R$ 69.852.585,80. Pago ≤ liquidado ≤ empenhado para todos.
- **Despesas da Câmara:** empenhado líquido de 2025 no TCE = R$ 81.631.121,56; "Realizado" no portal da Câmara = R$ 81.631.122 (mesmo valor, arredondado). 2026: R$ 102,1 milhões até outubro (TCE) e R$ 103,3 milhões até 09/12 (portal da Câmara): coerente.
- **Validação:** `validar.py` ganhou conferências de presença (25 nomes por sessão), emendas e despesas. Aprovou os dados reais; reprovou uma cópia em que um único registro de presença foi alterado.
- **Site:** testado no Chrome sem interface, 390 px: sem rolagem lateral, sem erros de JavaScript; com a API da Câmara bloqueada, o Meu bairro e a lista de projetos mostram a mensagem de indisponibilidade (nada fica "carregando"). Sem JavaScript, aparece o resumo estático com números reais.

## 9. Prefeitura, contratos e orçamento (11/12/2026)

- **PNCP:** coleta feita duas vezes por caminhos independentes (navegador e robô do GitHub), resultado idêntico: Câmara 185 contratos, R$ 14.850.526,90 em valor global; Prefeitura 1.144 contratos, R$ 499.434.638,97. Nenhum número de controle repetido. 9 contratos com pessoa física: nome e CPF não gravados.
- **TCE-SP:** os valores da Câmara obtidos na coleta de todos os órgãos são idênticos aos já publicados (2025 pago R$ 79.881.492,78). Prefeitura: soma dos meses = total anual; pago a pessoas jurídicas + pago a pessoas físicas = total pago; soma dos grupos de receita = receita total.
- **SICONFI:** a soma das funções é igual ao total empenhado e ao total liquidado (2025 e 2026). Na dotação, a diferença é a reserva de contingência (2025: R$ 520 mil na dotação atualizada).
- **Divergência registrada (não corrigida automaticamente):** função Legislativa no SICONFI 2025 (liquidado, sem intraorçamentárias): R$ 74.624.769,51. Câmara no TCE-SP 2025 (liquidado, todos os eventos): R$ 80.786.791,47. Diferença: R$ 6.162.021,96. Possível causa: o SICONFI separa as despesas intraorçamentárias (por exemplo, contribuições da Câmara à FUNSERV, que no TCE aparecem como pagamento à fundação, R$ 6,16 milhões em 2025). Situação: explicação compatível, ainda não confirmada no RREO por órgão. O site mostra cada número com a sua fonte e não escolhe um deles.

## Não verificado nesta fase

- Robô diário: nunca executou uma coleta completa automática. Dos servidores do GitHub, a Câmara não responde (item 7); falta registrar um computador no Brasil.
- `validar.py` foi executado com os dados reais desta prévia (aprovado) e com uma cópia adulterada em que um total caiu de 569 para 1 (reprovado, sem copiar nada para o site). `coletar.py` passou na verificação de sintaxe, mas não rodou com acesso à Câmara; a coleta real desta prévia foi feita no navegador, com o mesmo método (mesmos endpoints e paginação).
- Lista de projetos de lei e arquivo de pedidos (`pedidos.json`): não incluídos na prévia; serão gerados pelo robô.
- `coletor/fontes_extras.py` (presença, emendas, TCE) foi testado com um PDF de teste no formato real, mas não rodou contra as fontes: os números publicados vieram da leitura feita no navegador, com o mesmo método. A primeira execução no runner do Brasil precisa ser acompanhada.
