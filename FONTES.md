# FONTES.md — fontes oficiais e formas de coleta

Situação verificada em 10/12/2026. "Testado" quer dizer que a fonte foi acessada e os dados foram efetivamente baixados.

## Em uso nesta versão

### API de dados abertos da Câmara Municipal (sistema "Câmara sem Papel")

- Catálogo: https://sorocaba.camarasempapel.com.br/spl/dados-abertos.aspx
- Formato: JSON, sem cadastro nem chave. `robots.txt` permite robôs (`Allow: /`).
- Identificação: vereador por `parlamentarID` (ficha) e por `autorID` (autoria de proposições); proposição por `id`.

| Endpoint | O que traz | Situação |
|---|---|---|
| `/api/publico/parlamentar/?pag=&qtd=` | Lista de vereadores da legislatura atual (27 nomes). Máximo de 20 por página. | Testado, funciona |
| `/api/publico/parlamentar/?parlamentarID=&detalhes=true` | Ficha: partido, cargo na Mesa, telefone do gabinete, comissões, frequência, contagens | Funciona; **frequência vem vazia** e **contagens por tipo não são confiáveis** (ver LIMITACOES.md) |
| `/api/publico/proposicao/?autorID=&ano=&pag=&qtd=` | Proposições ligadas a um vereador num ano (autor, coautor ou signatário), com tramitação | Testado, funciona. 5 a 30 s por página de 100 |
| `/api/publico/proposicao/?tipoID=&ano=&qtd=1` | Total oficial por tipo (todos os autores) | Testado, funciona |
| `/api/publico/proposicao/?autorID=&ano=&sigla=&qtd=1` | Total de um vereador num tipo | Testado: menos de 1 s |
| `/api/publico/spl/sessoes?pag=&qtd=200` | Lista de sessões (1.267 desde 2016) | Testado, funciona |
| `/api/publico/spl/sessoes?id=` | Detalhe da sessão com pauta, oradores e **presenças** | **Erro 500 em todos os testes** (falha do servidor) |
| `/api/publico/spl/sessoes?data=` ou `datainicial=` | Filtro por data | Devolve 0 resultados |
| `/api/publico/spl/sessoes/tipos`, `/fases`, `/arquivo-tipos` | Tabelas auxiliares | Funciona |

**Atenção — bloqueio por sessão:** o servidor processa uma requisição por vez para cada cookie de sessão. Num navegador com sessão aberta, consultas simultâneas ficam em fila e parecem travar (uma esperou mais de 2 minutos). Sem o cookie, a mesma consulta levou 0,1 s. O robô em Python não guarda cookies, por isso não tem esse problema.

**Exportação CSV da lista por autor:** a página `consulta-producao.aspx` tem um botão CSV (postback ASP.NET) que devolve a lista inteira em cerca de 2 s. O arquivo vem em Windows-1252 e com aspas malformadas nas ementas, e voltou vazio para listas acima de cerca de 1.300 itens. Serve para conferência, não como fonte principal.

Paginação: parâmetros `pag` (página, começa em 1) e `qtd` (itens por página). O campo `total` informa o total de registros.

### Páginas oficiais usadas como link para o cidadão

- Produção por autor e ano: `https://sorocaba.camarasempapel.com.br/spl/consulta-producao.aspx?autor={autorID}&ano={ano}`
- Produção por tipo e ano: `.../spl/consulta-producao.aspx?tipo={tipoID}&ano_proposicao={ano}`
- Documento de uma proposição: `.../spl/processo.aspx?id={id}`
- Sessões, pautas e atas (PDF): `.../spl/sessoes.aspx` (filtro por tipo de documento é feito por formulário, sem endereço direto)
- Legislação municipal: `https://sorocaba.camarasempapel.com.br/legislacao/`

## Verificadas, ainda não integradas

- Atas das sessões (PDF com texto digital, não escaneado): registram resultado de cada votação e quórum, não o voto de cada vereador. Ex.: ata da 68ª Sessão Ordinária de 29/10/2026.
- Portal da Transparência da Câmara: http://leideacesso.etransparencia.com.br/sorocaba.camara.sp/TDAPortalClient.aspx?413 (link encontrado no site da Câmara; conteúdo ainda não analisado).
- Despesas de gabinete e Subsídios: páginas de arquivos públicos no site da Câmara (links no menu Transparência).

## Indicadas no plano, ainda não verificadas

Portal de Emendas (scmweb), Prefeitura de Sorocaba, TCE-SP, TSE (dados abertos), PNCP, Diário Oficial do Município. Serão verificadas nas Fases 5 e 6, antes de qualquer uso.

## Acesso a partir do exterior

Teste de 10/12/2026 (GitHub Actions, `ubuntu-latest`): conexão com `sorocaba.camarasempapel.com.br` não abriu em 120 s. Do Brasil, normal. Ver LIMITACOES.md.

## Regras do robô

- User-Agent identificado: `RadarSorocaba-coletor/1.0`.
- Pausa de 1 s entre requisições, uma requisição por vez, até 4 tentativas com espera crescente.
- Sem contornar bloqueios, autenticação ou limites.
