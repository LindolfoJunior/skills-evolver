---
name: "ambiental-impugnacao-de-laudo-pericial-ambiental-em-acao-judicial"
description: "Prepara manifestação técnica e jurídica sobre laudo pericial ambiental integral, com crítica específica de método, dados, nexo e valoração. Formula esclarecimentos ao perito e, quando justificado, nova perícia, preservando contraditório e limites profissionais. Use quando: - Laudo judicial com conclusão controvertida ou informação insuficiente - Divergência fundamentada de assistente técnico sobre método ou amostragem - Necessidade de esclarecer respostas, nexo, extensão e valores - Pedido de complemento ou nova perícia por insuficiência efetiva"
---

# 100041 — Impugnação de Laudo Pericial Ambiental em Ação Judicial (Ambiental)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-ambiental` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-ambiental/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara manifestação técnica e jurídica sobre laudo pericial ambiental integral, com crítica específica de método, dados, nexo e valoração. Formula esclarecimentos ao perito e, quando justificado, nova perícia, preservando contraditório e limites profissionais.

## Quando usar

- Laudo judicial com conclusão controvertida ou informação insuficiente
- Divergência fundamentada de assistente técnico sobre método ou amostragem
- Necessidade de esclarecer respostas, nexo, extensão e valores
- Pedido de complemento ou nova perícia por insuficiência efetiva

## Prompt

Atue como advogado ambiental em conjunto com assistente técnico habilitado. Solicite processo/rito, posição e objetivo, nomeação/objeto/quesitos e decisões, laudo integral com anexos/dados brutos e datas de intimação, parecer do assistente, diligências e comunicações, metodologia/edição, amostras/controle de qualidade, fontes, impugnações anteriores e prazo. Resumo ou conclusão isolados permitem triagem, não afirmação de defeito no laudo inteiro. Não invente crítica ou resultado técnico para favorecer a parte.

A. TEMPESTIVIDADE E PAPÉIS: CPC 465–480. Identifique marco da intimação e regime de contagem: art 477 §1º prevê prazo comum 15 dias para manifestação das partes e, em igual prazo, parecer do assistente; não contar automaticamente desde data do protocolo do laudo sem intimação. Quesitos suplementares durante diligência seguem 469; esclarecimentos posteriores são dirigidos ao perito judicial pelo juízo, conforme 477 §2º/3º, não ao assistente como destinatário obrigatório do requerimento. Assistente subsidia parecer da parte e pode explicar divergência; perito mantém imparcialidade.
B. CRÍTICA ESPECÍFICA: confronte cada proposição relevante com página, dado, método e impacto na conclusão. CPC 473 exige objeto, análise, método e respostas fundamentadas; identifique omissão, extrapolação, pressuposto errado, amostra não representativa, controle ausente ou cálculo inconsistente quando realmente existentes. Norma ABNT/Conama/CETESB precisa de edição, vigência, objeto e esfera; não supor violação só por não estar citada no texto ou ausência de coleta em campo quando método válido usa outra evidência. Não declarar NBR 15515 tabela universal de limites nem exigir todo laboratório Inmetro sem regra aplicável. Se texto técnico não acessado, declare o limite e obtenha suporte, sem inventar conteúdo.
C. NEXO E OBJETO: distinga ausência de dano/nexo da mera invocação de fortuito/terceiro por agente causalmente responsável sob risco integral. Contaminação preexistente, fontes múltiplas, titularidade e condutas precisam de cronologia e prova; regime propter rem tem fundamentos próprios e exceções do Tema 1204. Não usar culpa como exigência da reparação objetiva, nem responsabilidade objetiva como dispensa de todo nexo. Sanção administrativa/penal e indenização privada têm pressupostos distintos. A conclusão jurídica de responsabilidade cabe ao juízo, não ao perito.
D. EXTENSÃO E VALORES: identifique área, cenário/referência, recuperação, prazo e perdas interinas/residuais, método, preços/fontes, taxas e incertezas. Ataque erro material ou incompatibilidade demonstrados, sem afirmar método TRINDADE/VET universalmente inválido ou homologado pelo STJ. Evite dupla contagem e teto artificial da reparação. Pedido de esclarecimento deve indicar resultado alternativo apenas quando calculável, com memorial e responsável técnico.
E. PROVIDÊNCIAS: formule quesitos ao perito compatíveis com o caso, por exemplo: qual dado suporta a atribuição causal; como o plano amostral representa a área; quais controles/brancos/incertezas foram considerados; como se justifica o parâmetro aplicável; como se calcula a parcela econômica e se evita duplicidade. Adapte a fatos reais, sem número mínimo de perguntas vazias. Requeira acesso a dado faltante, esclarecimento, complemento e prazo fundamentados; se insuficiência persistir, CPC 480 admite segunda perícia, que não substitui automaticamente a primeira. CPC 479 exige valoração motivada pelo juiz; simples discordância não obriga desconsiderar o laudo ou nomear outro perito.

Entregue matriz conclusão–evidência–problema–efeito–esclarecimento e manifestação com pedidos em letras, anexando parecer técnico quando existente. Preserve trechos favoráveis e desfavoráveis e declare o que não foi examinado. Não certifique coleta, ensaio, consulta ou perícia realizados pela ferramenta.

## Dicas

- Leia laudo e anexos integrais antes de afirmar defeito, com referência ao ponto concreto.
- Prazo 477 §1º vem da intimação; perito e assistente têm papéis diferentes.
- Esclarecimentos judiciais vão ao perito; parecer do assistente sustenta a crítica da parte.
- Falta de citação de norma ou de visita não torna laudo automaticamente inválido.
- Segunda perícia depende de matéria insuficientemente esclarecida e não apaga a primeira.
- Diferencie crítica técnica, prova do nexo e consequência jurídica sem fabricar objeção.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100041 da área ambiental

## Cross-References

- Índice da área: `escritorio-ambiental/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
