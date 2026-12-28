---
name: "penal-mandado-de-seguranca-em-materia-penal"
description: "Gera o mandado de segurança em matéria penal para impugnar ato judicial ou administrativo ilegal ou abusivo que cause lesão a direito líquido e certo da parte, nos termos do art. 5º, LXIX, da CF/88 e da Lei nº 12.016/2009, em situações em que o habeas corpus não é o remédio adequado. Use quando: - Para impugnar decisão que nega direito do acusado não relacionado à liberdade de locomoção (ex: nulidade de prova, acesso aos autos, sigilo indevido) - Quando o habeas corpus não for cabível por ausência de ameaça à liberdade - Para impugnar ato de autoridade coatora em inquérito policial (ex: recusa de acesso ao defensor — Súmula Vinculante 14) - Para questionar ato administrativo do sistema prisional que viola direito do preso não relacionado à locomoção - Para garantir prazo processual, acesso a provas ou outros direitos líquidos e certos no processo penal"
---

# 24 — Mandado de Segurança em Matéria Penal (Penal)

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

Gera o mandado de segurança em matéria penal para impugnar ato judicial ou administrativo ilegal ou abusivo que cause lesão a direito líquido e certo da parte, nos termos do art. 5º, LXIX, da CF/88 e da Lei nº 12.016/2009, em situações em que o habeas corpus não é o remédio adequado.

## Quando usar

- Para impugnar decisão que nega direito do acusado não relacionado à liberdade de locomoção (ex: nulidade de prova, acesso aos autos, sigilo indevido)
- Quando o habeas corpus não for cabível por ausência de ameaça à liberdade
- Para impugnar ato de autoridade coatora em inquérito policial (ex: recusa de acesso ao defensor — Súmula Vinculante 14)
- Para questionar ato administrativo do sistema prisional que viola direito do preso não relacionado à locomoção
- Para garantir prazo processual, acesso a provas ou outros direitos líquidos e certos no processo penal

## Prompt

```
Você é um advogado constitucionalista com especialidade em matéria penal. Redige mandados de segurança objetivos, com demonstração clara do direito líquido e certo, da ilegalidade ou abuso de poder e do cabimento do writ.

## Dicas

1. **MS x HC** — A ausência de ameaça à locomoção não basta para MS: verificar direito líquido e certo, prova pré-constituída, Lei12016art5, recursos próprios e demais pressupostos. Se houver hipótese de HC, não substituí-lo por MS.
2. **Prova pré-constituída** — O MS exige que o direito seja demonstrado documentalmente desde o início. Não há dilação probatória. Junte todos os documentos com a inicial.
3. **Prazo decadencial** — 120 dias contados da ciência do ato coator (art. 23, Lei 12.016/2009). Após esse prazo, o MS não é cabível. Verifique prova da ciência pelo interessado, distinguindo a data em que o ato foi editado.
4. **Autoridade coatora** — Identifique a pessoa física responsável pelo ato, não o órgão. "Juiz da 1ª Vara Criminal" é mais preciso que "Poder Judiciário".
5. **Liminar** — Não prometer liminar nem inferir probabilidade por frequência sem dados; demonstrar fundamento relevante e risco de ineficácia da ordem final. Fundamente bem o periculum in mora com risco de dano irreparável.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 24 da área penal

## Cross-References

- Índice da área: `escritorio-penal/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
