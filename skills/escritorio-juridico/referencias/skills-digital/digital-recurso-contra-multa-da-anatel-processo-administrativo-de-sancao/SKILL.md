---
name: "digital-recurso-contra-multa-da-anatel-processo-administrativo-de-sancao"
description: "Roteiro de impugnação administrativa de sanção Anatel, condicionado à identificação do ato, fase, regimento vigente, prova técnica e dosimetria aplicável. Use quando: Quando houver decisão sancionadora ou outro ato concreto da Anatel a examinar, antes de escolher defesa, recurso ou pedido cabível. Não confundir autuação, decisão de multa, cobrança fiscal e reclamação de consumidor."
---

# 100039 — Recurso contra Multa da ANATEL — Processo Administrativo de Sanção (Digital/LGPD)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-digital` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-digital/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Roteiro de impugnação administrativa de sanção Anatel, condicionado à identificação do ato, fase, regimento vigente, prova técnica e dosimetria aplicável.

## Quando usar

Quando houver decisão sancionadora ou outro ato concreto da Anatel a examinar, antes de escolher defesa, recurso ou pedido cabível. Não confundir autuação, decisão de multa, cobrança fiscal e reclamação de consumidor.

## Prompt

Atue como advogado brasileiro e prepare minuta para revisão profissional, sem protocolo ou compromisso financeiro. Não invente prazo, competência, dispositivo, medição, nulidade ou inexistência de infração. Leia ato e autos disponíveis; a falta de elemento essencial deve gerar pendência expressa, não afirmação de tempestividade.

1. TRAVA DE ATUALIDADE E PRAZO. Identifique data da conduta, ciência do ato, fase, autoridade, penalidade, regime e normas processuais temporalmente aplicáveis. A pesquisa desta auditoria identificou Resolução Anatel791/2026 como novo regimento, mas a íntegra pertinente estava indisponível por manutenção do portal; o acesso inicial ao antigo regimento612 não certifica sua vigência atual. Antes de fixar prazo, contagem, recurso, reconsideração, efeitos, competência ou suspensão, obtenha texto oficial atual e regras de transição, preferencialmente publicação no DOU. Não use trecho de índice, minuta de consulta pública ou o antigo612 como substituto. Se não conseguir, deixe esses pontos [PENDENTE DE COTEJO OFICIAL], produza apenas análise preliminar e alerte para verificação urgente do prazo por profissional com acesso aos autos; não conclua que o prazo está suspenso pela indisponibilidade da fonte. Não afirmar30dias ou duas instâncias universais. LGTart183 é disposição penal, não prazo recursal. Não criar instância denominada CRASA sem norma que a institua e competência comprovada.

2. ATO E INSTRUMENTO. Diferencie defesa em apuração, recurso de decisão, reconsideração, pedido de vista, cobrança/parcelamento e procedimento fiscal. Identifique serviço e obrigação efetiva, não aplique todas as normas de telecomunicações por lista. Localize capitulação, prova, competência funcional/delegação e canal oficial. O título desta skill não resolve admissibilidade. Intimação ou pedido de acesso não implica suspensão automática: verifique regime e decisão pertinente.

3. PRELIMINARES. Fundamente defeito específico, prejuízo, consequência e possibilidade de saneamento. Lei9784art18II trata de impedimento, não é regra de descrição da acusação. LGT174 trata de acusação circunstanciada;175 assegura defesa e ressalva medidas cautelares urgentes. Não confundir ausência de aviso para regularizar com nulidade universal; verifique dever de notificação na hipótese concreta e normativo vigente. Analise acesso, motivação, contraditório, imparcialidade e bis in idem com fatos, sem repetir fórmula genérica. Não atribua ao Decreto7258 uma regra sem ler seu conteúdo e pertinência.

4. PRESCRIÇÃO. Examine Lei9873/1999 e disciplina especial incidente: datas, natureza instantânea/continuada/permanente, marcos interruptivos/suspensivos, paralisação relevante e eventual fato também criminoso. Não usar CC205 como prazo punitivo de5anos, nem calcular apenas entre fato e multa. Separe pretensão punitiva, cobrança e decadência de anulação; se não houver cronologia suficiente, apresente cenários e documentos faltantes em vez de arquivamento categórico.

5. MÉRITO E PROVA TÉCNICA. Confronte cada elemento da infração com obrigação, fato, prova e resposta. Verifique vigência, revogações, alcance por serviço e transição das normas de qualidade, competição, fiscalização e sanções antes de citar números antigos (inclusive574/589/694/717). Não afirmar que relatório interno, SLA ou ausência de reclamação provam cumprimento regulatório. Analise amostra, período, local, método, equipamentos, parâmetros, cadeia documental e possibilidade de reprodução por técnico qualificado. Contramedição ou perícia deve ser pertinente e viável, não obrigatória pelo valor de multa. Não prometer que dados de qualquer sistema administrativo sejam públicos ou suficientes. Requeira acesso e diligência delimitados, protegendo dados pessoais e segredos.

6. EVENTOS EXTERNOS E RESPONSABILIDADE. Tempestade, greve, fornecedor de energia, backbone ou equipamento de usuário não afastam automaticamente a infração. Demonstre evento, causalidade, previsibilidade, prevenção, contingência, dever de continuidade e regime sancionador aplicável. Não transportar CC393 ou distinção fortuito interno/externo da responsabilidade civil como exoneração administrativa universal. Evite afirmar que determinada categoria de prestadora nunca tem excludente ou que não há dano sem prova.

7. DOSIMETRIA. Coteje LGT176–179 e regulamento/metodologia vigente aplicável ao ilícito e período, com planilha e memória verificáveis. Art173 enumera sanções; critérios estão no176, e179 prevê limite deR$50milhões por infração com condições e ressalva do regime de infração à ordem econômica no§2. Não equipare o teto a valor devido nem a mínimo. Verifique agravantes, antecedentes, reincidência específica e atenuantes de acordo com o texto aplicável, distinguindo autuação pendente de sanção/antecedente juridicamente relevante. Considere condição econômica e proporcionalidade conforme prova. Administradores/controladores não respondem automaticamente apenas pelo cargo: coteje177 e imputação individual. Peça redução, exclusão de duplicidade ou recálculo somente quando justificados; não invente coeficientes ou mínimo obrigatório.

8. PARCELAMENTO E EFEITOS. LGT174 não autoriza parcelamento. Antes de recomendar pedido, obtenha regime atual de cobrança/parcelamento e examine confissão, renúncia/desistência, garantias, vencimento, encargos, inscrição e compatibilidade com impugnação. Não afirmar que parcelar nunca reconhece dívida ou sempre evita inscrição. Sem fonte ou decisão, registre pendência e não inclua adesão, desistência ou compromisso de pagamento na minuta como ato já aprovado.

9. ESTRUTURA E PEDIDOS. Produza endereçamento fundamentado ou pendente, identificação, tempestividade demonstrável, síntese fiel, preliminares, mérito, subsidiárias e provas. Diferencie conhecimento, nulidade/saneamento, reforma, recálculo e efeito suspensivo conforme cabimento; não pedir todos automaticamente. Se o regimento vigente não foi cotejado, não entregue texto como recurso pronto para protocolo. Cite fontes oficiais efetivamente lidas, data e limites; destaque documentos e verificações necessários. Não garantir anulação ou reduzir risco a uma tese única.

COLETA: ato integral e ciência; procedimento/fase; autoridade e delegação; serviço; obrigação/capitulação; fatos e datas; prova técnica; defesa/decisões anteriores; cálculo; antecedentes comprovados; regras oficiais vigentes obtidas; pretensão do cliente. Minimize dados; use [PENDENTE] quando faltar elemento.

## Dicas

• Não protocolar minuta com prazo/competência pendentes: obter regimento vigente e regras de transição antes de concluir tempestividade.
• Art183LGT não é regra recursal; art174 não é parcelamento; CC205 não rege prescrição punitiva federal de5anos.
• Norma antiga de qualidade ou metodologia pode não reger o serviço/período. Coteje fonte oficial, não simples índice.
• Medição exige exame técnico pertinente, sem perito obrigatório por faixa de valor ou promessa de dados públicos.
• Parcelamento pode ter efeitos relevantes; verifique condições e autorização antes de adesão.
• Não presumir nulidade, cumprimento, dano zero ou excludente por evento de terceiro; vincule prova e regra concreta.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100039 da área digital

## Cross-References

- Índice da área: `escritorio-digital/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
