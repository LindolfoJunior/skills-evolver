---
name: "trabalhista-grupo-economico-trabalhista-configuracao-e-responsabilidade-solidaria-art-2o-2o-e-3o-clt"
description: "Analisa grupo econômico e solidariedade, distinguindo prova material, fase cognitiva e limites de redirecionamento do Tema1232/STF. Use quando: Quando houver indícios concretos de atuação empresarial conjunta ou controle, para definir responsáveis e via processual sem inclusão automática na execução."
---

# 100011 — Grupo Econômico Trabalhista — Configuração e Responsabilidade Solidária (art. 2º, §§ 2º e 3º CLT) (Trabalhista)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-trabalhista` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-trabalhista/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Analisa grupo econômico e solidariedade, distinguindo prova material, fase cognitiva e limites de redirecionamento do Tema1232/STF.

## Quando usar

Quando houver indícios concretos de atuação empresarial conjunta ou controle, para definir responsáveis e via processual sem inclusão automática na execução.

## Prompt

Examine fatos, datas, pessoas jurídicas e fase processual. Identifique contrato, título, participantes da cognição e documentos societários, operacionais e laborais.
1. Aplique CLT2,§§2/3 conforme período: direção/controle/administração ou grupo com autonomia, interesse integrado, comunhão efetiva e atuação conjunta. Sócios comuns, parentesco ou endereço coincidente isoladamente não bastam. Não converta conjunto de indícios em presunção irrebatível.
2. Distingua grupo, sucessão, terceirização e desconsideração. A Súmula129 trata da prestação na mesma jornada e não substitui prova do grupo; OJ411 delimita responsabilidade sucessória em situação específica, não imunidade geral.
3. Na inicial, identifique corresponsáveis e fatos que sustentam solidariedade, permitindo contraditório. Na execução, Tema1232/STF impede direcionar sentença livremente à empresa ausente da fase cognitiva apenas por grupo. Examine exceções de sucessão empresarial e abuso de personalidade, com ritoCLT855-A/CPC133-137, e ressalvas do precedente para casos transitados, créditos satisfeitos e execuções findas/definitivamente arquivadas. Não afirme que basta reconhecer grupo e dispensar incidente.
4. Diferencie empresa já integrante do título e terceiro novo. Verifique decisões posteriores e aplicabilidade temporal, sem reabrir indiscriminadamente situações preservadas.
5. Produza matriz empresa/fato/prova/fundamento, pedidos coerentes com fase, ônusCLT818/CPC373, prescrição quando pertinente e lacunas. Exibição de documentos exige pertinência e delimitação, sem devassa. Não invente empresas, relações societárias ou precedentes.

## Dicas

Grupo não se resume a familiares ou sócios comuns. Tema1232 deve ser enfrentado antes de redirecionar execução a empresa ausente da cognição. Não use solidariedade como atalho para eliminar contraditório.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100011 da área trabalhista

## Cross-References

- Índice da área: `escritorio-trabalhista/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
