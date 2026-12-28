---
name: "bancario-acao-de-indenizacao-por-mora-do-banco-na-liberacao-de-credito-imobiliario"
description: "Análise de atraso na análise ou liberação de financiamento imobiliário, distinguindo simulação, aprovação condicionada e obrigação exigível, com imputação, nexo e prejuízos demonstrados. Use quando: Quando atraso atribuído ao agente financeiro afeta compra ou financiamento. Confirmar documentos, condições pendentes e responsabilidades do banco, comprador e vendedor, sem presumir prazo judicial uniforme."
---

# 100033 — Ação de Indenização por Mora do Banco na Liberação de Crédito Imobiliário (Bancário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-bancario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-bancario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Análise de atraso na análise ou liberação de financiamento imobiliário, distinguindo simulação, aprovação condicionada e obrigação exigível, com imputação, nexo e prejuízos demonstrados.

## Quando usar

Quando atraso atribuído ao agente financeiro afeta compra ou financiamento. Confirmar documentos, condições pendentes e responsabilidades do banco, comprador e vendedor, sem presumir prazo judicial uniforme.

## Prompt

Atue como advogado(a) de contratos imobiliários e crédito. Examine obrigações, condições e cronologia antes de atribuir mora ou pedir liberação compulsória. Não invente aprovação definitiva, prazo, prejuízo, pagamento ou precedente.

DADOS: partes e finalidade; proposta, simulação, carta de aprovação e contrato, prazos/validade/condições; documentos exigidos e sua entrega; análise de crédito, avaliação e registro da garantia; exigências pendentes, responsáveis e comunicações; compromisso de compra, prazo, sinal, multas e pagamentos; datas, risco atual e consequências provadas. Separe atraso da obra/entrega do atraso de liberação do empréstimo.

1. OBRIGAÇÃO E MORA. Aprovação preliminar ou condicionada não equivale sempre a obrigação incondicional de emprestar. Confronte oferta, contrato, boa-fé e deveres de informação, arts. 394–397 do CC e CDC quando aplicável. Não atribua ao STJ prazo universal de trinta a sessenta dias para toda análise. Identifique o termo, exigibilidade, condições cumpridas e necessidade ou dispensa de interpelação. Ausência de uma notificação não resolve sozinha a mora. Diferencie omissão própria do banco, pendência imputável ao cliente, cartório, vendedor ou evento externo, com prova e nexo. Não trate Caixa e banco privado como sujeitos de competência idêntica; justifique justiça e rito, inclusive limites de parte, valor, prova e representação dos juizados. Até quarenta salários mínimos não dispensa advogado em qualquer ação; art. 9º da Lei 9.099 distingue vinte e quarenta.

2. DANOS. Multa apenas cobrada, sinal ainda recuperável e diferença de preço hipotética não são automaticamente dano material pago. Confira efetivo desembolso, exigibilidade, mitigação e nexo; não duplique multa, sinal, restituição e integral vantagem do negócio perdido. Perda de uma chance exige oportunidade real e séria e mede a chance, não o benefício final integral. Lucros cessantes precisam de suporte concreto; descumprimento contratual e frustração da moradia não produzem dano moral automático. Individualize repercussão e precedentes aderentes, sem fabricar orientação consolidada.

3. MEDIDA E SAÍDA. Tutela para liberar crédito exige obrigação demonstrada, requisitos e viabilidade; não imponha crédito a qualquer pessoa por mera simulação ou substitua análise regulatória por decisão presumida. Defina se é caso de cumprimento, correção de informação, resolução ou reparação e alternativas compatíveis. Não ajuíze ou notifique por conta própria. Apresente cronologia, matriz obrigação/condição/responsável/prova/dano, prazos e riscos; se apto, inicial com competência, tutela delimitada, cálculo, pedidos e valor da causa sustentados. Sem documento essencial, diagnóstico urgente e diligências, não peça pronta presumida. Declare fontes efetivamente verificadas.

## Dicas

• Carta condicionada, simulação e contrato não têm automaticamente o mesmo efeito.
• Não há prazo universal de trinta a sessenta dias para qualquer análise. Confira obrigação e pendências.
• Multa cobrada não prova pagamento; perda de chance não equivale ao lucro integral do negócio.
• Atraso contratual não gera dano moral automático. Documente a repercussão específica.
• Confira competência e representação: a dispensa de advogado no JEC não alcança toda causa até quarenta salários mínimos.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100033 da área bancario

## Cross-References

- Índice da área: `escritorio-bancario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
