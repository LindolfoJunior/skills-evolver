# Microsoft 365, Exchange e Entra ID

## Coleta

Registrar tenant, janela UTC, timezone, retenção/licença, papéis usados, filtros, API/cmdlet, versão, paginação e exportação bruta. Preservar JSON/CSV original e hashes. Distinguir ausência de evento de ausência por retenção, escopo, latência ou permissão.

Antes de executar consultas, confirmar na documentação oficial vigente e no próprio tenant os cmdlets/endpoints, licenças, papéis, limites, latência e retenção. Não assumir que exemplos antigos ou capacidades de outro tenant continuam válidos.

## Exchange e fluxo

- Correlacionar `NetworkMessageId`, `InternetMessageId`, `MessageTraceId`, IDs de fila e timestamps; não presumir que sejam intercambiáveis.
- Obter Message Trace/extended trace conforme período e disponibilidade.
- Examinar eventos Receive, Submit, Send, Deliver, Fail, Expand, Redirect, Transfer, Drop e regras/transport agents.
- Correlacionar headers `X-MS-Exchange-*`, antispam, connector, TLS, IP original e direção.
- Consultar audit/eDiscovery, journaling, quarantine, Defender Explorer/Advanced Hunting e logs de gateway quando autorizados.
- Identificar regras de inbox, forwarding SMTP, delegates, SendAs, SendOnBehalf, mailbox audit, alterações de permissões e transport rules.
- Em Exchange on-premises, preservar message tracking logs, protocol logs SMTP, IIS/HTTP proxy e logs de auditoria.

## Entra ID

- Correlacionar sign-in interativo e não interativo, `CorrelationId`, `RequestId`, usuário, app/service principal, recurso, IP, device, client app, user agent, MFA, Conditional Access, risco e token claims disponíveis.
- Avaliar mudanças de senha/MFA, registro de método, device enrollment, role activation, consentimento e criação/alteração de service principals.
- Considerar VPN, proxy, token replay, impossible travel falso-positivo, IP de egress e divergência de relógio.
- Não concluir que um sign-in bem-sucedido representa ação humana específica.

## OAuth e aplicativos

- Inventariar grants delegados/application, scopes/roles, consent type, publisher verification, redirect URIs, secrets/certificates e datas.
- Correlacionar consentimento, emissão/uso de token, sign-in do service principal, chamadas de API e ação na caixa.
- Investigar `Mail.Send`, `Mail.ReadWrite`, `full_access_as_app`, EWS, Graph, SMTP AUTH e aplicações multi-tenant.
- Considerar refresh tokens, token theft, device code phishing, consent phishing, app-only access e managed identities.
- Revogar somente como ação de resposta explicitamente autorizada; preservar evidência antes.

## MAPI e clientes

- Comparar propriedades MAPI/MSG com headers de transporte e item no servidor.
- Examinar client info, protocolo (MAPI/HTTP, EWS, ActiveSync, Graph, OWA, SMTP AUTH), delegates e add-ins.
- Correlacionar auditoria de `Send`, `SendAs`, `SendOnBehalf`, `Create`, `Update`, `Move`, `SoftDelete`, `HardDelete` e acesso a item quando disponível.
- Tratar EntryID como dependente do store; usar múltiplos identificadores e contexto.

## Perguntas de decisão

- A mensagem entrou externamente, foi submetida internamente ou criada por API?
- Qual identidade/autorização efetivamente executou o envio?
- Houve regra, delegate, aplicativo ou connector intermediário?
- O item do servidor corresponde byte/logicamente ao artefato entregue?
- A telemetria cobre toda a janela e todos os workloads relevantes?
