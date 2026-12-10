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

O robô (`.github/workflows/atualizar.yml`) roda todo dia às 07:17 de Brasília, num computador no Brasil (ver abaixo). Se a coleta ou a validação falhar, nada é publicado e o GitHub manda um e-mail de aviso.

## Como o site é publicado

O repositório já está configurado:

- **Publicar site** (`.github/workflows/publicar.yml`): publica a pasta `site/` no GitHub Pages sempre que algo muda nela, ou pelo botão *Run workflow*. Endereço: https://alexandreassisaa-cpu.github.io/radar-sorocaba/
- **Atualizar dados e publicar** (`.github/workflows/atualizar.yml`): o robô diário (07:17 de Brasília). Coleta, valida e publica; se algo falhar, não publica.
- **Testar conexão com a Câmara** (`.github/workflows/testar-conexao.yml`): teste rápido, não publica nada.

## Robô diário: por que precisa de um computador no Brasil

Em 10/12/2026, o teste feito a partir dos servidores do GitHub (no exterior) falhou: a conexão com o servidor da Câmara não abriu ("Connection timed out" após 2 minutos). Do Brasil, a mesma consulta responde em menos de 1 segundo. O projeto não contorna bloqueios (CLAUDE.md), então o robô roda num computador comum, no Brasil, do mesmo jeito que você acessa o site da Câmara pelo navegador. Enquanto isso não for feito, o agendamento diário fica **parado sem erro** e o site mostra a última coleta validada.

Recomendação: escreva à Câmara (Fale Conosco ou Lei de Acesso à Informação) perguntando se o bloqueio de acessos do exterior é intencional e se há objeção a uma consulta diária identificada à API pública. Registre a resposta no CHANGELOG.

### Ligar o robô no seu computador (uma vez só)

O computador precisa estar ligado e com internet no horário do robô (07:17). Se preferir outro horário, peça ao Claude para mudar.

1. No GitHub, abra o repositório → **Settings** → **Actions** → **Runners** → botão **New self-hosted runner**.
2. Escolha o sistema do seu computador (Windows, macOS ou Linux). O GitHub mostra uma lista de comandos.
3. Abra o terminal (Windows: *PowerShell*; Mac: *Terminal*) e copie e cole os comandos da seção **Download**, um por vez.
4. Depois cole o comando da seção **Configure** (começa com `./config` ou `config.cmd`). Quando ele fizer perguntas, aperte **Enter** em todas para aceitar o padrão.
5. Por último, rode `./run.sh` (Mac/Linux) ou `run.cmd` (Windows). Deixe essa janela aberta. Para iniciar sozinho com o computador, o GitHub explica a opção "run as a service" na mesma página.
6. **Windows:** instale também o **Git for Windows** (git-scm.com), porque o robô usa o terminal "bash" que vem com ele.
7. No GitHub, **Settings** → **Secrets and variables** → **Actions** → aba **Variables** → **New repository variable**. Nome: `RADAR_RUNNER`. Valor: `self-hosted`. Salve.
8. Aba **Actions** → **Testar conexão com a Câmara** → **Run workflow** → em "Onde testar", deixe **meu-computador** → **Run workflow**. Se aparecer "Falhas: 0 de 3", está funcionando.
9. Aba **Actions** → **Atualizar dados e publicar** → **Run workflow**. A primeira coleta leva até 1 hora.

**Segurança:** num repositório público, outras pessoas podem propor mudanças. Nenhum robô deste projeto roda com propostas de terceiros (não usam o gatilho `pull_request`). Por garantia, em **Settings → Actions → General → Fork pull request workflows**, marque **Require approval for all external contributors**.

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

Zero. GitHub, GitHub Pages e GitHub Actions são gratuitos para repositórios públicos, e um runner no seu próprio computador também não tem custo no GitHub (só a energia e a internet do computador). Nenhum serviço pago é usado.
