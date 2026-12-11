# PROGRESSO.md — onde o trabalho parou

Arquivo para retomar o desenvolvimento sem repetir etapas. Atualizado a cada etapa concluída.

Última atualização: 10/12/2026, noite.

## Ponto de recuperação

- Ramo `ponto-recuperacao-2026-12-10` no GitHub = site funcionando antes do comando mestre (a criação de *tag* foi recusada pelo GitHub; o ramo cumpre o mesmo papel).
- Para voltar: abrir um pedido de mesclagem desse ramo para `main`, ou pedir ao Claude.

## Comando mestre — situação por fase

| Fase | Situação |
|---|---|
| 1. Diagnóstico e segurança | Concluída. Carregamento corrigido na segunda etapa (dados embutidos). Ponto de recuperação criado. |
| 2. Integração das fontes | Em andamento. Feito: Câmara (propostas, presença, comissões), emendas, TCE (despesas da Câmara), TSE 2024 (votos, bens declarados, histórico de candidaturas), subsídio (Portaria 001/2026), IBGE (população 2025). Politicômetro: sem API autorizada (ver FONTES.md). |
| 3. Identidade visual | Em andamento: nova página inicial no modelo da imagem enviada. |
| 4. Transparência política | Parcial: perfis, presença, eleições 2024, patrimônio declarado 2024, prefeito e vice (eleição 2024). Faltam: campanhas (receitas/despesas), votos nominais (a Câmara não publica). |
| 5. Transparência financeira | Parcial: despesas da Câmara, emendas, subsídio legal. Faltam: folha efetivamente paga, assessores, diárias, contratos, orçamento da Prefeitura. |
| 6. Cruzamento de dados | Não iniciada (depende de contratos e de receitas/despesas de campanha). |
| 7. Engajamento | Parcial: busca por bairro ao vivo, WhatsApp no perfil. Faltam: pedidos recorrentes, cartões compartilháveis. |
| 8. Publicação | Repetida a cada etapa. |

## Dados já coletados (não coletar de novo sem motivo)

- `scripts_locais/contagens_2025_2026_principal.txt` — propostas por vereador, ano e tipo (com autoria principal).
- `scripts_locais/presenca_2025_2026.txt` — presença (44 relatórios oficiais).
- `scripts_locais/emendas_por_vereador.txt` — emendas 2026 e 2027.
- `scripts_locais/despesas_camara_tce.txt` — despesas da Câmara por mês (TCE).
- `scripts_locais/tse_2024_vereadores.jsonl` — TSE 2024: votos, % válidos, bens declarados (total e grupos), candidaturas anteriores. Formato: `[id_radar, id_tse, nome_urna, numero, partido, resultado, votos, pct, total_bens_centavos, n_bens, grupos, anteriores]`.
- `scripts_locais/outras_fontes_2026-12-10.json` — prefeito e vice (TSE 2024), subsídio, IBGE, Politicômetro, RadarPTlândia, fotos livres do Commons.

## Como a coleta foi feita (para automatizar)

- TSE: `divulgacandcontas.tse.jus.br/divulga/rest/v1/candidatura/listar/2024/71455/2045202024/13/candidatos` (lista) e `.../candidatura/buscar/2024/71455/2045202024/candidato/{id}` (detalhe com bens); votos em `resultados.tse.jus.br/oficial/ele2024/619/dados/sp/sp71455-c0013-e000619-u.json`. Código TSE de Sorocaba: 71455 (IBGE 3552205). A coleta automática ainda não foi escrita no robô.
- Subsídio: PDF digitalizado (imagem), lido visualmente; precisa de conferência a cada nova portaria.

## Próximos passos

1. Publicar a nova página inicial e as novas seções (em andamento).
2. Receitas e despesas de campanha (TSE, dados abertos de prestação de contas).
3. Folha de pagamento efetiva (portal de transparência da Câmara: "Vencimentos").
4. Contratos e fornecedores (PNCP e portais).
5. Pedidos recorrentes (agrupar Indicações por endereço com regra transparente).
6. Coletor automático do TSE no robô.
