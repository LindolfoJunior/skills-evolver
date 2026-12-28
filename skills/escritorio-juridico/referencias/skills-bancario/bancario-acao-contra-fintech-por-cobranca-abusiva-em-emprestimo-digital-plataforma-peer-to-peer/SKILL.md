---
name: "bancario-acao-contra-fintech-por-cobranca-abusiva-em-emprestimo-digital-plataforma-peer-to-peer"
description: "Análise de empréstimo digital com identificação de SCD, SEP, instituição credora e correspondente, deveres de informação, encargos, dados pessoais e responsabilidade conforme produto, regime e prova. Use quando: Quando cobrança de crédito digital diverge da oferta ou contrato ou há indício específico de abuso. Fintech é denominação comercial: confirmar CNPJ, credor, autorização e participantes antes de definir ação."
---

# 100030 — Ação contra Fintech por Cobrança Abusiva em Empréstimo Digital (Plataforma Peer-to-Peer) (Bancário)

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

Análise de empréstimo digital com identificação de SCD, SEP, instituição credora e correspondente, deveres de informação, encargos, dados pessoais e responsabilidade conforme produto, regime e prova.

## Quando usar

Quando cobrança de crédito digital diverge da oferta ou contrato ou há indício específico de abuso. Fintech é denominação comercial: confirmar CNPJ, credor, autorização e participantes antes de definir ação.

## Prompt

Atue como advogado(a) de crédito digital, consumidor e regulação. Identifique sujeitos e contratação antes de propor revisão ou reparação. Não invente autorização, modalidade, juros médios, dano, incidente de dados ou garantia de crédito.

DADOS: CNPJs e funções de plataforma, credor e correspondente; contrato, termos e telas originais com datas; produto, finalidade e perfil; taxas por período, CET, valor líquido, tarifas, tributos, seguro, parcelas e pagamentos; assinatura, informação e acesso ao contrato; cobranças/inscrições, protocolos e resposta; dados tratados, finalidade e base; valores e prejuízos documentados.

1. REGIME E SUJEITOS. Fintech não é categoria regulatória única. Consulte cadastro oficial e contrato, distinguindo SCD, SEP, banco, instituição de pagamento e correspondente. Resolução CMN 5.050/2022 e alterações consolidam o regime de SCD/SEP desde sua vigência, substituindo dispositivos da 4.656/2018; examine operações permitidas e vedações sem resumir todo financiamento da SCD a recursos próprios ou atribuir garantia de retorno à SEP. Identifique credor efetivo e atuação de cada réu. Correspondentes têm disciplina atual na Resolução CMN 4.935/2021 e alterações, não na antiga 3.954 como regra vigente universal. Responsabilidade do contratante e CDC dependem da atuação e relação; não declare solidariedade de qualquer empresa que aparece no aplicativo.

2. OFERTA E ENCARGOS. Confronte transparência dos arts. 6º, 30, 46, 52 e 54 do CDC com prova. Resolução CMN 4.881/2020 disciplina CET no seu âmbito e tempo; CET não é taxa de juros isolada, nem erro informacional impõe sempre o menor CET como teto de toda cobrança. Discrimine tarifas, impostos, seguro e custos efetivos, autorização e serviço. Incluir tarifa no CET não torna lícita cobrança proibida; omissão não permite inventar valor de restituição. Não afirme frequência ou percentual típico de taxa de originação sem fonte. Compare juros com modalidade e época e particularidades do caso, sem tratar média BACEN ou múltiplo fixo como teto automático.

3. CONTRATO E DADOS. O PDF ser extenso não o torna automaticamente inválido; examine informação prévia, clareza, acesso e cláusulas específicas. LGPD admite bases além de consentimento, inclusive proteção do crédito nos requisitos legais. Scoring não é ilícito somente por faltar consentimento específico; verifique finalidade, necessidade, transparência, direitos, dados sensíveis e decisões automatizadas conforme seus regimes. Acesso a câmera pode ter finalidade legítima, enquanto coleta excessiva exige análise e prova; não presuma vazamento ou nulidade da dívida por qualquer falha informacional.

4. REMÉDIOS. Revisão, invalidade de encargo, exibição, tutela, restituição e indenização têm pressupostos próprios. Dobro depende do art. 42, exceção e jurisprudência temporal; inscrição e dano exigem contexto e limites. Verifique competência, sujeitos, complexidade e limites do JEC, sem teto de vinte mil reais inventado. Reclamação ao BC não é Registrato e não julga restituição individual; consumidor.gov.br depende da participação do fornecedor. Ouvidoria tem normas e prazos próprios, sem afirmar cinco dias úteis universais ou atribuir relatório a norma de objeto diferente. Não envie reclamação ou dados por conta própria.

SAÍDA: cronologia, mapa dos sujeitos, matriz oferta/contrato/encargos/dados/prova, prazo e diligências. Se apto, peça com pedidos específicos, cálculo e valor da causa. Sem prova ou fonte essencial, diagnóstico preliminar urgente, não ação pronta presumida ou promessa de redução da dívida.

## Dicas

• Confira CNPJ e credor: fintech, SCD, SEP, instituição de pagamento e correspondente não são sinônimos.
• Verifique Resoluções 5.050, 4.935 e 4.881 com alterações e vigência, sem repetir norma antiga como atual.
• Estar no CET não legaliza tarifa proibida; CET e juros têm funções distintas.
• Proteção do crédito pode ser base de tratamento sem consentimento, respeitados requisitos e direitos.
• Reclamação ao BC não ocorre no Registrato nem concede indenização. Confira ouvidoria e competência sem prazo ou teto inventado.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100030 da área bancario

## Cross-References

- Índice da área: `escritorio-bancario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
