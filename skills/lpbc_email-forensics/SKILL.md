---
name: lpbc_email-forensics
description: Analisar e-mails com finalidade técnica, investigativa, antifraude, resposta a incidentes ou suporte probatório. Usar para preservar e examinar EML/MSG e caixas postais; validar historicamente DKIM, SPF, DMARC, ARC, S/MIME e canonicalização; interpretar cabeçalhos Received e MIME; correlacionar Exchange Message Trace, Microsoft 365, Entra ID, MAPI, OAuth, auditoria, endpoints e eventos bancários; estabelecer cadeia de custódia; reconstruir cronologia; detectar spoofing, BEC, phishing, adulteração, comprometimento de conta e fraude de pagamento; ou elaborar relatório forense com limitações e nível de confiança.
---

# Email Forensics

## Princípios obrigatórios

- Preservar o original antes de abrir, converter, encaminhar ou extrair conteúdo.
- Trabalhar em cópia verificada; calcular hashes antes e depois de cada transformação.
- Manter bytes, line endings, ordem e folding dos cabeçalhos. Nunca “corrigir” a evidência.
- Registrar origem, coletor, autoridade, ferramenta/versão, timezone, comando, data/hora e hash.
- Normalizar a cronologia em UTC sem apagar o valor e o fuso originais.
- Separar observação, interpretação, hipótese e conclusão. Explicitar alternativas plausíveis.
- Não tratar `From`, `Date`, `Message-ID`, `Received`, `Authentication-Results` ou screenshots isolados como prova autossuficiente.
- Não consultar URLs, anexos ou indicadores na infraestrutura da vítima sem autorização e contenção.
- Preservar dados pessoais, sigilo e privilégio; minimizar exposição em relatórios.

## Fluxo

### 1. Definir escopo

Registrar pergunta investigativa, sistemas e contas envolvidos, período, timezone, autoridade de coleta, requisitos jurídicos e padrão de tempo. Solicitar artefatos faltantes; não bloquear a análise preliminar por ausência deles.

### 2. Adquirir e preservar

Ler [evidence-acquisition.md](references/evidence-acquisition.md). Priorizar exportação nativa EML/MIME e, quando relevante, MSG/MAPI e exportação da caixa. Guardar original somente leitura, manifesto e cópia de trabalho. Calcular ao menos SHA-256; adicionar SHA-512 quando política ou processo exigir.

### 3. Fazer triagem estrutural

Inventariar cabeçalhos, partes MIME, anexos, objetos incorporados, URLs, codificações, TNEF/RTF, assinaturas e anomalias de parsing. Comparar a apresentação do cliente com os bytes originais.

### 4. Validar transporte e identidade

Ler [authentication-and-routing.md](references/authentication-and-routing.md). Reconstruir `Received` de baixo para cima, delimitando a fronteira confiável. Validar DKIM sobre os bytes originais, incluindo canonicalização e seleção DNS histórica. Avaliar SPF/DMARC no salto receptor e tempo corretos. Tratar ARC como cadeia de atestação, não como prova independente.

### 5. Correlacionar controles e telemetria

Para Microsoft 365, Exchange, Entra ID, MAPI ou OAuth, ler [microsoft-cloud.md](references/microsoft-cloud.md). Correlacionar IDs estáveis, janelas temporais e fontes independentes. Diferenciar submissão autenticada, envio por aplicativo, encaminhamento, regra de caixa e falsificação externa.

### 6. Analisar conteúdo e infraestrutura

Examinar domínios semelhantes, Unicode/punycode, URLs visíveis versus destinos, redirects, anexos, macros, QR codes, metadados, reputação histórica e infraestrutura. Usar ambiente isolado quando houver autorização para análise dinâmica. Preservar todos os derivados com relação ao artefato-pai.

### 7. Reconstruir a hipótese

Construir uma linha do tempo em UTC e testar hipóteses concorrentes, por exemplo: spoofing, comprometimento de conta, abuso de OAuth, relay/forward legítimo, regra maliciosa, adulteração após entrega ou montagem artificial do arquivo. Procurar evidência que refute a hipótese preferida.

### 8. Correlacionar eventos financeiros

Quando houver pagamento, alteração de beneficiário ou BEC, ler [banking-correlation.md](references/banking-correlation.md). Usar apenas dados obtidos com autoridade adequada. Não inferir titularidade ou causalidade somente por coincidência de nome, valor, IP ou horário.

### 9. Relatar

Ler [reporting.md](references/reporting.md). Entregar resumo executivo, escopo, fontes, cadeia de custódia, metodologia reproduzível, cronologia, achados numerados, hipóteses alternativas, limitações, conclusões calibradas e apêndice de hashes/indicadores. Informar claramente quando a ausência de logs impede confirmação.

## Matriz mínima de evidências

| Pergunta | Evidência preferencial | Corroboração |
|---|---|---|
| O domínio autorizou a mensagem? | DKIM/SPF/DMARC avaliados no tempo e contexto corretos | DNS histórico, logs do receptor |
| A mensagem percorreu esta rota? | `Received` inseridos dentro da fronteira confiável | Message Trace, logs MTA/gateway |
| A conta enviou a mensagem? | auditoria/submissão do provedor e IDs correlatos | Entra sign-in, endpoint, MAPI/OAuth |
| O arquivo foi alterado? | hashes e comparação byte a byte | cópias independentes, assinatura S/MIME |
| Houve fraude financeira? | instrução, autorização e registro bancário oficial | comunicação fora de banda, logs e cronologia |

## Limites

- DKIM válido demonstra que uma assinatura verificava determinado conteúdo e domínio; não prova intenção humana, identidade civil ou ausência de comprometimento.
- SPF autentica o caminho/envelope observado, não o autor no cabeçalho.
- DMARC avalia alinhamento; `pass` não elimina abuso de domínio ou conta comprometida.
- ARC preserva alegações entre intermediários; a confiança depende do sealer e da cadeia.
- Um EML/MSG pode ser fabricado. Corroborar com fonte independente ou registros do provedor.
- Falha histórica pode resultar de indisponibilidade do DNS antigo, rotação de chave ou retenção expirada; classificar como inconclusivo quando apropriado.

## Seleção de referências

- Aquisição, EML/MSG, hashes, cadeia de custódia e derivados: [evidence-acquisition.md](references/evidence-acquisition.md)
- DKIM histórico, canonicalização, SPF, DMARC, ARC, S/MIME, Received e MIME: [authentication-and-routing.md](references/authentication-and-routing.md)
- Exchange Message Trace, Microsoft 365, Entra ID, MAPI, OAuth e auditoria: [microsoft-cloud.md](references/microsoft-cloud.md)
- BEC, pagamentos, beneficiários e correlação bancária: [banking-correlation.md](references/banking-correlation.md)
- Estrutura do laudo, linguagem probatória e níveis de confiança: [reporting.md](references/reporting.md)
