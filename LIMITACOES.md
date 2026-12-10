# LIMITACOES.md — dados indisponíveis e dificuldades

Atualizado em 10/12/2026.

## Dados que a Câmara não publica (ou publica com defeito)

| Dado | Situação | O que o site mostra |
|---|---|---|
| Voto de cada vereador | Não existe em nenhuma fonte encontrada (API, sessões, atas). As atas trazem só o resultado. | "Dado indisponível" |
| Presença nas sessões | **Corrigido em 10/12/2026:** a API e a página de sessões não trazem presença, mas a Câmara publica relatórios mensais em PDF em Arquivos Públicos → "Lista de presença dos Vereadores". Sem relatório: sessões solenes (nenhum publicado), a 19ª Extraordinária de 27/11/2025 (o arquivo de novembro de 2025 não tem texto legível) e a 20ª Extraordinária de 02/12/2025 (não consta do relatório de dezembro). Os relatórios só trazem "Presença" e "Ausência Justificada". | Presenças ÷ sessões em que o nome aparece no relatório; sessões sem relatório listadas no site. |
| Contagem de proposições por tipo na ficha do vereador | Números repetidos em vários tipos (ex.: mesmo valor para Veto, Resposta e Subemenda), somando toda a carreira. | Não usamos. Contamos a partir das proposições baixadas. |
| Resposta da Prefeitura a cada pedido | Não localizada na API. | Não mostrado. |
| Se um projeto virou lei | Só pela leitura da tramitação; a situação oficial diz apenas "Tramitando" ou "Finalizado". | Mostramos a situação oficial e explicamos que "Finalizado" não significa aprovado. |

| Fotografias oficiais dos vereadores | Não foi localizada autorização expressa de reutilização. | Ícone neutro igual para todos e aviso "fotografia oficial não disponível". |
| Remuneração, despesas de gabinete, diárias e assessores por vereador | Publicados pela Câmara em PDFs e no portal de transparência; ainda não integrados. | "Ainda não integrado", com links para a Câmara. |

**Caminho sugerido:** pedir à Câmara, pela Lei de Acesso à Informação, (1) a correção do endpoint de detalhe de sessão, (2) a publicação dos votos nominais do painel eletrônico, (3) os relatórios de presença que faltam (sessões solenes, 19ª e 20ª Extraordinárias de 2025, arquivo de novembro de 2025 legível) e (4) a política de reutilização das fotografias oficiais.

## Dificuldades técnicas

- A coleta completa (27 vereadores × 2 anos, cerca de 23 mil registros) levou perto de 40 minutos, em parte por causa do bloqueio por sessão descrito em FONTES.md. Sem cookies, deve ser mais rápida; isso ainda não foi medido no GitHub.
- Cada número do site abre a lista oficial do vereador no ano, que é uma página legível. O link exato por tipo (resposta em JSON) fica em "Conferir cada número por tipo oficial".
- A lista oficial por autor (`consulta-producao`) não mostra alguns documentos que a API liga ao vereador: em 13 dos 54 lotes, de 1 a 3 documentos (13 documentos diferentes: 7 pedidos de CPI de novembro de 2026, 3 ofícios de 2026 — dois relatórios finais de comissão especial e uma juntada de declaração — e 3 emendas de 2025 de Fausto Peres). O motivo não foi identificado; não é o tipo (o pedido de CPI de 2025 aparece na lista) nem a autoria (há casos do próprio autor). O caminho é perguntar à Câmara. O site usa a contagem da API e avisa que a lista pode mostrar até 3 itens a menos.
- A exportação CSV da Câmara recusa listas acima de 1.000 registros (mensagem do sistema: "Não é possível imprimir acima de 1000 registros"). Para os 4 lotes maiores, a conferência foi feita percorrendo a lista oficial de 100 em 100.
- O ano usado é o do número oficial do documento, não o da data de apresentação (diferença em 0,7% dos documentos; ver METODOLOGIA.md).
- Uma proposição com coautores aparece na lista de cada autor. Nos totais gerais, contamos cada uma uma vez (pelo `id`).
- A lista de vereadores da API traz só a legislatura atual; suplentes que já assumiram e saíram aparecem como "INATIVO".
- A consulta por autor inclui documentos em que o vereador é coautor ou signatário (2,1% dos registros têm outro autor principal). Ver METODOLOGIA.md.
- A classificação em grupos é feita pelo tipo oficial. Projetos de Decreto Legislativo entram em "Homenagens e decisões da Câmara" mesmo quando não são homenagem. A classificação por conteúdo é a Fase 3.
- A busca do "Meu bairro" é por palavras. Ainda não normaliza abreviações nem separa endereço específico de bairro inteiro (Fase 4).

## Acesso do robô à Câmara

Em 10/12/2026, o teste a partir dos servidores do GitHub Actions (no exterior) falhou: "Connection timed out" após 120 s, na primeira consulta (`/api/publico/spl/partidos`). Do Brasil, a mesma consulta responde em 0,1 s. Não se sabe se é bloqueio intencional por país, por tipo de rede ou instabilidade. O projeto não contorna o bloqueio: o robô passa a rodar num computador no Brasil (runner próprio). Pergunta registrada para a Câmara.

## Despesas da Câmara (TCE-SP)

- Novembro de 2026 ainda não estava na API do TCE em 10/12/2026: o período mostrado vai até outubro e o mês sem dados não vira zero.
- A documentação oficial da API fala em 2014–2019, mas ela responde para 2025 e 2026; a conferência com o portal da Câmara bateu (AUDITORIA.md).
- Pelo número do empenho não é possível separar restos a pagar de anos anteriores.
- No TCE, o CPF de pessoas físicas vem truncado; o site soma esses pagamentos sem mostrar nomes.

## Emendas parlamentares

- O portal de emendas não tem dados para o orçamento de 2025. O de 2027 ainda não tem execução.
- O portal traz o nome do vereador escrito de formas diferentes; a ligação com o vereador foi feita pelo número oficial de cada emenda (Emenda à LOA) na API da Câmara, sem falhas.
- Em pelo menos um caso o valor empenhado é maior que o valor previsto na emenda (registro da fonte, mostrado como está).

## Fora desta versão

Remunerações, assessores e despesas de gabinete por vereador, Prefeitura (receitas, despesas, contratos, fornecedores, pagamentos), PNCP, votos recebidos na eleição (TSE). Nenhum número desses módulos é exibido.
