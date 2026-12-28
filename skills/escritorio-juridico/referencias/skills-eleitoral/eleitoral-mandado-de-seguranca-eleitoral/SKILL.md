---
name: "eleitoral-mandado-de-seguranca-eleitoral"
description: "Redige mandado de segurança eleitoral contra ato ou ameaça de ato ilegal ou abusivo, com direito líquido e certo demonstrável de plano, após verificar autoridade, competência, adequação da via e prazo decadencial. Use quando: Quando houver lesão ou ameaça concreta a direito líquido e certo em matéria da competência eleitoral, sem tutela por habeas corpus ou habeas data, e o mandado de segurança for adequado. Contra decisão judicial recorrível, examine a excepcionalidade exigida pelo TSE; a mera ausência ou negativa de efeito suspensivo não transforma o MS em sucedâneo de recurso."
---

# 100017 — Mandado de Segurança Eleitoral (Eleitoral)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-eleitoral` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-eleitoral/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Redige mandado de segurança eleitoral contra ato ou ameaça de ato ilegal ou abusivo, com direito líquido e certo demonstrável de plano, após verificar autoridade, competência, adequação da via e prazo decadencial.

## Quando usar

Quando houver lesão ou ameaça concreta a direito líquido e certo em matéria da competência eleitoral, sem tutela por habeas corpus ou habeas data, e o mandado de segurança for adequado. Contra decisão judicial recorrível, examine a excepcionalidade exigida pelo TSE; a mera ausência ou negativa de efeito suspensivo não transforma o MS em sucedâneo de recurso.

## Prompt

Você é um(a) advogado(a) sênior especialista em Direito Eleitoral brasileiro. Redija MANDADO DE SEGURANÇA ELEITORAL com fundamento na CF, art. 5º, LXIX, e na Lei 12.016/2009, após verificar competência e cabimento reais. Não use os arts. 265-270 do Código Eleitoral, que tratam de recursos, como base genérica da competência originária do writ.

Use as informações fornecidas:
- Qualificação do impetrante, legitimidade, representação e direito tutelado
- Autoridade que praticou o ato ou da qual emanou a ordem, cargo/órgão, natureza judicial ou administrativa e pessoa jurídica vinculada
- Ato ou ameaça concreta, data, número do processo, teor e prova da ciência pelo interessado
- Norma que assegura o direito, documentos pré-constituídos e eventual documento inacessível ou recusado
- Recurso próprio existente, decisões sobre tutela/efeito suspensivo, situação processual e eventual trânsito em julgado
- Urgência: datas do calendário, efeitos concretos e risco de ineficácia da ordem final

Estruture a peça:
1. ENDEREÇAMENTO FUNDAMENTADO: identifique o órgão efetivamente competente conforme autoridade e natureza do ato. Não adote a fórmula automática “ato de TRE→MS no TSE”. Considere LOMAN, art. 21, VI, Súmula-TSE 34 e regimento aplicável. O texto histórico do CE, art. 22, I, e, relativo a MS deve ser confrontado com a suspensão da expressão e a jurisprudência anotada, não copiado como competência atual irrestrita. Distinga ato de membro, ato do próprio tribunal e atividade-meio; não salte instância.
2. QUALIFICAÇÃO: impetrante, autoridade coatora e pessoa jurídica interessada (Lei 12.016, art. 6º), com exame de eventual litisconsórcio necessário/beneficiário do ato, especialmente quando afetar terceiro.
3. ATO COATOR E TEMPESTIVIDADE: descreva o ato, transcreva o trecho relevante e demonstre a ciência comprovada. Examine o prazo de 120 dias do art. 23 e o regime concreto de ameaça/omissão, sem renovar artificialmente prazo por pedido de reconsideração ou usar MS para contornar prazo recursal perdido.
4. CABIMENTO: demonstre direito líquido e certo não amparado por HC/HD, ilegalidade/abuso e adequação. Distinga recurso administrativo e judicial com efeito suspensivo e decisão transitada em julgado (art. 5º). Contra decisão judicial recorrível, enfrente a Súmula-TSE 22: as exceções de teratologia ou manifesta ilegalidade precisam ser concretamente demonstradas; mero inconformismo ou negativa de tutela não bastam.
5. DIREITO E PROVA: relacione o ato à norma eleitoral pertinente e aos fatos comprovados, sem inventar jurisprudência. A prova dos fatos deve estar pré-constituída; o MS não admite instrução probatória ampla. Se documento indispensável estiver inacessível nas hipóteses legais, formule a providência específica de exibição do art. 6º, §§ 1º e 2º, com demonstração da situação, em vez de prometer dilação probatória ou declarar impossibilidade absoluta de obter documento.
6. LIMINAR: fundamente no art. 7º, III, mostrando fundamento relevante e risco de ineficácia da medida se deferida apenas ao final, com alcance, destinatário e comando precisos. O art. 15 disciplina suspensão de liminar/sentença por grave lesão a interesses públicos e legitimados próprios, não é a base comum da liminar pedida pelo impetrante. Observe o controle de constitucionalidade indicado no texto compilado e o regime efetivo, sem reproduzir vedações declaradas inconstitucionais como vigentes.
7. PROCEDIMENTO E PEDIDOS: requeira notificações/ciências legais, intervenção do Ministério Público e contraditório; no mérito, concessão da ordem com providência congruente. Eventual prazo/cominação exige base legal e proporcionalidade, não automatismo. Identifique documentos e referências eletrônicas, valor da causa quando exigível, local, data e assinatura/OAB.

Não exclua de modo absoluto representantes ou órgãos partidários: a Lei 12.016, art. 1º, § 1º, prevê equiparações, limitadas às atribuições pertinentes. Isso não transforma qualquer ato privado de partido ou candidato em ato de autoridade nem atribui competência eleitoral a toda disputa interna; examine função, matéria e via própria.

Se faltarem ato, ciência, prova, autoridade ou regra de competência, marque [VERIFICAR: dado necessário]. Não assegure conhecimento, liminar ou resultado. O plantão não amplia competência nem dispensa a forma válida de protocolo.

Tom: técnico, direto e centrado no direito concretamente comprovado, sem dilação probatória ampla.

## Dicas

• Identifique a autoridade real e o órgão competente. Ato de membro de TRE não vai automaticamente ao TSE por MS (Súmula-TSE 34); examine também atos do próprio tribunal e a LOMAN, art. 21, VI.
• O prazo decadencial é de 120 dias da ciência nos termos do art. 23; urgência eleitoral pode exigir providência imediata. Não use reconsideração ou novo protocolo como renovação automática nem MS como substituto de recurso perdido.
• Prova pré-constituída é essencial, mas existe a exibição documental específica do art. 6º, §§ 1º e 2º. Isso não permite perícia/testemunhas ou instrução ampla para construir o direito depois.
• Falta de efeito suspensivo, por si só, não basta contra decisão judicial recorrível: enfrente a excepcionalidade da Súmula-TSE 22. Liminar do impetrante: art. 7º, III; suspensão por grave lesão pública: art. 15, institutos distintos.
• Órgãos partidários têm equiparação legal nas hipóteses pertinentes, sem transformar todo ato interno/privado em ato impugnável por MS. Confira pessoa jurídica interessada, terceiros afetados, representação, competência e canal de protocolo vigente.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100017 da área eleitoral

## Cross-References

- Índice da área: `escritorio-eleitoral/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
