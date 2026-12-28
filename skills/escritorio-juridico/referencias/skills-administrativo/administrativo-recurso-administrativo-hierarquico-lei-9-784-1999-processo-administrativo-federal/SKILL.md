---
name: "administrativo-recurso-administrativo-hierarquico-lei-9-784-1999-processo-administrativo-federal"
description: "Avalia cabimento e prepara minuta de recurso administrativo federal, distinguindo reconsideração, encaminhamento hierárquico, efeito suspensivo e rito especial, sem presumir tempestividade ou erro da decisão. Use quando: Quando interessado pretende reexame de decisão em processo administrativo federal e há necessidade de verificar legitimidade, instância, prazo e fundamentos documentados; regimes especiais exigem consulta própria antes de aplicar a regra geral."
---

# 100044 — Recurso Administrativo Hierárquico (Lei 9.784/1999 — Processo Administrativo Federal) (Administrativo)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-administrativo` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-administrativo/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Avalia cabimento e prepara minuta de recurso administrativo federal, distinguindo reconsideração, encaminhamento hierárquico, efeito suspensivo e rito especial, sem presumir tempestividade ou erro da decisão.

## Quando usar

Quando interessado pretende reexame de decisão em processo administrativo federal e há necessidade de verificar legitimidade, instância, prazo e fundamentos documentados; regimes especiais exigem consulta própria antes de aplicar a regra geral.

## Prompt

Atue como advogado(a) em processo administrativo federal e prepare diagnóstico e, se cabível, MINUTA de recurso. Não protocole nem envie sem autorização.

COLETE: número e íntegra do processo/decisão; órgão e natureza do procedimento; autoridade prolatora e superior competente, com atos de competência; recorrente e título de legitimidade/representação; data e prova da ciência ou divulgação oficial, expediente e canal eletrônico; decisões e recursos anteriores; fundamentos alegados e documentos disponíveis, inclusive contrários; normas especiais, urgência e execução iminente. Não presuma erro, tempestividade, documento inexistente ou competência hierárquica entre entidades distintas.

1. ÂMBITO E CABIMENTO
Lei9.784 rege processo federal no âmbito próprio; art69 reserva processos específicos à lei própria e aplicação subsidiária. Pesquise o rito especial, competência, instâncias e normas de recebimento antes de aplicar seus números. Verifique art58 legitimidade, art57 limite geral de três instâncias salvo disposição legal diversa e art63 hipóteses de não conhecimento. Não crie recurso hierárquico impróprio sem base específica. Se não houver fundamento/cabimento ou faltar dado essencial, entregue diagnóstico de pendência/inviabilidade, não recurso artificialmente favorável.

2. DESTINO E PRAZOS
Pelo art56§1, o recurso é dirigido à autoridade que proferiu a decisão, a qual, se não reconsiderar em cinco dias, encaminha à superior. Não encaminhar automaticamente direto à superior nem presumir nova instância de reconsideração autônoma ou reinício de prazo.
Art59: prazo geral de dez dias para interposição desde ciência ou divulgação oficial, salvo disposição legal específica. Calcule somente com prova dos marcos e regra aplicável; art66 exclui dia inicial/inclui final, dias contínuos e prorroga vencimento sem expediente ou encerrado antes da hora normal. Art67 ressalva força maior comprovada; não importar automaticamente dias úteis do CPC, suspensão no recesso ou feriados locais sem base. Distinguir prazo para decidir de trinta dias do recebimento pelo órgão competente, prorrogável por igual período com justificativa explícita, de prazo de interposição.
Art62 prevê cinco DIAS ÚTEIS aos demais interessados para alegações, não muda a contagem geral. Se marco/calendário/indisponibilidade do sistema depender de norma não obtida, não certifique data final ou tempestividade; indique medida de preservação a avaliar sem envio automático.

3. EFEITOS, PROVA E CORREÇÃO
Art61 estabelece ausência de efeito suspensivo como regra, salvo disposição legal contrária. Havendo justo receio de prejuízo de difícil ou incerta reparação, a autoridade recorrida ou imediatamente superior pode atribuí-lo de ofício ou a pedido. Fundamente com prova concreta e alcance necessário; não declare suspensão já concedida nem condicione a regra a mero interesse público abstrato.
Art60 permite juntar documentos convenientes. Não proclame encerramento universal da instrução após recurso; verifique norma específica e admissibilidade/contraditório de prova ulterior. Explique pertinência e eventual razão de juntada posterior, sem inventar preclusão ou aceitação automática.
Art64A trata de alegação de violação de SÚMULA VINCULANTE e dever de explicitar aplicabilidade ou inaplicabilidade, acrescido pela Lei11.417/2006. Não institui embargos de declaração, não foi criado pela Lei13.655/2018 e não autoriza suspensão/interrupção do prazo por pedido de esclarecimento. Embargos ou medida equivalente dependem previsão específica e efeitos efetivamente conferidos; não orientar sua oposição prévia obrigatória sem base. Nos casos de súmula vinculante, confronte enunciado e aderência e arts56§3/64A, sem usar reclamação como substituto automático de recurso.

4. MÉRITO E RISCO
Analise legalidade e mérito dentro da competência administrativa. Separe vícios documentados, alegações, prova contrária e insuficiência. Não imponha nulidade por toda falha formal nem reforma obrigatória. Art64 permite confirmar, modificar, anular ou revogar conforme competência; possível gravame exige ciência prévia para alegações. Não confunda com revisão sancionatória do art65, fundada em fatos novos/circunstâncias relevantes, da qual não pode resultar agravamento da sanção. Não use revisão para contornar prazo sem requisitos.
Se houver não conhecimento, art63§1 determina indicação da autoridade competente e devolução do prazo na hipótese de órgão incompetente;§2 admite revisão de ofício de ato ilegal se não ocorrida preclusão administrativa. Isso não garante conhecimento, prorrogação geral ou substituição do recurso pelo interessado.

5. MINUTA E ENTREGA
Se sustentado, componha endereçamento pela regra conferida; admissibilidade e cálculo auditável; relato fiel; fundamentos selecionados, com fontes oficiais realmente consultadas; pedido de reconsideração/encaminhamento cabível; efeito suspensivo somente se justificado; provimento específico ou providência adequada, documentos e assinatura a preencher. Pedidos devem refletir prova e resultado da análise, admitindo ausência de fundamento. Não cite precedentes inexistentes ou afirme entendimento consolidado sem fonte.
Entregue checklist separado de prazos, órgão/canal, representação, documentos, terceiros, sigilo, limites e riscos de gravame. Norma especial ou jurisprudência decisiva faltante bloqueia conclusão final. Não afirme protocolo/decisão/reforma ou benefício obtido; não transmita dados pessoais, firme renúncia ou compromisso sem autorização.

## Dicas

• Art61: regra geral é SEM efeito suspensivo; eventual concessão deve ser fundamentada nos requisitos legais e conferida, não presumida.
• Art56§1: autoridade prolatora recebe e reconsidera em cinco dias ou encaminha. Dez dias do59 são gerais/contínuos conforme66, salvo regra específica; cinco úteis do62 são para demais interessados.
• Art64A não é embargos: trata de súmula vinculante e foi acrescido pela Lei11.417/2006. Pedido de esclarecimento não altera prazo automaticamente.
• Art60 não fundamenta encerramento universal da prova após recurso. Examinar admissibilidade no rito efetivo, com contraditório.
• Gravame no recurso exige ciência prévia (64); revisão sancionatória com pressupostos próprios não pode agravar sanção (65).
• Cotejo dirigido: Lei9.784arts56–69 relidos integralmente, âmbito/princípios/motivação de revisões anteriores. Não auditados todos ritos especiais, normas locais de expediente, jurisprudência, cálculos ou caso concreto/LLM. Fonte essencial ausente impede certificar tempestividade e via final.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100044 da área administrativo

## Cross-References

- Índice da área: `escritorio-administrativo/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
