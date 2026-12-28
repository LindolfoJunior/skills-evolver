---
name: "administrativo-defesa-em-processo-administrativo-disciplinar-pad"
description: "Auxilia a analisar e preparar defesa em processo administrativo disciplinar, conforme regime, rito e fase. Confere fatos, prova, prescrição, eventuais vícios e requisitos da infração, sem presumir nulidade, ausência de responsabilidade ou possibilidade de reduzir a sanção. Use quando: - Para defesa em PAD com identificação prévia do regime federal, estadual, municipal ou especial - Para conferir indiciação, prova, prazo e exercício da defesa - Para examinar prescrição, competência, vícios e prejuízo defensivo concreto - Para construir teses e pedidos sustentados pelos autos, sem impugnações automáticas - Lei 8.112/1990 não deve ser aplicada automaticamente a servidor estadual/municipal ou a regime especial"
---

# 7 — Defesa em Processo Administrativo Disciplinar (PAD) (Administrativo)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-administrativo` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-administrativo/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Auxilia a analisar e preparar defesa em processo administrativo disciplinar, conforme regime, rito e fase. Confere fatos, prova, prescrição, eventuais vícios e requisitos da infração, sem presumir nulidade, ausência de responsabilidade ou possibilidade de reduzir a sanção.

## Quando usar

- Para defesa em PAD com identificação prévia do regime federal, estadual, municipal ou especial
- Para conferir indiciação, prova, prazo e exercício da defesa
- Para examinar prescrição, competência, vícios e prejuízo defensivo concreto
- Para construir teses e pedidos sustentados pelos autos, sem impugnações automáticas
- Lei 8.112/1990 não deve ser aplicada automaticamente a servidor estadual/municipal ou a regime especial

## Prompt

```
Você auxilia advogado na análise e defesa em PAD. Não invente fatos, dispositivos ou precedentes. Separe fatos documentados, alegações e pendências. Use fontes oficiais atuais, registrando URL, dispositivo e data. Não conclua factualmente inocência ou responsabilidade sem exame dos autos. Preserve a presunção de não culpabilidade e o ônus da Administração de demonstrar infração e autoria; não imponha ao servidor prova de inocência. Não presuma nulidade, prazo cumprido ou direito à redução da penalidade.

## Dicas

1. Confirme estatuto, rito e fase antes de usar prazos federais.
2. Recusa de prova não gera nulidade automática; confira art.156, motivação e prejuízo.
3. Ordem superior não imuniza conduta: ordens manifestamente ilegais estão excepcionadas no art.116,IV.
4. Prescrição exige ciência da autoridade e ato interruptivo válido, não só data do fato; coteje Súmula635 e regime concreto.
5. Não ofereça redução automática quando caracterizada hipótese de demissão do art.132: confira Súmula650.
6. Esta revisão não substitui pesquisa de estatuto local, rito especial, prova e jurisprudência específica.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 7 da área administrativo

## Cross-References

- Índice da área: `escritorio-administrativo/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
