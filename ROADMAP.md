# ROADMAP.md — etapas

| Fase | Situação |
|---|---|
| 1. Investigação | Concluída em 10/12/2026 (ver FONTES.md e LIMITACOES.md) |
| 2. Primeira versão (vereadores, propostas, presença e votações disponíveis) | Publicada em 10/12/2026. Segunda etapa (10/12/2026): dados embutidos na página, presença oficial, autoria principal, nova identidade visual |
| 3. Classificação por conteúdo | A fazer |
| 4. Meu bairro completo e pedidos repetidos | Busca simples por palavras já existe; falta normalizar logradouros e agrupar repetições |
| 5. Transparência financeira da Câmara e emendas | Em andamento: despesas da Câmara (TCE-SP) e emendas integradas em 10/12/2026; faltam remuneração, gabinete, diárias e assessores |
| 6. Prefeitura | A fazer: verificar fontes primeiro |
| 7. Auditoria | Conferência parcial feita na Fase 2 (AUDITORIA.md) |
| 8. Publicação no GitHub Pages | Configurada em 10/12/2026 (workflow "Publicar site") |
| 9. Automação | Robô pronto; aguarda um computador no Brasil registrado como runner (a Câmara não responde aos servidores do GitHub) |
| 10. Aperfeiçoamento | A fazer |

## Pendências registradas

- Registrar o runner no Brasil e criar a variável `RADAR_RUNNER` (README, "Robô diário").
- Perguntar à Câmara se o bloqueio de acessos do exterior é intencional.

- Fotografias oficiais: pedir à Câmara a política de reutilização; só então incluir, com origem registrada.
- Pedir à Câmara (LAI): correção do detalhe de sessão (erro 500), votos nominais, relatórios de presença que faltam, e por que a lista pública por autor não mostra 13 documentos que a API inclui (AUDITORIA.md, seção 2).
- Datas de início e fim do exercício de cada vereador (suplências e licenças).
- Filtro por mês na página do vereador.
- Imagem institucional para o link compartilhado no WhatsApp (og:image).
- O robô ainda não executou as novas fontes (presença, emendas, TCE) de forma automática: testar no runner do Brasil.
- Verificar o domínio radarsorocaba.com.br (sem comprar nada sem autorização).
