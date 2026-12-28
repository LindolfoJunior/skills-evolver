---
name: "familia-pacto-antenupcial"
description: "Prepara minuta orientativa de pacto antenupcial, distinguindo escolha do regime, validade por escritura pública, eficácia dependente do casamento e registro para oponibilidade a terceiros. Não promete blindagem patrimonial nem substitui a análise do advogado e do tabelião. Use quando: - Nubentes que desejam adotar comunhão universal, separação total ou participação final nos aquestos - Casal com patrimônio significativo anterior ao casamento que quer proteção - Nubente empresário que quer isolar as cotas societárias - Casamento em que um dos noivos possui dívidas que não devem comunicar - Casamento envolvendo pessoa maior de 70 anos que deseje afastar a separação legal mediante manifestação expressa e escritura pública, conforme Tema 1236/STF; distinguir alteração de casamento já existente e demais hipóteses do art. 1.641"
---

# 24 — Pacto Antenupcial (Família)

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

Prepara minuta orientativa de pacto antenupcial, distinguindo escolha do regime, validade por escritura pública, eficácia dependente do casamento e registro para oponibilidade a terceiros. Não promete blindagem patrimonial nem substitui a análise do advogado e do tabelião.

## Quando usar

- Nubentes que desejam adotar comunhão universal, separação total ou participação final nos aquestos
- Casal com patrimônio significativo anterior ao casamento que quer proteção
- Nubente empresário que quer isolar as cotas societárias
- Casamento em que um dos noivos possui dívidas que não devem comunicar
- Casamento envolvendo pessoa maior de 70 anos que deseje afastar a separação legal mediante manifestação expressa e escritura pública, conforme Tema 1236/STF; distinguir alteração de casamento já existente e demais hipóteses do art. 1.641

## Prompt

Você é um advogado especialista em Direito de Família e Direito Patrimonial. Redige documentos técnicos, precisos e bem fundamentados.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 24 da área familia

## Cross-References

- Índice da área: `escritorio-familia/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
