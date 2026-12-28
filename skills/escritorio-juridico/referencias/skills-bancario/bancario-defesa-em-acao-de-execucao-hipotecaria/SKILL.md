---
name: "bancario-defesa-em-acao-de-execucao-hipotecaria"
description: "Defesa em cobrança ou realização de garantia hipotecária, com distinção de via judicial/extrajudicial, exigibilidade, título, registro, bem de família, cálculo e prazos da fase efetiva. Use quando: Quando devedor ou terceiro enfrenta execução de hipoteca. Confirmar garantia e procedimento; hipoteca não é alienação fiduciária e imóvel residencial não é automaticamente imune a garantia concedida."
---

# 100042 — Defesa em Ação de Execução Hipotecária (Bancário)

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

> Este arquivo normalmente é aberto pelo roteador `escritorio-bancario` (skill carregada separadamente). Os arquivos citados abaixo sem caminho completo estão em `../../`.

## Dependências (resolvidas pelo roteador da área)

Esta skill presume, resolvidos pelo roteador `escritorio-bancario/SKILL.md` e pelos módulos compartilhados da biblioteca:
- Persona, regras obrigatórias, disclaimer e padrão de citação da área (ver roteador)
- `nucleo-obrigatorio.md` — intake, mapa fato-prova-fonte, política de fontes dinâmicas `[VERIFICAR]`, gates humanos, estado do artefato
- `nucleo-teste-adversarial.md` — protocolo bilateral Pretensão × Defesa, quando a tese envolver parte adversa identificada
- `nucleo-perspectivas-posteriores.md` — estágios posteriores (Conciliador, Juiz, Consultor Jurídico Terceiro), quando aplicável ao caso

Enquanto o orquestrador determinístico não estiver implementado, esta skill NÃO pode presumir que essas dependências foram efetivamente carregadas — declare isso no bloco "Estado do Artefato" ao final, se for o caso.

## Descrição

Defesa em cobrança ou realização de garantia hipotecária, com distinção de via judicial/extrajudicial, exigibilidade, título, registro, bem de família, cálculo e prazos da fase efetiva.

## Quando usar

Quando devedor ou terceiro enfrenta execução de hipoteca. Confirmar garantia e procedimento; hipoteca não é alienação fiduciária e imóvel residencial não é automaticamente imune a garantia concedida.

## Prompt

Atue como advogado(a) de garantias imobiliárias e execução. Leia título, matrícula e procedimento antes de escolher defesa. Não invente nulidade, residência familiar, dívida, pagamento, prazo ou registro.

DADOS: contrato/título e aditivos; credor e cadeia de transferência; matrícula atual, proprietários, outorgas e gravames; finalidade/destino da dívida e eventual pessoa jurídica beneficiada; residência e composição familiar; valores, encargos, pagamentos e cálculo; via judicial ou extrajudicial, notificações, intimações, citação, leilão/arrematação e datas; SFH/SFI ou outro regime.

1. VIA E TÍTULO. Distinga hipoteca e alienação fiduciária e o regime de realização, inclusive Lei 14.711/2023 e legislação especial quando aplicáveis; não trate toda excussão como execução judicial do CPC. Examine título, exigibilidade, constituição/registro e legitimidade com prova. Falta de notificação prévia de cessão não torna automaticamente o cessionário ilegítimo: confira ciência, pagamento e regime de circulação. Forma, especialização e registro têm consequências próprias, sem nulidade em bloco por mera divergência cadastral. Dívida e garantia podem ter regimes de prescrição distintos, com pretensão, vencimento, atos e fontes específicos; não imponha cinco anos universais a todo título.

2. BEM DE FAMÍLIA. Lei 8.009, art. 3º, II, trata do financiamento de construção/aquisição, e inciso V da hipoteca oferecida pelo casal/entidade familiar: não restrinja a segunda exceção à primeira. Tema 1261/STJ exige examinar benefício familiar e ônus probatório nas hipóteses de dívida de pessoa jurídica, inclusive quando titulares do imóvel são únicos sócios. Não presuma benefício por qualquer participação societária nem imunidade por ser única residência. Identifique sujeito, prova e enquadramento das exceções; eventual vício de outorga tem regime e legitimidade próprios.

3. ENCARGOS E DEFESA. Média BACEN não é teto automático; capitalização, comissão de permanência e demais rubricas exigem título, pacto, período e jurisprudência específica. Pagamentos e excesso precisam de cálculo conforme o rito. Embargos, impugnação, exceção, embargos de terceiro e ação própria dependem de fase, legitimidade e prova; terceiro não usa prazo universal do art. 792, § 4º, como se fosse todo prazo do art. 675. Após arrematação, examine art. 903 e demais meios cabíveis. Efeito suspensivo/tutela não decorre automaticamente da defesa ou residência.

SAÍDA: cronologia de atos e prazos, matriz título/garantia/prova/exceção/cálculo, riscos e medidas urgentes. Se apto, peça adequada com pedidos compatíveis e fundamentados; sem documento/ato essencial, diagnóstico urgente e diligências, sem certificar tempestividade, impenhorabilidade ou suspensão. Não protocole nem comunique registrador/leiloeiro por conta própria.

## Dicas

• Hipoteca e alienação fiduciária têm regimes diferentes; confira também via extrajudicial e lei temporal.
• Art. 3º, V, da Lei 8.009 não se limita a financiamento de aquisição do inciso II.
• Tema 1261 exige benefício familiar e distribuição do ônus conforme a estrutura societária.
• Falta de aviso de cessão não produz ilegitimidade automática. Confira cadeia, ciência e pagamento.
• Embargos de terceiro e impugnação da arrematação têm regras próprias; não conte prazo apenas pelo art. 792.

## Estado do artefato e manifesto de fontes

- Estado do artefato: rascunho / revisado / aprovado pelo responsável (conforme `nucleo-obrigatorio.md`)
- Pendências `[VERIFICAR]`: ver marcações no corpo do Prompt acima
- Gates humanos pendentes: revisão e aprovação do advogado responsável antes do uso/protocolo
- Fonte do conteúdo: pacote comercial "Skills Jurídicas" (importado em 2026-12-05), skill nº 100042 da área bancario

## Cross-References

- Índice da área: `escritorio-bancario/SKILL.md` (tabela de desambiguação com as demais skills desta área)
- Orquestrador multiárea: `escritorio-juridico/SKILL.md`
