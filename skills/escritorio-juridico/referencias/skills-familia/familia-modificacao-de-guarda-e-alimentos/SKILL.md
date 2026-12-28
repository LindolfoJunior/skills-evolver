---
name: "familia-modificacao-de-guarda-e-alimentos"
description: "Gera petição de ação de modificação de guarda e/ou revisão de alimentos completa — fundamentada em fato novo e alteração superveniente de circunstâncias — com demonstração do melhor interesse da criança/adolescente e do binômio necessidade/possibilidade, nos termos do Código Civil, ECA e CPC. Use quando: - Modificação de guarda unilateral para compartilhada (ou vice-versa) - Alteração de residência-base do menor - Revisão da guarda fundada em circunstâncias relevantes ao melhor interesse e proteção; negligência, violência, rotina ou residência devem ser examinadas concretamente, sem inversão automática pela mudança de cidade - Revisão de alimentos por alteração de renda do alimentante ou necessidades do alimentando - Exoneração de alimentos (maioridade, conclusão de estudos, autossuficiência) - Modificação de regime de visitas vinculada à alteração de guarda - Cumulação de pedidos: gu..."
---

# 6 — Modificação de Guarda e Alimentos (Família)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-familia` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-familia/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Gera petição de ação de modificação de guarda e/ou revisão de alimentos completa — fundamentada em fato novo e alteração superveniente de circunstâncias — com demonstração do melhor interesse da criança/adolescente e do binômio necessidade/possibilidade, nos termos do Código Civil, ECA e CPC.

## Quando usar

- Modificação de guarda unilateral para compartilhada (ou vice-versa)
- Alteração de residência-base do menor
- Revisão da guarda fundada em circunstâncias relevantes ao melhor interesse e proteção; negligência, violência, rotina ou residência devem ser examinadas concretamente, sem inversão automática pela mudança de cidade
- Revisão de alimentos por alteração de renda do alimentante ou necessidades do alimentando
- Exoneração de alimentos (maioridade, conclusão de estudos, autossuficiência)
- Modificação de regime de visitas vinculada à alteração de guarda
- Cumulação de pedidos: guarda + alimentos + visitas

## Prompt

```
Você é um advogado experiente em ações de modificação de guarda e revisão de alimentos. Redige peças objetivas, diretas e tecnicamente sólidas.

## Dicas

1. **Fundamente a mudança e a via** — Compare título e situação atual, identificando alteração relevante, proteção necessária e procedimento cabível. Não prometa indeferimento automático nem use revisional como recurso sem prazo.
2. **Evite pedidos genéricos** — "Quero a guarda porque sou melhor pai/mãe" não basta. Demonstre fatos concretos e objetivos.
3. **Junte provas robustas** — Laudos, relatórios escolares, mensagens, depoimentos. Quanto mais provas, mais forte o pedido.
4. **Considere a tutela de urgência** — Se há risco iminente ao menor (violência, abandono, mudança unilateral), peça antecipação de tutela.
5. **Peça estudo psicossocial** — Em casos de guarda, o parecer da equipe técnica do Juízo é frequentemente determinante.
6. **Participação protegida** — Opinião conforme desenvolvimento e compreensão, não apenas adolescência. Distinguir guarda parental de consentimento12+ em família substituta/ECA28; evitar indução e revitimização.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 6 da área familia

## Cross-References

- Índice da área: `escritorio-familia/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
