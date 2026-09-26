# Correlação bancária e BEC

## Preservar e normalizar

- Obter, com autorização, comprovantes originais, extratos oficiais, mensagens interbancárias, registros de aprovação, callbacks e gravações relevantes.
- Registrar banco, canal, identificador end-to-end/transação, conta/IBAN/chave, beneficiário, valor, moeda, taxas, timestamps, status e reversões.
- Mascarar dados em cópias de trabalho e relatórios, mantendo o original sob acesso restrito.
- Normalizar horários em UTC e preservar timezone/horário bancário original.

## Correlacionar

- Ligar cada instrução de pagamento à mensagem, thread, anexo, versão de documento, aprovação e transação.
- Comparar beneficiário novo/alterado, conta, banco, país, valor, moeda, urgência, linguagem e desvio do processo normal.
- Correlacionar IDs bancários oficiais, logs de ERP, workflow de aprovação, telefonia e confirmação fora de banda.
- Avaliar se a fraude começou antes do e-mail aparente: takeover, regra de inbox, thread hijacking, fornecedor comprometido ou documento adulterado.
- Construir janela prévia e posterior para mudanças de credenciais, consentimentos OAuth, logins, deleções e novas regras.

## Cautelas

- Não atribuir titularidade real somente pelo nome da conta, chave, alias ou documento enviado por e-mail.
- Não inferir causalidade de mera proximidade temporal.
- Diferenciar autorização técnica, autorização empresarial e consentimento válido.
- Tratar dados de terceiros, sigilo bancário e pedidos de preservação conforme lei, política e autoridade aplicáveis.
- Acionar banco, jurídico ou autoridade apenas se o usuário autorizar e pelo canal oficial; a skill analisa, não representa poderes legais.

## Saída

Produzir tabela com evento, fonte, ID, tempo original, UTC, parte, valor, evidência associada, confiança e lacunas. Destacar janela de recall/freeze apenas como urgência operacional sujeita à confirmação do banco.
