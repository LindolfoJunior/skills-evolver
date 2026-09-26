# Relatório forense

## Estrutura

1. Identificação do caso e pergunta examinada
2. Resumo executivo
3. Escopo, autoridade e limitações
4. Fontes e cadeia de custódia
5. Ferramentas, versões, configurações e metodologia
6. Cronologia normalizada
7. Achados numerados
8. Hipóteses concorrentes e testes de refutação
9. Conclusões e nível de confiança
10. Recomendações separadas das conclusões
11. Apêndices: hashes, headers, consultas, indicadores e glossário

## Formato de achado

- **Fato observado:** dado diretamente sustentado pela fonte.
- **Fonte:** artefato, caminho lógico, identificador e hash.
- **Método:** comando/consulta e versão reproduzíveis.
- **Interpretação:** significado técnico.
- **Corroboração/contradição:** fontes independentes.
- **Limitação:** retenção, qualidade, cobertura ou ambiguidade.
- **Confiança:** alta, moderada, baixa ou inconclusiva, com justificativa.

## Linguagem

- Usar “é consistente com” quando houver explicações alternativas.
- Reservar “demonstra” para evidência direta e suficientemente corroborada.
- Não usar “autêntico” sem definir se significa integridade, domínio, conta, pessoa ou intenção.
- Distinguir `pass`, `fail`, `temperror`, `permerror`, “não testado” e “historicamente não verificável”.
- Declarar evidência exculpatória e resultados negativos relevantes.

## Controle de qualidade

- Recalcular hashes e revisar a cadeia de custódia.
- Reproduzir pelo menos os achados críticos a partir do original.
- Conferir cálculos de timezone e ordenar eventos com incerteza explícita.
- Verificar se cada conclusão aponta para achados e se estes apontam para fontes.
- Remover segredos, tokens e dados pessoais desnecessários da cópia de distribuição.
- Solicitar revisão técnica independente quando o impacto jurídico, financeiro ou disciplinar for material.
