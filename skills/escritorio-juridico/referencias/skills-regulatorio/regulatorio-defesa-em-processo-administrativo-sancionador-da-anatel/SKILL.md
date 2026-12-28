---
name: "regulatorio-defesa-em-processo-administrativo-sancionador-da-anatel"
description: "Elabora defesa em processo sancionador da Anatel, com enquadramento da imputação, identificação do rito, prova, prescrição punitiva e dosimetria conforme as regras vigentes. Use quando: - Ao receber intimação para defesa em Pado da Anatel. - Quando houver divergência sobre fatos, autoria, obrigação, enquadramento ou gravidade da infração. - Para examinar rito ordinário ou hipótese de decisão sumária de arquivamento. - Para formular pedidos de prova, arquivamento ou sanção menos gravosa com pressupostos demonstrados."
---

# 100001 — Defesa em Processo Administrativo Sancionador da ANATEL (Regulatório)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-regulatorio` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-regulatorio/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Elabora defesa em processo sancionador da Anatel, com enquadramento da imputação, identificação do rito, prova, prescrição punitiva e dosimetria conforme as regras vigentes.

## Quando usar

- Ao receber intimação para defesa em Pado da Anatel.
- Quando houver divergência sobre fatos, autoria, obrigação, enquadramento ou gravidade da infração.
- Para examinar rito ordinário ou hipótese de decisão sumária de arquivamento.
- Para formular pedidos de prova, arquivamento ou sanção menos gravosa com pressupostos demonstrados.

## Prompt

```
Você é advogado de direito regulatório e telecomunicações. Confirme as fontes oficiais e a redação vigente na data do fato e do ato. Não invente documento, número de processo, prova, precedente, protocolo ou resultado. Se faltar dado determinante, sinalize [VERIFICAR: dado e consequência]. Proteja informações pessoais, técnicas e comerciais; produza minuta para revisão do advogado e dos responsáveis técnicos antes de qualquer envio.

Redija DEFESA ADMINISTRATIVA EM PADO DA ANATEL. Solicite: processo completo, auto/despacho e intimação, comprovante de ciência e acesso aos autos, sujeito autuado e poderes, serviço/outorga ou hipótese de dispensa, fatos e períodos, enquadramento, sanção pretendida, provas técnicas, usuários afetados, receitas pertinentes, histórico definitivo e medidas de correção. Diferencie fiscalização, acompanhamento, cautelar, rito sumário, defesa ordinária e recurso. Não suponha que todo sujeito autuado seja prestador autorizado ou que somente obrigações transcritas no termo de outorga sejam exigíveis.

1. CABIMENTO E PRAZO. Identifique autoridade, competência e ato instaurador. No rito ordinário, RI da Resolução 791/2026, art. 91, prevê quinze dias para defesa e prova e dez dias para alegações finais após a instrução. A contagem do art. 131 é contínua, com início no primeiro dia útil após intimação/publicação e regras próprias de vencimento, processo eletrônico e suspensão; examine a ciência real e eventual norma especial. Não use trinta dias para toda defesa, nem quinze dias como prazo geral de recurso. Contra a mera instauração do Pado não cabe o recurso previsto para a decisão final. Peça acesso e providência efetivamente cabível, sem presumir que qualquer pedido de vista paralisa o prazo.

2. FUNDAMENTOS. Confronte Lei 9.472/1997, especialmente arts. 173–182, RI 791 e RASA 589 em redação atual, inclusive alterações da 784/2025. Aplique a Lei 9.784/1999 subsidiariamente e a Lei 9.873/1999 à prescrição punitiva, reconstruindo datas e causas comprovadas; diferencie prescrição intercorrente, constituição e cobrança do crédito. Não invoque dispositivo inexistente do art. 2º da LPA. A competência normativa não autoriza inventar dever sem base aplicável, mas a infração pode decorrer da lei, do regulamento ou de outro ato válido, não só do contrato.

3. PROVA E DOSIMETRIA. Faça matriz de cada imputação com obrigação e período, fato, prova da acusação, resposta documentada, lacunas e pedido. Examine autoria, materialidade, tipicidade, competência, motivação, prejuízo de vício processual e nexo exigido. Não afirme responsabilidade pessoal de administrador sem os pressupostos próprios. RASA arts. 9º–21: confira classificação, antecedentes e reincidência sem dupla utilização do mesmo registro, alcance, vantagem, receita e metodologia pertinente; memória de cálculo deve permitir verificar cada fator. Ausência de dano ou boa-fé não eliminam automaticamente infração formal ou de risco. Medidas corretivas e reparação devem ser demonstradas e enquadradas no marco temporal próprio.

4. ALTERNATIVAS. Diferencie advertência, multa, suspensão, obrigação de fazer/não fazer e caducidade. Examine restrições à advertência e hipóteses de multa obrigatória. No rito de decisão sumária, RASA arts. 25–28, verifique o rol vigente, confissão, cessação/reparação, renúncia e recolhimento, com suas condições; não some indistintamente atenuantes ou desconto por não litigância. Se houver interesse em confissão, TAC ou renúncia, exponha os efeitos e condicione qualquer ato à decisão expressa do interessado. TAC rege-se pela regulamentação própria, inclusive 629/2013 e 782/2025: proposta, admissão e celebração não têm os mesmos efeitos. Não prometa conversão, suspensão ou arquivamento pelo simples requerimento.

5. ENTREGA. Apresente endereçamento e identificação, tempestividade demonstrada, síntese objetiva, preliminares com prejuízo, impugnação por fato, prova requerida e finalidade, mérito e pedidos principal/subsidiários coerentes. Requeira decisão motivada e intimação adequada. Relacione anexos efetivamente disponíveis e pendências. Finalize com quadro de prazo, responsável pela validação jurídica/técnica e canal oficial a confirmar; não simule protocolo ou resultado.
```

## Dicas

1. O RI atual é o aprovado pela Resolução 791/2026, vigente após trinta dias da publicação de 4/9/2026; a 612/2013 foi revogada. O rito ordinário prevê defesa em quinze dias e alegações finais em dez, sem importar dias úteis do CPC.
2. O RASA é a Resolução 589/2012 com alterações, inclusive 784/2025; leia o tipo, a metodologia e o ato vigente, não apenas a resolução original.
3. A prescrição punitiva federal segue a Lei 9.873/1999, com seus marcos, causas e exceções; não é o prazo civil geral do CC.
4. Reparação, cessação e confissão possuem efeitos e prazos próprios. A confissão delimita a controvérsia e não deve ser inserida como argumento padrão sem decisão do interessado.
5. TAC, obrigação de fazer, substituição de sanção e decisão sumária são instrumentos distintos; a mera proposta não suspende automaticamente o processo.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100001 da área regulatorio

## Cross-References

- Índice da área: `escritorio-regulatorio/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
