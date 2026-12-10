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

## Presença e votos

Não calculados. Ver LIMITACOES.md. Quando houver dados oficiais, a fórmula prevista é: presença = sessões com presença registrada ÷ sessões realizadas enquanto o vereador estava em exercício, mostrando sempre o número de sessões consideradas e as exclusões.

## Meu bairro (versão inicial)

Busca, sem diferenciar acentos e maiúsculas, de todas as palavras digitadas (com 2 letras ou mais) na ementa oficial de cada Indicação. Cada pedido aparece uma vez, com todos os seus autores.

## O que o site não faz

Não ordena vereadores por quantidade, não dá notas, não compara "produtividade" e não interpreta conteúdo. Ordem sempre alfabética.
