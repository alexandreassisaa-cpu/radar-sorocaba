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

### Relatórios de presença (Arquivos Públicos da Câmara) — integrado em 10/12/2026

- Pasta "Lista de presença dos Vereadores": https://www.camarasorocaba.sp.gov.br/arquivos_publicos.html?id=5e3f0d0305d7040f28b44772 (subpastas por ano e mês; um PDF para ordinárias e outro para extraordinárias).
- PDFs com texto digital (FlateDecode, WinAnsi). Padrão: "Vereador", nome, e trios situação / data / nº da sessão.
- 44 arquivos lidos (jan/2025 a out/2026), 4.350 registros. Situações encontradas: Presença (4.313) e Ausência Justificada (37).
- Nomes nos relatórios ligados ao vereador pelo nome completo; duas grafias com erro de digitação ligadas por tabela revisada (`MAPA_NOMES` em `coletor/fontes_extras.py`).

### Portal de Transparência — Emendas Parlamentares (scmweb) — integrado em 10/12/2026

- Página: https://www.scmweb.com.br/processos/index.php?p289=&page=sobre&pg=transparencia_emendas
- Exportação JSON oficial do próprio portal: `?pg=transparencia_emendas&p289=&page=emendas&ano=ANO&export=json&suppressHeaders=1`.
- Campos: número, ano, tipo, parlamentar, partido, entidade, CNPJ, valor, empenhado, liquidado, pago, situação.
- O número da emenda no portal é o número da Emenda à LOA (EMELOA) na API da Câmara, do ano anterior; usado para conferir o autor.

### API do Portal da Transparência Municipal do TCE-SP — integrado em 10/12/2026

- `https://transparencia.tce.sp.gov.br/api/json/despesas/sorocaba/{ano}/{mes}` — todas as despesas do município no mês; o Radar usa só o órgão "CÂMARA MUNICIPAL DE SOROCABA".
- Eventos: Empenhado, Reforço, Anulação, Valor Liquidado, Valor Pago. Valores com vírgula decimal.

### TSE — DivulgaCandContas e resultados oficiais — integrado em 10/12/2026

- Código TSE de Sorocaba: **71455** (o código IBGE é 3552205; são diferentes). Eleição municipal 2024: id 2045202024.
- Candidaturas: `https://divulgacandcontas.tse.jus.br/divulga/rest/v1/candidatura/listar/2024/71455/2045202024/13/candidatos` (13 = vereador, 11 = prefeito) e o detalhe `.../candidatura/buscar/2024/71455/2045202024/candidato/{id}` (bens declarados, candidaturas anteriores).
- Votos: `https://resultados.tse.jus.br/oficial/ele2024/619/dados/sp/sp71455-c0013-e000619-u.json` (campo `vap`; `sqcand` = id da candidatura).
- Identidade: nome completo igual, dentro das candidaturas a vereador de Sorocaba em 2024; 27 de 27 com correspondência única.
- O campo `gastoCampanha1T` é igual para todos (R$ 206.163,89): é o limite legal de gastos, não o gasto. Não é usado.
- Prestação de contas de campanha: a consulta testada respondeu vazia; pendente.
- Registro: `scripts_locais/tse_eleicao_2024.jsonl`.

### Subsídio dos vereadores (Arquivos Públicos da Câmara) — integrado em 10/12/2026

- Pasta "Valor de Subsídio e Remuneração de Cargos e Empregos Públicos": https://www.camarasorocaba.sp.gov.br/arquivos_publicos.html?id=5e3f0d0305d7040f28b4477b
- Portaria nº 001/2026 (05/01/2026), valores em 31/12/2025: vereador R$ 18.000,00; presidente R$ 18.900,00. PDF digitalizado (imagem), lido visualmente; a Portaria 004/2026 retifica só o cargo de Oficial de Comunicação.

### IBGE — integrado em 10/12/2026

- IBGE Cidades: população estimada 2025 = 762.172 (Censo 2022: 723.682). https://www.ibge.gov.br/cidades-e-estados/sp/sorocaba.html

### Imagens (Wikimedia Commons)

- Catedral Metropolitana de Sorocaba, foto de Ferik80, CC BY-SA 4.0: https://commons.wikimedia.org/wiki/File:Catedral_Metropolitana_de_Sorocaba_-_Sorocaba_-_20240919105254.jpg
- Bandeira do Município (domínio público): https://commons.wikimedia.org/wiki/File:BandeiraSorocaba.svg
- Exibidas por link direto (o servidor de trabalho não acessa a Wikimedia para baixar cópias). Não há foto da sede atual da Câmara com licença livre na Commons.

### PNCP — contratos — integrado em 11/12/2026

- API pública de consulta: `https://pncp.gov.br/api/consulta/v1/contratos?dataInicial=AAAAMMDD&dataFinal=AAAAMMDD&cnpjOrgao=...&pagina=N&tamanhoPagina=100` (documentação: https://pncp.gov.br/api/consulta/swagger-ui/index.html).
- CNPJs confirmados no próprio PNCP (órgãos com unidade em Sorocaba): Câmara 50.333.616/0001-52; Município de Sorocaba (Prefeitura) 46.634.044/0001-74.
- O filtro de data é a data de publicação no PNCP. Janelas de um ano dão erro 504; o coletor consulta mês a mês.
- Coletor `coletor/pncp.py`, executado pelo GitHub Actions (o PNCP aceita os servidores do GitHub). Robô semanal: `.github/workflows/coletar-pncp.yml`.

### TCE-SP — despesas e receitas de todos os órgãos do município — integrado em 11/12/2026

- Mesmas APIs de despesas e receitas (`/api/json/despesas|receitas/sorocaba/{ano}/{mes}`). Órgãos: Prefeitura, Câmara, SAAE, FUNSERV Previdência, FUNSERV Assistência Médica, URBES, Parque Tecnológico.
- Formatos diferentes de número: despesas "22937,23"; receitas "658.160,53".
- Registro: `scripts_locais/prefeitura_tce.txt`.

### SICONFI (Tesouro Nacional) — RREO do município — integrado em 11/12/2026

- `https://apidatalake.tesouro.gov.br/ords/siconfi/tt/rreo?an_exercicio=ANO&nr_periodo=BIMESTRE&co_tipo_demonstrativo=RREO&no_anexo=RREO-Anexo%2001&id_ente=3552205` (Anexo 01: balanço orçamentário; Anexo 02: despesa por função).
- Registro: `scripts_locais/siconfi_rreo.txt`.

### Contatos dos vereadores e canais da Prefeitura (Radar Cidadão) — verificados em 11/12/2026

- Ficha oficial de cada vereador: `https://sorocaba.camarasempapel.com.br/spl/parlamentar.aspx?id=ID` (Telefone(s), Celular, E-mail, Site, Nº do Gabinete, redes, formulário "Fale com o vereador" em `parlamentar-formulario.aspx?id=ID`), conferida com a API (`parlamentarTelefone`, `parlamentarEmail`). O site da Câmara (camarasorocaba.sp.gov.br) aponta para essas fichas.
- Nenhuma ficha informa WhatsApp. O campo "Celular" é mostrado como celular divulgado, sem botão de WhatsApp.
- Divergências: Silvano Júnior sem e-mail na ficha (usado o da API); João Donizeti com e-mail de gabinete fora do domínio da Câmara (mostrado com aviso); Rafael Militão e Rogério Marques sem formulário "Fale com o vereador".
- Prefeitura (página oficial da Ouvidoria, https://ouvidoria.sorocaba.sp.gov.br/): telefone 156 e (15) 3238-2159; WhatsApp (15) 99129-2426, dias úteis das 8h às 17h; Central 156 on-line 24h (central156.sorocaba.sp.gov.br/atendimento, que redireciona para servicos.sorocaba.sp.gov.br); novo sistema atendimento156.sorocaba.sp.gov.br, com consulta de protocolo e Carta de Serviços; e-mail gabineteouvidoria@sorocaba.sp.gov.br.
- API pública para abrir ou consultar protocolos: não localizada. O Radar só usa links.
- Registro: `scripts_locais/contatos_oficiais.json`.

### Politicômetro

- Não tem API pública autorizada: o `robots.txt` proíbe `/api/` a todos os robôs, e não há documentação, licença de dados nem termos que permitam reuso. O Radar não usa o Politicômetro; usa as mesmas fontes oficiais diretamente (TSE, Câmara, TCE).

## Verificadas, ainda não integradas

- Atas das sessões (PDF com texto digital, não escaneado): registram resultado de cada votação e quórum, não o voto de cada vereador. Ex.: ata da 68ª Sessão Ordinária de 29/10/2026.
- Portal da Transparência da Câmara: http://leideacesso.etransparencia.com.br/sorocaba.camara.sp/TDAPortalClient.aspx?413 — usado para conferir o total anual de despesas (bateu com o TCE). Tem também vencimentos, presença, despesas de gabinete e diárias; ainda não integrados.
- Despesas de gabinete e Subsídios: páginas de arquivos públicos no site da Câmara (links no menu Transparência).

## Indicadas no plano, ainda não verificadas

Prefeitura de Sorocaba (portal de transparência), TSE (dados abertos), PNCP, Diário Oficial do Município. Serão verificadas na Fase 6, antes de qualquer uso. A API do TCE-SP já traz as despesas de todos os órgãos do município e é a candidata principal para a Prefeitura.

### Consulta ao vivo pelo site

A API da Câmara permite consultas diretas do navegador (CORS liberado para o endereço do site, testado em 10/12/2026). O "Meu bairro" e a lista de projetos de lei do perfil consultam a API oficial na hora, com tempo limite e mensagem clara se ela não responder.

## Acesso a partir do exterior

Teste de 10/12/2026 (GitHub Actions, `ubuntu-latest`): conexão com `sorocaba.camarasempapel.com.br` não abriu em 120 s. Do Brasil, normal. Ver LIMITACOES.md.

## Regras do robô

- User-Agent identificado: `RadarSorocaba-coletor/1.0`.
- Pausa de 1 s entre requisições, uma requisição por vez, até 4 tentativas com espera crescente.
- Sem contornar bloqueios, autenticação ou limites.
