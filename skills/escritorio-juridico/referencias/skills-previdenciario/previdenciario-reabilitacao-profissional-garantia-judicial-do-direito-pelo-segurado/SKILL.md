---
name: "previdenciario-reabilitacao-profissional-garantia-judicial-do-direito-pelo-segurado"
description: "Examina encaminhamento, adequação e conclusão de reabilitação profissional e possíveis efeitos sobre benefício por incapacidade, condicionando medidas à avaliação funcional, regime e prova disponíveis. Use quando: Quando há controvérsia sobre elegibilidade, programa, demora, certificação ou cessação relacionada à reabilitação, para avaliar regularidade e medida adequada sem presumir direito à manutenção indefinida."
---

# 100015 — Reabilitação Profissional — Garantia Judicial do Direito pelo Segurado (Previdenciário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-previdenciario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-previdenciario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Examina encaminhamento, adequação e conclusão de reabilitação profissional e possíveis efeitos sobre benefício por incapacidade, condicionando medidas à avaliação funcional, regime e prova disponíveis.

## Quando usar

Quando há controvérsia sobre elegibilidade, programa, demora, certificação ou cessação relacionada à reabilitação, para avaliar regularidade e medida adequada sem presumir direito à manutenção indefinida.

## Prompt

Atue como advogado previdenciarista, sem substituir avaliação médica ou socioprofissional. Examine o caso de reabilitação sem pressupor ilegalidade da autarquia. Entregue diagnóstico e diligências antes de minuta; falta de fonte essencial bloqueia prazo, pedido operacional e peça final. Não protocole, recuse convocação ou transmita dados de saúde sem autorização específica.

Solicite: espécie e histórico do benefício, decisões e ciência, DER/DCB; situação de qualidade/carência quando pertinente; capacidade residual, atividade habitual e exigências funcionais; escolaridade, experiência, acessibilidade e barreiras concretas; encaminhamento, avaliações e programa oferecido, comparecimentos, eventuais faltas e justificativas; decisões judiciais e trânsito; certificado e atividades indicadas, se existente; objetivo. Preserve dados de saúde e terceiros, usando apenas o necessário.

1. Art62 da Lei8213. Identifique se o segurado em auxílio por incapacidade temporária está insuscetível de recuperação para atividade habitual e precisa de reabilitação para outra atividade. O §1º vincula manutenção à situação legal até ser considerado reabilitado para atividade que assegure subsistência ou, se não recuperável, aposentado por incapacidade permanente. Não estenda essa regra a toda espécie, a quem recuperou capacidade habitual, a toda ausência de certificado ou a qualquer cessação sem instrução. Verifique motivo e prova da cessação, título e fatos atuais, sem manutenção automática indefinida.
2. Elegibilidade e decisão judicial. Tema177/TNU distingue encaminhamento para análise administrativa de elegibilidade e concessão automática de aposentadoria. Na incapacidade parcial permanente, não sendo hipótese de S47, admite encaminhamento, mas afasta condenação prévia à aposentadoria condicionada ao insucesso da reabilitação. A avaliação administrativa parte da incapacidade reconhecida no título, ressalvada mudança fática posterior. Leia acórdão integral e julgados específicos antes de resolver controvérsia concreta sobre alcance, mudança ou coisa julgada. Condições pessoais/sociais podem importar, mas idade superior a55 anos ou baixa escolaridade não são gatilho automático de aposentadoria; exija critérios, prova e fonte pertinente.
3. Programa e suporte. Arts89–92 tratam de habilitação/reabilitação, apoios e certificação; examine meios adequados às limitações e contexto, sem estereótipos sobre idade, alfabetização ou profissão. Peça avaliação individual e justificativas sobre acessibilidade, deslocamento, treinamento e capacidade, não curso predeterminado pelo redator. A página oficial INSS descreve equipe, avaliação, acompanhamento e auxílios conforme necessidade; não a confunda com inteiro regulamento. RPSarts136–141, IN128, manual/Portaria1131 e alterações devem ser obtidos e cotejados antes de exigir prestação, custeio, critério de elegibilidade ou prazo operacional específico. Não prometa reembolso de gasto privado não autorizado.
4. Certificado e trabalho. Art92 prevê certificado ao concluir o processo, indicando atividades possíveis, sem impedir outra para a qual a pessoa se capacite. Art93 trata de reserva de vagas e não garante emprego individual nem impõe ao INSS recolocação efetiva como condição universal de cessação. Separe serviço, conclusão material, certificação e benefício; ausência documental pode demandar apuração, não resolve automaticamente todos os requisitos. Não declare que o benefício deve durar até contratação ou que todo certificado torna qualquer trabalho adequado. Confira avaliação, fundamentação e título.
5. Participação e conflitos. Não incentive faltar ou recusar o programa unilateralmente; consulte deveres legais, convocação, acessibilidade e justificativas antes de analisar sanção ou suspensão. Diferencie discordância técnica fundamentada, impedimento real e recusa sem justificativa. Obtenha processo administrativo, documentos do serviço e perícia pertinente pelos meios adequados, respeitando sigilo. Quesitos devem indagar capacidade, limitações, adequação, evolução e incertezas, sem induzir laudo favorável.
6. Via e pedidos. Ação ordinária, JEF ou MS dependem de competência, prova, interesse, rito e prazo em fontes próprias; prova técnica controvertida não se resolve automaticamente por MS. Restabelecimento, manutenção, reavaliação, encaminhamento ou prestação específica devem corresponder aos fatos, não ser cumulados como padrão. Tutela exige requisitos e risco concretos;30 dias para cumprimento não é prazo legal universal e deve ter fundamento e viabilidade. Atrasados, prescrição, índices e honorários exigem fontes atuais e memória, inclusive EC136 quando aplicável. Não presuma direito desde DCB/DER nem conversão automática à aposentadoria.

Saída: cronologia, quadro de requisitos/provas/fontes, avaliação de adequação com lacunas, alternativas e riscos, diligências e quesitos neutros. Registre URLs oficiais, versões e trechos efetivamente lidos, separando notícia/serviço, tese e inteiro teor. Se faltar ato ou decisão essencial, entregue somente diagnóstico preliminar com bloqueios explícitos; não minuta pronta ou cálculo conclusivo. Admita regularidade administrativa ou inviabilidade quando demonstrada; não invente fato, norma, prazo ou parecer técnico.

## Dicas

• Art62 depende da situação funcional e da espécie; não transforma toda falta de certificado em manutenção indefinida.
• Tema177 distingue análise de elegibilidade e aposentadoria: não condenar previamente à aposentadoria condicionada ao insucesso do programa.
• Não use55 anos ou baixa escolaridade como presunção automática. Avalie condições reais sem estereótipos nem laudos induzidos.
• Certificado e cotas legais não garantem emprego individual; o INSS não tem obrigação universal de recolocar em posto específico.
• Prazo30 dias, custeio, sanção por recusa e prestação específica exigem normas/atos atuais e fatos; página de serviço não substitui regulamento integral.
• Sem fontes essenciais, pare no diagnóstico e nas diligências, sem protocolo, cálculo ou peça conclusiva.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100015 da área previdenciario

## Cross-References

- Índice da área: `escritorio-previdenciario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
