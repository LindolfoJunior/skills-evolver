# Autenticação, rota e estrutura

## DKIM histórico e canonicalização

1. Extrair cada `DKIM-Signature` dos bytes originais.
2. Registrar `d`, `s`, `a`, `c`, `h`, `i`, `t`, `x`, `l`, `bh` e `b`.
3. Aplicar exatamente a canonicalização indicada, separadamente para headers e body.
4. Selecionar instâncias de headers de baixo para cima conforme `h=`; considerar headers repetidos e oversigning.
5. Remover apenas o valor de `b=` durante a verificação do header assinado.
6. Validar `bh` antes da assinatura; respeitar `l=` e apontar conteúdo não coberto.
7. Obter a chave em `selector._domainkey.domain` na data relevante. Preferir snapshots DNS autoritativos, passive DNS com proveniência, registros do provedor ou arquivos de zona.
8. Registrar fonte, timestamp e DNSSEC quando disponível. Não usar a chave atual como se fosse necessariamente histórica.
9. Avaliar chave revogada, expirada, fraca, selector reutilizado, algoritmo, timestamps e clock skew.
10. Se a chave histórica não puder ser estabelecida, reportar “não verificável/inconclusivo”, não “fail” definitivo.

Preservar uma cópia dos dados canonicalizados e hashes intermediários para reprodução.

## SPF e DMARC

- Reconstruir IP cliente, `MAIL FROM`/Return-Path, HELO e receptor no momento do salto avaliado.
- Considerar que SPF depende de DNS temporal, includes, redirects, macros, limites de lookup e encaminhamento.
- Não reexecutar SPF atual e chamá-lo de resultado histórico sem ressalva.
- Para DMARC, avaliar domínio organizacional conforme PSL aplicável à época, alinhamento SPF/DKIM, modo estrito/relaxado, política e subdomínio.
- Correlacionar `Authentication-Results` somente quando emitido por um receptor confiável; distinguir resultados copiados ou inseridos pelo remetente.
- Avaliar relatórios DMARC agregados/forenses quando legalmente disponíveis.

## ARC

- Ordenar `ARC-Seal`, `ARC-Message-Signature` e `ARC-Authentication-Results` por instância.
- Verificar integridade criptográfica, sequência sem lacunas, `cv`, domínio do sealer e política de confiança.
- Comparar o estado autenticado antes e depois de listas, gateways ou forwarders.
- Não converter ARC válido em prova de autenticidade do remetente original.

## Received e rota

- Analisar de baixo para cima, começando no primeiro header criado por infraestrutura confiável.
- Delimitar headers não confiáveis que poderiam ter sido injetados pelo originador.
- Comparar `from`, `by`, `with`, `id`, `for`, IP, rDNS, HELO, TLS, cipher, timestamps e fusos.
- Validar continuidade temporal, atrasos, saltos impossíveis, IP privado/público, NAT, IPv6, aliases, relógios divergentes e padrões do MTA.
- Correlacionar com `Return-Path`, `Message-ID`, IDs de fila, `X-MS-Exchange-*`, gateway, antispam e logs SMTP/TLS.
- Tratar geolocalização de IP como aproximada; considerar VPN, proxy, egress corporativo e infraestrutura cloud.

## MIME, conteúdo e assinaturas

- Construir árvore MIME e validar boundaries, nesting, charsets e `Content-Transfer-Encoding`.
- Detectar MIME smuggling, polyglots, dupla extensão, anexos ocultos, TNEF, RTF comprimido, HTML divergente do texto e Unicode confusável.
- Comparar URLs exibidas, `href`, redirects, QR codes e recursos remotos sem acioná-los na rede da vítima.
- Extrair hashes de anexos e metadados; distinguir metadados originais dos criados pela exportação.
- Para S/MIME, verificar assinatura, cadeia, EKU, validade no tempo, revogação histórica quando disponível e conteúdo exato assinado.
- Para PGP/MIME, preservar canonicalização e verificar chave, fingerprint, confiança e validade temporal.
- Considerar BIMI/VMC e indicadores antispam apenas como contexto, não autenticação suficiente.

## Validações adicionais

- DNSSEC e proveniência de DNS histórico
- MTA-STS, TLS-RPT, DANE/TLSA e evidência de TLS nos logs, quando relevantes
- Header injection, duplicação de campos, display-name spoofing e lookalike domains
- Replay de mensagem assinada, abuso de domínio legítimo e conta comprometida
- Logs de secure email gateway, sandbox, URL rewriting, EDR, proxy, DNS e firewall
- Comparação com cópias do remetente, destinatário, journaling e archive/eDiscovery
