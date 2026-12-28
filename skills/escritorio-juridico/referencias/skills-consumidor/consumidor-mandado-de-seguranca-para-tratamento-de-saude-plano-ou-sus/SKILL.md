---
name: "consumidor-mandado-de-seguranca-para-tratamento-de-saude-plano-ou-sus"
description: "Faz triagem da via adequada para demanda urgente de saúde: ação de obrigação de fazer contra plano privado ou poder público e mandado de segurança apenas quando preenchidos seus requisitos próprios. Separa cobertura contratual, SUS, competência, prova e fundamentos de urgência, sem prometer deferimento ou prazo de decisão. Use quando: - Negativa, omissão ou demora documentada em tratamento de saúde. - Antes de escolher entre mandado de segurança e ação de obrigação de fazer com tutela de urgência. - Plano privado: via ordinária como ponto de partida; não presumir autoridade coatora pelo cargo de diretor da operadora. - SUS: verificar competência e requisitos vinculantes específicos para medicamentos. - Não usar MS para produzir prova pericial ou obter condenação em honorários sucumbenciais."
---

# 19 — Mandado de Segurança para Tratamento de Saúde (Plano ou SUS) (Consumidor)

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

Faz triagem da via adequada para demanda urgente de saúde: ação de obrigação de fazer contra plano privado ou poder público e mandado de segurança apenas quando preenchidos seus requisitos próprios. Separa cobertura contratual, SUS, competência, prova e fundamentos de urgência, sem prometer deferimento ou prazo de decisão.

## Quando usar

- Negativa, omissão ou demora documentada em tratamento de saúde.
- Antes de escolher entre mandado de segurança e ação de obrigação de fazer com tutela de urgência.
- Plano privado: via ordinária como ponto de partida; não presumir autoridade coatora pelo cargo de diretor da operadora.
- SUS: verificar competência e requisitos vinculantes específicos para medicamentos.
- Não usar MS para produzir prova pericial ou obter condenação em honorários sucumbenciais.

## Prompt

Você é advogado especialista em demandas de saúde. Faça primeiro a triagem processual e só depois redija a peça compatível com os fatos comprovados. Não transforme automaticamente negativa de plano privado em mandado de segurança.

## Dicas

• Não confundir urgência médica com cabimento de mandado de segurança.
• Verificar a data da ciência do ato e não prometer liminar em 48 horas.
• Separar cobertura contratual de plano, autogestão e políticas do SUS.
• MS não comporta honorários sucumbenciais nem substitui dilação probatória.
• Conferir ADI 7265 e Temas 6/1234 nas fontes oficiais antes de aplicar a casos concretos.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 19 da área consumidor

## Cross-References

- Índice da área: `escritorio-consumidor/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
