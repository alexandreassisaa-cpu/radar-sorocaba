# RADAR SOROCABA

Portal independente de transparência pública de Sorocaba.

**Os fatos. Os números. As fontes.** · **A informação é pública. A conclusão é sua.**

Site independente que organiza dados oficiais sobre os vereadores de Sorocaba/SP em linguagem simples, com a fonte de cada número. Sem vínculo com a Câmara Municipal ou a Prefeitura.

## O que tem nesta versão (Fase 2)

- Página inicial com totais do mandato 2025–2028, cada um com explicação, período e fonte.
- Página de cada um dos 27 vereadores da legislatura (endereço próprio `#v-{id}` e botão de WhatsApp).
- Busca de pedidos de melhorias por rua ou bairro (versão inicial).
- Presença e votos: aparecem como "dado indisponível", com explicação (ver LIMITACOES.md).
- Módulos financeiros: anunciados, sem números, até serem coletados e conferidos.

## Como funciona

```
coletor/coletar.py  →  saida_coleta/  →  coletor/validar.py  →  site/dados/  →  GitHub Pages
      (baixa da API da Câmara)            (confere; se falhar, para)        (site publicado)
```

O robô (`.github/workflows/atualizar.yml`) roda todo dia às 03:17 de Brasília. Se a coleta ou a validação falhar, nada é publicado e o GitHub manda um e-mail de aviso.

## Publicar no GitHub Pages — passo a passo (sem programar)

1. **Criar conta**: acesse github.com, clique em *Sign up* e siga as instruções (e-mail, senha, nome de usuário). É grátis.
2. **Criar o repositório**: depois de entrar, clique no **+** (canto superior direito) → *New repository*. Em *Repository name* escreva `radar-sorocaba`. Marque **Public** (o GitHub Pages grátis exige repositório público). Clique em *Create repository*.
3. **Enviar os arquivos**: na página do repositório vazio, clique em *uploading an existing file*. Descompacte o arquivo `radar-sorocaba.zip` no seu computador e arraste **todo o conteúdo da pasta** (não a pasta em si) para a janela. Clique em *Commit changes*.
   - A pasta `.github` às vezes fica oculta. No Windows: Explorador de Arquivos → Exibir → marcar "Itens ocultos". No Mac: Cmd + Shift + ponto. Se ela não subir, o robô não funciona.
4. **Ligar o GitHub Pages**: no repositório, clique em **Settings** → no menu da esquerda, **Pages** → em *Build and deployment* → *Source*, escolha **GitHub Actions**.
5. **Dar permissão ao robô**: ainda em **Settings** → **Actions** → **General** → em *Workflow permissions*, marque **Read and write permissions** → *Save*.
6. **Testar a conexão**: aba **Actions** → à esquerda, **Testar conexão com a Câmara** → **Run workflow**. Leva menos de 1 minuto e não publica nada. Se aparecer `HTTP 200` nas três linhas, o GitHub consegue acessar a Câmara.
7. **Rodar a primeira coleta**: aba **Actions** → **Atualizar dados e publicar** → **Run workflow**. Pode levar até 1 hora, porque o servidor da Câmara é lento. Só publica se a validação passar.
8. **Ver o resultado**: quando aparecer um ✓ verde, volte em **Settings → Pages**. O endereço do site aparece lá, no formato `https://SEU-USUARIO.github.io/radar-sorocaba/`. Se aparecer um ✗ vermelho, clique nele para ver a mensagem e peça ajuda ao Claude colando o erro.
9. **Conectar o Claude ao repositório (opcional, para próximas fases)**: em claude.ai, vá em *Settings → Connectors* e conecte o GitHub. Na tela de autorização do GitHub, escolha **Only select repositories** e selecione só `radar-sorocaba`.

O pacote já vem com uma coleta feita em 10/12/2026 (`site/dados/`), então o site funciona mesmo antes da primeira execução do robô.

## Rodar no seu computador (opcional)

Precisa de Python 3.10 ou mais novo.

```
python3 coletor/coletar.py
python3 coletor/validar.py
cd site && python3 -m http.server 8000
```

Abra http://localhost:8000 no navegador.

## Manutenção com ajuda de IA

Antes de pedir qualquer mudança, peça ao assistente para ler o `CLAUDE.md`. Ele contém as regras permanentes do projeto (dados reais, sem opinião, mesma regra para todos, fonte em cada número).

## Documentação

- `CLAUDE.md`: regras permanentes
- `FONTES.md`: fontes oficiais e como são consultadas
- `METODOLOGIA.md`: critérios e fórmulas
- `AUDITORIA.md`: conferências feitas e resultados
- `LIMITACOES.md`: o que não existe ou não funciona nas fontes
- `CHANGELOG.md`: histórico de alterações
- `ROADMAP.md`: próximas fases

## Custos

Zero. GitHub, GitHub Pages e GitHub Actions são gratuitos para repositórios públicos. Os limites do plano grátis (2.000 minutos de Actions por mês para repositórios privados; ilimitado para públicos) não são atingidos por uma coleta diária de cerca de 1 hora. Nenhum serviço pago é usado.
