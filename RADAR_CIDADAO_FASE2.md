# Radar Cidadão — estudo da fase 2 (não implementada)

A fase 2 só será implementada com a aprovação expressa do responsável pelo projeto. Nada foi contratado.

## O que a fase 1 já faz sem servidor (custo zero)

Formulário, gerador de mensagens, envio iniciado pelo próprio cidadão (e-mail, formulário oficial da Câmara, compartilhar no WhatsApp, telefone, Central 156), histórico **só no aparelho** (opcional), exportação, importação e exclusão, lembretes pessoais com arquivo de agenda (.ics), pedido de retorno e pedido de esclarecimentos a partir de documentos oficiais. Nenhum dado do cidadão sai do aparelho para o Radar.

## O que a fase 2 exigiria

| Recurso | O que precisa | Opções e custo aproximado (a confirmar antes de contratar) |
|---|---|---|
| Cadastro e login | Autenticação segura (e-mail com código, ou Gov.br para cidadãos; nunca senha própria simples) | Supabase Auth ou Firebase Auth: planos gratuitos para poucos milhares de usuários; acima disso, a partir de ~US$ 25/mês |
| Banco de dados privado | Base com acesso restrito, criptografia, cópias de segurança | Supabase/Postgres gerenciado: gratuito até 500 MB; plano pago a partir de ~US$ 25/mês |
| Acompanhamento entre aparelhos | Login + banco | Incluído acima |
| Fotografias | Armazenamento privado, remoção de metadados no envio, análise antes de publicar | Supabase Storage/Cloudflare R2: gratuito até alguns GB; depois centavos por GB |
| Protocolos internos do Radar | Numeração própria, deixando claro que **não** é protocolo da Prefeitura | Incluído no banco |
| Respostas autenticadas dos gabinetes | Contas verificadas com e-mail institucional @camarasorocaba.sp.gov.br; histórico imutável de alterações | Incluído; exige processo manual de verificação |
| Mapa de demandas | Agregação por bairro, sem endereço exato; mapa base livre (OpenStreetMap) | Gratuito com limites; geocodificação pode ter custo |
| Indicadores agregados | Só com amostra suficiente e metodologia publicada | Sem custo extra |
| Moderação e denúncia | Fila de moderação humana, filtro de spam, limite de envios por pessoa | Custo principal: **tempo de pessoas**; anti-spam (Cloudflare Turnstile) gratuito |
| Notificações | E-mail transacional ou push | Gratuito até ~3.000 e-mails/mês em vários serviços |

O GitHub Pages continua servindo o site; a fase 2 acrescentaria um serviço externo com banco e autenticação.

## Riscos de privacidade (LGPD)

- Pedidos podem conter endereço, saúde, crianças, conflitos com vizinhos: dados sensíveis que exigem base legal, finalidade clara, consentimento específico para publicação e prazo de guarda.
- Será preciso um **encarregado (DPO)** ou responsável designado, termo de uso, política de privacidade revisada e canal para o titular pedir acesso e exclusão.
- Fotos podem identificar pessoas e casas: análise antes de qualquer publicação.
- Respostas de gabinetes: risco de alguém se passar por gabinete; só com verificação institucional.
- Indicadores: ausência de resposta registrada no Radar **não** prova que o vereador ignorou o cidadão.

## Manutenção necessária

Moderação diária, atualização de dependências, monitoramento de abuso, cópias de segurança, revisão periódica dos contatos oficiais e resposta a pedidos de titulares de dados.

## Recomendação

Manter a fase 1 até haver: (1) responsável pela moderação, (2) política de privacidade revisada por quem conhece a LGPD, (3) escolha e aprovação do serviço de banco/autenticação e do custo mensal.
