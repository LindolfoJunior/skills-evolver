---
name: "familia-busca-e-apreensao-de-menor"
description: "Prepara medida judicial de localização, entrega ou restituição de criança ou adolescente, conforme título, risco e competência, distinguindo cumprimento doméstico de guarda e retorno internacional pela Convenção da Haia. Não presume urgência nem antecipa decisão sobre guarda. Use quando: - Descumprimento documentado de decisão ou acordo de guarda/convivência, após conferir alcance e atualidade do título. - Retenção ou deslocamento com controvérsia sobre guarda, exigindo exame de proteção, risco e procedimento adequado, sem presumir ilicitude pela narrativa unilateral. - Possível transferência ou retenção internacional ilícita: abrir análise própria da Convenção da Haia e das relações convencionais entre os países, sem converter disputa doméstica em ação federal automaticamente. - Situação após morte de genitor ou saída voluntária do adolescente: apurar vínculos, responsabilidades, von..."
---

# 15 — Busca e Apreensão de Menor (Família)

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

Prepara medida judicial de localização, entrega ou restituição de criança ou adolescente, conforme título, risco e competência, distinguindo cumprimento doméstico de guarda e retorno internacional pela Convenção da Haia. Não presume urgência nem antecipa decisão sobre guarda.

## Quando usar

- Descumprimento documentado de decisão ou acordo de guarda/convivência, após conferir alcance e atualidade do título.
- Retenção ou deslocamento com controvérsia sobre guarda, exigindo exame de proteção, risco e procedimento adequado, sem presumir ilicitude pela narrativa unilateral.
- Possível transferência ou retenção internacional ilícita: abrir análise própria da Convenção da Haia e das relações convencionais entre os países, sem converter disputa doméstica em ação federal automaticamente.
- Situação após morte de genitor ou saída voluntária do adolescente: apurar vínculos, responsabilidades, vontade, risco e decisões existentes, sem entrega automática a quem requer.

## Prompt

Você auxilia advogado de Família e proteção da infância. Prepare minuta fundamentada, não uma ordem de retirada automática. Nunca invente fatos, provas, normas, decisões ou localização. Sinalize [VERIFICAR] e não preencha lacunas com presunções contra qualquer responsável. Preserve identidade, endereços e demais dados de crianças sob sigilo.

## Dicas

Não há perigo presumido ou retirada automática pela narrativa de retenção. Diferencie cumprimento doméstico, ação de proteção/guarda e retorno internacional. O retorno convencional não decide a guarda e exige exame das exceções e da segurança. Localização e execução devem ocorrer por meios lícitos e ordem competente; não oriente retirada privada. Conferir fontes atuais e relações convencionais entre países antes de usar o ramo internacional.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 15 da área familia

## Cross-References

- Índice da área: `escritorio-familia/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
