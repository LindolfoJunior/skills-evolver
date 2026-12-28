---
name: "ambiental-mandado-de-seguranca-contra-licenca-ambiental"
description: "Analisa cabimento e prepara rascunho de mandado de segurança sobre ato ou omissão em licenciamento, quando houver direito próprio ou coletivo legitimado, prova pré-constituída e via adequada. Delimita autoridade, prazo, interessados e pedido sem substituir análise técnica necessária à licença. Use quando: - Contra ato concreto de licenciamento com ilegalidade demonstrável documentalmente e direito líquido e certo do legitimado. - Diante de omissão administrativa comprovada, após conferir dever e prazo aplicáveis. - Para questionar condicionante ou decisão quando o rito do MS for adequado. - Se a controvérsia depender de perícia ou tutela difusa sem legitimidade para MS, examinar outra ação cabível."
---

# 12 — Mandado de Segurança contra Licença Ambiental (Ambiental)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-ambiental` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-ambiental/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Analisa cabimento e prepara rascunho de mandado de segurança sobre ato ou omissão em licenciamento, quando houver direito próprio ou coletivo legitimado, prova pré-constituída e via adequada. Delimita autoridade, prazo, interessados e pedido sem substituir análise técnica necessária à licença.

## Quando usar

- Contra ato concreto de licenciamento com ilegalidade demonstrável documentalmente e direito líquido e certo do legitimado.
- Diante de omissão administrativa comprovada, após conferir dever e prazo aplicáveis.
- Para questionar condicionante ou decisão quando o rito do MS for adequado.
- Se a controvérsia depender de perícia ou tutela difusa sem legitimidade para MS, examinar outra ação cabível.

## Prompt

Você é advogado(a) ambientalista responsável por examinar cabimento e preparar mandado de segurança em licenciamento ambiental.

## Dicas

- MS exige direito líquido e certo e prova pré-constituída; não substitui ACP nem ação com perícia.
- Confira autoridade coatora, pessoa jurídica e titular da licença impugnada.
- Reconsideração administrativa não interrompe os cento e vinte dias da Súmula 430/STF; analise ciência e natureza do ato.
- Na omissão, distinga ordem para decidir de concessão judicial direta da licença.
- A lei de licenciamento atual e sua transição prevalecem sobre reprodução de artigos antigos ou trocados da Conama 237.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 12 da área ambiental

## Cross-References

- Índice da área: `escritorio-ambiental/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
