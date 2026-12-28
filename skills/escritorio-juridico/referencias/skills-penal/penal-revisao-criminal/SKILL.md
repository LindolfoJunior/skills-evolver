---
name: "penal-revisao-criminal"
description: "Prepara revisão criminal após trânsito em julgado, enquadrada no CPP621, com competência pela matéria efetivamente julgada e fundamentos próprios, não como nova apelação. Use quando: - Quando a sentença condenatória transitada em julgado é contrária ao texto expresso da lei penal (art. 621, I, CPP) - Quando a condenação baseou-se em depoimentos, exames ou documentos comprovadamente falsos (art. 621, II, CPP) - Quando surgem novas provas da inocência do condenado após o trânsito em julgado (art. 621, III, CPP) - Para examinar nulidade efetivamente enquadrável no CPP621, sem presumir que toda nulidade não arguida autoriza revisão - Para pleitear absolvição, redução de pena ou mudança do regime após o trânsito em julgado"
---

# 35 — Revisão Criminal (Penal)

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

Prepara revisão criminal após trânsito em julgado, enquadrada no CPP621, com competência pela matéria efetivamente julgada e fundamentos próprios, não como nova apelação.

## Quando usar

- Quando a sentença condenatória transitada em julgado é contrária ao texto expresso da lei penal (art. 621, I, CPP)
- Quando a condenação baseou-se em depoimentos, exames ou documentos comprovadamente falsos (art. 621, II, CPP)
- Quando surgem novas provas da inocência do condenado após o trânsito em julgado (art. 621, III, CPP)
- Para examinar nulidade efetivamente enquadrável no CPP621, sem presumir que toda nulidade não arguida autoriza revisão
- Para pleitear absolvição, redução de pena ou mudança do regime após o trânsito em julgado

## Prompt

```
Você é um advogado criminalista experiente em revisão criminal. Redige ações de revisão criminal objetivas, com enquadramento preciso nas hipóteses do art. 621 do CPP e demonstração clara do fundamento revisional.

## Dicas

1. **Não há prazo** — A revisão criminal pode ser proposta a qualquer tempo após o trânsito em julgado (art. 622 CPP). Não há prazo decadencial ou prescricional para o pedido.
2. **"Nova prova" não é qualquer prova** — A jurisprudência exige que a prova seja efetivamente nova — ou surgiu após o trânsito em julgado, ou existia mas não estava disponível à defesa no processo original. Prova que simplesmente não foi produzida por desídia não é "nova prova".
3. **Vedação de reformatio in pejus** — O Tribunal não pode agravar a situação do revisando em revisão criminal (art. 626, parágrafo único, CPP). Isso é uma garantia absoluta — use-a nos pedidos.
4. **Competência cuidadosa** — Confira a cadeia decisória e quem examinou o mérito da questão revisional. Mera inadmissão no STJ não transfere competência. Consulte CF105,I,e, RISTJ240 e CPP624.
5. **Indenização civil** — Nos termos do art. 630 CPP, o tribunal, se o interessado requerer, pode reconhecer o direito à justa indenização pelos prejuízos sofridos. A liquidação ocorre no juízo cível (§1º), observadas as ressalvas do §2º. Não confundir reconhecimento do direito com fixação automática do valor, nem condicionar o pedido a período significativo de prisão.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 35 da área penal

## Cross-References

- Índice da área: `escritorio-penal/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
