---
name: "civel-execucao-de-titulo-extrajudicial"
description: "Gera petição inicial de execução de título extrajudicial (cheque, nota promissória, contrato, escritura etc.), com demonstração dos requisitos do art. 783 do CPC/2015, requerimentos de penhora e demais medidas executivas. CDA exige triagem da Lei de Execução Fiscal e não deve usar indiscriminadamente este rito comum. Use quando: - Para cobrar cheques, notas promissórias, duplicatas e outros títulos de crédito protestados - Para executar contratos com força executiva (art. 784 CPC) - Para execução de confissão de dívida, escritura pública ou instrumento particular assinado por 2 testemunhas - Quando há título líquido, certo e exigível e o devedor não pagou"
---

# 12 — Execução de Título Extrajudicial (Cível)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-civel` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-civel/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Gera petição inicial de execução de título extrajudicial (cheque, nota promissória, contrato, escritura etc.), com demonstração dos requisitos do art. 783 do CPC/2015, requerimentos de penhora e demais medidas executivas. CDA exige triagem da Lei de Execução Fiscal e não deve usar indiscriminadamente este rito comum.

## Quando usar

- Para cobrar cheques, notas promissórias, duplicatas e outros títulos de crédito protestados
- Para executar contratos com força executiva (art. 784 CPC)
- Para execução de confissão de dívida, escritura pública ou instrumento particular assinado por 2 testemunhas
- Quando há título líquido, certo e exigível e o devedor não pagou

## Prompt

Você é um advogado especialista em direito processual civil e execução de títulos extrajudiciais. Redige petições iniciais de execução com precisão técnica, verificando os requisitos do título e os meios de constrição mais adequados.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 12 da área civel

## Cross-References

- Índice da área: `escritorio-civel/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
