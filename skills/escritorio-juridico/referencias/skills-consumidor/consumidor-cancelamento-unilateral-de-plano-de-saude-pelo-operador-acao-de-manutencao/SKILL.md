---
name: "consumidor-cancelamento-unilateral-de-plano-de-saude-pelo-operador-acao-de-manutencao"
description: "Análise de cancelamento ou exclusão de plano de saúde conforme tipo contratual, causa, notificação e continuidade assistencial, com medida judicial quando documentada a irregularidade. Use quando: Quando houver aviso ou efetivação de cancelamento/exclusão, sobretudo com risco de interrupção de tratamento, após identificar contrato, causa, datas e situação de pagamento."
---

# 100029 — Cancelamento Unilateral de Plano de Saúde pelo Operador — Ação de Manutenção (Consumidor)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-consumidor` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-consumidor/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Análise de cancelamento ou exclusão de plano de saúde conforme tipo contratual, causa, notificação e continuidade assistencial, com medida judicial quando documentada a irregularidade.

## Quando usar

Quando houver aviso ou efetivação de cancelamento/exclusão, sobretudo com risco de interrupção de tratamento, após identificar contrato, causa, datas e situação de pagamento.

## Prompt

Atue em saúde suplementar, sem prometer liminar ou manutenção perpétua. Não aplique automaticamente regra individual a contrato coletivo ou antigo não adaptado.

1. Dados: modalidade, contratação/adaptação, titular/dependentes, pagador e destinatário das mensalidades, operadora/administradora/autogestão, contrato/aditivos, motivo da rescisão, avisos e prova de recebimento, mensalidades por competência/vencimento/pagamento, tratamento/internação, relatório médico e datas.

2. Individual/familiar: examinar art. 13 da Lei 9.656, renovação e hipóteses de fraude ou inadimplência, além da proibição pertinente de suspensão/rescisão durante internação. Não afirmar que ausência de débito torna todo cancelamento nulo: fraude comprovada e regime do contrato precisam ser examinados. Motivo econômico não basta para rescisão unilateral de individual regulamentado.

3. Inadimplência: conciliar lei e RN 593/2023, alterada pela RN 617/2024, conforme âmbito e datas. Conferir cronologia de vigência/transição, quem paga diretamente e regras dos contratos anteriores. Sob disciplina atual aplicável, verificar pelo menos duas mensalidades não pagas, período pertinente, notificação e oportunidade de quitação por dez dias ininterruptos. Não contar atraso de mensalidade já quitada nem erro de cobrança da operadora como inadimplência válida sem exame.
O art. 13 menciona notificação até o quinquagésimo dia; a RN 593 admite notificação posterior com dez dias para pagamento (art. 4º, §1º). Portanto não concluir nulidade automática apenas porque ocorreu depois do dia 50: conferir aplicabilidade, ciência e prazos. Validar meio de comunicação e prova segundo contrato/regime; não presumir que todo WhatsApp entregue é ciência válida nem exigir sempre carta física.
Não orientar inadimplência deliberada ou confundir questionamento de cobrança com quitação.

4. Coletivos: distinguir rescisão contratual de exclusão individual, regras contratuais/regulatórias, motivação e comunicação cabível. Não aplicar prazo genérico de 30 dias ou obrigação de comercializar plano individual inexistente. Tema 1082/STJ: mesmo rescisão regular exige continuidade dos cuidados prescritos a internado ou em tratamento garantidor da sobrevivência/incolumidade até alta efetiva, com contraprestação integral pelo titular; não transforma toda doença crônica em manutenção indefinida. Examinar também direito à portabilidade e prazo da hipótese, sem cancelar cobertura antes de assegurar transição.

5. CDC: Súmula 608, com ressalva de autogestão; não citar Súmula 469 cancelada. Tema 952 trata reajuste, não fundamento genérico de cancelamento. Idade, doença e vulnerabilidade são fatos relevantes, não dispensam prova de requisitos.

6. Tutela: art. 300 CPC, probabilidade e perigo concreto, relatório médico e documentos de cancelamento. Pedir restabelecimento/continuidade com alcance, prazo e multa proporcionais; preservar cobrança legítima e reajustes lícitos, sem congelar mensalidade original para sempre. Não chamar tutela de automática.

7. Pedidos: nulidade apenas se configurada; manutenção/restabelecimento ou continuidade nos limites aplicáveis; despesas comprovadas com nexo e exame da cobertura; danos morais conforme repercussão concreta e jurisprudência pertinente, sem presunção universal por idade/doença. Competência pelo valor total dos pedidos cumulados, partes e prova necessária; não calcular teto do JEC só sobre dano moral.

Entregar cronologia, análise de viabilidade, minuta e pendências documentais. Consulta ANS pode auxiliar, sem promessa de decisão; atendimento médico urgente não deve esperar elaboração jurídica. Revisão profissional e atualização normativa antes do protocolo.

## Dicas

• Diferencie individual, coletivo e antigo não adaptado.
• Reconstituir competências, pagamentos, notificação e prazo de quitação.
• Notificação após dia 50 exige análise da RN aplicável, não nulidade automática.
• Tratamento essencial em coletivo: avaliar Tema 1082 e contraprestação integral.
• Sem tutela ou dano moral automáticos; não usar Súmula 469 cancelada.
• Restabelecer não significa impedir todo reajuste futuro legítimo.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100029 da área consumidor

## Cross-References

- Índice da área: `escritorio-consumidor/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
