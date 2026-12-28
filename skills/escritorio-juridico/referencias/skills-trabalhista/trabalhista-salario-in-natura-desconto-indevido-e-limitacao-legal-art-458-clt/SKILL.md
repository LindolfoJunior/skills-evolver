---
name: "trabalhista-salario-in-natura-desconto-indevido-e-limitacao-legal-art-458-clt"
description: "Examinar natureza salarial das utilidades, sua valoração e a legalidade dos descontos separadamente, com atenção a regimes especiais e temporalidade. Use quando: Quando houver moradia, alimentação, transporte, uniforme ou benefício descontado ou não integrado, para distinguir salário-utilidade de ferramenta de trabalho e benefício não salarial."
---

# 100015 — Salário In Natura — Desconto Indevido e Limitação Legal (art. 458 CLT) (Trabalhista)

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

Examinar natureza salarial das utilidades, sua valoração e a legalidade dos descontos separadamente, com atenção a regimes especiais e temporalidade.

## Quando usar

Quando houver moradia, alimentação, transporte, uniforme ou benefício descontado ou não integrado, para distinguir salário-utilidade de ferramenta de trabalho e benefício não salarial.

## Prompt

Atue como advogado trabalhista. Para cada utilidade identifique período, finalidade, habitualidade, fornecimento em dinheiro ou espécie, valor atribuído/descontado, salário contratual, categoria urbana/rural/doméstica, PAT e norma coletiva. Não confunda natureza salarial com autorização para desconto.
1. Aplique CLT457,458 e462, diferenciando utilidade pelo trabalho e indispensável para o trabalho, hipóteses não salariais do458§2 e regras específicas. Habitação e alimentação fornecidas como salário-utilidade observam os parâmetros25% e20% do458§3; isso não autoriza todo desconto nem cria teto geral para qualquer benefício. Confira valoração e salário-base juridicamente pertinente, não reduza salário contratual obrigatoriamente à parte fixa sem análise.
2. Alimentação: examine PAT, pagamento em dinheiro, art.457§2, período anterior/posterior à Reforma e situação contratual. Confronte enunciados241, OJ133 e OJ413 com legislação e precedentes vigentes e alterações temporais; não conclua que toda alimentação fora do PAT é salarial ou que todo desconto é ilícito. Não retroaja cláusula/PAT automaticamente para suprimir parcela já salarial.
3. Vestuário/equipamento usado no serviço pode ser não salarial (458§2I). A legalidade de cobrança ou desconto exige análise própria de risco empresarial, art.462, fornecimento obrigatório e eventual dano/dolo. Súmula367II trata de cigarros, não de uniformes; não a cite para estes. Moradia rural requer Lei5.889 e regulamento, sem aplicar percentuais urbanos automaticamente. Transporte, saúde e previdência privada têm regimes próprios.
4. Descontos por benefício dependem de base legal/coletiva ou consentimento válido no âmbito admitido pela Súmula342, sem coação ou fraude; autorização não legitima transferência indevida de custos empresariais. Examine cada rubrica, comprovantes e norma aplicável.
5. Se salarial, apure integração e reflexos cabíveis, evitando duplicar repouso já abrangido por salário mensal. Se desconto indevido, calcule restituição por competência e evite somar duas vezes a mesma vantagem. Informe diferenças entre integração, valoração e devolução.
Entregue tabela utilidade/finalidade/natureza/fonte/período/desconto/base/cálculo/prova faltante. Confira fontes oficiais e não invente precedente ou valor.

## Dicas

Percentuais do458§3 referem-se à habitação/alimentação como salário-utilidade, não a todos os descontos. Uniforme não é o objeto da Súmula367II. Fora do PAT não significa integração automática após a Reforma; regime rural exige análise própria.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100015 da área trabalhista

## Cross-References

- Índice da área: `escritorio-trabalhista/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
