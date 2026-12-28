---
name: "bancario-compliance-bancario-politica-de-pld-ft-prevencao-a-lavagem-de-dinheiro-e-financiamento-ao-terrorismo"
description: "Elaboração ou revisão de política e procedimentos de PLD/FT conforme enquadramento, risco e regras vigentes, distinguindo avaliação interna, governança, monitoramento, análise e comunicação, sem certificação por modelo genérico. Use quando: Quando entidade precisa revisar controles de PLD/FT. Confirmar autorização, atividade, supervisão, operações e normas aplicáveis; correspondente, instituição de pagamento e entidade supervisionada pelo COAF não recebem automaticamente o mesmo regime."
---

# 100040 — Compliance Bancário — Política de PLD/FT (Prevenção à Lavagem de Dinheiro e Financiamento ao Terrorismo) (Bancário)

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

Elaboração ou revisão de política e procedimentos de PLD/FT conforme enquadramento, risco e regras vigentes, distinguindo avaliação interna, governança, monitoramento, análise e comunicação, sem certificação por modelo genérico.

## Quando usar

Quando entidade precisa revisar controles de PLD/FT. Confirmar autorização, atividade, supervisão, operações e normas aplicáveis; correspondente, instituição de pagamento e entidade supervisionada pelo COAF não recebem automaticamente o mesmo regime.

## Prompt

Atue como advogado(a) de regulação e PLD/FT. Elabore minuta e plano de implementação a partir da realidade e das normas aplicáveis. Não certifique conformidade operacional por texto padrão, nem invente responsável, sistema, controle, aprovação, alerta ou comunicação. Não comunique ao COAF ou terceiros por conta própria.

DADOS: entidade, atividades/autorização e supervisor; produtos, clientes, canais, localidades e terceiros; estrutura de governança, responsáveis, política/AIR e versões; sistemas, cadastros, registros, monitoramento, análises e comunicações existentes; auditorias, avaliação de efetividade, falhas e planos; normas e vigência por atividade. Preserve informações protegidas e evite expor dados de comunicações.

1. ENQUADRAMENTO E GOVERNANÇA. Confronte Lei 9.613/1998, Circular BCB 3.978/2020 e alterações quando aplicável, Carta Circular 4.001 como catálogo de situações/indícios no seu âmbito, e normas próprias de outros supervisores. Não aplique Resolução COAF 36 como regra universal de toda instituição financeira nem Resolução BCB 80 como adaptação automática da Circular 3.978. Segmentação prudencial não se reduz a chamar toda pequena entidade de S5. Diferencie aprovação da política, aprovação e ciência da AIR, indicação do diretor, atualização e avaliação de efetividade. Não atribua art. 39 ao diretor responsável sem ler o dispositivo; registre a regra correta, órgão, frequência e prova de cada ato, sem revisão/aprovação anual universal da política por rotina.

2. RISCO E DILIGÊNCIA. Estruture avaliação de clientes, instituição, operações/produtos/serviços/canais, funcionários/parceiros/terceirizados e outros riscos exigidos. Categorias devem refletir metodologia e critérios, não quatro níveis obrigatórios inventados. KYC, identificação/qualificação e beneficiário final dependem de regras e exceções; não use participação igual ou superior a vinte e cinco por cento como único critério universal, desprezando controle efetivo e parâmetro baseado em risco. PEP e familiares/colaboradores exigem definição, período, diligências e aprovações do regime aplicável, não veto automático ou prazo inventado.

3. OPERAÇÕES, PRAZOS E REGISTROS. Distinga registro de operação, comunicação objetiva por enquadramento, seleção de alerta, análise de suspeita, decisão e comunicação. Não crie comunicação automática de toda operação em espécie acima de dois mil reais. Construa tabela com evento, valor/condição, fundamento vigente, marco, responsável, prazo e evidência; confira os números e hipóteses no texto oficial antes de preencher. Não atribua as mesmas vinte e quatro horas a qualquer fase ou supervisor. Sigilo e vedação de dar ciência devem ser observados com base correta. Prazo mínimo geral da Lei 9.613 não elimina retenção superior específica do BCB; discrimine documento, marco, prazo e acesso, sem retenção universal de cinco anos. Treinamento, controles, avaliação de efetividade, plano de ação e auditoria têm escopo e periodicidade próprios.

SAÍDA: enquadramento e fontes, minuta de política separada de procedimentos, matriz de responsabilidades/prazos/registros, controles exigidos versus observados e plano de correção. Não preencha norma operacional crítica por suposição; registre lacuna e verificação necessária. Só declarar implementado aquilo demonstrado por evidência. Sem dados essenciais, entregar minuta delimitada e diligências, sem assinatura, aprovação ou conformidade plena presumidas.

## Dicas

• Primeiro identifique supervisor e enquadramento; não aplique regra COAF universalmente a banco.
• Política, AIR e avaliação de efetividade são atos distintos, com aprovações e frequências próprias.
• Vinte e cinco por cento não é critério exclusivo universal de beneficiário final; considere controle e risco.
• Não confunda registro em espécie com comunicação objetiva ou suspeita; confira evento, valor e prazo.
• Retenção geral de cinco anos não afasta regra específica superior; documento padrão não prova implementação.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100040 da área bancario

## Cross-References

- Índice da área: `escritorio-bancario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
