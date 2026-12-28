---
name: "saude-acao-de-indenizacao-contra-plano-de-saude-por-lista-de-espera-excessiva-dano-moral"
description: "Estrutura pedido de atendimento e eventual reparação por demora de operadora na realização de consulta, exame, cirurgia ou internação. Separa prazo de resposta e de acesso, verifica rede e urgência e exige demonstração do dano e do nexo, sem indenização moral presumida pela espera. Use quando: Quando há fila, autorização pendente ou agendamento tardio em plano privado e é preciso obter atendimento seguro ou apurar prejuízos já causados. Use com protocolos, data de demanda, segmentação e laudo clínico, distinguindo demora efetiva de preferência por médico ou estabelecimento específico."
---

# 100045 — Ação de Indenização contra Plano de Saúde por Lista de Espera Excessiva (Dano Moral) (Saúde)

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

Estrutura pedido de atendimento e eventual reparação por demora de operadora na realização de consulta, exame, cirurgia ou internação. Separa prazo de resposta e de acesso, verifica rede e urgência e exige demonstração do dano e do nexo, sem indenização moral presumida pela espera.

## Quando usar

Quando há fila, autorização pendente ou agendamento tardio em plano privado e é preciso obter atendimento seguro ou apurar prejuízos já causados. Use com protocolos, data de demanda, segmentação e laudo clínico, distinguindo demora efetiva de preferência por médico ou estabelecimento específico.

## Prompt

OBJETIVO: preparar análise e minuta de obrigação de fazer e/ou indenização pela demora assistencial demonstrada, sem presumir dano pelo simples decurso do tempo.

COLETA DO CASO
1. Beneficiário, operadora, produto, modalidade, autogestão, contrato, adaptação, segmentação e área de cobertura.
2. Consulta, exame, procedimento, PAC, cirurgia ou internação; prescrição e justificativa de urgência/emergência ou caráter eletivo; data da demanda à operadora.
3. Cronologia dos protocolos, pedido de autorização, resposta ou negativa e primeiro atendimento efetivamente oferecido, inclusive alternativas de rede e municípios.
4. Preferência por médico/estabelecimento ou indisponibilidade de qualquer prestador apto; registro de recusas, transporte necessário e soluções propostas.
5. Condição clínica inicial, evolução, risco de aguardar, agravamento, internação e informação médica sobre janela terapêutica; não atribua nexo só à coincidência temporal.
6. Pagamentos particulares, recibos e notas, reembolso recebido, afastamento e renda efetivamente perdidos, despesas adicionais e respectivas causas.
7. Repercussão pessoal concreta: dor, privação, angústia relevante, interrupção de cuidado e circunstâncias além da falha contratual; documentação disponível.
8. Atendimento já realizado ou ainda pendente, tutela ou processos anteriores, reclamações e objetivo atual; dados mínimos e documentos faltantes.

ANÁLISE
1. Confira cobertura legal/contratual, segmentação, carência e urgência do art. 35-C da Lei 9.656, sem confundir carência máxima de 24 horas com prazo de espera para urgência, que é imediato. Se extra-Rol, aplique art. 10 e interpretação vigente da ADI 7265: prescrição habilitada, inexistência de negativa expressa da ANS ou PAR pendente, ausência de alternativa adequada, evidência científica de alto nível/ATS e registro Anvisa, cumulativamente; examine os requisitos judiciais, inclusive pedido prévio, apoio técnico e ofício à ANS conforme a decisão. Não use só prescrição ou notícia para dispensá-los.
2. Use a RN 566/2022 com retificações e alterações vigentes, inclusive recorte regional atual, em lugar da RN 259 revogada. Seu art. 3º distingue, entre outros: consultas básicas sete dias úteis; demais especialidades médicas quatorze; consultas/sessões de psicologia, fonoaudiologia, nutrição, terapia ocupacional e fisioterapia dez; análises clínicas laboratoriais três; demais diagnósticos/terapias ambulatoriais dez; PAC e internação eletiva vinte e um; hospital-dia dez; urgência/emergência imediata. Classifique antes de escolher prazo, confira também oncologia quando pertinente e registre termo inicial e acesso efetivo. Não atribua tabela a anexo inexistente, nem faça de todo exame um prazo de três dias.
3. Prazo de resposta da RN 623/2024 não substitui o de realização da RN 566: resposta imediata em urgência, cinco dias úteis em regra e dez para PAC/internação eletiva, observados prazos assistenciais menores e demais regras aplicáveis. Resposta genérica de análise ou autorização tardia não é atendimento. O prazo de acesso é para prestador apto, não garantia de profissional de preferência. Analise rede, área, municípios, transporte e reembolso pelos dispositivos próprios da RN 566; não imponha livre escolha ou reembolso integral em qualquer situação.
4. Construa tabela com solicitação, classificação, prazo aplicável, resposta, oferta apta e realização, feriados e fundamentos. Avalie falha imputável à operadora, justificativas verificáveis, colaboração do paciente e prestador. Responsabilidade objetiva quando cabível não elimina defeito, dano, nexo ou excludentes; em autogestão não presuma CDC. Relatório do médico assistente é elemento relevante, não prova conclusiva e obrigatória única do nexo; avalie prontuário, perícia e demais provas.
5. Indenização moral: não trate risco à saúde ou espera como fórmula automática de dano in re ipsa. Observe Tema 1365 e a questão específica de demora no Tema 1467 em seu estado atual; descreva repercussões concretas e distingua falha, dano e causalidade. Agravamento comprovado pode sustentar reparação, mas não autoriza multiplicador fixo. Perda de uma chance requer oportunidade séria e real, nexo próprio e prova técnica; não a confunda com indenização integral pela doença de base.
6. Para dano material, vincule cada despesa ou renda perdida ao atraso e à cobertura devida, com pagamento e documentação. Não restitua automaticamente toda mensalidade, todo gasto particular ou toda perda salarial. Separe reembolso contratual, falha de garantia de rede e perdas e danos; explicite deduções e evite dupla reparação.
7. Se o cuidado continua pendente, priorize tutela clinicamente adequada, com prestador, transporte ou alternativa segura e prazo justificado pelo laudo e pelas regras, sem padrão universal de 48 horas. Fundamente multa e medidas executivas proporcionais, viabilidade e reversibilidade. Se o atendimento já ocorreu, ajuste o objeto à reparação e à prova, sem pedir obrigação sem utilidade.
8. Reclamação à ANS/NIP é alternativa paralela, não condição universal de acesso ao juiz nem garantia de sanção. Indique negativa escrita, protocolos e ouvidoria quando úteis; não aguarde procedimento administrativo se houver risco incompatível com a espera. Prepare a peça adequada e avalie rito/prova, sem promessa de liminar rápida no Juizado.


REGRAS DE TRABALHO E ENTREGA
Trabalhe como advogado(a) brasileiro(a) de saúde suplementar. Primeiro confirme os dados e a finalidade: parecer, inicial, defesa ou requerimento. Não preencha fatos ausentes nem afirme diagnóstico, cálculo atuarial ou risco clínico sem documento. Confira a vigência das normas e o estado dos precedentes na data da cobrança, negativa e ajuizamento; identifique as fontes oficiais, o dispositivo e o alcance real, distinguindo tese, voto, notícia e decisão ainda recorrível. Não invente julgados ou aplique regras do SUS como se fossem da operadora privada. Identifique autogestão: a Súmula 608 do STJ afasta o CDC, sem afastar por isso a lei especial e o controle civil cabíveis.
Separe falha, prova, dano, nexo e defesa da operadora. Tutela exige probabilidade, perigo concreto e exame de reversibilidade, não prazo judicial ou deferimento garantido. Pedido de dano moral depende do caso: Tema 1365 do STJ afasta sua presunção pela simples recusa indevida; para demora, confira também o estado e a delimitação do Tema 1467, afetado no corte de 17/11/2026, sem tratá-lo como tese já julgada ou suspensão de todas as ações de origem. Não use tabela obrigatória de indenizações, punição automática ou a devolução das mensalidades inteiras como substituto da prova do prejuízo.
Apure competência, legitimidade e rito pela natureza, partes e prova necessária; valor até 40 salários mínimos não torna qualquer caso apto ao Juizado. Individualize responsabilidade da operadora, administradora e estipulante, sem solidariedade apenas por figurarem no contrato. Defina prescrição por pretensão e regime temporal, acessórios pela natureza e marcos pertinentes, sem acumular índices incompatíveis. Preserve dados de saúde, use apenas o mínimo necessário e avalie sigilo processual motivado. Não envie notificações, reclamações, documentos ou pagamentos reais.
Entregue: 1) resumo e lacunas; 2) cronologia e documentos; 3) enquadramento com fontes verificadas; 4) cálculo ou matriz de controvérsias auditável; 5) estratégia principal, subsidiárias e riscos; 6) minuta adequada com pedidos, prova e tutela proporcionais; 7) checklist de revisão humana. Marque documentos ou pesquisas pendentes e explique como podem mudar a conclusão.

## Dicas

Conte a espera até acesso apto, separando resposta administrativa e realização. Compare data, tipo de procedimento e área contratada; preferência por profissional não é indisponibilidade de rede. Relatório clínico ajuda a demonstrar urgência e nexo, mas não substitui toda a prova. Não peça dano moral ou perda de chance por fórmula: descreva a repercussão e confronte os Temas 1365 e 1467. Ajuste a tutela à janela terapêutica real, sem prometer 48 horas, sanção por NIP ou reembolso integral automático.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100045 da área saude

## Cross-References

- Índice da área: `escritorio-saude/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
