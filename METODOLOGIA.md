# METODOLOGIA.md — critérios e fórmulas

Versão 1 (Fase 2), 10/12/2026.

## Período

Legislatura 2025–2028. Documentos com ano oficial 2025 e 2026 (o ano do número, como em "Indicação nº 5630/2026"), até a data da coleta. É o mesmo critério do filtro `ano` da API e das listas da Câmara.

Em 160 de 23.364 documentos conferidos (0,7%), a data de apresentação cai em outro ano: ofícios numerados "/2025" apresentados em 2026, emendas que levam o ano do projeto emendado e projetos de 2026 registrados em 31/12/2025. Eles ficam no ano do número. Como cada documento é assinado pelo próprio vereador, não há atribuição de atividade a quem não exercia o mandato; só o ano exibido pode diferir da data. O robô passa a registrar, por vereador e ano, quantos documentos estão nessa situação.

## Quem é contado

Os 27 nomes devolvidos pela API de parlamentares da legislatura 19 (25 em exercício, 1 licenciado e 1 inativo na coleta de 10/12/2026). A situação (ATIVO, LICENCIADO, INATIVO) é a informada pela Câmara.

**Pendência:** a API não informa as datas de início e fim do exercício de cada um. Como a consulta é por autor, um vereador só tem atribuídas as proposições que ele mesmo assinou; não há risco de atribuir a ele atividade de outra pessoa. Mas o site ainda não mostra por quantos meses cada um exerceu o mandato.

## Contagens por vereador

A consulta por `autorID` devolve todos os documentos que a Câmara liga ao vereador: como autor principal, coautor ou signatário (ex.: projetos da Mesa Diretora para seus membros, pedidos de CPI com várias assinaturas). Na coleta de 10/12/2026, 490 de 23.381 registros (2,1%) tinham outro autor principal. Todos entram na contagem, porque é assim que a Câmara os atribui.

Para cada vereador (`autorID`) e ano:

- `total` = campo `total` da consulta `/api/publico/proposicao/?autorID={autorID}&ano={ano}`.
- Por tipo = número de proposições baixadas com cada `sigla`.
- Controle: a soma dos tipos tem de ser igual ao total; se não for, a validação reprova a publicação.

## Totais gerais (página inicial)

União das proposições de todos os vereadores, **deduplicada pelo `id`** oficial. Uma proposição com três autores conta uma vez. Por isso o total geral é menor que a soma dos totais individuais.

Também mostramos, para comparação, o total oficial da Câmara por tipo (todos os autores, incluindo Prefeitura e comissões), pela consulta `?tipoID={id}&ano={ano}`.

## Grupos em linguagem popular (regra desta versão: tipo oficial)

| Grupo | Siglas oficiais |
|---|---|
| A. Pedidos de melhorias | IND (Indicação) |
| B. Perguntas, cobranças e fiscalização | REQ (Requerimento, inclusive convocações), CPI |
| C. Homenagens e decisões da Câmara | MOC (Moção), PDL (Projeto de Decreto Legislativo) |
| D. Propostas de lei | PLO, PLC, PELOM |
| Emendas ao orçamento | EMELOA |
| E. Outras atividades | Todas as demais (EME, SUBEM, PS, PRE, OFLEG, OFLGEX, VET…) |

Cada proposição pertence a um só grupo, e o tipo oficial aparece sempre junto. Na Fase 3 o conteúdo também será considerado (ex.: projeto de lei de data comemorativa → Homenagens, com etiqueta "Projeto de Lei").

## Sessões realizadas

Sessões da lista oficial com data a partir de 01/01/2025 e até a data da coleta, excluindo as que têm "CANCELADA" na descrição. Separadas por tipo (Ordinária, Extraordinária, Solene).

## Autor principal

Para cada documento, a API informa o autor principal (`AutorRequerenteDados.nomeRazao`). Quando ele é o próprio vereador (nome completo igual, sem diferenciar acentos), o documento conta como "autor principal". Os demais documentos da lista do vereador são de coautoria ou assinatura conjunta; a fonte não separa esses dois casos.

## Presença

- Fonte: relatórios mensais oficiais (FONTES.md).
- Presença = sessões com situação "Presença" ÷ sessões em que o nome aparece no relatório. Separado por ano e por tipo (ordinária, extraordinária).
- Ausência justificada é mostrada à parte. Nenhum relatório traz ausência sem justificativa; o site não deduz faltas.
- Sessões em que o nome não aparece (vereador fora do cargo) não entram na conta. Sessões sem relatório não entram e são listadas.
- Conferência automática: cada sessão tem exatamente 25 nomes (o tamanho da Câmara).

## Votos

Não calculados. Ver LIMITACOES.md.

## Emendas parlamentares

Por vereador e por orçamento (exercício): quantidade de emendas, quantas para entidades e para secretarias, e as somas de valor previsto, empenhado, liquidado e pago, como no portal. Os quatro valores são etapas diferentes e nunca são somados entre si.

## Despesas da Câmara

Dados do TCE-SP, órgão "CÂMARA MUNICIPAL DE SOROCABA". Empenhado líquido = Empenhado + Reforço − Anulação. Liquidado e pago são as somas dos eventos "Valor Liquidado" e "Valor Pago". Maiores recebedores: pessoas jurídicas, pela soma do valor pago no ano. Pessoas físicas: só a soma, sem nomes.

## Meu bairro (versão inicial)

Consulta direta à API oficial: Indicações cujo assunto contém o texto digitado (filtro `assunto` da própria Câmara), no ano escolhido. O resultado e a ordem são os da Câmara.

## O que o site não faz

Não ordena vereadores por quantidade, não dá notas, não compara "produtividade" e não interpreta conteúdo. Ordem sempre alfabética.

## Eleição de 2024, patrimônio declarado (TSE)

- Votos: votos nominais do candidato no resultado oficial do TSE; percentual sobre os votos válidos para vereador (339.367).
- Bens: soma dos valores declarados, agrupada em imóveis, veículos, dinheiro e aplicações, participações em empresas e outros, pelo tipo de bem informado ao TSE. A soma dos grupos é conferida contra o total.
- Patrimônio declarado não é patrimônio atual nem valor de mercado; variações não são indício de irregularidade.

## Custo da Câmara: indicadores

- Divisão por credor (2025, valor pago): própria Câmara (CNPJ 50.333.616/0001-52), previdência (FUNSERV, CNPJ 67.366.310/0001-03, e INSS, CNPJ 29.979.036/0001-40), pessoas físicas (somadas) e demais pessoas jurídicas (= total − as três anteriores). As partes não se sobrepõem.
- Por habitante = pago em 2025 ÷ 762.172. Médio mensal = ÷ 12. Médio diário = ÷ 365. Média por cadeira = ÷ 25 (média institucional).
- Comparação 2026 × 2025: sempre o mesmo intervalo de meses (janeiro até o último mês de 2026 disponível no TCE). Variação nominal; correção pela inflação pendente.

## Contratos (PNCP)

- Contratos publicados no PNCP pela Câmara e pela Prefeitura desde janeiro de 2025 (data de publicação no PNCP). Cada contrato conta uma vez (número de controle PNCP).
- Valor inicial, valor global e valor acumulado são os informados ao PNCP. Valor contratado não é valor pago; os dois nunca são somados.
- Ficha do fornecedor: contratos do mesmo CNPJ; pagamentos mostrados só quando o CNPJ está entre os maiores recebedores já integrados do TCE-SP.
- Pessoa física contratada: nome e CPF não são publicados.

## Finanças do município

- Orçamento consolidado (SICONFI/RREO): receita prevista atualizada e arrecadada até o bimestre; despesa com dotação atualizada, empenhada, liquidada e paga; sem intraorçamentárias.
- Despesa por função: liquidado até o bimestre; percentual sobre o total liquidado (exceto intraorçamentárias).
- Por habitante: despesa liquidada consolidada de 2025 ÷ 762.172.
- Prefeitura (TCE-SP): administração direta apenas; empenhado líquido = empenhado + reforço − anulação. Órgãos não são somados entre si (repasses internos apareceriam duas vezes).
