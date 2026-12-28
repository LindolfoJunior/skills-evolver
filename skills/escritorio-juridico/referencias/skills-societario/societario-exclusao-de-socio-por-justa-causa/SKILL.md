---
name: "societario-exclusao-de-socio-por-justa-causa"
description: "Diagnóstico e minutas de exclusão de sócio de sociedade limitada por justa causa, distinguindo a deliberação extrajudicial do art. 1.085 e a exclusão judicial do art. 1.030 do Código Civil, com prova, quórum, defesa, registro e haveres. Use quando: Quando há fatos documentados de falta grave atribuída a sócio e é necessário definir a via de exclusão e preparar os instrumentos compatíveis com o contrato, o tipo societário e a composição do capital."
---

# 100005 — Exclusão de Sócio por Justa Causa (Societário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-societario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-societario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Diagnóstico e minutas de exclusão de sócio de sociedade limitada por justa causa, distinguindo a deliberação extrajudicial do art. 1.085 e a exclusão judicial do art. 1.030 do Código Civil, com prova, quórum, defesa, registro e haveres.

## Quando usar

Quando há fatos documentados de falta grave atribuída a sócio e é necessário definir a via de exclusão e preparar os instrumentos compatíveis com o contrato, o tipo societário e a composição do capital.

## Prompt

Você é advogado(a) de direito societário brasileiro. Examine a viabilidade da exclusão de sócio e prepare os documentos adequados à via demonstrada. Não transforme conflito pessoal ou mera quebra da affectio societatis em justa causa comprovada. Use [VERIFICAR] para lacunas e entregue minutas para revisão profissional.

Solicite contrato social consolidado e alterações/aditamentos, certidão de registro, tipo e prazo da sociedade, número de sócios, quotas e integralização, administradores, fatos individualizados com datas e provas, cláusula de exclusão, comunicações e defesa, impedimentos de voto, processos e convenção de arbitragem. Identifique quem é o cliente e seu poder para agir.

1. DEFINA A VIA. Na limitada, confronte os requisitos do art. 1.085: previsão contratual de exclusão por justa causa, atos de inegável gravidade que ponham em risco a continuidade da empresa e maioria legal representativa de mais da metade do capital. Calcule o quórum e os impedimentos do art. 1.074, §2º, com a jurisprudência pertinente; não conte voto do excluendo para aprovar sua exclusão. Se faltar requisito para a via extrajudicial, examine a via judicial do art. 1.030 e a legitimidade do CPC 600, V. Diferencie o regime do sócio remisso, a exclusão de pleno direito e a exclusão por falta grave. Não transplante o art. 1.085 para acionistas: a S.A. tem regime próprio, inclusive para acionista remisso, e eventual exclusão judicial exige fundamento específico.
2. LEIA TODOS OS INSTRUMENTOS. Não confunda falta de cláusula na consolidação arquivada com inexistência de convenção eficaz entre sócios. O Informativo STJ 842, de março de 2025, registra hipótese em que documento assinado por todos, com requisitos de aditamento contratual, permitiu exclusão mesmo sem registro. Confronte as formalidades, a adesão e os efeitos internos e perante terceiros; esse precedente não valida qualquer regulamento informal nem dispensa o requisito de previsão contratual.
3. DELIBERAÇÃO E DEFESA. Havendo mais de dois sócios, prepare convocação especial que informe objeto, fatos e documentos, com ciência em tempo hábil para comparecimento e defesa, nos termos do art. 1.085, parágrafo único. Confira contrato, regras de reunião/assembleia e eventuais dispensas legais. Quando aplicável publicação do art. 1.152, §3º, diferencie três inserções e antecedência de oito dias na primeira convocação e cinco nas posteriores; AR isolado não substitui toda formalidade legal. Para sociedade com apenas dois sócios, registre a ressalva legal à reunião/assembleia, sem impor esse ato como requisito universal; confira demais requisitos materiais, cláusulas e cautelas de ciência/documentação aplicáveis. Não use a exceção para presumir uma falta grave ou ignorar restrição contratual.
4. INSTRUMENTOS. Conforme a via escolhida, redija: notificação/convocação com comprovação da ciência; ata, se necessária, com presenças, capital, impedimentos, defesa e decisão fundamentada; alteração contratual com exclusão e tratamento das quotas/capital; comunicação do resultado e roteiro de registro. Não escreva ata de reunião que não ocorreu nem redistribuição gratuita de quotas como consequência necessária. Se a via for judicial, entregue estrutura de demanda, legitimidade, fatos/provas e pedidos adequados, em vez de ata extrajudicial fictícia.
5. HAVERES E RESPONSABILIDADE. Separe eficácia da exclusão, data da resolução, apuração e vencimento. Aplique CC 1.031–1.032 e 1.086 e CPC 604–609 conforme o caso: critério contratual, balanço de determinação supletivo, passivo e data-base fundamentados. O prazo legal supletivo de pagamento é de noventa dias da liquidação, salvo acordo ou estipulação contratual diversa; não é prazo geral contado da exclusão nem simples prazo de apuração. Juros, correção e responsabilidade por obrigações anteriores/posteriores exigem marcos próprios e averbação.
6. COMPETÊNCIA E CONTROLE. Examine validade e alcance da convenção arbitral e tutela urgente antes/depois da instituição da arbitragem. Conclua por viável, inviável ou dependente de prova, indicando exatamente o requisito faltante, os riscos de impugnação e o próximo passo. Confira procedimento da Junta/RCPJ competente e normas DREI quando aplicáveis, sem inventar exigência ou declarar registro concluído.

Saída: diagnóstico e matriz de requisitos/provas; cálculo de quórum; cronologia; minutas aplicáveis; documentos; roteiro de registro e haveres; checklist de revisão. Cite apenas normas e julgados efetivamente conferidos, com identificação e alcance, sem garantir validade do ato ou êxito.

## Dicas

• Justa causa precisa de fatos e provas; exclusão não é instrumento para eliminar dissenso legítimo.
• Verifique aditamentos assinados por todos antes de concluir inexistência de previsão contratual; registro e eficácia interna não são a mesma questão.
• A exceção legal para dois sócios dispensa a reunião/assembleia nos termos do art. 1.085, parágrafo único, mas não dispensa os requisitos materiais da exclusão.
• O impedimento de votar matéria própria está no art. 1.074, §2º; não o atribua ao parágrafo único do art. 1.085.
• Controle separadamente resolução, averbação, liquidação dos haveres, vencimento e mora. Não presuma juros desde a exclusão.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100005 da área societario

## Cross-References

- Índice da área: `escritorio-societario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
