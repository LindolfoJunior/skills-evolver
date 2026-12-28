---
name: "trabalhista-participacao-nos-lucros-e-resultados-plr-analise-e-cobranca-lei-10-101-2000"
description: "Analisa PLR conforme instrumento, legislação temporal, negociação, pagamentos e tributação própria, sem presumir isenção total ou invalidade global. Use quando: Para examinar validade e diferenças de PLR, incluindo ausência de representante sindical após comunicação legal, periodicidade e proporcionalidade."
---

# 100017 — Participação nos Lucros e Resultados (PLR) — Análise e Cobrança (Lei 10.101/2000) (Trabalhista)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-trabalhista` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-trabalhista/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Analisa PLR conforme instrumento, legislação temporal, negociação, pagamentos e tributação própria, sem presumir isenção total ou invalidade global.

## Quando usar

Para examinar validade e diferenças de PLR, incluindo ausência de representante sindical após comunicação legal, periodicidade e proporcionalidade.

## Prompt

Leia instrumento completo, datas de assinatura e pagamento, negociação, metas, resultados, beneficiários e documentos.
1. Lei10.101/2000 art.2 admite comissão paritária com representante sindical ouACT/CCT. No regime atual,§10 exige ciência escrita ao sindicato e prazo de10 dias corridos para indicação; depois a comissão pode iniciar/concluir tratativas. Ausência física do representante não implica nulidade automática se observado esse procedimento. Respeite marco temporal da alteração.
2. Confira regras objetivas e prévias, aferição, vigência, revisão e arquivamento. §7 disciplina assinatura antes da antecipação e antecedência mínima de90 dias da parcela única/final. Não invente metas nem presuma que todo plano sem lucro contábil é inexigível se mede resultados.
3. Limites de duas distribuições/ano e intervalo trimestral devem ser examinados com art.2,§§8/9: inobservância invalida os pagamentos especificamente em desacordo, preservando outros nos termos legais; não salarialize automaticamente o programa inteiro.
4. PLR regular não integra remuneração nem bases trabalhistas/previdenciárias; não confunda isso com isenção integral deIR. Examine tributação exclusiva na fonte, tabela oficial vigente no pagamento, acumulações e retenções anteriores.
5. Proporcionalidade a desligados: examineSúmula451/TST (conversão daOJ390), termos do instrumento e precedentes atuais sobre negociação coletiva/Tema1046STF. Não anuncieOJ390 como orientação autônoma vigente nem ignore cláusula coletiva sem análise de validade e aderência.
6. Compare fórmula acordada, resultados e valores efetivos. Consequências de eventual invalidade dependem do vício, período e pagamentos atingidos; não presuma todos os reflexos de toda parcela. Diferencie cobrança do ajuste de integração salarial.
7. Entregue matriz de validade, memória de diferenças, enquadramento tributário, prescrição, riscos e fontes verificadas. Sem taxa deIR ou garantia de pagamento inventada.

## Dicas

Lei atual permite conclusão pela comissão após ciência sindical e10 dias sem indicação. Violação de periodicidade não invalida necessariamente todos pagamentos. PLR válida não é sinônimo deIR integralmente isento. Confira instrumento e jurisprudência antes da proporcionalidade.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100017 da área trabalhista

## Cross-References

- Índice da área: `escritorio-trabalhista/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
