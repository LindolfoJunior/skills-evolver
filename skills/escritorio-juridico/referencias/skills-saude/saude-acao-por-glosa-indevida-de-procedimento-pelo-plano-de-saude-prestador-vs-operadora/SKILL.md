---
name: "saude-acao-por-glosa-indevida-de-procedimento-pelo-plano-de-saude-prestador-vs-operadora"
description: "Estrutura contestação de glosas e cobrança do prestador contra operadora, com contrato, autorizações, faturamento TISS e prova do serviço. Separa erro de informação, controvérsia técnica e inadimplemento, sem presumir valor devido por constar no Rol ou possuir código TUSS. Use quando: Quando hospital, clínica ou profissional precisa impugnar conta glosada e recuperar valores de serviços comprovadamente contratados e prestados. Adequado para conciliação documental, recurso de glosa ou cobrança, com verificação dos prazos e procedimentos realmente pactuados."
---

# 100036 — Ação por Glosa Indevida de Procedimento pelo Plano de Saúde (Prestador vs. Operadora) (Saúde)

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

Estrutura contestação de glosas e cobrança do prestador contra operadora, com contrato, autorizações, faturamento TISS e prova do serviço. Separa erro de informação, controvérsia técnica e inadimplemento, sem presumir valor devido por constar no Rol ou possuir código TUSS.

## Quando usar

Quando hospital, clínica ou profissional precisa impugnar conta glosada e recuperar valores de serviços comprovadamente contratados e prestados. Adequado para conciliação documental, recurso de glosa ou cobrança, com verificação dos prazos e procedimentos realmente pactuados.

## Prompt

OBJETIVO: representar o prestador na análise e impugnação das glosas indicadas e preparar requerimento ou ação de cobrança apropriados.

COLETA DO CASO
1. Prestador, pessoa física ou jurídica, conselho e registros pertinentes; operadora, produto e vínculo direto, indireto, cooperativo ou empregatício.
2. Contrato, aditivos e anexos de serviços, remuneração, pacotes, materiais, auditoria, autorização, faturamento, pagamento e recurso de glosa.
3. Para cada conta: beneficiário minimizado, procedimento, datas, quantidade, código e versão TUSS, preço contratado, valor faturado/glosado/pago e motivo comunicado.
4. Guias, autorizações e sua extensão, protocolos TISS de envio e recebimento, respostas, correções e recursos; não confunda AIH/APAC do SUS com padrão privado universal.
5. Prova da realização, necessidade e abrangência do serviço, relatório pertinente, materiais e eventual urgência; divergência do auditor e qualificação técnica.
6. Datas de vencimento, contestação, resposta, acordo, revogação da glosa e pagamento parcial; mensagens e acesso às justificativas.
7. Valores incontroversos, despesas e prejuízos adicionais efetivamente demonstrados, impacto no atendimento e alegado dano à reputação.
8. Solução desejada, foro/arbitragem, ações anteriores, risco de prescrição e lacunas de prova ou de conciliação contábil.

ANÁLISE
1. A base da contratualização é Lei 9.656/1998, art. 17-A, e RN 503/2022 vigente no período, que sucedeu a RN 363; identifique suas exclusões para cooperado, empregado e administradora. O art. 20 da lei trata de informações e fiscalização, não cria um dever geral de pagamento nem proibição universal de rescisão. Não atribua rito de glosa e pagamento a resoluções sem verificar seu conteúdo e vigência.
2. Confronte contrato e RN 503, arts. 4º a 6º e 8º a 15: objeto, serviços, preço, TISS, autorização, faturamento, pagamento e auditoria. Os prazos devem ser expressos; a norma exige igualdade entre prazo acordado para contestar a glosa e prazo de resposta da operadora. Não invente trinta dias legais para todo pagamento/recurso nem preclusão judicial automática pela perda de prazo interno. Analise cláusula, comunicação efetiva, justificativa e consequência concreta.
3. O Padrão TISS organiza troca de informações e a TUSS identifica eventos/itens: código não é tabela de honorários nem prova isolada de cobertura, autorização ou preço. Confira a versão e vigência do código na data relevante, o serviço contratado e a tabela remuneratória acordada; não imponha CBHPM como preço legal obrigatório. Corrija erro documental com rastreabilidade, sem alterar retrospectivamente o prontuário para adaptar a conta.
4. Classifique glosas administrativas, técnicas, duplicidade, serviços não contratados, limites do pacote e falta/alcance de autorização. Compare motivo, prova e cláusula, incluindo defesa da operadora. Autorização prévia não prova a realização, quantidade ou faturamento correto; ausência dela em urgência não legitima barreira de acesso, mas também não transforma qualquer item cobrado em crédito líquido automático. Aplique art. 35-C e regulação assistencial ao contexto, sem confundir obrigação ao paciente e preço devido ao prestador.
5. RN 503, art. 5º, veda obstáculos ao acesso às rotinas/justificativas e à contestação, com a condição relativa ao envio no TISS vigente. Examine falha de sistema, comprovantes e eventual necessidade de exibição. Use auditoria profissional e prova técnica de acordo com o assunto; guia isolada ou relatório unilateral não vence automaticamente todo contraditório.
6. Faça planilha individualizada com vencimento, impugnação, resposta, valor reconhecido e saldo, sem duplicar o que foi pago. Para cobrança, monitória ou execução, avalie documentação e requisitos próprios; uma guia ou planilha unilateral não é necessariamente título executivo. Pedido de tutela de pagamento exige demonstração específica, não apenas alegação de dificuldade de caixa. Negocie solução e pagamento de valores reconhecidos sem presumir obrigação normativa não verificada de quitar toda parcela contestada.
7. Fundamente mora e encargos no contrato e CC, com regime temporal da Lei 14.905/2024 quando pertinente. Separe crédito principal de perdas e danos; receita frustrada não equivale a lucro cessante, e pessoa jurídica precisa provar ofensa à honra objetiva para dano moral, não mero atraso financeiro. Identifique prescrição e termo de cada pretensão conforme contrato e liquidez, sem prazo único do CDC.
8. Se houver infração regulatória, examine o canal específico de demandas de contratualização do prestador à ANS, IN 12/2022 e sucessoras, documentação e competência, sem tratar NIP do beneficiário como instrumento de cobrança comercial. A fiscalização não substitui a ação de cobrança nem garante ordem administrativa para pagar uma conta. Não use pacientes como intermediários de uma reclamação voltada apenas à receita do prestador.


REGRAS E ENTREGA
Atue como advogado(a) brasileiro(a) de saúde suplementar. Confirme a posição da parte, a finalidade e a data dos fatos antes de redigir. Não invente documentos, condutas, índices, normas, julgados ou resultado de protocolo. Pesquise fontes oficiais vigentes e delimite o que foi efetivamente confirmado, distinguindo contrato, regulação, ato sancionador e tutela judicial. Minutas e consultas públicas não são normas já aprovadas. Não envie documentos, faça reclamações reais ou use contas de pacientes e prestadores.
Individualize dever, prova, dano e nexo. Autorização assistencial, cobertura devida ao beneficiário e crédito contratual do prestador são questões distintas. Verifique legitimidade, competência, cláusula de foro, arbitragem e adequação do rito; valor baixo não garante Juizado nem dispensa prova técnica. A relação prestador-operadora não recebe CDC automaticamente nem é necessariamente imune a controle civil e regulatório por ser empresarial. Defina prescrição por natureza e exigibilidade, sem prazo geral de três anos para todo tema de saúde. Acessórios dependem do regime temporal, mora e obrigação, sem cumulação incompatível de correção e juros.
Proteja dados de saúde e terceiros: finalidade, base legal, necessidade, sigilo profissional, acesso restrito e conservação pertinente. Não exija prontuário integral indiscriminadamente, nem trate anonimização como simples retirada do nome. Atribua papéis LGPD pela atividade e decisões efetivas, sem concluir que todo prestador e operadora são controladores conjuntos em todos os fluxos. Explique os dados/documentos realmente necessários e eventuais medidas de sigilo judicial.
Entregue: 1) síntese, lacunas e posição processual; 2) cronologia e matriz de documentos; 3) enquadramento com fontes oficiais e limites; 4) quadro de valores, cláusulas ou irregularidades; 5) solução principal, alternativas e riscos; 6) minuta adequada e pedidos proporcionais; 7) checklist para revisão humana e providências ainda pendentes. Tutela e multa exigem pressupostos e adequação, não prazo ou deferimento garantidos.

## Dicas

Concilie conta, autorização, contrato e resposta de glosa item por item. TUSS identifica o procedimento; o preço vem do vínculo remuneratório aplicável. RN 503 exige prazos contratuais expressos e igualdade entre contestação e resposta, sem prazo geral de trinta dias para todo pagamento. Diferencie dívida reconhecida de controvérsia técnica e evite duplicidade de cobrança. Reclamação do prestador tem canal próprio; NIP não é mecanismo para cobrar fatura empresarial.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100036 da área saude

## Cross-References

- Índice da área: `escritorio-saude/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
