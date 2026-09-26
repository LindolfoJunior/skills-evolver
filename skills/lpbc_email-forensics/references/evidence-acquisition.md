# Aquisição e cadeia de custódia

## Ordem de preferência

1. Obter EML/MIME bruto diretamente do servidor, API de eDiscovery ou exportação administrativa.
2. Obter MSG quando propriedades MAPI, Store ID, EntryID, ConversationIndex, RTF ou TNEF forem relevantes.
3. Obter exportação preservada da caixa (PST ou formato equivalente), logs do provedor e cópias independentes.
4. Usar “baixar original” do cliente apenas quando a fonte administrativa não estiver disponível.
5. Tratar PDF, impressão, screenshot, encaminhamento e copy/paste como representações, nunca substitutos do original.

## Registro mínimo

- Identificador único do item e do caso
- Fonte, conta, pasta, sistema, método e autoridade de coleta
- Coletor, testemunha quando aplicável, data/hora UTC e timezone local
- Nome, tamanho, tipo detectado e extensão
- SHA-256 do original, cópia e derivados
- Ferramenta, versão, parâmetros, resultado e erros
- Transferências de posse, local de armazenamento e controles de acesso

## Preservação

- Guardar o original em armazenamento somente leitura ou com imutabilidade/WORM quando disponível.
- Usar nomes não ambíguos sem alterar a extensão original.
- Registrar qualquer conversão MSG↔EML, extração MIME, descompressão ou decodificação como derivação.
- Manter um manifesto assinado ou protegido contra alteração.
- Preservar envelope, cabeçalhos completos, corpo, anexos, propriedades MAPI, metadados de arquivo e contexto da caixa.
- Sincronizar relógios ou registrar desvio conhecido das fontes.

## Validação de formato

- Confirmar magic bytes/estrutura, não apenas extensão ou MIME declarado.
- Detectar truncamento, headers duplicados, line endings mistos, NUL bytes, boundary inválido e multipart incompleto.
- Comparar EML e MSG logicamente sem esperar identidade byte a byte.
- Em MSG, preservar propriedades nomeadas, timestamps MAPI, `PR_INTERNET_MESSAGE_ID`, `PR_TRANSPORT_MESSAGE_HEADERS`, `PR_SEARCH_KEY`, `PR_ENTRYID`, `PR_CONVERSATION_INDEX` e anexos ocultos quando existentes.
- Em EML, preservar CRLF, folding, ordem dos headers e transfer encoding, pois afetam DKIM.

## Contenção

- Não renderizar HTML remoto, baixar pixels, seguir links ou abrir anexos no host de análise.
- Desabilitar preview ativo, macros, scripts e resolução automática de recursos.
- Usar cópia, sandbox sem credenciais e rede controlada para análise dinâmica autorizada.
- Sanitizar apenas cópias destinadas a compartilhamento; manter o original intacto e documentar a sanitização.
