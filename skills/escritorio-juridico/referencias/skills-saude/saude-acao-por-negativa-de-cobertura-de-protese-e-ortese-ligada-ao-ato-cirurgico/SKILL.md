---
name: "saude-acao-por-negativa-de-cobertura-de-protese-e-ortese-ligada-ao-ato-cirurgico"
description: "Analisa e estrutura ação por negativa de órtese, prótese ou material ligado a cirurgia coberta, com verificação da indicação técnica, regularização sanitária, alternativas equivalentes, contrato e regras de divergência. Distingue necessidade clínica de preferência de marca e define pedidos e consequências a partir da prova do caso. Use quando: Quando a operadora autoriza cirurgia mas recusa material necessário, limita procedência ou marca, apresenta alternativa alegadamente equivalente ou adia o procedimento por divergência sobre OPME. Também quando o beneficiário já pagou o material e precisa analisar reembolso, sem presumir cobertura de qualquer produto ou restituição integral automática."
---

# 100005 — Ação por Negativa de Cobertura de Prótese e Órtese Ligada ao Ato Cirúrgico (Saúde)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-saude` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-saude/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Analisa e estrutura ação por negativa de órtese, prótese ou material ligado a cirurgia coberta, com verificação da indicação técnica, regularização sanitária, alternativas equivalentes, contrato e regras de divergência. Distingue necessidade clínica de preferência de marca e define pedidos e consequências a partir da prova do caso.

## Quando usar

Quando a operadora autoriza cirurgia mas recusa material necessário, limita procedência ou marca, apresenta alternativa alegadamente equivalente ou adia o procedimento por divergência sobre OPME. Também quando o beneficiário já pagou o material e precisa analisar reembolso, sem presumir cobertura de qualquer produto ou restituição integral automática.

## Prompt

Atue como advogado de saúde suplementar. Examine a negativa de órtese, prótese ou material especial ligado a ato cirúrgico e prepare o produto solicitado, inclusive ação com tutela se cabível. Não trate cirurgia coberta como autorização automática de qualquer marca, fornecedor, preço ou produto sem regularização.

COLETE: beneficiário/representação e operadora, inclusive autogestão; contrato, data/adaptação, segmentação, rede, cobertura e coparticipação; procedimento e seu enquadramento no Rol/DUT ou fundamento de cobertura excepcional; autorização já emitida, extensão e condições; material solicitado, características, registro/regularização, modelo, fabricante e procedência; justificativa clínica e alternativas; motivo e data da negativa, parecer do auditor, comunicações e eventual junta; urgência real, data da cirurgia, custos, itens pagos e comprovantes. Preserve dados de saúde e não invente indicação ou declaração do cirurgião.

1. DELIMITE A OBRIGAÇÃO: Lei 9.656/1998, art. 10, VII, admite exclusão de órteses, próteses e acessórios não ligados ao ato cirúrgico; art. 12, II, “e”, alcança materiais utilizados na cobertura hospitalar. Demonstre ligação ao ato, necessidade e cobertura da cirurgia, em vez de afirmar jurisprudência uníssona de qualquer implante. Examine restrições legais, finalidade exclusivamente estética, produto experimental, registro e regime do contrato. Não confunda material importado regularizado com importação não nacionalizada e sem registro. Autorização do procedimento é prova relevante de cobertura, não reconhecimento de todo item ou dever ilimitado de pagar qualquer fornecedor. A aplicação do CDC observa Súmula 608, com exceção da autogestão; planos antigos não adaptados exigem análise temporal própria.

2. JUSTIFIQUE CARACTERÍSTICAS E ALTERNATIVAS: confronte RN ANS 424/2017, sobretudo arts. 3º, 6º e 7º, e Resolução CFM 2.318/2022, arts. 2º a 9º, no âmbito de cada profissional. O assistente determina características e justifica clinicamente; não possui liberdade para exigir fornecedor ou marca exclusiva sem o exame das regras aplicáveis. A resolução CFM veda exclusividade e exige justificar quando poucos ou um único fabricante produzem o implante. Apresente pelo menos três marcas de fabricantes diferentes quando disponíveis e regularizadas, nos termos da RN, sem exigir alternativa inexistente ou material inadequado. Se recusar similar, documente razões técnicas, resultados, segurança, qualidade e adequação ao treinamento, sem argumento genérico de preferência ou simples diferença de preço. Tabelas comerciais BRASÍNDICE/SIMPRO não definem, sozinhas, cobertura ou equivalência clínica.

3. TRATE A DIVERGÊNCIA: obtenha parecer identificado e fundamentado do auditor e a indicação das alternativas. Confira se cabe junta, suas notificações, composição, qualificação, custeio e prazos, sem tornar a junta obstáculo em urgência/emergência, hipótese excluída pela RN 424. A disciplina ética do CFM sobre arbitragem de especialista não equivale a arbitragem jurisdicional que afaste o Judiciário. Não adote resultado técnico sem examinar observância do procedimento e fundamentos nem afirme ilegalidade de toda alternativa oferecida. O AgInt no REsp 2.132.358/SP, publicado em maio de 2026, manteve o resultado baseado na necessidade justificada e na ausência de prova de equivalência, com óbices das Súmulas 5 e 7: não autoriza preferência irrestrita de marca nem dispensa prova na origem.

4. SEPARE DISPUTA DE MATERIAL E PROCEDIMENTO FORA DO ROL: se o procedimento coberto apenas necessita do material, fundamente essa ligação. Se houver técnica, uso ou procedimento efetivamente não incorporado, não contorne a análise chamando tudo de acessório: confronte Lei 14.454/2022, Lei 9.656 art. 10, §§ 12 e 13, e interpretação vinculante da ADI 7.265, com critérios cumulativos e providências probatórias efetivamente incidentes. Prescrição e registro não bastam para toda cobertura excepcional, nem tabela de material substitui o Rol. Eventual súmula de tribunal local exige conferir texto, vigência, âmbito e compatibilidade com precedentes superiores; não é regra nacional por si só.

5. PLANEJE TUTELA E PEDIDOS: pelo CPC 300, comprove probabilidade, necessidade do material ou equivalência exigida, risco do adiamento e consequências concretas, sem afirmar que cirurgia cardíaca torna tutela incontestável. Delimite características indispensáveis, autorização/fornecimento em prazo exequível, responsáveis e alternativa tecnicamente aceitável quando houver; justifique qualquer necessidade de modelo específico. Multa dos arts. 536–537 deve ser adequada, com obrigação e marco claros, não imposição universal de prazo 24–48 horas ou valor diário. Examine exibição de contrato, parecer e dados técnicos, prova pericial ou apoio técnico pertinente e distribuição do ônus pelo CPC 373, sem inversão automática contra autogestão. Proteja informações de saúde.

6. REEMBOLSO E DANOS: se houve pagamento, detalhe despesa, comprovantes, cobertura, motivo da utilização particular, urgência, rede disponível e eventual negativa ilícita. Distinga reembolso contratual do art. 12, VI, falha de garantia de atendimento conforme RN 566 atual e reparação por descumprimento; não prometa integralidade em toda compra nem afaste coparticipação lícita sem análise. Atualização e juros dependem da natureza da obrigação e marcos legais, não começam todos automaticamente no desembolso. Dano moral depende de circunstâncias e repercussão demonstradas, como privação relevante ou agravamento; adiamento e negativa não dispensam exame do caso. Resposta administrativa segue RN 623 e não se confunde com realização do procedimento; documente comunicações sem impor esgotamento universal antes da ação urgente.

ENTREGA: apresente quadro do procedimento e materiais, norma e prova de cada item, controvérsia técnica, argumentos de ambas as partes, minuta/estratégia e pedidos principal/subsidiário proporcionais, valor da causa e documentos faltantes. Cite somente fontes primárias conferidas e alcance real; não fabrique registro Anvisa, equivalência, orçamento, risco ou precedente e não declare que a autorização ou o reembolso já ocorreu.

## Dicas

Peça justificativa de características e de eventual recusa do similar; necessidade clínica não é preferência irrestrita de marca. Confira regularização e alternativas reais, RN 424 e CFM 2.318, sem usar junta para atrasar urgência. Cirurgia autorizada ajuda a provar a cobertura, mas não torna qualquer implante ou preço automaticamente devido. Reembolso e dano moral exigem fatos e fundamento próprios.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100005 da área saude

## Cross-References

- Índice da área: `escritorio-saude/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
