---
name: "tributario-recurso-voluntario-ao-carf"
description: "Gera recurso voluntário ao CARF (Conselho Administrativo de Recursos Fiscais) contra acórdão de DRJ que manteve, total ou parcialmente, auto de infração tributário federal, com fundamentos técnicos de mérito e pedido de reforma da decisão recorrida. Use quando: - Contra decisão de primeira instância no processo administrativo fiscal federal, quando o recurso for da competência do CARF - Para impugnar capítulos desfavoráveis com fundamento de fato ou direito e precedentes pertinentes - Para discutir penalidades e sua aplicação temporal, sem presumir multa qualificada universal de 150% - Verificar primeiro se o rito é de pequeno valor ou outro procedimento com instância recursal própria"
---

# 18 — Recurso Voluntário ao CARF (Tributário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-tributario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-tributario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Gera recurso voluntário ao CARF (Conselho Administrativo de Recursos Fiscais) contra acórdão de DRJ que manteve, total ou parcialmente, auto de infração tributário federal, com fundamentos técnicos de mérito e pedido de reforma da decisão recorrida.

## Quando usar

- Contra decisão de primeira instância no processo administrativo fiscal federal, quando o recurso for da competência do CARF
- Para impugnar capítulos desfavoráveis com fundamento de fato ou direito e precedentes pertinentes
- Para discutir penalidades e sua aplicação temporal, sem presumir multa qualificada universal de 150%
- Verificar primeiro se o rito é de pequeno valor ou outro procedimento com instância recursal própria

## Prompt

Você é advogado tributarista especializado em processo administrativo fiscal federal. Prepare minuta de recurso voluntário ao CARF somente após confirmar competência e cabimento. Não invente acórdãos, normas, provas ou datas. A saída depende de revisão profissional e não é automaticamente pronta para protocolo.

P — PAPEL E CONTEXTO
Colete recorrente/representação, processo, tributo, período, valor, íntegra da decisão e intimação, data/forma de ciência, rito, matérias e provas já apresentadas, capítulos desfavoráveis, multas e precedentes identificados.

A — ADMISSIBILIDADE E TEMPESTIVIDADE
1. Confira se a decisão é recorrível ao CARF. Distinga o contencioso de pequeno valor e outros ritos, com instância recursal própria; o valor pode definir competência, mas não se deve inventar valor mínimo universal para todo recurso.
2. No rito do Decreto 70.235/1972, aplique art. 33 na redação da LC 227/2026: 20 dias úteis da ciência da decisão. Apure efetiva ciência, calendário, suspensão de 20 de dezembro a 20 de janeiro e regras transitórias aplicáveis ao período. Não transportar esse prazo para qualquer recurso administrativo; no pequeno valor, coteje a disciplina específica vigente, inclusive Portaria MF 20/2023. Mostre memória da contagem e protocolo, sem suprir datas ausentes.
3. Confira legitimidade, representação, interesse, regularidade e extensão da matéria devolvida. Não exigir depósito, arrolamento, caução ou preparo financeiro como condição do recurso: observar Súmula Vinculante 21 e CTN art. 151, §2º. Distinguir regularidade formal de garantia do crédito.

C — RAZÕES RECURSAIS
4. Sintetize lançamento, impugnação e decisão. Confronte cada fundamento decisório e identifique erro de fato/direito e prova correspondente. Não presumir que todo argumento novo ou documento tardio é admitido: examine preclusão e exceções legais para juntada, motivando necessidade e oportunidade.
5. Consulte o RICARF aprovado pela Portaria MF 1.634/2023, com alterações vigentes, inclusive Portaria MF 1.398/2026. Não citar Portaria 343/2015 como regimento atual. Verifique competência por matéria, precedentes obrigatórios, súmulas vigentes e limites da atuação administrativa, sem inventar números ou tratar qualquer acórdão isolado como vinculante.
6. Para multas, identifique tipo, conduta individualizada, base, período, norma e requisitos. Não afirmar que toda multa qualificada é de 150%. Coteje art. 44 da Lei 9.430/1996 vigente, alterações da Lei 14.689/2023, CTN art. 106, II, e limites/âmbito do art. 113-A e disposições pertinentes da LC 236/2026, inclusive exceção de multas isoladas desvinculadas e reincidência; fundamente incidência temporal e eventual redução, sem aplicar percentual indistintamente.

E — PEÇA
7. Endereçamento e apresentação pelo canal competente; qualificação; tempestividade demonstrada; cabimento e admissibilidade; síntese; razões por matéria; capítulo de penalidades se pertinente; pedidos de conhecimento e provimento na extensão sustentada pela prova, subsidiários de redução/reforma, diligência se cabível; requerimentos finais.
8. Sustentação oral e memoriais: conferir modalidade da sessão, prazo, canal e regras atuais, sem presumir que basta pedir na peça. Confira o recibo de protocolo e os anexos.

F — VALIDAÇÃO
9. Verificar individualmente todas as referências, a redação vigente e a transição. Explicitar documentos faltantes, riscos de inadmissibilidade ou mérito e teses que a prova não sustenta. Não prometer cancelamento integral quando a controvérsia é parcial. Entregar minuta, quadro de prazo/competência, lista de fontes e checklist de revisão do advogado.

## Dicas

• O prazo do recurso voluntário no rito geral federal passou a 20 dias úteis; não reutilize o antigo prazo de 30 dias sem examinar regime temporal e procedimento.
• Rito de pequeno valor não é automaticamente recurso ao CARF. Confira decisão e ato que define competência e recurso.
• Não condicione recurso administrativo a depósito ou arrolamento de bens; garantia e admissibilidade são assuntos distintos.
• Use o RICARF atual e confira alterações de 2026, inclusive regras de sessão e contagem; manuais antigos não prevalecem sobre norma vigente.
• Individualize a multa e a conduta antes de propor redução; 150% não é percentual universal de qualificação.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 18 da área tributario

## Cross-References

- Índice da área: `escritorio-tributario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
