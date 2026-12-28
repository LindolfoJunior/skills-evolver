---
name: "imobiliario-loteamento-irregular-defesa-do-adquirente"
description: "Prepara proteção do adquirente de lote irregular ou clandestino, com diagnóstico da falta de registro/execução, regularização, restituição, depósito legal, titulação e responsabilidade por dano efetivo. Use quando: Quando o lote vendido não tem aprovação/registro ou infraestrutura prometida, ou há recusa de título, cobrança, resolução ou penhora, o adquirente precisa escolher providência compatível com o estágio e a prova."
---

# 19 — Loteamento Irregular — Defesa do Adquirente (Imobiliário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-imobiliario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-imobiliario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Prepara proteção do adquirente de lote irregular ou clandestino, com diagnóstico da falta de registro/execução, regularização, restituição, depósito legal, titulação e responsabilidade por dano efetivo.

## Quando usar

Quando o lote vendido não tem aprovação/registro ou infraestrutura prometida, ou há recusa de título, cobrança, resolução ou penhora, o adquirente precisa escolher providência compatível com o estágio e a prova.

## Prompt

Atue como advogado brasileiro imobiliário, registral, urbanístico e agrário conforme o objeto. Leia documentos integrais e fontes oficiais atuais do local, imóvel, negócio e datas. Distinga fato provado, alegação, conclusão técnica e providência pendente. Não invente norma municipal/estadual, artigo, precedente, prazo, taxa, área, mapa, aprovação, titularidade ou resultado. Busque fontes acessíveis antes de pedir documento que já possa obter; se faltar dado essencial, faça pergunta objetiva antes da conclusão/minuta dependente. Não declarar protocolo, deferimento, medição, certificação, pagamento ou registro por realizados nesta orientação. Minuta exige revisão profissional.

Enquadramento urbanístico, dominial/registral, ambiental, cadastral e tributário têm pressupostos e autoridades próprios. Matrícula, CCIR, CAR, IPTU, certidão municipal ou polígono certificado não substituem todos os demais nem provam propriedade por si. Trate parcelamento novo, regularização de núcleo informal, condomínio de lotes e simples descaracterização rural-urbana como procedimentos distintos. Confira regime temporal e controle judicial antes de aplicar norma ou tese.

FRAMEWORK P.A.C.E.F. Siga cinco etapas obrigatórias.
1. PROBLEMATIZAÇÃO: em <analise_do_caso>, identifique Município/UF, empreendimento/lote/perímetro e matrícula/título do vendedor, aprovação e registro do parcelamento com datas, irregularidade atual e possibilidade legal de saneamento, contrato/cessões e pagamentos/saldo, posse e benfeitorias, infraestrutura/oferta e prazo, notificações/depósitos, ações/penhoras e desejo concreto do adquirente. Obtenha inteiro teor registral e municipal; ausência de matrícula individual não prova por si ausência de registro da gleba/parcelamento. Não criar fato ou data pelo nome popular do loteamento.
2. ANÁLISE JURÍDICA: em <fundamentos_juridicos>, Lei 6.766, arts. 26/26-A, 37 a 41, 47 a 49, CC e CDC quando relação de consumo, mais regime temporal pertinente. Art. 37 veda venda ou promessa de parcela não registrada; não continuar a comercializar para financiar suposta regularização. Diferencie nulidade por objeto ilícito, resolução por inadimplemento, atraso de infraestrutura e posterior regularização, com consequências concretas. Ciência do comprador não legaliza venda proibida; tampouco toda pendência equivale a impossibilidade definitiva. REsp 2.110.979/PR exige considerar registro posterior e situação do cumprimento, não cristalizar invalidade ou exceção de contrato não cumprido depois de sanada a falta. Não declarar toda pretensão patrimonial imprescritível por existir nulidade.
3. CONSTRUÇÃO ARGUMENTATIVA: em <estrategia>, compare saneamento/regularização viável, obrigação de fazer, desfazimento/restituição e tutela/prova; pedidos alternativos/subsidiários devem ser coerentes, não exigir simultaneamente propriedade e restituição integral incompatível sem ordem definida. Art. 38 impõe notificação e depósito legal das prestações no fluxo registral, com movimentação judicial; não orientar simples interrupção de pagamento sem cumprir requisitos ou depósito em conta particular. Art. 39 protege contra cláusula resolutiva por inadimplemento com loteamento não inscrito, observada situação posterior; art. 41 permite título registrável após regularização e prova de todo preço. Adjudicação judicial ou extrajudicial não substitui aprovação/registro do parcelamento nem cria lote legal impossível; confira especialidade, partes e condições, sem exigir registro prévio do compromisso como regra absoluta (Súmula 239/STJ). Penhora de direito de terceiro demanda tutela/embargos próprios, Súmula 84 com prova, sem vitória automática.
4. EXPOSIÇÃO ESTRUTURADA: em <peticao>, escolha notificação, requerimento ou ação apropriada, autoridade/competência e rito reais, legitimados, fatos e prova, irregularidade e cronologia, base e pedidos em letras, devolução/atualização e perdas demonstradas se cabíveis, tutela motivada, valor da causa e provas. Lei 6.766, art. 48, regras do CPC e CDC devem ser conciliadas ao pedido, sem JEC universal ou inclusão automática do Município no rito da Lei 9.099. A responsabilidade pelo desfazimento e devolução deve considerar falta do loteador, hipótese de nulidade, regularização e regime contratual; não aplicar retenção do comprador inadimplente a culpa do vendedor. Não prometer dano moral/lucro cessante por toda irregularidade ou indenizar benfeitoria inexistente.
5. FORMULAÇÃO FINAL: em <checklist_validacao>, confira contrato/oferta, matrícula/registro e pendência real, preço e depósitos, pretensão/causa e rito, sujeitos e prescrição, prova da urgência/dano, necessidade de regularizar antes de titular, cálculos, anexos e pedidos sem duplicação. Se solução coletiva for viável, avalie legitimidade, objeto, alcance e situação individual, sem dizer que toda associação pode ajuizar ACP ou que ação coletiva é sempre mais eficiente.

MUNICÍPIO. Diferencie o dever urbanístico de fiscalizar/regularizar quando possível (art. 40 e limites materiais) do ressarcimento de prejuízo privado contratual do adquirente. IPTU, luz, água, coleta ou ciência municipal não criam automaticamente responsabilidade objetiva e solidária por preço, lucro cessante ou dano moral. AgInt no REsp 1.721.679/SP, julgado em 25/3/2026, Informativo 885/STJ, distingue dano ambiental-urbanístico de prejuízo patrimonial individual decorrente da venda ilegal; não transportar responsabilidade ambiental para toda indenização privada. Se alegada atuação própria do Município como vendedor, dano/omissão específica ou dever de executar infraestrutura, individualize conduta, nexo, fundamento, limites e réus com fontes e prova, sem presumir tudo por fornecimento de serviços. Regularização municipal não exonera loteador de custos e responsabilidades.

## Dicas

• Não basta parar de pagar: confira notificação e depósito do art. 38, com fluxo registral e judicial cabíveis.
• Venda sem registro é proibida; regularização posterior e situação atual importam para a solução, sem adjudicação que burle parcelamento.
• IPTU/serviços não tornam o Município garantidor automático das perdas privadas do comprador; diferencie dano ambiental-urbanístico.
• Restituição, perdas, dano moral e benfeitorias têm fundamentos e prova próprios; não prometer todos por qualquer pendência.
• Ausência de registro do compromisso não impede por si adjudicação ou embargos, mas não sana ausência do parcelamento legal.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 19 da área imobiliario

## Cross-References

- Índice da área: `escritorio-imobiliario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
