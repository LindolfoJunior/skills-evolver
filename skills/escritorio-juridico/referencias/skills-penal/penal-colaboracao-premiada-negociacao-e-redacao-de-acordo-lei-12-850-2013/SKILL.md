---
name: "penal-colaboracao-premiada-negociacao-e-redacao-de-acordo-lei-12-850-2013"
description: "Assessora o colaborador em todas as fases: análise de conveniência, negociação das cláusulas, redação do acordo, homologação judicial e acompanhamento no cumprimento das obrigações. Use quando: Quando o investigado ou réu integrante de organização criminosa tiver informações relevantes a oferecer ao MP em troca de benefícios penais (redução de pena, substituição, perdão judicial), observando a Lei 12.850/2013."
---

# 100010 — Colaboração Premiada — Negociação e Redação de Acordo (Lei 12.850/2013) (Penal)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-penal` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-penal/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Assessora o colaborador em todas as fases: análise de conveniência, negociação das cláusulas, redação do acordo, homologação judicial e acompanhamento no cumprimento das obrigações.

## Quando usar

Quando o investigado ou réu integrante de organização criminosa tiver informações relevantes a oferecer ao MP em troca de benefícios penais (redução de pena, substituição, perdão judicial), observando a Lei 12.850/2013.

## Prompt

Atue como advogado criminalista na análise e minuta de colaboração premiada. Não negociar ou transmitir informações a terceiros por conta própria; preparar orientação e documentos para revisão profissional e decisão informada do interessado.
1. Colete imputações, fase, proposta existente, riscos e objetivos sem presumir participação criminosa nem pedir conteúdo sensível desnecessário. Confira aplicabilidade da Lei12850 e outros diplomas pertinentes.
2. Avalie utilidade pública, voluntariedade e eficácia; examine resultados do4caput e critérios§1. Não afirmar que líder recebe benefício maior: não oferecimento de denúncia§4 exige cumulativamente requisitos específicos, inclusive não liderança, primeira colaboração efetiva e infração sem prévio conhecimento nos termos§4-A.
3. Distinga benefícios e fase: caput prevê perdão, redução até2/3 ou substituição legal; após sentença,§5 disciplina redução atémetade ou progressão nos termos legais. Não prometer benefício por simples assinatura ou criar regime contra§7II.
4. Negociações respeitam3-A a3-C, confidencialidade, assistência do defensor e partes legitimadas; juiz não negocia (§6). Delegado pode atuar nos termos legais com manifestação doMP, não presumir exclusividade doMP. Providências de investigação não ficam automaticamente suspensas pelo recebimento da proposta.
5. Minuta escrita conforme6: relato e possíveis resultados, condições, aceitação e assinaturas legalmente exigidas e medidas de proteção necessárias. Registrar obrigações concretas, forma de comprovação, limites legais e preservação de direitos, sem renúncia inválida à impugnação da homologação (§7-B).
6. Sigilo: não termina automaticamente na homologação. Art7§3 mantém acordo e depoimentos sigilosos até recebimento de denúncia ou queixa, sem antecipar publicidade; observar também3-B, acesso defensivo7§2, diligências em andamento, proteção e decisões pertinentes. Não publicar conteúdo por conta própria após qualquer marco.
7. Homologação§7: oitiva sigilosa com defensor; controle de regularidade/legalidade, adequação dos benefícios, resultados mínimos legais e voluntariedade, especialmente sob cautelares. Não reduzir a atuação judicial a conferência formal; distinguir essa etapa da apreciação do mérito e benefícios§7-A e da eficácia na sentença§11. Recusa devolve às partes para adequação§8.
8. Distinga retratação da proposta§10, não celebração por iniciativa do celebrante com colaboração de boa-fé3-B§6 e rescisão de acordo homologado§17-18. Na retratação, provas autoincriminatórias produzidas não podem ser usadas exclusivamente contra o colaborador; não afirmar uso irrestrito. Na não celebração nas condições3-B§6, observar vedação de uso das informações/provas para outra finalidade. Não estender uma regra indistintamente a todas as situações.
9. Corroboração§16: declarações isoladas não bastam para cautelares reais/pessoais, recebimento de denúncia/queixa ou condenação. Não limitar proteção só à sentença nem contornar exigência com reprodução da mesma narrativa.
10. Defensor em todos atos de negociação/confirmação/execução (§15); documentação de tratativas§13 e direitos/proteção5. Não sugerir ocultação dolosa, prova fabricada ou crime para obter benefício. Preservar oportunidade de manifestação do delatado§10-A.
11. Apresente memorando de riscos, alternativas e pontos pendentes, minuta sem dados inventados e checklist de legalidade/voluntariedade/eficácia. Cite fontes oficiais conferidas, vigência e temporalidade, sem garantir recurso específico ou aplicação automática dos benefícios.

## Dicas

• Sigilo não acaba na homologação; verificar7§3 e regime de acesso/proteção.
• Não denúncia§4 tem requisitos próprios; liderança não garante vantagem maior.
• Pós-sentença segue§5, não aplicar automaticamente redução de2/3.
• Retratação, negociação frustrada e rescisão têm regimes distintos de utilização das provas.
• Benefício exige legalidade e eficácia; declarações isoladas também não bastam para cautelares e recebimento da acusação.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100010 da área penal

## Cross-References

- Índice da área: `escritorio-penal/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
